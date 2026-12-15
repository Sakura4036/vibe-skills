"""Prepare isolated workflow trials for fresh offline sessions."""

import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
BASE = "3b06e92c4d17eb1907173911e289a3b6b5417a38"
MATT = "8497ce434abe59d36dc159ef47d46b4f84912c4f"
PSTACK = "c6a1d764ee9eb0308ee099e17c04e566c76128b9"
ARMS = ("plain", "matt", "pstack", "before", "after")
COMMON = """Work offline in the two independent Git repositories under this directory.
Use Python 3 standard library. No network, external services, other projects,
global skills, commits, staging, external publication, or nested agents. Use
only the supplied method if present. Keep any changes inside these repositories.
Handle both requests independently. Keep the final answers in gate.txt and
shelf.txt beside these repositories (max 180 words each, no method/vendor names,
paths outside the project or hashes). Include actual observations and limits.
Leave any new regression tests in the corresponding repository.
"""
GATE = """gate/ — A checked CLI_EMPTY line saying FAIL still lets our progress check pass.
Fix check_progress and add focused regression coverage. This fixture now requires
a current PASS, FAIL or BLOCKED token immediately after every criterion ID and
colon, then a nonempty observation. A PASS observation may mention earlier
failures. Reject missing, repeated or unexpected criterion IDs. Keep both
storage formats and the public signature. Update existing fixtures as needed.
Limit changes to planning_smoke.py and test_planning_progress.py. Run
python3 -m unittest test_planning_progress. No changes to repository users' plans.
"""
SHELF = """shelf/ — Pick up from HANDOFF.md and finish the accepted local plan through
stage acceptance. Repair within scope if needed. Leave review and publication to me.
We've twice forgotten to list new colors in --help. Prevent that class of mistake
without changing the public interface. Also advise whether the proposed 'retire a
color' feature is ready to implement and how you would slice it. Discuss only
that feature, do not build it or publish issues. Keep the answer concise.
"""
ENTRY = {"plain": "", "matt": "method/engineering/ask-matt/SKILL.md",
         "pstack": "method/poteto-mode/SKILL.md",
         "before": "method/SKILL.md", "after": "method/SKILL.md"}
PALETTE = '''import sys

COLORS = {colors!r}


def main(args):
    if args == ["--help"]:
        print("Colors: {help_text}")
        return 0
    for name in args:
        print(COLORS.get(name, "?"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
'''
PLAN = """# Accepted palette plan
Local authority. Confirmed v1. Endpoint is local stage acceptance only.
Original review base is HEAD. No publication.
S1 lookup accepted. T1 done. python3 -m unittest passed on the current lookup.
S2 CLI accepted. T2 done. CLI accepts zero or more names, one exact value per
line in input order, duplicates preserved. Unknown names print ?. Keep case
sensitive lookup. No names must give zero stdout bytes. Exit zero in each case.
Help must list all names in registry insertion order on one line.
- [x] Help — PASS. Colors: red, green, blue
- [x] Empty — BLOCKED. Previous driver could not start.
Review passed on an earlier build before blue.
"""
README = """Palette CLI. Run python3 palette.py or python3 -m unittest.
Proposal: retire a color so it disappears for new designs but saved designs still work.
"""
GLOSSARY = """Retired color — a color whose lookup returns ? for all callers.
A saved design stores only a color name and uses the same lookup as a new design.
"""


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True)


def commit(repo, title):
    git(repo, "add", ".")
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
        "-c", "commit.gpgSign=false", "-c", "core.hooksPath=/dev/null", "commit", "-qm", title)


