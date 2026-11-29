"""Run the published CLI entry points against a copied skill and a disposable project."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]


class DeckScripts(unittest.TestCase):
    def setUp(self):
        cases = ROOT / "tests" / "cases"
        cases.mkdir(parents=True, exist_ok=True)
        case = tempfile.TemporaryDirectory(dir=cases, prefix="explainer-scripts-")
        self.addCleanup(case.cleanup)
        self.case = Path(case.name)
        self.skill = self.case / "installed" / "explainer-deck"
        shutil.copytree(ROOT / "skills" / "explainer-deck", self.skill)
        self.project = self.case / "project"
        subprocess.run(["git", "init", "--quiet", self.project], check=True)
        self.deck = self.project / "deck"

    def cli(self, script, *args):
        return subprocess.run([sys.executable, script, *args], cwd=self.project, text=True,
                              env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT)

    def generate(self, *args):
        return self.cli(self.skill / "scripts" / "new_deck.py", self.deck, *args)

    def build(self):
        return self.cli(self.deck / "build.py")

    def check(self):
        return self.cli(self.skill / "scripts" / "check_deck.py", self.deck)

    def success(self, result):
        self.assertEqual(result.returncode, 0, result.stdout)

    def failure(self, result, message):
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn(message, result.stdout)

    def replace_slides(self, markup):
        (self.deck / "_parts" / "10-content.html").write_text(markup, encoding="utf-8")

    def test_demo_builds_and_checks(self):
        self.success(self.generate())
        result = self.check()
        self.success(result)
        self.assertIn("12 页，0 个错误，0 个提醒", result.stdout)
        out = (self.deck / "index.html").read_text()
        self.assertIn("<title>同一张首页，第二次还要下载吗？</title>", out)
        self.assertNotIn("<!--FILE:", out)
        self.assertRegex(out, r'<div class="vl" data-n="[0-9]+" data-g="[0-9 ]+">')

    def test_escaped_titles_and_arbitrary_parts(self):
        title = 'R&D <v2> "alpha"'
        self.success(self.generate("--no-demo", "--title", title, "--parts", r'A\1,"B" & <C>'))
        out = (self.deck / "index.html").read_text()
        self.assertIn('<title>R&amp;D &lt;v2&gt; &quot;alpha&quot;</title>', out)
        self.assertIn('>R&amp;D &lt;v2&gt; &quot;alpha&quot;</h1>', out)
        self.assertIn(r'data-parts="A\1,&quot;B&quot; &amp; &lt;C&gt;"', out)
        self.success(self.check())

    def test_shorter_outline_keeps_demo_slides_within_range(self):
        self.success(self.generate("--parts", "第一,第二"))
        out = (self.deck / "index.html").read_text()
        self.assertIn('data-part="1"', out)
        self.assertNotRegex(out, r'data-part="[2-9]')
        self.success(self.check())

    def test_valid_nested_markup_and_svg_survive_both_commands(self):
        self.success(self.generate("--no-demo"))
        self.replace_slides("""<section data-title='测试' class='other slide'>
          <section><h2 data-heading class='r t'><em>标题</em></h2></section>
          <svg><g><rect/><path></path><circle /></g></svg>
          <p><img src='x'><br/><input disabled><wbr>内容</p>
          <aside data-id='1' class='formatted notes'><p><b>讲解</b>这里。</p></aside>
          </section>""")
        self.success(self.build())
        self.success(self.check())

    def test_missing_slides_or_real_notes_fail_both_commands(self):
        self.success(self.generate("--no-demo"))
        index = self.deck / "index.html"
        prior = index.read_text()
        self.assertIn("<title>未命名讲解</title>", prior)
        for body, message in [
            ("<div>No pages</div>", "没有幻灯片"),
            ("<section class='slide' data-title='x'><aside>其他</aside></section>", "aside.notes"),
            ("<section class='slide' data-title='外层'><section class='slide' data-title='内层'>"
             "<aside class='notes'>内层的备注</aside></section></section>", "外层"),
            ("<section class='slide' data-title='x'><aside class='notes'><b>&nbsp;</b>"
             "<!-- note --><script>1</script></aside></section>", "aside.notes"),
        ]:
            with self.subTest(body=body):
                index.write_text(prior)
                self.replace_slides(body)
                self.failure(self.build(), message)
                self.assertEqual(index.read_text(), prior)
                result = self.check()
                self.failure(result, message)
                self.assertIn("index.html 与当前页面或嵌入文件不一致", result.stdout)
                exact = "".join(p.read_text() for p in sorted((self.deck / "_parts").glob("*.html")))
                index.write_text(exact)
                self.failure(self.check(), message)

    def test_generator_propagates_failed_build(self):
        (self.skill / "assets" / "template" / "build.py").write_text("raise SystemExit(7)")
        result = self.generate()
        self.assertEqual(result.returncode, 7, result.stdout)
        self.assertNotIn("已生成", result.stdout)

    def test_title_and_reveal_rules_after_nested_section(self):
        self.success(self.generate("--no-demo"))
        self.replace_slides("""<section data-title='重复' class='other slide'>
          <section>引言</section><div><h2 data-id='4' class='r t'><em>一二三四五六七八九十一二三
          四五六七八九十一二三四五六七八九十</em><br/><i class='info'></i></h2></div>
          <i class='r' data-s='2'></i><aside class='notes'><p>备注</p></aside></section>
          <section class='slide' data-title='重复'><a data-jump='错'>跳转</a><aside class='notes'>备注</aside></section>""")
        self.success(self.build())
        result = self.check()
        self.failure(result, "data-title 必须非空且唯一")
        for message in ["标题手动换行", "放不进一行", "info 图标", 'class="r" 和 data-s', "找不到目标页"]:
            self.assertIn(message, result.stdout)

    def test_shared_and_part_styles_are_checked_by_declaration(self):
        self.success(self.generate("--no-demo"))
        css = self.deck / "deck.css"
        with css.open("a") as f:
            f.write(""":root { --test: #abc; color: #112233; }
                    @media print { .dupe { color: #ccaa33; } }
                    .test { mask-image: linear-gradient(#000, transparent); color: rgb(1,2,3); }""")
        (self.deck / "_parts" / "15-style.html").write_text("""
          <style media='all'>.dupe:hover {background:linear-gradient(var(--blue),var(--paper))}
               .scope > .label {border-left:12px solid var(--blue)}</style>
          <div style='color: hsl(20 30% 40%)'></div>
          <svg><path fill='#abcd' stroke='tomato'/><path fill='url(#fff)'/></svg>
          <script>
            document.querySelector('#abc')
            // A comment about #000 is allowed.
            const paint = '#112255'
          </script>""")
        (self.deck / "_parts" / "16-style.html").write_text("<style>.scope>.label{color:var(--ink)}</style>")
        self.success(self.build())
        result = self.check()
        self.failure(result, "#112233")
        for message in ["#ccaa33", "rgb(1,2,3)", "hsl(20 30% 40%)", "#abcd", "tomato", "#112255", "用了渐变", "左侧粗边框",
                        ".dupe 在", ".scope>.label 在"]:
            self.assertIn(message, result.stdout)
        self.assertNotIn("色值 #abc（", result.stdout)
        self.assertNotIn("色值 #000", result.stdout)
        self.assertNotIn("色值 #fff", result.stdout)

    def test_included_file_is_escaped_and_highlights_must_exist(self):
        self.success(self.generate("--no-demo"))
        (self.deck / "_data" / "例子.md").write_text("# Test\n**<item>** & data")
        source = """<section class="slide" data-title="file">
        <!--FILE:_data/例子.md#1=2;2=2--><aside class="notes">讲解。</aside></section>"""
        self.replace_slides(source)
        self.success(self.build())
        out = (self.deck / "index.html").read_text()
        self.assertIn('data-n="2" data-g="1 2"', out)
        self.assertIn("&lt;item&gt;", out)
        (self.deck / "_data" / "例子.md").write_text("# Changed\nupdated")
        self.failure(self.check(), "index.html 与当前页面或嵌入文件不一致")
        self.success(self.build())
        self.success(self.check())
        self.replace_slides(source.replace("#1=2;2=2", "#1=3"))
        self.failure(self.build(), "高亮行超出范围")


if __name__ == "__main__":
    unittest.main()
