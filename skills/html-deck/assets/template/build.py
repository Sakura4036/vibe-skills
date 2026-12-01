"""把 _parts/*.html 按文件名顺序拼成 index.html。

额外功能：页面里写 <!--FILE:相对路径--> 会被替换成该文件的编辑器行（.vl），
Markdown 带简单语法高亮，其他文件原样转义。放在 .vsl 的 .vcode 里用。
要配合 edhl 钩子逐步高亮时，在路径后写 #步号=行号，用分号分隔，行号可以是范围：
<!--FILE:_data/spec.md#1=3;2=5-7;3=12-->
"""
import html
from pathlib import Path
import re
import sys

from deck_html import Document, slide_errors


def md_lines(text):
    out, fm, fence = [], 0, False

    def inl(e):
        e = re.sub(r'`([^`]+)`', r'<span class="c">`\1`</span>', e)
        return re.sub(r'\*\*([^*]+)\*\*', r'<b>**\1**</b>', e)

    for ln in text.split('\n'):
        e = html.escape(ln)
        if ln.strip() == '---' and fm < 2 and (fm == 1 or not out):
            fm += 1; out.append(f'<span class="m">{e}</span>'); continue
        if fm == 1:
            key, colon, value = e.partition(':')
            out.append(f'<span class="li">{key}</span>{colon}<span class="c">{value}</span>')
            continue
        if ln.startswith('```'):
            fence = not fence; out.append(f'<span class="m">{e}</span>'); continue
        if fence:
            out.append(f'<span class="c">{e}</span>'); continue
        if ln.startswith('#'):
            out.append(f'<span class="h">{e}</span>'); continue
        m = re.match(r'^(\s*)([-*]|\d+\.)(\s)(.*)$', e)
        out.append(f'{m[1]}<span class="li">{m[2]}</span>{m[3]}{inl(m[4])}' if m else inl(e))
    return out


def file_html(root, spec):
    rel, _, marks = spec.partition('#')
    path = (root / rel.strip()).resolve()
    if not rel.strip() or Path(rel.strip()).is_absolute() or root not in path.parents:
        raise ValueError(f'FILE 需要 deck 内的相对路径：{rel}')
    text = path.read_text(encoding='utf-8')
    lines = (md_lines(text) if path.suffix.lower() in ('.md', '.markdown')
             else [html.escape(line) for line in text.split('\n')])
    highlights = {}
    for mark in filter(None, marks.split(';')):
        match = re.fullmatch(r'\s*([0-9]+)\s*=\s*([0-9]+)(?:-([0-9]+))?\s*', mark)
        if not match:
            raise ValueError(f'{rel}：无效的步号或行号 {mark}')
        step, first, last = match.groups()
        start, end = int(first), int(last or first)
        if not 1 <= start <= end <= len(lines):
            raise ValueError(f'{rel}：高亮行超出范围 {mark}（共 {len(lines)} 行）')
        for n in range(start, end + 1):
            highlights.setdefault(n, []).append(str(int(step)))

    rendered = []
    for i, line in enumerate(lines, 1):
        groups = ' '.join(highlights.get(i, []))
        attr = f' data-g="{groups}"' if groups else ''
        rendered.append(f'<div class="vl" data-n="{i}"{attr}>{line or " "}</div>')
    return ''.join(rendered)


def render(root):
    parts = sorted((root / '_parts').glob('*.html'))
    source = ''.join(part.read_text(encoding='utf-8') for part in parts)
    return re.sub(r'<!--FILE:(.*?)-->', lambda m: file_html(root, m[1].strip()), source, flags=re.S)


def main():
    root = Path(__file__).resolve().parent
    try:
        out = render(root)
        slides = Document(out).slides()
        errors = list(slide_errors(slides))
        if errors:
            sys.exit('\n'.join(errors))
        (root / 'index.html').write_text(out, encoding='utf-8')
    except (OSError, ValueError) as exc:
        sys.exit(f'构建失败：{exc}')
    print(f'{len(slides)} slides → index.html')


if __name__ == '__main__':
    main()
