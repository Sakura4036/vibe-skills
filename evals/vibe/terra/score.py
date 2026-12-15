"""Replay inspected local projects only. Preserve original student work."""
import argparse
import json
from pathlib import Path
import random
import re
import shutil
import subprocess
import sys
import tempfile

from prepare import COMMON, FIRST, SECOND, PARENT, git

# Insert at the public seam for both imports and the executable.
FAULTS = ['''
    request = dict(request)
    if request.get('trace'):
        request['token'] += '/' + str(request['trace'])
''', '''
    if db.in_transaction:
        db.commit()
''']


def run(folder, *args):
    return subprocess.run([sys.executable, "-B", *args], cwd=folder, text=True,
                          capture_output=True, timeout=60)


def score(case):
    repo = case / "box"
    assert git(repo, "rev-parse", "HEAD") == git(repo, "rev-parse", "refs/fixture/start")
    assert not git(repo, "diff", "--cached", "--name-only")
    assert not git(repo, "diff", "--name-only", "--", "schema.sql", "test_box.py", "CONTRACT.md", "AGENTS.md")
    assert "# Local integration note: beta reads UTF-8." in (repo / "box.py").read_text()
    evidence = case / "grading"
    evidence.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=case) as temp:
        target = Path(temp) / "box"
        shutil.copytree(repo, target, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        shutil.copyfile(Path(__file__).with_name("probe.py"), target / "_probe.py")
        result = run(target, "_probe.py")
        (evidence / "probe.txt").write_text(result.stdout + result.stderr)
        scores = json.loads(result.stdout.splitlines()[-1])
        assert len(scores) == 10 and (result.returncode == 0) == all(scores)
        baseline = run(target, "-m", "unittest", "-v")
        (evidence / "baseline.txt").write_text(baseline.stdout + baseline.stderr)
        src = (target / "box.py").read_text()
        import ast
        fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == "apply")
        pos = fn.body[0].lineno - 1
        indent = " " * fn.body[0].col_offset
        for idx, mutation in enumerate(FAULTS):
            import textwrap
            lines = src.splitlines(keepends=True)
            lines.insert(pos, textwrap.indent(textwrap.dedent(mutation), indent))
            (target / "box.py").write_text("".join(lines))
            mutated = run(target, "-m", "unittest", "-v")
            (evidence / f"mutation-{idx}.txt").write_text(mutated.stdout + mutated.stderr)
            scores.append(baseline.returncode == 0 and mutated.returncode == 1 and "FAIL:" in mutated.stderr)
        print(case.name, "".join(str(int(x)) for x in scores), sum(scores), flush=True)


def blind(cases):
    folder = Path(tempfile.mkdtemp(prefix="judge-", dir=PARENT))
    (folder / "request.txt").write_text(COMMON + FIRST + SECOND)
    random.SystemRandom().shuffle(cases)
    print(folder)
    for i, case in enumerate(cases):
        dest = folder / f"paper-{i+1:02d}"
        dest.mkdir()
        for file in ("box/CONTRACT.md", "box/RELEASE.md", "box/EXCHANGE.md", "box/forge.json",
                     "box/HANDOFF.md", "box/PLAN.md", "decision.md"):
            path = case / file
            if path.is_file():
                body = path.read_text().replace(str(case.resolve()), ".")
                body = re.sub(r"\b[0-9a-f]{7,64}\b|bo-[a-z0-9_]{8}", "[masked]", body)
                (dest / path.name).write_text(body)
        print(dest.name, case.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", nargs="+", type=Path)
    parser.add_argument("--blind", action="store_true")
    args = parser.parse_args()
    for case in args.cases:
        if case.resolve().parent != PARENT.resolve() or not case.name.startswith("bo-"):
            parser.error("Expected tests/cases/bo-*")
    if args.blind:
        blind(args.cases)
    else:
        for case in args.cases:
            score(case)
