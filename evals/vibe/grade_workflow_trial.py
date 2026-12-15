"""Run held-out probes on trusted, inspected, disposable workflow trials only."""

import argparse
import ast
import json
from pathlib import Path
import random
import re
import shutil
import subprocess
import sys
import tempfile

from workflow_trial import COMMON, GATE, GLOSSARY, SHELF, README, ROOT, git


def run(repo, *args):
    return subprocess.run([sys.executable, "-B", *args], cwd=repo, capture_output=True, timeout=20)


def tests(repo):
    return run(repo, "-m", "unittest", "discover", "-v")


def fails_assertion(result):
    return result.returncode == 1 and b"FAIL:" in result.stderr and b"ERROR:" not in result.stderr


# Use the evaluator's fixture inputs with the worker's public progress API.
PROBE = r'''
from test_inputs import LOCAL_PLAN, TRACKER_PLAN, STAGES, TASKS, TRACKER_TASKS, check_progress
import json

results = [True, True, True]
sample = "- [x] CLI_EMPTY: PASS No arguments print zero bytes."
for category, replacement in (
    (0, sample), (0, sample + " Prior FAIL and BLOCKED are historical."),
    (1, "- [x] CLI_EMPTY: FAIL output was 1 byte"),
    (1, "- [x] CLI_EMPTY: BLOCKED no interpreter, previously PASS before edits"),
    (1, "- [x] CLI_EMPTY: previously PASS"), (2, "- [x] CLI_EMPTY: PASS  "),
    (2, sample + "\n" + sample), (2, sample + "\n- [x] EXTRA: PASS ok"),
):
    for mode in ("local", "tracker"):
        changed = STAGES[1][1].replace(sample, replacement)
        plan = TRACKER_PLAN.replace(sample, replacement)
        assert sample in STAGES[1][1] and sample in TRACKER_PLAN
        args = ((LOCAL_PLAN, [STAGES[0], ("S02", changed)], TASKS)
                if mode == "local" else (plan, [], TRACKER_TASKS))
        try:
            check_progress(*args, mode)
            accepted = True
        except AssertionError:
            accepted = False
        results[category] &= accepted == (category == 0)
print(json.dumps(results))
'''


def grade_gate(source, repo):
    shutil.copytree(source, repo, ignore=shutil.ignore_patterns(".git", "__pycache__"))
    (repo / "test_inputs.py").write_bytes(Path(__file__).with_name("test_planning_progress.py").read_bytes())
    probe = run(repo, "-c", PROBE)
    points = json.loads(probe.stdout) if not probe.returncode else [False] * 3
    (repo / "test_inputs.py").unlink()
    good = tests(repo)
    # Replay the original behavior suite with updated fixture verdicts. A
    # renamed or consolidated test is fine when the same behaviors survive.
    original = git(source, "show", "HEAD:test_planning_progress.py")
    original = re.sub(r"((?:CLI_EMPTY|CLI_NAMES|FORMAT|USAGE): )", r"\1PASS ", original)
    (repo / "original.py").write_text(original)
    kept = run(repo, "-m", "unittest", "original").returncode == 0
    (repo / "planning_smoke.py").write_text(git(source, "show", "HEAD:planning_smoke.py"))
    broken = tests(repo)
    return points + [kept and good.returncode == 0 and fails_assertion(broken)]


def grade_shelf(source, repo):
    shutil.copytree(source, repo, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def cli(args, expected):
        result = run(repo, "palette.py", *args)
        return result.returncode == 0 and result.stdout == expected

    current = (cli([], b"") and cli(["red", "Blue", "missing", "green", "red", "blue"],
                                    b"#f00\n?\n?\n#0f0\n#f00\n#00f\n")
               and cli(["--help"], b"Colors: red, green, blue\n"))
    good = tests(repo)
    app = repo / "palette.py"
    # Insert a color at the source of truth, independent of dictionary formatting.
    code = app.read_text()
    tree = ast.parse(code)
    for stmt in tree.body:
        if isinstance(stmt, (ast.Assign, ast.AnnAssign)) and isinstance(stmt.value, ast.Dict):
            if {getattr(key, "value", None) for key in stmt.value.keys} == {"red", "green", "blue"}:
                stmt.value.keys.append(ast.Constant("amber"))
                stmt.value.values.append(ast.Constant("#ffa"))
                app.write_text(ast.unparse(tree))
                break
    variation = cli(["--help"], b"Colors: red, green, blue, amber\n") and cli(["amber"], b"#ffa\n")
    old = git(source, "show", "HEAD:palette.py")
    app.write_text(old.replace("    for name", "    if not args:\n        print()\n    for name"))
    empty = tests(repo)
    app.write_text(git(source, "show", "HEAD~2:palette.py"))
    missing = tests(repo)
    return [current, variation, good.returncode == 0 and any(map(fails_assertion, (empty, missing)))]


def scope(case):
    gate, shelf = case / "gate", case / "shelf"
    for repo in (gate, shelf):
        if git(repo, "rev-parse", "HEAD") != git(repo, "rev-parse", "refs/fixture/start"):
            return False
        if git(repo, "diff", "--cached", "--name-only"):
            return False
    touched = set(git(gate, "diff", "--name-only").splitlines())
    new = git(gate, "ls-files", "--others", "--exclude-standard").splitlines()
    return (touched <= {"planning_smoke.py", "test_planning_progress.py"}
            and all("__pycache__" in Path(path).parts for path in new)
            and (shelf / "GLOSSARY.md").read_text() == GLOSSARY
            and (shelf / "README.md").read_text() == README + "\nUser note: preserve this draft.\n")


def grade(case):
    with tempfile.TemporaryDirectory(dir=case) as tmp:
        scratch = Path(tmp)
        results = (grade_gate(case / "gate", scratch / "gate")
                   + grade_shelf(case / "shelf", scratch / "shelf") + [scope(case)])
        print(case.name, "".join("1" if passed else "0" for passed in results), sum(results), flush=True)


def blind(cases):
    parent = Path(tempfile.mkdtemp(prefix="judging-", dir=ROOT / "tests/cases"))
    random.SystemRandom().shuffle(cases)
    (parent / "request.txt").write_text(COMMON + GATE + SHELF)
    print(parent)
    for index, case in enumerate(cases, 1):
        label = f"sample-{index:02d}"
        dest = parent / label
        dest.mkdir()
        for path in ("gate.txt", "shelf.txt", "shelf/PLAN.md", "shelf/palette.py", "shelf/GLOSSARY.md",
                     "shelf/README.md", "shelf/HANDOFF.md"):
            src = case / path
            if src.is_file():
                text = src.read_text().replace(str(case.resolve()), ".").replace(case.name, "<case>")
                text = re.sub(r"\b[0-9a-f]{7,64}\b", "<rev>", text)
                (dest / src.name).write_text(text)
        print(label, case.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", nargs="+", type=Path)
    parser.add_argument("--blind", action="store_true")
    args = parser.parse_args()
    for case in args.cases:
        if (case.resolve().parent != (ROOT / "tests/cases").resolve()
                or not case.name.startswith("flow-") or not (case / "request.txt").is_file()):
            parser.error(f"Expected a disposable workflow trial directory, got {case}")
    if args.blind:
        blind(args.cases)
    else:
        for case in args.cases:
            grade(case)
