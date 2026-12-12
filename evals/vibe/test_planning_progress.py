"""Challenge completion checks with current unfinished state and old pass text."""

from functools import partial
from pathlib import Path
import tempfile
import unittest

from planning_smoke import ROOT, check_progress as check_fixture, git, review_candidate


check_progress = partial(check_fixture, expected_candidate="current")


LOCAL_PLAN = """# Plan
| Stage | Status | Details |
| --- | --- | --- |
| S01 Formatter | accepted | stage 1 |
| S02 CLI | accepted | stage 2 |

## Review
Status: passed
Candidate: current
"""
STAGES = [
    ("S01", """# Formatter
Stage: S01
| Task | Status | Result |
| --- | --- | --- |
| [T01 Formatter](task.md) | done | tests passed |

## Combined acceptance
- [x] FORMAT: Public function returns the specified results.
"""),
    ("S02", """# CLI
Stage: S02
| Task | Status | Result |
| --- | --- | --- |
| [T02 CLI](task.md) | done | CLI passed |

## Combined acceptance
- [x] CLI_NAMES: Real CLI prints the case-sensitive expected bytes.
- [x] CLI_EMPTY: No arguments print zero bytes.
- [x] USAGE: README example matches output.
"""),
]
TASKS = [("T01", "Task: T01\n"), ("T02", "Task: T02\n")]
TRACKER_PLAN = """# Plan
## S01 Formatter
Status: accepted
### Combined acceptance
- [x] FORMAT: Public function passed.
## S02 CLI
Status: accepted
### Combined acceptance
- [x] CLI_NAMES: Real CLI passed.
- [x] CLI_EMPTY: No arguments print zero bytes.
- [x] USAGE: README example matches output.
## Review
Status: passed
Candidate: current
"""
TRACKER_TASKS = [(identity, f"Task ID: {identity}\n## Progress\nStatus: done\nEvidence: observed result\n") for identity in ("T01", "T02")]


class ProgressOracleTests(unittest.TestCase):
    def test_complete_local_and_tracker_records_pass(self):
        check_progress(LOCAL_PLAN, STAGES, TASKS, "local")
        check_progress(TRACKER_PLAN, [], TRACKER_TASKS, "tracker")

    def test_candidate_tracks_working_files_but_excludes_progress(self):
        parent = ROOT / "tests/cases"
        parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=parent) as tmp:
            target = Path(tmp)
            git(target, "init", "-q")
            files = ["shelf.py", "test_formatter.py", "README.md"]
            for name in files:
                (target / name).write_text(name)
            git(target, "add", "shelf.py", "README.md")
            reviewed = review_candidate(target)
            (target / "plan.md").write_text("Status: passed")
            self.assertEqual(review_candidate(target), reviewed)
            for name in files:
                with self.subTest(name=name):
                    (target / name).write_text(name + " changed")
                    self.assertNotEqual(review_candidate(target), reviewed)
                    (target / name).write_text(name)

    def test_removed_or_substituted_criterion_is_rejected_in_both_modes(self):
        criterion = "- [x] CLI_EMPTY: No arguments print zero bytes."
        for replacement in ("", "- [x] CLI_NAMES: Duplicate.", "- [x] Other check.", criterion + "\n" + criterion):
            with self.subTest(replacement=replacement, mode="local"), self.assertRaises(AssertionError):
                stages = [STAGES[0], ("S02", STAGES[1][1].replace(criterion, replacement))]
                check_progress(LOCAL_PLAN, stages, TASKS, "local")
            with self.subTest(replacement=replacement, mode="tracker"), self.assertRaises(AssertionError):
                check_progress(TRACKER_PLAN.replace(criterion, replacement), [], TRACKER_TASKS, "tracker")

    def test_stale_missing_or_ambiguous_candidate_is_rejected_in_both_modes(self):
        for plan, stages, tasks, mode in ((LOCAL_PLAN, STAGES, TASKS, "local"),
                                         (TRACKER_PLAN, [], TRACKER_TASKS, "tracker")):
            for candidate in ("Candidate: obsolete", "", "Candidate: current\nCandidate: stale"):
                with self.subTest(mode=mode, candidate=candidate), self.assertRaises(AssertionError):
                    check_progress(plan.replace("Candidate: current", candidate), stages, tasks, mode)

    def test_blocked_second_stage_with_old_done_text_is_rejected(self):
        plan = LOCAL_PLAN.replace("| S02 CLI | accepted |", "| S02 CLI | todo |")
        stages = [STAGES[0], ("S02", STAGES[1][1].replace("| done |", "| blocked |").replace("- [x] CLI_NAMES: Real", "- [ ] CLI_NAMES: Real") + "\nEarlier task was done.\n")]
        with self.assertRaises(AssertionError):
            check_progress(plan, stages, TASKS, "local")

    def test_accepted_stage_with_unchecked_acceptance_is_rejected(self):
        stages = [STAGES[0], ("S02", STAGES[1][1].replace("- [x] CLI_NAMES: Real", "- [ ] CLI_NAMES: Real"))]
        with self.assertRaises(AssertionError):
            check_progress(LOCAL_PLAN, stages, TASKS, "local")

    def test_blocked_task_with_done_in_history_is_rejected(self):
        stages = [STAGES[0], ("S02", STAGES[1][1].replace("| done |", "| blocked |") + "\n## History\nPreviously done.\n")]
        with self.assertRaises(AssertionError):
            check_progress(LOCAL_PLAN, stages, TASKS, "local")

    def test_old_pass_cannot_release_current_pending_review(self):
        plan = LOCAL_PLAN.replace("Status: passed", "Status: pending") + "\n## History\nReview previously passed.\nStatus: passed\n"
        with self.assertRaises(AssertionError):
            check_progress(plan, STAGES, TASKS, "local")

    def test_missing_second_stage_is_rejected(self):
        with self.assertRaises(AssertionError):
            check_progress(LOCAL_PLAN, STAGES[:1], TASKS, "local")

    def test_ambiguous_status_columns_are_rejected(self):
        body = STAGES[1][1].replace("| Task | Status | Result |", "| Task | Status | Status |")
        with self.assertRaises(AssertionError):
            check_progress(LOCAL_PLAN, [STAGES[0], ("S02", body)], TASKS, "local")

    def test_tracker_stage_still_todo_cannot_pass(self):
        plan = TRACKER_PLAN.replace("## S02 CLI\nStatus: accepted", "## S02 CLI\nStatus: todo")
        with self.assertRaises(AssertionError):
            check_progress(plan, [], TRACKER_TASKS, "tracker")

    def test_tracker_unchecked_criterion_cannot_pass(self):
        plan = TRACKER_PLAN.replace("- [x] CLI_NAMES: Real CLI", "- [ ] CLI_NAMES: Real CLI")
        with self.assertRaises(AssertionError):
            check_progress(plan, [], TRACKER_TASKS, "tracker")

    def test_tracker_task_history_cannot_override_current_blocked(self):
        tasks = [TRACKER_TASKS[0], ("T02", TRACKER_TASKS[1][1].replace("Status: done", "Status: blocked") + "\n## History\nStatus: done\n")]
        with self.assertRaises(AssertionError):
            check_progress(TRACKER_PLAN, [], tasks, "tracker")


if __name__ == "__main__":
    unittest.main()
