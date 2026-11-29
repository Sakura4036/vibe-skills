#!/usr/bin/env python3
"""Copy the example deck, or create a single cover slide with --no-demo."""

import argparse
from html import escape
from pathlib import Path
import re
import shutil
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dest", type=Path)
    parser.add_argument("--title")
    parser.add_argument("--parts", help="逗号分隔的章节名")
    parser.add_argument("--no-demo", action="store_true")
    args = parser.parse_args()
    dest = args.dest.resolve()
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        parser.exit(1, f"{dest} 已存在且不是空目录\n")

    parts = None
    if args.parts is not None:
        parts = [part.strip() for part in args.parts.split(",") if part.strip()]
        if not parts:
            parser.error("--parts 需要至少一个章节名")
    elif args.no_demo:
        parts = ["开场"]

    template = Path(__file__).resolve().parent.parent / "assets" / "template"
    shutil.copytree(template, dest, dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("index.html", "__pycache__", ".claude", ".DS_Store"))
    head = dest / "_parts" / "00-head.html"
    source = head.read_text(encoding="utf-8")
    if parts:
        attr = 'data-parts="' + escape(",".join(parts)) + '"'
        source = re.sub(r'(<body\b[^>]*?\s)data-parts="[^"]*"', lambda m: m[1] + attr, source)
    default_title = "未命名讲解" if args.no_demo else "同一张首页，第二次还要下载吗？"
    title = escape(args.title if args.title is not None else default_title)
    head.write_text(source.replace("<title>DECK_TITLE</title>", f"<title>{title}</title>"),
                    encoding="utf-8")

    demo = dest / "_parts" / "10-demo.html"
    if args.no_demo:
        demo.unlink()
        (dest / "_data" / "response.txt").unlink()
        (dest / "_parts" / "10-content.html").write_text(f'''<section class="slide cover-s" data-title="封面" data-part="0" data-hook="cover" data-cover>
  <canvas></canvas>
  <h1 class="t r">{title}</h1>
  <div class="sub r">副标题</div>
  <aside class="notes">开场要说的话。</aside>
</section>
''', encoding="utf-8")
    elif parts:
        # When a shorter outline is supplied, keep all sample pages in range.
        source = re.sub(r'data-part="(\d+)"', lambda m: f'data-part="{min(int(m[1]), len(parts) - 1)}"',
                        demo.read_text(encoding="utf-8"))
        demo.write_text(source, encoding="utf-8")

    result = subprocess.run([sys.executable, str(dest / "build.py")])
    if result.returncode:
        return result.returncode
    print(f"\n已生成：{dest}\n预览：在目标目录运行 python3 -m http.server 8811 --bind 127.0.0.1，然后打开 http://127.0.0.1:8811/index.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
