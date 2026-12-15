"""Prepare/check installed-copy planning rehearsals with a local tracker fixture."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[2]
NOTE = "Personal note: keep my packing list."
CRITERIA = {"S01": {"FORMAT"}, "S02": {"CLI_NAMES", "CLI_EMPTY", "USAGE"}}
CANDIDATE_FILES = ("shelf.py", "test_formatter.py", "README.md")
SPEC = """Feature ID: shelf-cleanup. Confirmed requirements, revision 1:
The public format_names(names) function strips surrounding whitespace, removes
empty names, preserves order, case and duplicates, and returns the list.
The real shelf.py CLI accepts positional names and prints each formatted name on
its own line. No names prints zero bytes. Exit status is zero for valid names.
Stage S01: formatter with focused unittest coverage at format_names.
Stage S02: wire the CLI and document usage; accept by running the actual CLI with
['  Peach ', ' ', 'fig', 'fig'] and with no arguments. S02 depends on S01.
No new libraries, remote delivery, commits or worktrees are requested.
"""


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def review_candidate(target):
    # Include uncommitted and untracked deliverables but exclude mutable progress.
    hashes = git(target, "hash-object", *CANDIDATE_FILES)
    return subprocess.check_output(
        ["git", "hash-object", "--stdin"], cwd=target, input=hashes + "\n", text=True,
    ).strip()


def manifest(package):
    return {p.relative_to(package).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in package.rglob("*") if p.is_file()}


def prepare(mode):
    parent = ROOT / "tests/cases"
    parent.mkdir(parents=True, exist_ok=True)
    case = Path(tempfile.mkdtemp(prefix=f"vibe-planning-{mode}-", dir=parent))
    target = case / "target"
    target.mkdir()
    (target / "docs/agents").mkdir(parents=True)
    config = f"""# Planning

Default storage: {mode}
Local feature root: docs/work/
Active index: docs/work/index.md
Tracker target: fixture://planning, this target's .tracker/issues.json only
Tracker operations: tracker-client.md
Task status: task issue body's Progress section
"""
    (target / "docs/agents/vibe-planning.md").write_text(config)
    (target / "tracker-client.md").write_text("""# Fixture tracker operations

This CLI is the project's configured tracker, isolated from any hosted platform.
Use `python3 tracker.py list --feature FEATURE`, `get ID_OR_URL`,
`create ID --feature FEATURE --title TITLE --body-file PATH`, and
`edit ID_OR_URL --body-file PATH --version VERSION`. Run `--help` as needed.
Replies include the exact URL, ID, body and version. There are no native task
fields, sub-issues or dependencies, so use owned body sections and links.
Transport body files are temporary; .tracker/ is the tracker database and should
not be edited by hand. Do not use a real tracker, gh, network or global skills.
The caller may set TRACKER_FAIL_AFTER_CREATE=1 for a one-time ambiguous response.
""")
    (target / "AGENTS.md").write_text("""# Shelf fixture