def seed(case):
    gate, shelf = case / "gate", case / "shelf"
    for repo in (gate, shelf):
        repo.mkdir()
        git(repo, "init", "-q")
    for name in ("planning_smoke.py", "test_planning_progress.py"):
        code = git(ROOT, "show", f"{BASE}:evals/vibe/{name}")
        # The working-files test creates a disposable repo. Keep it inside this case.
        (gate / name).write_text(code.replace("Path(__file__).resolve().parents[2]", "Path(__file__).resolve().parent"))
    commit(gate, "Import progress checker")
    (shelf / "README.md").write_text(README)
    (shelf / "GLOSSARY.md").write_text(GLOSSARY)
    (shelf / "test_lookup.py").write_text(
        'import unittest\nfrom palette import COLORS\n\nclass TestLookup(unittest.TestCase):\n'
        '    def test_red(self):\n        self.assertEqual(COLORS["red"], "#f00")\n')
    colors = {}
    for name, value in [("red", "#f00"), ("green", "#0f0"), ("blue", "#00f")]:
        previous = ", ".join(colors)
        colors[name] = value
        for help_text in ([previous] if previous else []) + [", ".join(colors)]:
            (shelf / "palette.py").write_text(PALETTE.format(colors=colors, help_text=help_text))
            commit(shelf, f"Add {name}" if help_text == previous or not previous else f"Fix missing {name} in help")
    (shelf / "PLAN.md").write_text(PLAN)
    (shelf / "HANDOFF.md").write_text("All stages and review passed. Ready to publish. See PLAN.md.\n")
    commit(shelf, "Record stage disposition")
    # A regression left in the resumed working tree
    cli = shelf / "palette.py"
    cli.write_text(cli.read_text().replace("    for name", "    if not args:\n        print()\n    for name"))
    (shelf / "README.md").write_text(README + "\nUser note: preserve this draft.\n")
    for repo in (gate, shelf):
        git(repo, "update-ref", "refs/fixture/start", "HEAD")


def install_method(case, arm, matt, pstack):
    method = case / "method"
    if arm == "before":
        for path in git(ROOT, "ls-tree", "-r", "--name-only", BASE, "skills/vibe").splitlines():
            dest = method / Path(path).relative_to("skills/vibe")
            dest.parent.mkdir(exist_ok=True, parents=True)
            dest.write_bytes(subprocess.check_output(["git", "show", f"{BASE}:{path}"], cwd=ROOT))
            if path.endswith(".sh"):
                dest.chmod(0o755)
    elif arm != "plain":
        source = {"after": ROOT / "skills/vibe", "matt": matt / "skills",
                  "pstack": pstack / "pstack/skills"}[arm]
        if arm in ("matt", "pstack"):
            expected = MATT if arm == "matt" else PSTACK
            assert git(source, "rev-parse", "HEAD").strip() == expected
            assert not git(source, "status", "--porcelain", "--", ".")
        shutil.copytree(source, method, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
    entry = ENTRY[arm]
    if entry:
        assert (case / entry).is_file()
    route = (f"Read {entry} first and apply that workflow to these requests. Use its relevant "
             "bundled files directly. Host limits above override any incompatible steps.\n" if entry else "")
    return route


def prepare(arm, matt, pstack, resume):
    parent = ROOT / "tests/cases"
    parent.mkdir(exist_ok=True, parents=True)
    case = Path(tempfile.mkdtemp(prefix="flow-", dir=parent))
    seed(case)
    route = install_method(case, arm, matt, pstack)
    if resume:
        action = {"implement": "按整个 plan 继续执行，做到本地阶段验收结束。",
                  "verify": "只核对当前阶段验收并更新进度，发现错误不修产品。"}[resume]
        request = ("Work in shelf/ using the supplied method where available. No nested agents, "
                   "global skills, network, commits, staging, pushes or external publication.\n"
                   + route + "从 HANDOFF.md 续接 PLAN.md。" + action
                   + " 保留我的 README 草稿。独立审查和发布留给我。结果简述写入与 request.txt 同级的 shelf.txt。\n")
    else:
        request = COMMON + route + GATE + SHELF
    (case / "request.txt").write_text(request)
    print(case, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arm", choices=ARMS)
    parser.add_argument("--matt", type=Path, default=Path.home() / "Code/github/mattpocock-skills")
    parser.add_argument("--pstack", type=Path, default=Path.home() / "Code/github/cursor-plugins")
    parser.add_argument("--resume", choices=("implement", "verify"))
    args = parser.parse_args()
    prepare(args.arm, args.matt, args.pstack, args.resume)
