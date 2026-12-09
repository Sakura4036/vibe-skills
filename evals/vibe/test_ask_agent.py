"""Exercise a copied vibe package's ask helper in disposable target Git repositories."""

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
FIXTURES = Path(__file__).resolve().parent / "fixtures"
VERIFY = "python3 -m unittest tests.test_value"


def finding(**updates):
    value = {"id": "R1", "priority": "P1", "file": "src/value.py", "line": 1, "problem": "Spec: wrong value", "required": True, "status": "open"}
    return {**value, **updates}


def review(verdict="changes_requested", findings=None):
    return {"structured_output": {"verdict": verdict, "summary": "Review", "findings": [finding()] if findings is None else findings}}


def check(verdict="pass"):
    return {"id": "V1", "target": "unit", "command": VERIFY, "expected": "ok", "observed": verdict, "verdict": verdict, "evidence": "stdout"}


def verification(verdict="pass", checks=None):
    return {"structured_output": {"verdict": verdict, "summary": "Ran", "revision": "HEAD", "checks": [check(verdict)] if checks is None else checks}}


class Shared:
    AGENT = None

    def setUp(self):
        CASES.mkdir(parents=True, exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(prefix=f"vibe-ask-{self.AGENT}-unit-", dir=CASES)
        self.addCleanup(self.temporary.cleanup)
        self.case = Path(self.temporary.name)
        self.package = self.case / "installed/vibe"
        shutil.copytree(ROOT / "skills/vibe", self.package)
        self.helper = self.package / "scripts/ask_agent.py"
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
        self.binary = self.fixture / self.AGENT
        shutil.copyfile(FIXTURES / f"fake_{self.AGENT}.py", self.binary)
        self.binary.chmod(0o755)
        self.queue()
        self.env = {**os.environ, "ASK_FIXTURE": str(self.fixture), "CODEX_HOME": str(self.fixture / "codex-home")}
        if self.AGENT == "claude":
            self.env["CLAUDE_CONFIG_DIR"] = str(self.fixture / "claude-config")
            self.env.pop("CLAUDE_CODE_PROJECT_DIR_NAME", None)
            self.env.pop("CLAUDE_CODE_SKIP_PROMPT_HISTORY", None)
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

    def start(self, mode="advice", ok=True, **options):
        args = ["start", "--agent", self.AGENT, "--executable", self.binary, "--cwd", self.repo, "--state", self.state, "--task", "example", "--mode", mode]
        if mode.startswith("review"):
            args += ["--base", self.base]
        if mode.startswith("review") or mode == "implement":
            args += ["--path", "src"]
        if mode == "verify" and "verify_command" not in options:
            args += ["--verify-command", VERIFY]
        for name, value in options.items():
            args += ["--" + name.replace("_", "-"), str(value)]
        return self.run_cli(*args, ok=ok)

    def send(self, kind="consult", ok=True, *args):
        return self.run_cli("send", "--state", self.state, "--kind", kind, "--prompt-file", self.brief, *args, ok=ok)

    def status(self):
        return self.run_cli("status", "--state", self.state)

    def requests(self):
        log = self.fixture / "requests.jsonl"
        return [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []

    # Shared workflow ------------------------------------------------------

    def test_consultation_uses_same_session_cwd_and_literal_prompt(self):
        self.start()
        first = self.send()
        second = self.send()
        self.assertEqual(first["session_id"], second["session_id"])
        calls = self.requests()
        self.assertFalse(self.resumed(calls[0]))
        self.assertTrue(self.resumed(calls[1]))
        for call in calls:
            self.assertEqual(call["cwd"], str(self.repo))
            self.assertIn(self.brief.read_text(), call["prompt"])
            self.assert_read_only(call)
            self.assert_isolated(call)
        self.assertFalse((self.repo / "HACKED").exists())
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_consultation_limit_and_explicit_continuation(self):
        self.start()
        for _ in range(3):
            before = self.send()
        self.send(ok=False)
        self.assertEqual(len(self.requests()), 3)
        auth = self.case / "authorization.txt"
        auth.write_text("继续这个问题，再讨论一轮。")
        self.run_cli("continue", "--state", self.state, "--authorization-file", auth)
        result = self.send()
        self.assertEqual(result["session_id"], before["session_id"])
        self.assertTrue(self.resumed(self.requests()[-1]))
        self.assertEqual(len(self.status()["continuations"]), 1)

    def test_kind_must_belong_to_mode(self):
        self.start()
        for kind in ("review", "fix", "implement", "verify"):
            self.send(kind, ok=False)
        self.assertEqual(self.requests(), [])

    def test_review_stops_after_exactly_two_rereviews(self):
        self.start("review")
        self.queue(review(), review(), review())
        self.send("fix", ok=False)
        for number in range(1, 4):
            self.assertEqual(self.send("review")["counts"]["review"], number)
        self.send("review", ok=False)
        self.send("fix", ok=False)
        self.assertEqual(len(self.requests()), 3)
        self.assertEqual(self.status()["status"], "limit_reached")

    def test_review_fix_orders_turns_and_restores_read_only_tools(self):
        self.start("review-fix", verify_command=VERIFY)
        self.queue(review(), {}, review(), {}, review("pass", []))
        self.send("fix", ok=False)
        self.send("review")
        self.send("review", ok=False)
        self.send("fix")
        self.send("fix", ok=False)
        self.send("review")
        self.send("fix")
        self.assertEqual(self.send("review")["status"], "agent_pass")
        self.send("fix", ok=False)
        calls = self.requests()
        for i in (0, 2, 4):
            self.assert_read_only(calls[i])
        for i in (1, 3):
            self.assert_editable(calls[i])
            self.assertIn(VERIFY, calls[i]["prompt"])
        self.assertEqual(len({self.session(call) for call in calls[1:]}), 1)

    def test_review_fix_never_fixes_after_final_failed_rereview(self):
        self.start("review-fix")
        self.queue(review(), {}, review(), {}, review())
        for kind in ("review", "fix", "review", "fix", "review"):
            self.send(kind)
        self.send("fix", ok=False)
        self.assertEqual(len(self.requests()), 5)

    def test_review_carries_two_axes_and_vibe_guidance_once(self):
        self.start("review")
        self.queue(review(), review())
        self.send("review")
        self.send("review")
        first, second = (call["prompt"] for call in self.requests())
        self.assertIn("Standards", first)
        self.assertIn("=== review.md ===", first)
        self.assertNotIn("=== review.md ===", second)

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

    def test_missing_or_contradictory_review_verdict_is_not_pass(self):
        values = [None, {}, {"verdict": "pass", "summary": "fine", "findings": [finding()]},
                  {"verdict": "pass", "summary": "fine", "findings": [finding(required=False, status="disputed")]},
                  {"verdict": "pass", "summary": "fine", "findings": [finding(status="suggestion")]}]
        for number, value in enumerate(values):
            with self.subTest(value=value):
                self.state = self.case / f"verdict-{number}"
                self.start("review")
                self.queue({"structured_output": value})
                self.send("review", ok=False)
                self.assertEqual(self.status()["status"], "blocked")

    def test_suggestions_do_not_block_pass(self):
        self.start("review")
        self.queue(review("pass", [finding(required=False, status="suggestion")]))
        self.assertEqual(self.send("review")["status"], "agent_pass")

    def test_non_editing_turn_that_changes_workspace_is_blocked(self):
        for number, (mode, kind) in enumerate((("advice", "consult"), ("review", "review"), ("verify", "verify"))):
            with self.subTest(mode=mode):
                self.state = self.case / f"readonly-{number}"
                self.start(mode)
                self.queue({"_write": {f"src/sneaky_{number}.py": "X = 1\n"}})
                self.send(kind, ok=False)
                self.assertIn(f"src/sneaky_{number}.py", self.status()["calls"][0]["error"])

    def test_implement_then_two_host_directed_fixes(self):
        self.start("implement", verify_command=VERIFY)
        self.send("fix", ok=False)
        self.queue({"_write": {"src/value.py": "VALUE = 2\n", "notes.txt": "outside\n"}}, {}, {})
        result = self.send("implement")
        self.assertEqual(result["status"], "needs_host_check")
        self.assertEqual(result["changed_paths"], ["notes.txt", "src/value.py"])
        self.assertEqual(result["out_of_scope"], ["notes.txt"])
        self.send("implement", ok=False)
        self.send("fix")
        self.assertEqual(self.send("fix")["counts"]["fix"], 2)
        self.send("fix", ok=False)
        calls = self.requests()
        self.assertEqual(len(calls), 3)
        for call in calls:
            self.assert_editable(call)
        self.assertIn("=== tdd.md ===", calls[0]["prompt"])
        self.assertIn("=== verification.md ===", calls[0]["prompt"])
        self.assertNotIn("=== tdd.md ===", calls[1]["prompt"])
        self.assertEqual(len({self.session(call) for call in calls[1:]} | {result["session_id"]}), 1)
        auth = self.case / "authorization.txt"
        auth.write_text("再修一轮")
        self.assertEqual(self.run_cli("continue", "--state", self.state, "--authorization-file", auth)["status"], "needs_host_check")
        self.send("fix")

    def test_implement_requires_write_scope_and_known_guides(self):
        self.run_cli("start", "--agent", self.AGENT, "--executable", self.binary, "--cwd", self.repo, "--state", self.state, "--task", "x", "--mode", "implement", ok=False)
        self.start("implement", ok=False, guide="../SKILL.md")
        self.start("implement", ok=False, guide="missing.md")
        self.start("implement", guide="architect.md")
        self.send("implement")
        self.assertIn("=== architect.md ===", self.requests()[0]["prompt"])
        self.assertEqual(self.status()["base"], self.base)

    def test_verify_pass_and_failure_states(self):
        self.start("verify")
        self.queue(verification("fail"), verification("pass"))
        failed = self.send("verify")
        self.assertEqual(failed["status"], "needs_host_fix")
        self.assertEqual(self.send("verify")["status"], "agent_pass")
        calls = self.requests()
        self.assert_command_only(calls[0])
        self.assertIn("=== verification.md ===", calls[0]["prompt"])
        self.assertIn(VERIFY, calls[0]["prompt"])

    def test_verify_requires_commands_and_consistent_verdict(self):
        self.run_cli("start", "--agent", self.AGENT, "--executable", self.binary, "--cwd", self.repo, "--state", self.state, "--task", "x", "--mode", "verify", ok=False)
        values = [verification("pass", []), verification("pass", [check("fail")]), verification("fail", [check("pass")]),
                  {"structured_output": {"verdict": "pass", "summary": "x", "checks": [check()]}}]
        for number, value in enumerate(values):
            with self.subTest(value=value):
                self.state = self.case / f"verify-{number}"
                self.start("verify")
                self.queue(value)
                self.send("verify", ok=False)
                self.assertEqual(self.status()["status"], "blocked")

    def test_verify_blocked_and_limit(self):
        self.start("verify")
        self.queue(verification("blocked"))
        self.assertEqual(self.send("verify")["status"], "blocked")
        self.state = self.case / "verify-limit"
        self.start("verify")
        self.queue(verification("fail"), verification("fail"), verification("fail"))
        for _ in range(3):
            last = self.send("verify")
        self.assertEqual(last["status"], "limit_reached")
        self.send("verify", ok=False)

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
        self.assertEqual(self.status()["status"], "blocked")

    def test_existing_state_is_not_overwritten(self):
        initial = self.start()
        self.start(ok=False)
        self.assertEqual(self.status()["session_id"], initial["session_id"])

    def test_new_task_has_different_session_and_independent_budget(self):
        self.start()
        first = self.send()
        self.state = self.case / "another-task"
        second = self.start()
        self.assertNotEqual(first["session_id"], self.send()["session_id"])
        self.assertEqual(second["counts"]["consult"], 0)

    def test_default_state_is_in_target_git_directory(self):
        value = self.run_cli("start", "--agent", self.AGENT, "--executable", self.binary, "--cwd", self.repo, "--task", "default-place")
        self.assertEqual(Path(value["state"]), self.repo / ".git/vibe-ask/default-place")
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_extending_scope_preserves_base_session_and_used_rounds(self):
        self.start("review")
        self.queue(review())
        response = self.send("review")
        (self.repo / "new_test.py").write_text("NEW_REGRESSION = True\n")
        updated = self.run_cli("scope", "--state", self.state, "--path", "new_test.py")
        self.assertEqual(updated["session_id"], response["session_id"])
        self.assertEqual(updated["base"], self.base)
        self.assertEqual(updated["counts"]["review"], 1)
        self.send("review")
        self.assertIn("NEW_REGRESSION = True", self.requests()[-1]["prompt"])

    def test_scope_rejects_paths_outside_repository(self):
        self.start("review")
        for path in ("../other", "/tmp/other", ":(glob)**"):
            self.run_cli("scope", "--state", self.state, "--path", path, ok=False)
        self.assertEqual(self.status()["paths"], ["src"])


class CodexTest(Shared, unittest.TestCase):
    AGENT = "codex"

    @staticmethod
    def resumed(call):
        return "resume" in call["args"]

    @staticmethod
    def session(call):
        return call["args"][call["args"].index("resume") + 1]

    @staticmethod
    def sandbox(call):
        return call["args"][call["args"].index("--sandbox") + 1]

    def assert_read_only(self, call):
        self.assertEqual(self.sandbox(call), "read-only")

    def assert_editable(self, call):
        self.assertEqual(self.sandbox(call), "workspace-write")

    def assert_command_only(self, call):
        self.assertEqual(self.sandbox(call), "workspace-write")
        self.assertIn("Do not edit any project file", call["prompt"])

    def assert_isolated(self, call):
        for flag in ("--ignore-user-config", "--ignore-rules", "mcp_servers={}", 'approval_policy="never"'):
            self.assertIn(flag, call["args"])
        for flag in ("--last", "--ephemeral", "--dangerously-bypass-approvals-and-sandbox"):
            self.assertNotIn(flag, call["args"])

    def test_verified_session_returns_copyable_resume_command(self):
        self.start()
        first = self.send()
        second = self.send()
        command = f"codex resume --include-non-interactive {first['session_id']}"
        self.assertEqual(first["resume_command"], command)
        self.assertEqual(second["resume_command"], command)
        self.assertEqual(self.status()["calls"][-1]["model_evidence"]["resume_command"], command)

    def test_old_transcript_cannot_verify_identical_brief_and_reply(self):
        self.start()
        first = self.send()
        self.queue({"_no_transcript": True})
        error = self.send(ok=False)
        self.assertIn("current turn was not verified", error["error"])
        self.assertNotIn("resume_command", error)
        state = self.status()
        self.assertEqual(state["session_id"], first["session_id"])
        self.assertEqual(state["status"], "blocked")
        self.assertIn("Fixture answer", (Path(state["calls"][-1]["directory"]) / "reply.txt").read_text())

    def test_invalid_results_stop_without_new_session_or_extra_call(self):
        cases = [
            {"_raw": "not JSON"}, {"_exit": 1}, {"_no_reply": True},
            {"_events": [{"type": "error", "message": "Failed"}]},
            {"_items": [{"type": "item.completed", "item": {"type": "command_execution", "status": "declined"}}]},
            {"_model": "another-model"}, {"_model": None},
            {"_no_transcript": True}, {"_no_transcript_completion": True}, {"_sandbox": "danger-full-access"},
            {"_approval": "on-request"}, {"_reply": ""},
        ]
        for number, payload in enumerate(cases):
            with self.subTest(payload=payload):
                self.state = self.case / f"invalid-{number}"
                self.start()
                self.queue(payload)
                self.send(ok=False)
                before = len(self.requests())
                self.send(ok=False)
                self.assertEqual(len(self.requests()), before)
                state = self.status()
                self.assertEqual(state["status"], "blocked")
                self.assertTrue(Path(state["calls"][0]["directory"]).joinpath("stdout.jsonl").exists())

    def test_resume_thread_mismatch_does_not_overwrite_original_id(self):
        self.start()
        first = self.send()
        self.queue({"_thread": "00000000-0000-4000-8000-000000000001"})
        self.send(ok=False)
        self.assertEqual(self.status()["session_id"], first["session_id"])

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

    def test_verify_turn_cannot_report_file_edits(self):
        self.start("verify")
        self.queue({"_items": [{"type": "item.completed", "item": {"type": "file_change", "status": "completed"}}]})
        self.send("verify", ok=False)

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

    def test_explicit_model_override_and_effort_choices(self):
        self.start("ask", model="user-selected-model")
        self.assertEqual(self.send()["model_evidence"]["model"], "user-selected-model")
        self.state = self.case / "effort"
        self.start(ok=False, effort="max")

    def test_timeout_retains_emitted_initial_thread_for_explicit_resume(self):
        self.start()
        thread = "00000000-0000-4000-8000-000000000001"
        self.queue({"_delay": 5, "_early_thread": thread})
        self.send("consult", False, "--timeout", "1")
        state = self.status()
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


class ClaudeTest(Shared, unittest.TestCase):
    AGENT = "claude"

    @staticmethod
    def resumed(call):
        return "--resume" in call["args"]

    @staticmethod
    def session(call):
        flag = "--resume" if "--resume" in call["args"] else "--session-id"
        return call["args"][call["args"].index(flag) + 1]

    @staticmethod
    def tools(call):
        return call["args"][call["args"].index("--tools") + 1]

    def assert_read_only(self, call):
        self.assertEqual(self.tools(call), "Read,Glob,Grep")

    def assert_editable(self, call):
        self.assertEqual(self.tools(call), "Read,Glob,Grep,Edit,Write,Bash")
        self.assertIn(f"Bash({VERIFY})", call["args"])

    def assert_command_only(self, call):
        self.assertEqual(self.tools(call), "Read,Glob,Grep,Bash")
        self.assertIn(f"Bash({VERIFY})", call["args"])
        self.assertNotIn("Edit", call["args"])

    def assert_isolated(self, call):
        for flag in ("--safe-mode", "--restricted", "mcp__*"):
            self.assertIn(flag, call["args"])
        for flag in ("--continue", "bypassPermissions"):
            self.assertNotIn(flag, call["args"])

    def test_session_id_is_preassigned_and_reused(self):
        initial = self.start()
        result = self.send()
        self.assertEqual(result["session_id"], initial["session_id"])
        self.assertEqual(result["resume_command"], f"/resume {initial['session_id']}")
        self.assertTrue(Path(result["claude_history"]["path"]).is_file())
        self.assertIn("--session-id", self.requests()[0]["args"])

    @unittest.skipIf(os.geteuid() == 0, "root can write to read-only test directories")
    def test_unwritable_history_stops_before_sending_or_counting_a_turn(self):
        self.env["CLAUDE_CODE_PROJECT_DIR_NAME"] = "named-workspace"
        self.start()
        projects = self.fixture / "claude-config/projects"
        projects.mkdir(parents=True)
        project = projects / "named-workspace"
        project.mkdir(mode=0o500)
        self.addCleanup(project.chmod, 0o700)
        before = self.status()
        failure = self.send(ok=False)
        self.assertEqual(failure["failure"], "claude_history_unwritable")
        self.assertEqual(failure["history_directory"], str(project))
        self.assertEqual(self.status(), before)
        self.assertEqual(self.requests(), [])
        project.chmod(0o700)
        recovered = self.send()
        self.assertEqual(recovered["session_id"], before["session_id"])
        self.assertEqual(Path(recovered["claude_history"]["path"]).parent, project)

    def test_old_transcript_does_not_verify_a_turn_that_failed_to_persist(self):
        first = self.start()
        self.send()
        self.queue({"_history": "metadata"})
        result = self.send()
        self.assertEqual(result["response"], "Fixture answer")
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(result["claude_history"]["status"], "unverified")
        self.assertNotIn("resume_command", result)
        self.assertEqual(self.status()["calls"][-1]["status"], "completed")
        self.assertEqual(result["session_id"], first["session_id"])

    def test_new_turn_in_rewritten_transcript_is_verified(self):
        self.start()
        self.queue({"result": "Previous response " * 250}, {"_history": "rewrite"})
        first = self.send()
        path = Path(first["claude_history"]["path"])
        size = path.stat().st_size
        second = self.send()
        self.assertLess(path.stat().st_size, size)
        self.assertEqual(second["resume_command"], first["resume_command"])

    def test_first_reply_without_a_transcript_is_available_but_cannot_claim_resume(self):
        self.start()
        self.queue({"_history": "missing"})
        result = self.send()
        self.assertEqual(result["response"], "Fixture answer")
        self.assertEqual(result["status"], "blocked")
        self.assertNotIn("resume_command", result)
        self.assertFalse(Path(result["claude_history"]["path"]).exists())

    def test_disabled_history_stops_before_the_first_turn(self):
        self.env["CLAUDE_CODE_SKIP_PROMPT_HISTORY"] = "1"
        original = self.start()
        self.assertIn("CLAUDE_CODE_SKIP_PROMPT_HISTORY", self.send(ok=False)["error"])
        self.assertFalse(self.requests())
        self.assertEqual(self.status()["counts"], original["counts"])

    def test_non_bmp_workspace_name_matches_native_transcript_directory(self):
        unicode_path = self.case / "target-蛋白-🚀"
        self.repo.rename(unicode_path)
        self.repo = unicode_path
        original = self.start()
        result = self.send()
        self.assertEqual(result["resume_command"], f"/resume {original['session_id']}")
        self.assertTrue(Path(result["claude_history"]["path"]).parent.name.endswith("-target------"))

    def test_long_project_requires_exact_session_directory_before_dispatch(self):
        long_path = self.case / ("long-path-" * 16) / ("nested/" * 10) / "target"
        long_path.parent.mkdir(parents=True)
        self.repo.rename(long_path)
        self.repo = long_path
        initial = self.start()
        self.assertIn("hashed project directory is unresolved", self.send(ok=False)["error"])
        self.assertFalse(self.requests())
        self.env["CLAUDE_CODE_PROJECT_DIR_NAME"] = "long-workspace"
        result = self.send()
        self.assertEqual(Path(result["claude_history"]["path"]).parent.name, "long-workspace")
        self.assertEqual(result["resume_command"], f"/resume {initial['session_id']}")

    def test_existing_transcript_identifies_hashed_project_directory_on_resume(self):
        long_path = self.case / ("long-path-" * 16) / ("nested/" * 10) / "target"
        long_path.parent.mkdir(parents=True)
        self.repo.rename(long_path)
        self.repo = long_path
        # The native CLI already owns this hashed directory in a legacy task.
        initial = self.start()
        subprocess.run([str(self.binary), "--session-id", initial["session_id"], "--model", initial["model"]],
                       cwd=long_path, env=self.env, input="Legacy turn", text=True, capture_output=True, check=True)
        state_file = self.state / "state.json"
        legacy = json.loads(state_file.read_text())
        legacy["calls"] = [{"kind": "consult", "status": "completed", "directory": str(self.state / "turn-001-consult")}]
        legacy["counts"]["consult"] = 1
        state_file.write_text(json.dumps(legacy))
        result = self.send()
        self.assertTrue(Path(result["claude_history"]["path"]).parent.name.endswith("-fixture-hash"))
        self.assertEqual(result["resume_command"], f"/resume {initial['session_id']}")

    def test_metadata_only_timeout_requires_separate_authorization_to_restart(self):
        original = self.start(guide="architect.md")
        self.queue({"_delay": 4, "_session": "metadata"})
        self.send("consult", False, "--timeout", "1")

        authorization = self.case / "authorization.txt"
        authorization.write_text("Continue the original conversation.")
        self.run_cli("continue", "--state", self.state, "--authorization-file", authorization)
        failure = self.send(ok=False)
        self.assertIn("No conversation found", failure["error"])
        blocked = self.status()
        self.assertEqual(blocked["status"], "blocked")
        self.assertEqual(blocked["calls"][-1]["failure"], "session_not_found")
        self.assertEqual(blocked["session_id"], original["session_id"])
        self.send(ok=False)
        self.assertEqual(len(self.requests()), 2)

        authorization.write_text("Resend the initial brief in a new Claude session.")
        self.run_cli("continue", "--state", self.state, "--authorization-file", authorization, "--retry-first-turn")
        original_brief = self.brief.read_text()
        self.brief.write_text("A different task which the user did not authorize.")
        self.assertIn("original brief", self.send(ok=False)["error"])
        self.assertEqual(len(self.requests()), 2)
        self.brief.write_text(original_brief)
        result = self.send()
        first, resume, restarted = self.requests()
        self.assertTrue(self.resumed(resume))
        self.assertEqual(self.session(first), self.session(resume))
        self.assertFalse(self.resumed(restarted))
        self.assertNotEqual(result["session_id"], original["session_id"])
        self.assertEqual(self.session(restarted), result["session_id"])
        self.assertEqual(restarted["prompt"], first["prompt"])
        retry = self.status()["continuations"][-1]
        self.assertEqual(retry["previous_session_id"], original["session_id"])
        self.assertEqual(retry["session_id"], result["session_id"])
        self.assertEqual(self.send()["session_id"], result["session_id"])

    def test_existing_legacy_missing_session_receipt_allows_authorized_retry(self):
        original = self.start()
        self.queue({"_session": "missing", "_exit": 1, "is_error": True, "result": "Not logged in"})
        self.send(ok=False)
        self.run_cli("continue", "--state", self.state, "--authorization-file", self.brief)
        self.send(ok=False)
        old_state = self.status()
        old_state.pop("claude_config_dir", None)
        old_state["started"] = True
        for call in old_state["calls"]:
            for field in ("exit_code", "session_id", "session_action", "failure"):
                call.pop(field, None)
            call["error"] = "ValueError: Claude exited 1; inspect saved stdout/stderr"
            (Path(call["directory"]) / "brief.txt").unlink(missing_ok=True)
        (self.state / "state.json").write_text(json.dumps(old_state))

        authorization = self.case / "authorization.txt"
        authorization.write_text("Retry the initial brief in a new Claude session.")
        retried = self.run_cli("continue", "--state", self.state, "--authorization-file", authorization, "--retry-first-turn")
        self.assertEqual(len(self.requests()), 2)
        self.assertNotEqual(retried["session_id"], original["session_id"])
        self.assertEqual(self.send()["session_id"], retried["session_id"])

    def test_failed_authentication_with_saved_history_resumes_same_id(self):
        original = self.start()
        self.queue({"_exit": 1, "is_error": True, "result": "Not logged in"})
        self.send(ok=False)
        authorization = self.case / "authorization.txt"
        authorization.write_text("Logged in again. Continue the original conversation.")
        self.run_cli("continue", "--state", self.state, "--authorization-file", authorization)
        self.assertEqual(self.send()["session_id"], original["session_id"])
        self.assertTrue(self.resumed(self.requests()[-1]))
        self.assertEqual(self.status()["calls"][0]["exit_code"], 1)

    def test_missing_history_after_completed_legacy_turn_does_not_allow_restart(self):
        self.start()
        first = self.send()
        state_path = self.state / "state.json"
        old_state = self.status()
        old_state.pop("claude_config_dir")
        old_state["calls"][0] = {key: old_state["calls"][0][key] for key in ("directory", "kind", "status", "model_evidence")}
        state_path.write_text(json.dumps(old_state))
        (self.fixture / "sessions" / first["session_id"]).unlink()

        self.assertIn("No conversation found", self.send(ok=False)["error"])
        error = self.run_cli("continue", "--state", self.state, "--authorization-file", self.brief, "--retry-first-turn", ok=False)
        self.assertIn("already completed a turn", error["error"])
        self.assertEqual(self.status()["session_id"], first["session_id"])
        self.assertEqual(len(self.requests()), 2)

    def test_failed_implementation_records_edits_and_requires_effects_review_before_retry(self):
        original = self.start("implement")
        self.queue({"_session": "metadata", "_delay": 4, "_write": {"src/value.py": "VALUE = 2\n", "notes.txt": "outside scope\n"}})
        self.send("implement", False, "--timeout", "1")
        receipt = self.status()["calls"][0]
        self.assertEqual(receipt["changed_paths"], ["notes.txt", "src/value.py"])
        self.assertEqual(receipt["out_of_scope"], ["notes.txt"])
        self.assertEqual((receipt["head_before"], receipt["head_after"]), (self.base, self.base))

        authorization = self.case / "authorization.txt"
        authorization.write_text("Resume the original implementation session.")
        continuation = ("continue", "--state", self.state, "--authorization-file", authorization)
        self.run_cli(*continuation)
        self.assertIn("No conversation found", self.send("fix", ok=False)["error"])
        authorization.write_text("I reviewed the partial changes and authorize a new Claude session for the initial turn.")
        self.run_cli(*continuation, "--retry-first-turn", ok=False)
        self.assertEqual(len(self.requests()), 2)
        self.assertEqual(self.status()["session_id"], original["session_id"])
        new_state = self.run_cli(*continuation, "--retry-first-turn", "--effects-reviewed")
        self.assertTrue(new_state["continuations"][-1]["effects_reviewed"])
        self.assertEqual(new_state["paths"], original["paths"])
        self.assertEqual(self.send("implement")["session_id"], new_state["session_id"])

    def test_changed_claude_config_dir_is_rejected_before_dispatch(self):
        self.env["CLAUDE_CONFIG_DIR"] = "../test-profile"
        original = self.start()
        self.assertEqual(original["claude_config_dir"], str(self.case / "test-profile"))
        self.send()
        self.env["CLAUDE_CONFIG_DIR"] = str(self.case / "other-profile")
        self.assertIn("configuration directory changed", self.send(ok=False)["error"])
        self.run_cli("continue", "--state", self.state, "--authorization-file", self.brief, ok=False)
        self.assertEqual(len(self.requests()), 1)

    def test_model_output_mentioning_missing_session_does_not_enable_retry(self):
        original = self.start()
        self.queue({"_exit": 1, "is_error": True})
        self.send(ok=False)
        self.run_cli("continue", "--state", self.state, "--authorization-file", self.brief)
        self.queue({"_raw": f"No conversation found with session ID: {original['session_id']}", "_exit": 1})
        self.send(ok=False)
        self.run_cli("continue", "--state", self.state, "--authorization-file", self.brief, "--retry-first-turn", ok=False)
        self.assertEqual(len(self.requests()), 2)
        self.assertEqual(self.status()["session_id"], original["session_id"])

    def test_invalid_results_stop_without_new_session_or_extra_call(self):
        cases = [
            {"_raw": "not JSON"}, {"_exit": 1}, {"is_error": True},
            {"subtype": "error_max_turns"}, {"session_id": "different"},
            {"permission_denials": [{"tool_name": "Read"}]},
            {"modelUsage": {"another-model": {}}}, {"modelUsage": None},
            {"result": ""},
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
                state = self.status()
                self.assertEqual(state["status"], "blocked")
                self.assertEqual(state["session_id"], original["session_id"])
                self.assertTrue(Path(state["calls"][0]["directory"]).joinpath("stdout.json").exists())

    def test_implement_without_verify_commands_has_no_shell(self):
        self.start("implement")
        self.send("implement")
        self.assertEqual(self.tools(self.requests()[0]), "Read,Glob,Grep,Edit,Write")

    def test_max_effort_is_accepted(self):
        self.assertEqual(self.start(effort="max")["effort"], "max")


if __name__ == "__main__":
    unittest.main()
