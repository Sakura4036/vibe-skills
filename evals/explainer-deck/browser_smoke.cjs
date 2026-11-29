// node evals/explainer-deck/browser_smoke.cjs
// Needs Playwright, Chromium and Python with pypdfium2. Optional paths:
// PLAYWRIGHT_MODULE, CHROMIUM_EXECUTABLE, PYTHON.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { execFileSync } = require('node:child_process');
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');

const repo = path.resolve(__dirname, '../..');
const parent = path.join(repo, 'tests/cases');
fs.mkdirSync(parent, { recursive: true });
const testCase = fs.mkdtempSync(path.join(parent, 'explainer-browser-'));
const screenshots = path.join(testCase, 'screenshots');
const python = process.env.PYTHON || 'python3';
const title = 'C++ vector<int> & "引用"';
const base = 'http://deck.test';

function prepare() {
  console.log('Evidence directory:', testCase);
  fs.cpSync(path.join(repo, 'skills/explainer-deck'), path.join(testCase, 'skill'), { recursive: true });
  fs.mkdirSync(screenshots);
  for (const name of ['demo', 'blank']) {
    const args = name === 'blank' ? ['--no-demo', '--title', title] : [];
    execFileSync(python, ['skill/scripts/new_deck.py', name, ...args], { cwd: testCase, stdio: 'inherit' });
    execFileSync(python, ['skill/scripts/check_deck.py', name], { cwd: testCase, stdio: 'inherit' });
  }
}

async function state(page, index, step) {
  await page.waitForFunction(([i, s]) => window.Deck?.cur === i && Deck.step === s, [index, step], { timeout: 4000 });
}

async function navigation(page) {
  await page.goto(base + '/demo/index.html?full#/9');
  await state(page, 8, 4);
  await page.keyboard.press('ArrowRight');
  await state(page, 9, 2);
  await speakerSync(page, pathToFileURL(path.join(testCase, 'demo/index.html')).href);
  await speakerSync(page, base + '/demo/index.html');
  assert.equal(await page.locator('.active .glist .gon').count(), 1);
  assert.match(await page.locator('.active .vl.gon').innerText(), /content-type/i);
  const fromLink = await page.locator('.active .src a[href^="_data/"]').first().evaluate(async link => {
    const response = await fetch(link.href);
    return response.ok ? response.text() : null;
  });
  assert.equal(fromLink, fs.readFileSync(path.join(testCase, 'demo/_data/response.txt'), 'utf8'));
}

async function speakerSync(page, url) {
  await page.goto(url + '#/9');
  await page.keyboard.press('ArrowRight');
  await page.keyboard.press('ArrowRight');
  await state(page, 8, 2);
  const opened = page.waitForEvent('popup');
  await page.keyboard.press('s');
  const speaker = await opened;
  try {
    await state(speaker, 8, 2);
    await state(page, 8, 2);
    await speaker.keyboard.press('ArrowRight');
    await state(page, 8, 3);
    await page.keyboard.press('ArrowLeft');
    await state(speaker, 8, 2);
    assert.equal(await speaker.locator('#pv .pvx').innerText(), await page.locator('.active .notes').textContent());
  } finally { await speaker.close(); }
}

