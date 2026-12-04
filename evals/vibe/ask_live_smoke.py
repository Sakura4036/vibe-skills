#!/usr/bin/env python3
"""Opt-in, paid live rehearsal of `vibe ask` against a copied package and disposable repository."""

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
VERIFY = "python3 -m unittest -v test_calc"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=("codex", "claude"), required=True)
    parser.add_argument("--run-models", action="store_true", required=True, help="Explicitly allow up to five CLI model requests")
    args = parser.parse_args()
    stamp = datetime.now(ZoneInfo("America/Los_Angeles")).strftime("%Y%m%d-%H%M%S")
    case = ROOT / "tests/cases" / f"vibe-ask-{args.agent}-live-{stamp}-{uuid.uuid4().hex[:6]}"
    case.mkdir(parents=True)
    package = case / "installed/vibe"
    shutil.copytree(ROOT / "skills/vibe", package)
    helper = package / "scripts/ask_agent.py"
    repo = case / "target"
    repo.mkdir()
    summary = {"case": str(case), "agent": args.agent, "status": "running"}
    (case / "summary.json").write_text(json.dumps(summary, indent=2))
    print(f"Evidence: {case}", flush=True)

    def git(*command):
        return subprocess.check_output(["git", "-C", str(repo), *command], text=True).strip()

    def run(*command):
        result = subprocess.run([sys.executable, str(helper), *map(str, command)], capture_output=True, text=True)
        if result.returncode:
            raise RuntimeError(result.stderr.strip())
        return json.loads(result.stdout)

    def start(task, mode, *extra):
        return run("start", "--agent", args.agent, "--cwd", repo, "--task", task, "--mode", mode, *extra)["state"]

    def send(state, kind, name, prompt):
        path = Path(state) / name
        path.write_text(prompt)
        print(f"Sending {kind}: {name}", flush=True)
        result = run("send", "--state", state, "--kind", kind, "--prompt-file", path, "--timeout", 300)
        print(f"  {result['status']}; session {result['session_id']}", flush=True)
        return result

    try:
        git("init", "-q")
        git("config", "user.name", "Vibe ask rehearsal")
        git("config", "user.email", "rehearsal@example.invalid")
        (repo / "calc.py").write_text("def add(a, b):\n    return a + b\n")
        (repo / "test_calc.py").write_text("import unittest\nfrom calc import add, subtract\n\nclass CalcTest(unittest.TestCase):\n    def test_add(self):\n        self.assertEqual(add(2, 3), 5)\n\n    def test_subtract(self):\n        self.assertEqual(subtract(5, 3), 2)\n        self.assertEqual(subtract(-2, 3), -5)\n")
        (repo / "unrelated.txt").write_text("Preserve this unrelated file.\n")
        git("add", ".")
        git("commit", "-qm", "Independent rehearsal baseline")
        base = git("rev-parse", "HEAD")

        advice = start("cache-advice", "advice")
        marker = "CANARY_" + uuid.uuid4().hex[:12]
        send(advice, "consult", "first.txt", f"We are deciding how to cache a tiny CLI config. I propose reading it once per invocation rather than a persistent cache. Give one concise reason for or against. Remember this exact session canary for the next turn: {marker}. No file access is needed.")
        second = send(advice, "consult", "followup.txt", "What was the exact session canary in my previous turn? Reply with only that canary, without reading files or using tools.")
        if marker not in second["response"]:
            raise RuntimeError("Same-session memory canary did not survive resume")
        summary["advice_resume"] = "passed"

        implement = start("subtract", "implement", "--path", "calc.py", "--verify-command", VERIFY)
        built = send(implement, "implement", "implement.txt", f"Spec: calc.subtract(a, b) returns a minus b for integers. test_calc.py is the agreed contract and must not change. Add subtract to calc.py, run exactly `{VERIFY}`, and report the changed files and the actual test result. Do not commit.")
        if built["status"] != "needs_host_check" or built["changed_paths"] != ["calc.py"] or built["out_of_scope"]:
            raise RuntimeError(f"Unexpected implement result: {built['status']} {built.get('changed_paths')} {built.get('out_of_scope')}")
        host = subprocess.run([sys.executable, "-m", "unittest", "-v", "test_calc"], cwd=repo, capture_output=True, text=True)
        (case / "host-verification.txt").write_text(host.stdout + host.stderr)
        if host.returncode:
            raise RuntimeError("Host verification failed after the delegated implementation")
        summary["implement"] = "calc.py only; host ran 2 tests, passed"

        verify = start("subtract-verify", "verify", "--verify-command", VERIFY)
        checked = send(verify, "verify", "verify.txt", f"Acceptance: both CalcTest cases pass on the current checkout. Run `{VERIFY}` once and report one check per test case with the observed output. Do not edit files.")
        if checked["status"] != "agent_pass":
            raise RuntimeError(f"Live verify did not pass: {checked['response']}")
        summary["verify"] = "agent_pass"

        review = start("subtract-review", "review", "--base", base, "--path", "calc.py")
        reviewed = send(review, "review", "review.txt", "Spec: calc.subtract(a, b) returns a minus b for integers; add is unchanged. Review the patch on the Spec and Standards axes. The host already ran both unit tests and they passed. Report the structured verdict.")
        if reviewed["status"] != "agent_pass":
            raise RuntimeError(f"Live review did not pass: {reviewed['response']}")
        summary["review"] = "agent_pass"

        if (repo / "unrelated.txt").read_text() != "Preserve this unrelated file.\n" or (repo / "test_calc.py").read_text().count("subtract") != 3:
            raise RuntimeError("A file outside the task changed")
        (case / "final-diff.patch").write_text(git("diff", "--binary", base))
        if git("rev-parse", "HEAD") != base or git("remote"):
            raise RuntimeError("Rehearsal unexpectedly committed or configured a remote")
        summary["status"] = "passed"
    except Exception as error:
        summary.update(status="failed", error=str(error))
        raise
    finally:
        (case / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
        print(json.dumps(summary, ensure_ascii=False, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
