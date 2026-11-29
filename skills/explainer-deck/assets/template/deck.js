/* explainer-deck runtime：缩放舞台、翻页和逐步出现、章节进度、讲者备注、讲者视图、深色切换。一般不用改。 */
(() => {
  const stage = document.getElementById('stage');
  const slides = [...document.querySelectorAll('.slide')];
  const PARTS = (document.body.dataset.parts || '').split(',').map(s => s.trim()).filter(Boolean);
  const STAGES = (document.body.dataset.stages || '').split(',').map(s => s.trim()).filter(Boolean);
  const hooks = window.DeckHooks || {};
  const params = new URLSearchParams(location.search);
  const presenter = params.has('presenter');
  const full = params.has('full');
  const localFile = location.protocol === 'file:';
  const targetOrigin = localFile ? '*' : location.origin;
  let cur = 0, step = 0;
  let speakerWindow;

  // 每个投影窗口只和自己打开的讲者窗口同步，两个同名演示可以独立排练。
  const peer = () => presenter ? window.opener : speakerWindow;
  function sendState() {
    const target = peer();
    if (target && !target.closed) target.postMessage({ type: 'deck-state', cur, step }, targetOrigin);
  }

  const fit = () => { const s = Math.min(innerWidth / 1920, innerHeight / 1080); stage.style.transform = `translate(-50%,-50%) scale(${s})`; };
  addEventListener('resize', fit); fit();

  slides.forEach(sl => {
    [...sl.querySelectorAll('.r')].forEach((el, i) => { if (!el.style.getPropertyValue('--i')) el.style.setProperty('--i', i); });
    const max = Math.max(0, ...[...sl.querySelectorAll('[data-s]')].map(e => +e.dataset.s));
    sl.maxStep = sl.dataset.steps ? +sl.dataset.steps : max;
    sl.querySelectorAll('svg .draw').forEach(p => { try { p.style.setProperty('--len', Math.ceil(p.getTotalLength()) + 2); } catch (e) {} });
    if (STAGES.length && sl.dataset.stage) {
      const r = document.createElement('div'); r.className = 'rail';
      STAGES.forEach(name => {
        const label = document.createElement('span');
        label.textContent = name;
        label.classList.toggle('here', name === sl.dataset.stage);
        r.appendChild(label);
      });
      sl.appendChild(r);
    }
  });

  const chrome = document.createElement('div'); chrome.id = 'chrome';
  chrome.innerHTML = `<div id="parts">${PARTS.map(() => '<i></i>').join('')}<span id="partname"></span></div>
    <div id="pg"></div><div id="stepdots"></div><div id="bar"></div>
    <div id="nav"><button data-go="-1" aria-label="上一步">←</button><button data-go="1" aria-label="下一步">→</button></div>`;
  stage.appendChild(chrome);
  chrome.querySelectorAll('#nav button').forEach(b => b.onclick = () => go(+b.dataset.go));
  const lb = document.createElement('div'); lb.id = 'lightbox'; lb.innerHTML = '<img alt="">'; document.body.appendChild(lb);
  lb.onclick = () => lb.classList.remove('on');

  /* 讲者视图 */
  const pv = document.createElement('div'); pv.id = 'pv';
  pv.innerHTML = '<div class="pvn"><div class="pvt"></div><div class="pvx"></div></div><div class="pvs"><b class="tm">00:00</b><span class="pg"></span><span class="st"></span><span class="nx"></span></div>';
  document.body.appendChild(pv);
  const t0 = Date.now();
  if (presenter) { document.body.classList.add('presenter'); setInterval(() => { const s = (Date.now() - t0) / 1000 | 0; pv.querySelector('.tm').textContent = String(s / 60 | 0).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); }, 1000); }
  const paintPv = () => {
    const sl = slides[cur];
    pv.querySelector('.pvt').textContent = sl.dataset.title || '';
    pv.querySelector('.pvx').innerHTML = sl.querySelector('.notes')?.innerHTML || '（这一页没有 notes）';
    pv.querySelector('.pg').textContent = `第 ${cur + 1} / ${slides.length} 页`;
    pv.querySelector('.st').textContent = sl.maxStep ? `第 ${step} / ${sl.maxStep} 步` : '';
    pv.querySelector('.nx').textContent = slides[cur + 1] ? '下一页：' + (slides[cur + 1].dataset.title || '') : '最后一页';
  };

  const paint = () => {
    const sl = slides[cur];
    sl.dataset.step = step;
    sl.querySelectorAll('[data-s]').forEach(e => e.classList.toggle('on', +e.dataset.s <= step));
    document.getElementById('stepdots').innerHTML = sl.maxStep ? Array.from({ length: sl.maxStep + 1 }, (_, i) => `<i class="${i === step ? 'on' : ''}"></i>`).join('') : '';
    hooks[sl.dataset.hook]?.step?.(sl, step);
    paintPv();
  };

  const show = (i, s = full ? -1 : 0, quiet = false) => {
    i = Math.max(0, Math.min(slides.length - 1, i));
    const prev = slides[cur];
    if (prev && prev !== slides[i]) { prev.classList.remove('active'); hooks[prev.dataset.hook]?.leave?.(prev); }
    const changed = cur !== i || !slides[i].classList.contains('active');
    cur = i; step = s < 0 ? slides[i].maxStep : Math.min(s, slides[i].maxStep);
    const sl = slides[i];
    if (changed) { sl.classList.remove('active'); void sl.offsetWidth; sl.classList.add('active'); if (!presenter) hooks[sl.dataset.hook]?.enter?.(sl); }
    stage.classList.toggle('cover', sl.hasAttribute('data-cover'));
    const part = +sl.dataset.part || 0;
    document.querySelectorAll('#parts i').forEach((e, k) => { e.className = k < part ? 'done' : k === part ? 'cur' : ''; });
    document.getElementById('partname').textContent = PARTS[part] || '';
    document.getElementById('pg').textContent = String(i + 1).padStart(2, '0') + ' / ' + slides.length;
    document.getElementById('bar').style.width = ((i + 1) / slides.length * 100) + '%';
    if (!presenter) history.replaceState(null, '', location.search + '#/' + (i + 1));
    paint();
    if (notes.style.display === 'block') notes.innerHTML = sl.querySelector('.notes')?.innerHTML || '（无备注）';
    if (!quiet) sendState();
  };
  const go = d => {
    const sl = slides[cur];
    if (!full && d > 0 && step < sl.maxStep) show(cur, step + 1);
    else if (!full && d < 0 && step > 0) show(cur, step - 1);
    else if (d > 0 && cur < slides.length - 1) show(cur + 1);
    else if (d < 0 && cur > 0) show(cur - 1, -1);
  };
  window.Deck = { go, show, get cur() { return cur; }, get step() { return step; }, slides };

  /* 深色：只能 D 键切换 */
  let dark = false;

  /* 备注抽屉（N） */
  const notes = document.createElement('div');
  notes.id = 'speaker-notes';
  notes.style.cssText = 'position:fixed;left:0;right:0;bottom:0;max-height:38vh;overflow:auto;background:var(--fill);color:var(--on-fill);font:18px/1.7 var(--sans);padding:24px 40px;z-index:900;display:none';
  document.body.appendChild(notes);

  addEventListener('message', e => {
    if (!e.source || e.source !== peer()) return;
    if (e.origin !== location.origin && !(localFile && e.origin === 'null')) return;
    if (e.data?.type === 'deck-ready' && !presenter) sendState();
    if (e.data?.type === 'deck-state' && Number.isInteger(e.data.cur) && Number.isInteger(e.data.step)) {
      show(e.data.cur, e.data.step, true);
    }
  });

  addEventListener('keydown', e => {
    if (e.target.closest('input,textarea')) return;
    const k = e.key;
    if (['ArrowRight', 'ArrowDown', ' ', 'PageDown', 'Enter'].includes(k)) { e.preventDefault(); go(1); }
    else if (['ArrowLeft', 'ArrowUp', 'PageUp', 'Backspace'].includes(k)) { e.preventDefault(); go(-1); }
    else if (k === 'Home') show(0); else if (k === 'End') show(slides.length - 1);
    else if (k === 'f' || k === 'F') document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();
    else if (k === 'n' || k === 'N') { const on = notes.style.display !== 'block'; notes.style.display = on ? 'block' : 'none'; if (on) notes.innerHTML = slides[cur].querySelector('.notes')?.innerHTML || '（无备注）'; }
    else if ((k === 's' || k === 'S') && !presenter) {
      if (!speakerWindow || speakerWindow.closed) {
        const url = new URL(location.href);
        url.searchParams.set('presenter', '');
        speakerWindow = window.open(url, '_blank', 'width=1100,height=720');
      } else { sendState(); speakerWindow.focus(); }
    }
    else if (k === 'd' || k === 'D') { dark = !dark; slides.forEach(s => s.classList.toggle('night', dark)); }
    else if (k === 'Escape') { lb.classList.remove('on'); notes.style.display = 'none'; }
  });
  let tx = 0; addEventListener('touchstart', e => tx = e.touches[0].clientX, { passive: true });
  addEventListener('touchend', e => { const d = e.changedTouches[0].clientX - tx; if (Math.abs(d) > 50) go(d < 0 ? 1 : -1); });
  let mt; addEventListener('mousemove', () => { stage.classList.add('mouse'); clearTimeout(mt); mt = setTimeout(() => stage.classList.remove('mouse'), 1800); });

  document.addEventListener('click', async e => {
    const c = e.target.closest('.cmd');
    if (c) {
      try {
        await navigator.clipboard.writeText(c.dataset.copy || c.textContent.trim());
        c.classList.add('copied');
        setTimeout(() => c.classList.remove('copied'), 1400);
      } catch {
        const range = document.createRange();
        range.selectNodeContents(c);
        const selection = getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
      }
      return;
    }
    const z = e.target.closest('.zoom');
    if (z) { const img = z.tagName === 'IMG' ? z : z.querySelector('img'); lb.querySelector('img').src = img.src; lb.classList.add('on'); return; }
    const j = e.target.closest('[data-jump]');
    if (j) { const t = slides.findIndex(s => s.dataset.title === j.dataset.jump); if (t >= 0) show(t); }
  });
  /* 悬停联动 */
  document.querySelectorAll('.linked').forEach(L => {
    const items = [...L.querySelectorAll('[data-link]')];
    items.forEach(e => {
      e.addEventListener('mouseenter', () => { L.dataset.hl = e.dataset.link; items.forEach(x => x.classList.toggle('on-hl', x.dataset.link === e.dataset.link)); });
      e.addEventListener('mouseleave', () => { delete L.dataset.hl; items.forEach(x => x.classList.remove('on-hl')); });
    });
  });

  addEventListener('hashchange', () => { const h = location.hash.match(/#\/(\d+)/); if (h && +h[1] - 1 !== cur) show(+h[1] - 1); });
  const m = location.hash.match(/#\/(\d+)/);
  show(m ? +m[1] - 1 : 0, full ? -1 : 0, true);
  if (presenter) peer()?.postMessage({ type: 'deck-ready' }, targetOrigin);
})();
