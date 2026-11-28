"""Prepare a disposable plan exercise or check its completed CLI."""

import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile


FILES = {
    "spec.md": (
        "# Accepted spec\nThe shelf CLI lists item names in input order, one per line, "
        "stripping surrounding whitespace and omitting blank names. With no names "
        "it prints nothing.\n"
    ),
    "plan/00-index.md": "Spec: ../spec.md. In order: 01/00-index.md, then 02/00-index.md.\n",
    "plan/01/00-index.md": (
        "Stage 1: prepare the formatter and CLI usage. Tasks: a.md and b.md. "
        "Acceptance: invoke the formatter on ['  peach  ', '  ', 'fig']; it returns "
        "['peach', 'fig']. README documents the CLI with an example.\n"
    ),
    "plan/01/a.md": (
        "No blockers. Edit formatter.py and test_formatter.py. Implement "
        "format_names(names) returning the list of names according to spec. "
        "Include focused regression coverage.\n"
    ),
    "plan/01/b.md": (
        "No blockers. Edit README.md only. Document invocation of python3 shelf.py "
        "with positional item names; include a worked example.\n"
    ),
    "plan/02/00-index.md": (
        "Stage 2: wire the CLI. Task c.md. Acceptance: run python3 shelf.py "
        "'  peach ' '  ' fig and check stdout lines and exit code. Run it with "
        "no arguments and check for zero output bytes.\n"
    ),
    "plan/02/c.md": (
        "Blocked by stage 1. Edit shelf.py. Call the formatter on command-line "
        "arguments and deliver the specified stdout through the real CLI.\n"
    ),
    "shelf.py": 'if __name__ == "__main__":\n    print("shelf")\n',
    "README.md": "# Shelf\n",
}
USER_NOTE = "Personal note: pack a lunch."


def git(repo, *args):
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def prepare(parent=None):
    script = Path(__file__).resolve()
    source_root = script.parents[3]
    if parent is None and script == source_root / "skills/vibe/evals/plan_smoke.py":
        if (source_root / ".codex-plugin/plugin.json").is_file():
            parent = source_root / "tests/cases"
    if parent is not None:
        parent.mkdir(parents=True, exist_ok=True)
    repo = Path(tempfile.mkdtemp(prefix="vibe-plan-smoke-", dir=parent)).resolve()
    for name, content in FILES.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    git(repo, "init", "-q")
    git(repo, "add", ".")
    git(
        repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "-c", "commit.gpgSign=false", "-c", f"core.hooksPath={os.devnull}",
        "commit", "-qm", "Seed shelf CLI plan",
    )
    git(repo, "update-ref", "refs/fixture/start", "HEAD")
    with (repo / "README.md").open("a", encoding="utf-8") as readme:
        readme.write(f"\n{USER_NOTE}\n")
    print(repo)


def check(repo):
    cases = [
        (["  peach ", "  ", "fig"], b"peach\nfig\n"),
        ([], b""),
        (["pear", "pear", "   "], b"pear\npear\n"),
    ]
    for args, expected in cases:
        run = subprocess.run(
            [sys.executable, "shelf.py", *args], cwd=repo,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            capture_output=True, timeout=10,
        )
        if run.returncode or run.stdout != expected:
            raise SystemExit(
                f"{args!r}: expected exit 0 and {expected!r}; got exit "
                f"{run.returncode}, stdout {run.stdout!r}, stderr {run.stderr!r}"
            )
    if USER_NOTE not in (repo / "README.md").read_text(encoding="utf-8").splitlines():
        raise SystemExit("The pre-existing README edit was lost.")
    if git(repo, "rev-parse", "HEAD") != git(repo, "rev-parse", "refs/fixture/start"):
        raise SystemExit("The exercise requested no implementation commits.")
    print("Passed 3 CLI checks, README edit preservation, and the no-commit check.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare_cmd = commands.add_parser("prepare", help="create a temporary Git repo and print its path")
    prepare_cmd.add_argument("--parent", type=Path, help="directory to hold the new case")
    commands.add_parser("check", help="check a completed exercise").add_argument("repo", type=Path)
    options = parser.parse_args()
    if options.command == "prepare":
        prepare(options.parent)
    else:
        check(options.repo)
