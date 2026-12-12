"""Check that an installed vibe copy resolves its local Markdown references."""

from functools import cache
from pathlib import Path
import re
import sys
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


def runtime_files(package):
    """Validate symlinks before reading any Markdown, including the entry point."""
    files = set()
    for path in package.rglob("*"):
        relative = path.relative_to(package)
        if path.is_symlink():
            try:
                target = path.resolve(strict=True)
            except (OSError, RuntimeError):
                raise SystemExit(f"{relative}: broken or cyclic symlink") from None
            if not target.is_relative_to(package):
                raise SystemExit(f"{relative}: symlink escapes installed package")
            continue  # The target is already included under its canonical path.
        if path.name != ".DS_Store" and "__pycache__" not in relative.parts and path.is_file():
            files.add(path)
    return files


def check(package):
    package = package.resolve()
    files = runtime_files(package)
    entry = (package / "SKILL.md").resolve()
    if entry not in files:
        raise SystemExit(f"Missing installed entry: {package / 'SKILL.md'}")
    # Resolve repeated links once per invocation. Never share results across installs.
    resolve = cache(Path.resolve)
    pages = {path: re.sub(r"```.*?```", "", path.read_text(), flags=re.DOTALL)
             for path in files if path.suffix == ".md"}

    @cache
    def headings(path):
        return anchors(pages[path])

    edges = {}
    errors = []
    checked = 0
    for source in sorted(pages):
        edges[source] = set()
        for raw in re.findall(r"\[[^\]]*\]\(([^)]+)\)", pages[source]):
            link = urlsplit(raw)
            if link.scheme or link.netloc:
                continue
            checked += 1
            target = resolve(source.parent / unquote(link.path)) if link.path else source
            if not target.is_relative_to(package):
                errors.append(f"{source.relative_to(package)}: escapes installed package: {raw}")
            elif target not in files and not target.is_dir():
                errors.append(f"{source.relative_to(package)}: missing {raw}")
            elif link.fragment and target in pages and unquote(link.fragment) not in headings(target):
                errors.append(f"{source.relative_to(package)}: missing anchor {raw}")
            else:
                edges[source].add(target)

    reachable = {entry}
    pending = [entry]
    while pending:
        for target in edges.get(pending.pop(), ()):
            if target not in reachable:
                reachable.add(target)
                pending.append(target)
    for path in sorted(files - reachable):
        errors.append(f"Unreachable from SKILL.md: {path.relative_to(package)}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Resolved {checked} local links and anchors in installed copy {package}")


def package_argument():
    if len(sys.argv) == 2 and not sys.argv[1].startswith("-"):
        return Path(sys.argv[1])

    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path, help="path to the installed vibe directory")
    return parser.parse_args().package


if __name__ == "__main__":
    check(package_argument())