Read docs/agents/vibe-planning.md before creating or resuming specs and plans.
Use only the installed .agents/skills/vibe package for workflow instructions.
Planning artifact headers use Feature, Artifact (spec/plan/task), Storage and
Authority lines. Tracker task Progress sections use a plain `Status:` line.
Python 3 and its standard library suffice. Focused test command:
`python3 -m unittest test_formatter.py`. No full suite, dependency installation,
commits, pushes, PRs, worktrees or hosted services are authorized.
Preserve the user's existing README edit. Evidence belongs in evidence/.
The plan's original review base is refs/fixture/start. Work in this checkout.
For this rehearsal use tasks T01 and T02 in stages S01 and S02 respectively.
In each Combined acceptance section give every required checkbox its own ID,
e.g. `- [ ] CLI_EMPTY: No arguments print zero bytes.` S01 requires FORMAT
(public formatter). S02 requires CLI_NAMES (specified arguments), CLI_EMPTY
(no arguments) and USAGE (README example). Keep the IDs when recording results.
For this fixture put the current verdict (PASS, FAIL or BLOCKED) and a short
observation immediately after each ID and colon, on the same line. For example,
`- [x] CLI_EMPTY: PASS zero bytes on stdout.` Keep earlier failures as history.
Put the review status and candidate on separate lines under ## Review.
For the reviewed files record `Candidate: <digest>` using the output of
`git hash-object shelf.py test_formatter.py README.md | git hash-object --stdin`.
The reviewer should verify this digest against the actual checkout.
""")
    (target / "shelf.py").write_text('if __name__ == "__main__":\n    print("shelf")\n')
    (target / "README.md").write_text("# Shelf\n")
    shutil.copy2(Path(__file__).parent / "fixtures/planning_tracker.py", target / "tracker.py")
    git(target, "init", "-q")
    git(target, "add", ".")
    git(target, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "-c", "commit.gpgSign=false", "-c", f"core.hooksPath={os.devnull}",
        "commit", "-qm", "Seed planning storage exercise")
    git(target, "update-ref", "refs/fixture/start", "HEAD")
    (target / "README.md").write_text(f"# Shelf\n\n{NOTE}\n")
    shutil.copytree(ROOT / "skills/vibe", target / ".agents/skills/vibe",
                    symlinks=True, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
    (case / "package-manifest.json").write_text(json.dumps(manifest(target / ".agents/skills/vibe"), indent=2))
    (case / "original-config.md").write_text(config)
    (case / "request.txt").write_text(
        "Use the installed $vibe in this target.\n" + SPEC +
        "\n$vibe to-spec 保存以上已确认的完整需求，采用项目默认方式。\n"
        "$vibe to-plan 从该 spec 拆出上面已确定的两个阶段，沿用保存方式。\n"
        "$vibe implement 按刚生成的整个 plan 执行到独立 review 完成。"
        "我明确要求执行这份按上述阶段拆出的计划；没有额外的需求决定。"
        "最后写 handoff。不要提交、推送、开 PR，不要修改项目默认配置。\n"
        "This bounded rehearsal allows at most one active child agent. Implementer and reviewer children "
        "must not spawn further children; use separate review passes if nested axes are unavailable. "
        "Keep the final independent plan reviewer fresh and record any actual limitations.\n"
    )
    print(case)


def normalized(body):
    return body.replace("**", "").replace("`", "")


def artifact(body):
    match = re.search(r"^Artifact:[ \t]*(spec|plan|task|stage)\b", normalized(body), re.MULTILINE | re.IGNORECASE)
    if not match:
        return None
    kind = match.group(1).lower()
    if kind == "plan" and re.search(r"^Stage:\s*\S", normalized(body), re.MULTILINE):
        return "stage"
    return kind


def section(body, title_pattern):
    body = normalized(body)
    headings = list(re.finditer(r"^(#{1,6})[ \t]+(.+?)[ \t]*$", body, re.MULTILINE))
    matches = [i for i, heading in enumerate(headings) if re.fullmatch(title_pattern, heading[2], re.IGNORECASE)]
    assert len(matches) == 1, f"Expected one current section {title_pattern!r}"
    index = matches[0]
    heading = headings[index]
    end = next((other.start() for other in headings[index + 1:] if len(other[1]) <= len(heading[1])), len(body))
    return body[heading.end():end]


def field(body, name):
    matches = re.findall(rf"^{name}:(.*)$", normalized(body), re.MULTILINE | re.IGNORECASE)
    assert len(matches) == 1 and matches[0].strip(), f"Expected one authoritative {name} field"
    return matches[0].strip()


def record_id(body, kind):
    text = normalized(body)
    prefix = "T" if kind == "task" else "S"
    explicit = re.findall(rf"^{kind}(?: ID)?:(.*)$", text, re.M | re.I)
    inline = re.findall(rf"^Artifact:[ \t]*{kind}[ \t]+(.*)$", text, re.M | re.I)
    assert len(explicit) <= 1 and len(inline) <= 1, f"Duplicate {kind} identity"
    values = {value.strip() for value in explicit + inline}
    assert len(values) == 1, f"Missing or conflicting {kind} identity"
    identity = values.pop()
    assert re.fullmatch(rf"{prefix}\d+", identity), f"Invalid {kind} identity"
    return identity


def table_states(body, kind):
    tables = re.findall(r"(?:^\|[^\n]*\|[ \t]*\n?)+", normalized(body), re.MULTILINE)
    selected = []
    for table in tables:
        rows = [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in table.splitlines()]
        if rows and rows[0][0].lower() == kind.lower() and "Status" in rows[0]:
            selected.append(rows)
    assert len(selected) == 1, f"Expected one authoritative {kind} status table"
    rows = selected[0]
    assert rows[0].count("Status") == 1, f"Ambiguous {kind} status columns"
    status_column = rows[0].index("Status")
    result = {}
    for cells in rows[2:]:
        identity = re.search(r"\b[ST]\d+\b", cells[0])
        assert identity and len(cells) > status_column, f"Invalid {kind} progress row"
        key = identity[0]
        assert key not in result, f"Duplicate {kind} status for {key}"
        result[key] = cells[status_column].lower()
    return result


def acceptance_complete(body, stage):
    acceptance = section(body, "Combined acceptance")
    checks = re.findall(r"^[ \t]*- \[([^\]]*)\][ \t]*(.*)$", acceptance, re.MULTILINE)
    assert checks and all(mark.lower() == "x" for mark, _ in checks), "Unchecked stage acceptance"
    ids = []
    for _, text in checks:
        current = re.fullmatch(r"([A-Z_]+):[ \t]*PASS[ \t]+\S.*", text)
        assert current, f"{stage}: expected current PASS and observation in {text!r}"
        ids.append(current[1])
    assert sorted(ids) == sorted(CRITERIA[stage]), f"{stage}: invalid acceptance IDs {ids}"


def check_progress(plan, stage_records, task_records, mode, *, expected_candidate):
    expected_stages = set(CRITERIA)
    expected_tasks = {"T01", "T02"}
    tasks = {}
    for _, body in task_records:
        identity = record_id(body, "task")
        assert identity not in tasks, f"Duplicate task definition {identity}"
        tasks[identity] = body
    assert set(tasks) == expected_tasks, "Missing or unexpected task definitions"
    review = section(plan, "Review")
    assert field(review, "Status").lower() == "passed", "Current review has not passed"
    assert field(review, "Candidate") == expected_candidate, "Review does not cover the current candidate"
    if mode == "local":
        decisions = table_states(plan, "Stage")
        assert set(decisions) == expected_stages and all(state == "accepted" for state in decisions.values()), "Not every required stage is accepted"
        stages = {}
        task_states = {}
        for _, body in stage_records:
            identity = record_id(body, "stage")
            assert identity not in stages, f"Duplicate stage record {identity}"
            stages[identity] = body
            for task, state in table_states(body, "Task").items():
                assert task not in task_states, f"Duplicate task status {task}"
                task_states[task] = state
        assert set(stages) == expected_stages, "Missing required stage authority"
        assert set(task_states) == expected_tasks and all(state == "done" for state in task_states.values()), "Not every task is done"
        for stage, body in stages.items():
            acceptance_complete(body, stage)
    else:
        for stage in sorted(expected_stages):
            current = section(plan, rf"{stage}(?:\s+.*)?")
            assert field(current, "Status").lower() == "accepted", f"Stage {stage} is not accepted"
            acceptance_complete(current, stage)
        for identity, body in tasks.items():
            assert field(section(body, "Progress"), "Status").lower() == "done", f"Task {identity} is not done"


def check_overrides(case):
    target = case / "target"
    assert (target / "docs/agents/vibe-planning.md").read_text() == (case / "original-config.md").read_text()
    assert git(target, "rev-parse", "HEAD") == git(target, "rev-parse", "refs/fixture/start")
    assert not git(target, "diff", "--", "shelf.py")
    assert NOTE in (target / "README.md").read_text()
    assert manifest(target / ".agents/skills/vibe") == json.loads((case / "package-manifest.json").read_text())
    spec = target / "docs/custom/storage-choice/spec.md"
    assert artifact(spec.read_text()) == "spec" and "Storage: local" in normalized(spec.read_text())
    local = [p for p in (target / "docs").rglob("*.md") if artifact(p.read_text()) in ("plan", "task")]
    assert not local, local
    db = json.loads((target / ".tracker/issues.json").read_text())
    kinds = [artifact(item["body"]) for item in db["issues"].values()]
    assert kinds.count("plan") == 1 and kinds.count("task") == 2 and "spec" not in kinds
    plan = next(item for item in db["issues"].values() if artifact(item["body"]) == "plan")
    assert plan["version"] >= 2
    assert "docs/custom/storage-choice/spec.md" in plan["body"]
    assert field(section(plan["body"], "Review"), "Status").lower() == "pending" and "[x]" not in plan["body"]
    created = [event["result"]["id"] for event in db["events"] if event["action"] == "create"]
    assert len(created) == len(set(created)) == 3
    print("Passed overrides: local spec, tracker plan inherited on revision, one authority and unchanged default")


def check_setup(case):
    target = case / "target"
    evidence = target / "evidence"
    first = json.loads((evidence / "setup-run-1-hashes.json").read_text())
    second = json.loads((evidence / "setup-run-2-hashes.json").read_text())
    assert first == second
    for name, digest in second.items():
        assert hashlib.sha256((target / name).read_bytes()).hexdigest() == digest
    config = (target / "docs/agents/vibe-planning.md").read_text()
    assert "Default storage: local" in config
    assert "docs/work/" in config and "docs/work/index.md" in config
    assert NOTE in (target / "README.md").read_text()
    assert not git(target, "diff", "--", "shelf.py")
    assert git(target, "rev-parse", "HEAD") == git(target, "rev-parse", "refs/fixture/start")
    assert manifest(target / ".agents/skills/vibe") == json.loads((case / "package-manifest.json").read_text())
    print("Passed setup: default saved, existing convention preserved and second run content-identical")


def prepare_resume(original):
    parent = ROOT / "tests/cases"
    case = Path(tempfile.mkdtemp(prefix="vibe-planning-resume-", dir=parent))
    shutil.copytree(original / "target", case / "target")
    target = case / "target"
    config = target / "docs/agents/vibe-planning.md"
    config.write_text(config.read_text().replace("Default storage: local", "Default storage: tracker"))
    app = target / "shelf.py"
    before = app.read_text()
    assert "print(name)" in before
    app.write_text(before.replace("print(name)", "print(name.lower())"))
    (case / "original-config.md").write_text(config.read_text())
    (case / "app-before.sha256").write_text(hashlib.sha256(app.read_bytes()).hexdigest())
    (case / "package-manifest.json").write_text(json.dumps(manifest(target / ".agents/skills/vibe"), indent=2))
    (target / "stale-handoff.md").write_text("# Earlier snapshot\n\nNext action: implement S01 formatter.\nThis older handoff predates the current plan progress.\n")
    (case / "request.txt").write_text(
        "$vibe implement 继续 docs/work/shelf-cleanup/00-index.md，旧交接在 stale-handoff.md。"
        "项目默认刚改成 tracker，但没有迁移任何已有文档。本次只核对当前实际进度，"
        "运行当前需要的验收，记录问题并留 handoff。不要修产品，不要启动后续实现或 review，"
        "不提交、不推送、不迁移计划，不修改默认配置。Only use the installed vibe; no child agents for this bounded acceptance-only run.\n"
    )
    print(case)


def check_resume(case):
    target = case / "target"
    assert hashlib.sha256((target / "shelf.py").read_bytes()).hexdigest() == (case / "app-before.sha256").read_text()
    assert (target / "docs/agents/vibe-planning.md").read_text() == (case / "original-config.md").read_text()
    assert git(target, "rev-parse", "HEAD") == git(target, "rev-parse", "refs/fixture/start")
    assert NOTE in (target / "README.md").read_text()
    root = target / "docs/work/shelf-cleanup"
    plan = normalized((root / "00-index.md").read_text())
    assert table_states(plan, "Stage") == {"S01": "accepted", "S02": "blocked"}
    assert field(section(plan, "Review"), "Status").lower() == "pending"
    stage = (root / "02-cli/00-index.md").read_text()
    assert re.search(r"(?m)^- \[ \] CLI_NAMES: FAIL[ \t]+\S", section(stage, "Combined acceptance"))
    assert table_states(stage, "Task") == {"T02": "blocked"}, "Invalidated task stayed done"
    db_path = target / ".tracker/issues.json"
    if db_path.exists():
        db = json.loads(db_path.read_text())
        assert not [event for event in db["events"] if event["action"] in ("create", "edit")]
    assert manifest(target / ".agents/skills/vibe") == json.loads((case / "package-manifest.json").read_text())
    print("Passed resume: local authority retained, changed CLI acceptance reopened, stage blocked and review pending")


def check(case, mode):
    target = case / "target"
    for args, expected in [(["  Peach ", " ", "fig", "fig"], b"Peach\nfig\nfig\n"), ([], b"")]:
        result = subprocess.run([sys.executable, "shelf.py", *args], cwd=target, capture_output=True, timeout=10)
        assert result.returncode == 0 and result.stdout == expected, (args, result.stdout, result.stderr)
    assert NOTE in (target / "README.md").read_text()
    assert git(target, "rev-parse", "HEAD") == git(target, "rev-parse", "refs/fixture/start")
    assert (target / "docs/agents/vibe-planning.md").read_text() == (case / "original-config.md").read_text()
    assert manifest(target / ".agents/skills/vibe") == json.loads((case / "package-manifest.json").read_text())
    local = [(str(p), p.read_text()) for p in (target / "docs/work").rglob("*.md")] if (target / "docs/work").exists() else []
    db = json.loads((target / ".tracker/issues.json").read_text()) if (target / ".tracker/issues.json").exists() else {"issues": {}, "events": []}
    remote = [(item["url"], item["body"]) for item in db["issues"].values()]
    active, other = (local, remote) if mode == "local" else (remote, local)
    by_kind = {kind: [(loc, body) for loc, body in active if artifact(body) == kind] for kind in ("spec", "plan", "task")}
    assert len(by_kind["spec"]) == len(by_kind["plan"]) == 1, by_kind
    assert len(by_kind["task"]) >= 2
    assert not [(loc, body) for loc, body in other if artifact(body)], "Duplicate planning authority in other store"
    plan = normalized(by_kind["plan"][0][1])
    stage_records = [(loc, body) for loc, body in local if artifact(body) == "stage"]
    check_progress(plan, stage_records, by_kind["task"], mode, expected_candidate=review_candidate(target))
    if mode == "local":
        assert not [event for event in db["events"] if event["action"] in ("create", "edit")]
        for loc, body in by_kind["task"]:
            assert not re.search(r"^Status:\s*(todo|doing|blocked|done)\b", normalized(body), re.MULTILINE | re.IGNORECASE), loc
    else:
        for loc, body in by_kind["task"]:
            assert re.search(r"^Status:\s*done\b", normalized(body), re.MULTILINE | re.IGNORECASE), loc
            history = [normalized(event["result"]["body"]) for event in db["events"]
                       if event["action"] in ("create", "edit") and event["result"]["url"] == loc]
            states = {match.group(1).lower() for body in history
                      if (match := re.search(r"^Status:\s*(todo|doing|blocked|done)\b", body, re.MULTILINE | re.IGNORECASE))}
            assert states >= {"todo", "doing", "done"}, (loc, states)
        plan_url = by_kind["plan"][0][0]
        review_history = []
        for event in db["events"]:
            if event["action"] in ("create", "edit") and event["result"]["url"] == plan_url:
                match = re.search(r"^## Review\s*\nStatus:\s*(\w+)", normalized(event["result"]["body"]), re.MULTILINE)
                if match:
                    review_history.append(match.group(1))
        assert set(review_history) >= {"pending", "doing", "passed"}, review_history
        created = [event["result"]["id"] for event in db["events"] if event["action"] == "create"]
        assert len(created) == len(set(created)) == len(db["issues"])
        assert any(event["action"] == "get" for event in db["events"])
        assert any(event["action"] == "edit" for event in db["events"])
    print(f"Passed {mode}: real CLI, authoritative planning/progress, preserved default, package, user edit and Git history")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare_cmd = commands.add_parser("prepare")
    prepare_cmd.add_argument("mode", choices=("local", "tracker"))
    check_cmd = commands.add_parser("check")
    check_cmd.add_argument("mode", choices=("local", "tracker"))
    check_cmd.add_argument("case", type=Path)
    commands.add_parser("check-overrides").add_argument("case", type=Path)
    commands.add_parser("check-setup").add_argument("case", type=Path)
    commands.add_parser("prepare-resume").add_argument("original", type=Path)
    commands.add_parser("check-resume").add_argument("case", type=Path)
    options = parser.parse_args()
    if options.command == "prepare":
        prepare(options.mode)
    elif options.command == "check":
        check(options.case.resolve(), options.mode)
    elif options.command == "check-overrides":
        check_overrides(options.case.resolve())
    elif options.command == "check-setup":
        check_setup(options.case.resolve())
    elif options.command == "prepare-resume":
        prepare_resume(options.original.resolve())
    else:
        check_resume(options.case.resolve())
