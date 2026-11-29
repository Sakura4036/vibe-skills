"""Check that an installed vibe copy resolves its local Markdown references."""

import argparse
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


def anchors(content):
    result = set()
    counts = {}
    for heading in re.findall(r"^#{1,6}\s+(.+)$", content, re.MULTILINE):
        base = re.sub(r"[^\w\s-]", "", heading.strip().lower()).replace(" ", "-")
        count = counts.get(base, 0)
        result.add(f"{base}-{count}" if count else base)
        counts[base] = count + 1
    return result


def check(package):
    package = package.resolve()
    if not (package / "SKILL.md").is_file():
        raise SystemExit(f"Missing installed entry: {package / 'SKILL.md'}")
    errors = []
    checked = 0
    for source in sorted(package.rglob("*.md")):
        content = re.sub(r"```.*?```", "", source.read_text(), flags=re.DOTALL)
        for raw in re.findall(r"\[[^\]]*\]\(([^)]+)\)", content):
            link = urlsplit(raw)
            if link.scheme or link.netloc:
                continue
            target = (source.parent / unquote(link.path)).resolve() if link.path else source
            checked += 1
            if not target.is_relative_to(package):
                errors.append(f"{source.relative_to(package)}: escapes installed package: {raw}")
            elif not target.exists():
                errors.append(f"{source.relative_to(package)}: missing {raw}")
            elif link.fragment and target.suffix == ".md" and unquote(link.fragment) not in anchors(target.read_text()):
                errors.append(f"{source.relative_to(package)}: missing anchor {raw}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Resolved {checked} local links and anchors in installed copy {package}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path, help="path to the installed vibe directory")
    check(parser.parse_args().package)
