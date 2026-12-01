"""Exercise a copied package in disposable target Git repositories."""

import fcntl
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest


ROOT = Path(__file__).resolve().parents[2]
CASES = ROOT / "tests/cases"


def finding(**updates):
    value = {"id": "R1", "priority": "P1", "file": "src/value.py", "line": 1, "problem": "Wrong value", "required": True, "status": "open"}
    return {**value, **updates}


def review(verdict="changes_requested", findings=None):
    return {"structured_output": {"verdict": verdict, "summary": "Review", "findings": [finding()] if findings is None else findings}}


class HelperTest(unittest.TestCase):
    def setUp(self):
        CASES.mkdir(parents=True, exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(prefix="ask-codex-unit-", dir=CASES)
        self.addCleanup(self.temporary.cleanup)
        self.case = Path(self.temporary.name)
        self.package = self.case / "installed/ask-codex"
        shutil.copytree(ROOT / "skills/ask-codex", self.package)
        self.helper = self.package / "scripts/ask_codex.py"
        self.repo = self.case / "target"
        self.repo.mkdir()
        self.git("init", "-q")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "user.name", "Skill fixture")
        (self.repo / "src").mkdir()
        (self.repo / "src/value.py").write_text("VALUE = 1\n")
        self.git("add", ".")
        self.git("commit", "-qm", "Baseline")
        self.base = self.git("rev-parse", "HEAD").strip()
        self.fixture = self.case / "fixture"
        self.fixture.mkdir()
        self.binary = self.fixture / "codex"
        shutil.copyfile(Path(__file__).with_name("fake_codex.py"), self.binary)
        self.binary.chmod(0o755)
        self.queue()
        self.env = {**os.environ, "ASK_CODEX_FIXTURE": str(self.fixture), "CODEX_HOME": str(self.fixture / "codex-home")}
        self.state = self.case / "evidence"
        self.brief = self.case / "brief.txt"
        self.brief.write_text("Review the task. Literal `backticks`, $(touch HACKED), $HOME, 中文.\n")

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args], text=True)

    def queue(self, *values):
        (self.fixture / "queue.json").write_text(json.dumps(list(values)))

    def run_cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, str(self.helper), *map(str, args)], env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0 if ok else 1, result.stderr + result.stdout)
        return json.loads(result.stdout if ok else result.stderr)

    def start(self, mode="advice", **options):
        args = ["start", "--cwd", self.repo, "--state", self.state, "--task", "example", "--mode", mode, "--codex", self.binary]
        if mode.startswith("review"):
            args += ["--base", self.base, "--path", "src"]
        for name, value in options.items():
            args += ["--" + name.replace("_", "-"), str(value)]
        return self.run_cli(*args)

    def send(self, kind="consult", ok=True, *args):
        return self.run_cli("send", "--state", self.state, "--kind", kind, "--prompt-file", self.brief, *args, ok=ok)

    def requests(self):
        log = self.fixture / "requests.jsonl"
        return [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []

    def test_consultation_uses_same_session_cwd_and_literal_prompt(self):
        initial = self.start()
        first = self.send()
        second = self.send()
        self.assertEqual(first["session_id"], second["session_id"])
        self.assertIsNone(initial["session_id"])
        calls = self.requests()
        self.assertNotIn("resume", calls[0]["args"])
        self.assertIn("resume", calls[1]["args"])
        self.assertEqual(calls[1]["args"][calls[1]["args"].index("resume") + 1], first["session_id"])
        for call in calls:
            self.assertEqual(call["cwd"], str(self.repo))
            self.assertIn(self.brief.read_text(), call["prompt"])
            self.assertIn("--ignore-user-config", call["args"])
            self.assertIn("--ignore-rules", call["args"])
            self.assertIn("mcp_servers={}", call["args"])
            self.assertEqual(call["args"][call["args"].index("--sandbox") + 1], "read-only")
            self.assertIn('approval_policy="never"', call["args"])
            self.assertNotIn("--last", call["args"])
            self.assertNotIn("--ephemeral", call["args"])
            self.assertNotIn("--dangerously-bypass-approvals-and-sandbox", call["args"])
        self.assertFalse((self.repo / "HACKED").exists())
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_consultation_limit_and_explicit_continuation(self):
        original = self.start()
        for _ in range(3):
            before = self.send()
        self.send(ok=False)
        self.assertEqual(len(self.requests()), 3)
        auth = self.case / "authorization.txt"
        auth.write_text("继续这个问题，再讨论一轮。")
        self.run_cli("continue", "--state", self.state, "--authorization-file", auth)
        result = self.send()
        self.assertEqual(result["session_id"], before["session_id"])
        self.assertIn("resume", self.requests()[-1]["args"])
        self.assertEqual(len(self.run_cli("status", "--state", self.state)["continuations"]), 1)

    def test_review_stops_after_exactly_two_rereviews(self):
        self.start("review")
        self.queue(review(), review(), review())
        self.send("fix", ok=False)
        for number in range(1, 4):
            self.assertEqual(self.send("review")["review_count"], number)
        self.send("review", ok=False)
        self.send("fix", ok=False)
        self.assertEqual(len(self.requests()), 3)
        self.assertEqual(self.run_cli("status", "--state", self.state)["status"], "limit_reached")

    def test_review_fix_orders_turns_and_restores_read_only_tools(self):
        self.start("review-fix", verify_command="python3 -m unittest tests.test_value")
        self.queue(review(), {}, review(), {}, review("pass", []))
        self.send("fix", ok=False)
        self.send("review")
        self.send("review", ok=False)
        self.send("fix")
        self.send("fix", ok=False)
        self.send("review")
        self.send("fix")
        result = self.send("review")
        self.assertEqual(result["status"], "codex_pass")
        self.send("fix", ok=False)
        calls = self.requests()
        for i in (0, 2, 4):
            self.assertEqual(calls[i]["args"][calls[i]["args"].index("--sandbox") + 1], "read-only")
        for i in (1, 3):
            self.assertIn("workspace-write", calls[i]["args"])
            self.assertIn("python3 -m unittest tests.test_value", calls[i]["prompt"])
        self.assertEqual(len({call["args"][call["args"].index("resume") + 1] for call in calls[1:]}), 1)

    def test_review_fix_never_fixes_after_final_failed_rereview(self):
        self.start("review-fix")
        self.queue(review(), {}, review(), {}, review())
        for kind in ("review", "fix", "review", "fix", "review"):
            self.send(kind)
        self.send("fix", ok=False)
        self.assertEqual(len(self.requests()), 5)

    def test_snapshot_includes_all_task_states_and_excludes_other_task(self):
        (self.repo / "src/committed.py").write_text("COMMITTED = 2\n")
        self.git("add", ".")
        self.git("commit", "-qm", "Task commit")
        (self.repo / "src/value.py").write_text("STAGED_ONLY = 3\n")
        self.git("add", ".")
        (self.repo / "src/value.py").write_text("UNSTAGED = 4\n")
        (self.repo / "src/untracked Ω.py").write_text("UNTRACKED = 5\n")
        (self.repo / "unrelated.py").write_text("OTHER_TASK = 6\n")
        self.start("review")
        self.send("review")
        prompt = self.requests()[0]["prompt"]
        for text in ("COMMITTED = 2", "STAGED_ONLY = 3", "UNSTAGED = 4", "UNTRACKED = 5", self.base):
            self.assertIn(text, prompt)
        self.assertNotIn("OTHER_TASK", prompt)

    def test_invalid_results_stop_without_new_session_or_extra_call(self):
        cases = [
            {"_raw": "not JSON"}, {"_exit": 1}, {"_no_reply": True},
            {"_events": [{"type": "error", "message": "Failed"}]},
            {"_items": [{"type": "item.completed", "item": {"type": "command_execution", "status": "declined"}}]},
            {"_model": "another-model"}, {"_model": None},
            {"_no_transcript": True}, {"_sandbox": "danger-full-access"},
            {"_approval": "on-request"}, {"_reply": ""},
        ]
        for number, payload in enumerate(cases):
            with self.subTest(payload=payload):
                self.state = self.case / f"invalid-{number}"
                original = self.start()
                self.queue(payload)
                self.send(ok=False)
                before = len(self.requests())
                self.send(ok=False)
                self.assertEqual(len(self.requests()), before)
                state = self.run_cli("status", "--state", self.state)
                self.assertEqual(state["status"], "blocked")
                self.assertTrue(Path(state["calls"][0]["directory"]).joinpath("stdout.jsonl").exists())

    def test_missing_or_contradictory_review_verdict_is_not_pass(self):
        values = [None, {}, {"verdict": "pass", "summary": "fine", "findings": [finding()]}, {"verdict": "pass", "summary": "fine", "findings": [finding(required=False, status="disputed")]}, {"verdict": "pass", "summary": "fine", "findings": [finding(status="suggestion")]}]
        for number, value in enumerate(values):
            with self.subTest(value=value):
                self.state = self.case / f"verdict-{number}"
                self.start("review")
                self.queue({"structured_output": value})
                self.send("review", ok=False)
                self.assertEqual(self.run_cli("status", "--state", self.state)["status"], "blocked")

    def test_suggestions_do_not_block_pass(self):
        self.start("review")
        self.queue(review("pass", [finding(required=False, status="suggestion")]))
        self.assertEqual(self.send("review")["status"], "codex_pass")

    def test_lock_rejects_second_writer_without_model_request(self):
        self.start()
        with (self.state / "lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.send(ok=False)
        self.assertEqual(self.requests(), [])
        self.send()

    def test_timeout_blocks_and_retains_evidence(self):
        self.start()
        self.queue({"_delay": 2})
        self.send("consult", False, "--timeout", "1")
        self.assertEqual(self.run_cli("status", "--state", self.state)["status"], "blocked")

    def test_existing_state_is_not_overwritten(self):
        initial = self.start()
        self.run_cli("start", "--cwd", self.repo, "--state", self.state, "--task", "example", "--codex", self.binary, ok=False)
        self.assertEqual(self.run_cli("status", "--state", self.state)["session_id"], initial["session_id"])

    def test_new_task_has_different_session_and_independent_budget(self):
        first = self.start()
        first_reply = self.send()
        self.state = self.case / "another-task"
        second = self.start()
        second_reply = self.send()
        self.assertNotEqual(first_reply["session_id"], second_reply["session_id"])
        self.assertEqual(second["consult_count"], 0)

    def test_default_state_is_in_target_git_directory(self):
        value = self.run_cli("start", "--cwd", self.repo, "--task", "default-place", "--codex", self.binary)
        self.assertEqual(Path(value["state"]), self.repo / ".git/ask-codex/default-place")
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_extending_scope_preserves_base_session_and_used_rounds(self):
        initial = self.start("review")
        self.queue(review())
        response = self.send("review")
        (self.repo / "new_test.py").write_text("NEW_REGRESSION = True\n")
        updated = self.run_cli("scope", "--state", self.state, "--path", "new_test.py")
        self.assertEqual(updated["session_id"], response["session_id"])
        self.assertEqual(updated["base"], self.base)
        self.assertEqual(updated["review_count"], 1)
        self.send("review")
        self.assertIn("NEW_REGRESSION = True", self.requests()[-1]["prompt"])

    def test_scope_rejects_paths_outside_repository(self):
        self.start("review")
        for path in ("../other", "/tmp/other", ":(glob)**"):
            self.run_cli("scope", "--state", self.state, "--path", path, ok=False)
        self.assertEqual(self.run_cli("status", "--state", self.state)["paths"], ["src"])

    def test_resume_thread_mismatch_does_not_overwrite_original_id(self):
        self.start()
        first = self.send()
        self.queue({"_thread": "00000000-0000-4000-8000-000000000001"})
        self.send(ok=False)
        self.assertEqual(self.run_cli("status", "--state", self.state)["session_id"], first["session_id"])

    def test_missing_initial_thread_cannot_be_silently_restarted(self):
        self.start()
        self.queue({"_raw": ""})
        self.send(ok=False)
        self.run_cli("continue", "--state", self.state, "--authorization-file", self.brief, ok=False)
        self.assertEqual(len(self.requests()), 1)

    def test_final_file_must_match_the_jsonl_agent_message(self):
        self.start()
        self.queue({"_file_reply": "A stale response from a different run"})
        self.send(ok=False)

    def test_read_only_edits_and_excluded_tools_stop_the_task(self):
        for number, item in enumerate([
            {"type": "file_change", "status": "completed"},
            {"type": "mcp_tool_call", "status": "completed"},
            {"type": "collab_tool_call", "status": "completed"},
            {"type": "error", "message": "Incomplete tool coverage"},
        ]):
            with self.subTest(item=item):
                self.state = self.case / f"excluded-{number}"
                self.start()
                self.queue({"_items": [{"type": "item.completed", "item": item}]})
                self.send(ok=False)

    def test_failed_test_command_can_be_reproduced_and_fixed_in_one_fix(self):
        self.start("review-fix")
        self.queue(review(), {"_items": [
            {"type": "item.completed", "item": {"type": "command_execution", "status": "failed", "exit_code": 1}},
            {"type": "item.completed", "item": {"type": "command_execution", "status": "completed", "exit_code": 0}},
        ]})
        self.send("review")
        self.assertEqual(self.send("fix")["status"], "ready")

    def test_timeout_stops_child_commands_before_reporting_stopped(self):
        self.start()
        self.queue({"_delay": 5, "_spawn_child": True})
        self.send("consult", False, "--timeout", "1")
        time.sleep(1.3)
        self.assertFalse((self.repo / "LATE_WRITE").exists())

    def test_changed_codex_home_is_rejected_before_dispatch(self):
        self.start()
        self.env["CODEX_HOME"] = str(self.case / "another-account-home")
        self.send(ok=False)
        self.assertEqual(self.requests(), [])

    def test_generic_ask_and_explicit_model_override(self):
        self.start("ask", model="user-selected-model")
        result = self.send()
        self.assertEqual(result["model_evidence"]["model"], "user-selected-model")

    def test_timeout_retains_emitted_initial_thread_for_explicit_resume(self):
        self.start()
        thread = "00000000-0000-4000-8000-000000000001"
        self.queue({"_delay": 5, "_early_thread": thread})
        self.send("consult", False, "--timeout", "1")
        state = self.run_cli("status", "--state", self.state)
        self.assertEqual(state["session_id"], thread)
        self.assertEqual(state["status"], "blocked")
        self.run_cli("continue", "--state", self.state, "--authorization-file", self.brief)
        self.assertEqual(self.send()["session_id"], thread)

    def test_truncated_or_duplicate_completion_is_not_success(self):
        thread = "00000000-0000-4000-8000-000000000001"
        for number, suffix in enumerate(([], [{"type": "turn.completed"}, {"type": "turn.completed"}])):
            self.state = self.case / f"completion-{number}"
            self.start()
            self.queue({"_events": [{"type": "thread.started", "thread_id": thread}, {"type": "turn.started"}, *suffix]})
            self.send(ok=False)


if __name__ == "__main__":
    unittest.main()
