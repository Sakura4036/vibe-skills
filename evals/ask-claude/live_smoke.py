#!/usr/bin/env python3
"""Opt-in, paid live rehearsal against a copied skill and disposable repository."""

import argparse
from datetime import datetime
import json
from pathlib import Path
import shutil
import subprocess
import sys
import uuid
from zoneinfo import ZoneInfo


ROOT = Path(__file__).resolve().parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-models", action="store_true", required=True, help="Explicitly allow up to five Claude CLI requests")
    args = parser.parse_args()
    if not args.run_models:
        return 1
    stamp = datetime.now(ZoneInfo("America/Los_Angeles")).strftime("%Y%m%d-%H%M%S")
    case = ROOT / "tests/cases" / f"ask-claude-live-{stamp}-{uuid.uuid4().hex[:6]}"
    case.mkdir(parents=True)
    package = case / "installed/ask-claude"
    shutil.copytree(ROOT / "skills/ask-claude", package)
    helper = package / "scripts/ask_claude.py"
    repo = case / "target"
    repo.mkdir()
    summary = {"case": str(case), "status": "running", "model": "claude-opus-5-5"}
    (case / "summary.json").write_text(json.dumps(summary, indent=2))
    print(f"Evidence: {case}", flush=True)

    def git(*command):
        return subprocess.check_output(["git", "-C", str(repo), *command], text=True).strip()

    def run(*command):
        result = subprocess.run([sys.executable, str(helper), *map(str, command)], capture_output=True, text=True)
        if result.returncode:
            raise RuntimeError(result.stderr.strip())
        return json.loads(result.stdout)

    def send(state, kind, name, prompt):
        path = Path(state) / name
        path.write_text(prompt)
        print(f"Sending {kind}: {name}", flush=True)
        result = run("send", "--state", state, "--kind", kind, "--prompt-file", path, "--timeout", 240)
        print(f"  {result['status']}; session {result['session_id']}", flush=True)
        return result

    try:
        git("init", "-q")
        git("config", "user.name", "Ask Claude rehearsal")
        git("config", "user.email", "rehearsal@example.invalid")
        (repo / "calc.py").write_text("def add(a, b):\n    return a + b\n")
        (repo / "test_calc.py").write_text("import unittest\nfrom calc import add\n\nclass AdditionTest(unittest.TestCase):\n    def test_add(self):\n        self.assertEqual(add(2, 3), 5)\n        self.assertEqual(add(-2, 3), 1)\n")
        (repo / "unrelated.txt").write_text("Preserve this unrelated file.\n")
        git("add", ".")
        git("commit", "-qm", "Independent rehearsal baseline")
        base = git("rev-parse", "HEAD")
        advice = run("start", "--cwd", repo, "--task", "cache-advice", "--mode", "advice")
        summary["advice_state"] = advice["state"]
        marker = "CANARY_" + uuid.uuid4().hex[:12]
        send(advice["state"], "consult", "first.txt", f"We are deciding how to cache a tiny CLI config. I propose reading it once per invocation rather than a persistent cache. Give one concise reason for or against. Remember this exact session canary for the next turn: {marker}. No file access is needed.")
        second = send(advice["state"], "consult", "followup.txt", "What was the exact session canary in my previous turn? Reply with only that canary, without reading files or using tools.")
        if marker not in second["response"]:
            raise RuntimeError("Same-session memory canary did not survive resume")
        summary["advice_resume"] = "passed"

        (repo / "calc.py").write_text("def add(a, b):\n    return a - b\n")
        target = run("start", "--cwd", repo, "--task", "addition-review", "--mode", "review-fix", "--base", base, "--path", "calc.py", "--path", "test_calc.py", "--verify-command", "python3 -m unittest -v test_calc")
        summary["review_state"] = target["state"]
        initial = send(target["state"], "review", "initial-review.txt", "Specification: add(a,b) returns the arithmetic sum for integers. Review the patch for correctness and conformance. The unittest cases are the agreed contract. Keep findings stable and return the schema. Read files if needed; inspect only, do not edit.")
        if initial["status"] != "needs_claude_fix":
            raise RuntimeError("Live review did not report the intentionally introduced regression")
        send(target["state"], "fix", "fix.txt", "The arithmetic regression from the previous review is confirmed. Fix calc.py to satisfy the stated addition contract. Preserve test_calc.py and unrelated.txt. Run exactly python3 -m unittest -v test_calc, report its actual result. Do not commit, push, or publish.")
        verification = subprocess.run([sys.executable, "-m", "unittest", "-v", "test_calc"], cwd=repo, capture_output=True, text=True)
        (case / "host-verification.txt").write_text(verification.stdout + verification.stderr)
        if verification.returncode:
            raise RuntimeError("Host verification failed after Claude's fix")
        final = send(target["state"], "review", "rereview.txt", "Re-review the actual current worktree against the same addition specification and frozen baseline. Confirm the previous finding is resolved and check for regression. Host independently ran python3 -m unittest -v test_calc and both assertions passed. Report the structured verdict.")
        if final["status"] != "claude_pass":
            raise RuntimeError("Live re-review did not pass")
        if (repo / "unrelated.txt").read_text() != "Preserve this unrelated file.\n":
            raise RuntimeError("Unrelated file was changed")
        (case / "final-diff.patch").write_text(git("diff", "--binary", base))
        if git("rev-parse", "HEAD") != base or git("remote"):
            raise RuntimeError("Rehearsal unexpectedly committed or configured a remote")
        summary.update(status="passed", review_fix="initial → Claude fix → re-review 1 passed", host_verification="2 assertions passed", review_session_id=final["session_id"], advice_session_id=advice["session_id"])
    except Exception as error:
        summary.update(status="failed", error=str(error))
        raise
    finally:
        (case / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
        print(json.dumps(summary, ensure_ascii=False, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