async function inspectSlides(page) {
  const slides = await page.locator('.slide').evaluateAll(nodes => nodes.map(slide => ({
    title: slide.querySelector('.t').textContent, steps: slide.maxStep, hook: slide.dataset.hook,
    printedDetails: [...slide.querySelectorAll('.seq [data-t]:last-child text, .chatbox .msg:first-child, .msg.done, .grid > .card:last-child > .k')]
      .map(element => element.textContent),
  })));
  assert.equal(slides.length, 12);
  for (const hook of ['seq', 'chat']) assert.ok(slides.some(slide => slide.hook === hook), 'missing ' + hook + ' demo');
  const active = page.locator('.slide.active');
  const settle = () => active.evaluate(slide => Promise.all(slide.getAnimations({ subtree: true })
    .filter(animation => animation.effect.getTiming().iterations !== Infinity)
    .map(animation => animation.finished.catch(() => {}))));
  for (const [index, slide] of slides.entries()) {
    await page.evaluate(i => Deck.show(i, 0), index);
    await settle();
    const bounds = await active.boundingBox();
    assert.ok(Math.abs(bounds.width - 1600) < 1 && Math.abs(bounds.height - 900) < 1, slide.title);
    const name = String(index + 1).padStart(2, '0');
    await page.screenshot({ path: path.join(screenshots, name + '-start.png') });
    if (slide.steps) await page.evaluate(([i, s]) => Deck.show(i, s), [index, slide.steps]);
    const timed = { seq: '.seq [data-t]', chat: '.chatbox .msg' }[slide.hook];
    if (timed) {
      await page.waitForFunction(sel => [...document.querySelectorAll('.active ' + sel)]
        .every(item => item.classList.contains('on')), timed, { timeout: 24000 });
    }
    if (timed || slide.steps) {
      await settle();
      await page.screenshot({ path: path.join(screenshots, name + '-final.png') });
    }
    if (timed) {
      const first = '.active ' + timed;
      await page.waitForFunction(sel => !document.querySelector(sel).classList.contains('on'), first, { timeout: 14000 });
      await page.waitForFunction(sel => document.querySelector(sel).classList.contains('on'), first);
    }
  }
  return slides;
}

async function verifyPrint(page, slides) {
  await page.goto(base + '/demo/index.html');
  await page.emulateMedia({ media: 'print' });
  const clippedMessages = await page.locator('.chatbox').evaluate(box => {
    const frame = box.getBoundingClientRect();
    return [...box.querySelectorAll('.msg')].filter(message => {
      const rect = message.getBoundingClientRect();
      return !rect.height || rect.top < frame.top || rect.bottom > frame.bottom;
    }).map(message => message.textContent);
  });
  assert.deepEqual(clippedMessages, [], 'clipped chat messages in print layout');
  const pdf = path.join(testCase, 'demo.pdf');
  await page.pdf({ path: pdf, preferCSSPageSize: true, printBackground: true });
  const output = execFileSync(python, ['-c',
    'import json, sys\nimport pypdfium2 as pdf\n' +
    'document = pdf.PdfDocument(sys.argv[1])\n' +
    'print(json.dumps([page.get_textpage().get_text_bounded() for page in document]))',
    pdf], { encoding: 'utf8' });
  const printed = JSON.parse(output);
  assert.equal(printed.length, slides.length, 'printed page count');
  const normalize = text => text.normalize('NFKC').replace(/\s+/g, '');
  for (const [index, slide] of slides.entries()) {
    for (const text of [slide.title, ...slide.printedDetails]) {
      assert.ok(normalize(printed[index]).includes(normalize(text)), 'missing from PDF page ' + (index + 1) + ': ' + text);
    }
  }
}

async function main() {
  prepare();
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_EXECUTABLE });
  try {
    const context = await browser.newContext({ viewport: { width: 1600, height: 900 } });
    const errors = [];
    context.on('page', tab => tab.on('pageerror', error => errors.push(error.message)));
    // Serve both decks from one origin and block external font fetches for repeatable offline checks.
    await context.route(/^https?:/, route => {
      const url = new URL(route.request().url());
      const match = /^\/(demo|blank)\/(index\.html|deck\.css|deck\.js|_data\/response\.txt)$/.exec(url.pathname);
      if (url.origin !== base || !match) return route.abort();
      return route.fulfill({ path: path.join(testCase, match[1], match[2]) });
    });
    const page = await context.newPage();
    await page.goto(base + '/blank/index.html');
    assert.equal(await page.locator('.slide').count(), 1);
    assert.equal(await page.locator('.active h1').textContent(), title);
    await navigation(page);
    const slides = await inspectSlides(page);
    await verifyPrint(page, slides);
    assert.deepEqual(errors, [], 'browser exceptions');
    console.log('PASS: 12 slides, PDF headings in order, speaker sync, full mode, cover title, looping demos and file highlights.');
  } finally { await browser.close(); }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
