"""Offline regression checks for PR recovery decisions."""

import sys
import unittest
from argparse import Namespace
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "skills/vibe/scripts"))
import github_pr_snapshot as reader


def pull(source="dev/notebook", head="reviewed", state="open", number=1):
    return {
        "number": number, "html_url": f"https://github.com/org/notebook/pull/{number}",
        "state": state, "draft": False,
        "base": {"repo": {"full_name": "org/notebook"}, "ref": "main", "sha": "base"},
        "head": {"repo": {"full_name": source}, "ref": "fix", "sha": head},
    }


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.args = Namespace(repo="org/notebook", source="dev/notebook", branch="fix", base="main", pr=None)

    def test_discovers_exact_fork_and_preserves_empty_checks(self):
        with patch.object(reader, "api", side_effect=[
            [[pull(source="other/notebook", number=2)], [pull()]],
            pull(), [{"check_runs": []}], [{"statuses": []}], pull(),
        ]) as api:
            observed = reader.snapshot(self.args)
        self.assertEqual(observed["number"], 1)
        self.assertEqual(observed["head_checks"], [])
        self.assertEqual(observed["head_statuses"], [])
        self.assertIn("/commits/reviewed/check-runs?", api.call_args_list[2].args[0])

    def test_known_pr_is_rechecked_for_closure(self):
        self.args.pr = 1
        with patch.object(reader, "api", return_value=pull(state="closed")), self.assertRaises(SystemExit):
            reader.snapshot(self.args)

    def test_no_match_does_not_select_another_destination(self):
        with patch.object(reader, "api", return_value=[[pull(source="other/notebook")]]), self.assertRaises(SystemExit):
            reader.snapshot(self.args)

    def test_head_moving_during_check_reads_invalidates_snapshot(self):
        self.args.pr = 1
        with patch.object(reader, "api", side_effect=[
            pull(), [{"check_runs": []}], [{"statuses": []}], pull(head="newer"),
        ]), self.assertRaisesRegex(SystemExit, "changed during"):
            reader.snapshot(self.args)


if __name__ == "__main__":
    unittest.main()
