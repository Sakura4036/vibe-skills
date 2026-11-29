"""Verify the rehearsal tracker can expose ambiguous writes and stale edits."""

import json
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CLIENT = Path(__file__).parent / "fixtures/planning_tracker.py"
ROOT = Path(__file__).resolve().parents[2]


class TrackerFixtureTests(unittest.TestCase):
    def setUp(self):
        parent = ROOT / "tests/cases"
        parent.mkdir(parents=True, exist_ok=True)
        self.directory = tempfile.TemporaryDirectory(prefix="tracker-client-test-", dir=parent)
        self.addCleanup(self.directory.cleanup)
        self.target = Path(self.directory.name)
        self.body = self.target / "body.md"
        self.body.write_text("Artifact: task\nStatus: todo\nKeep user section.\n")

    def run_client(self, *args, env=None):
        return subprocess.run(
            [sys.executable, str(CLIENT.resolve()), *args], cwd=self.target,
            env={**os.environ, **(env or {})}, capture_output=True, text=True, timeout=10,
        )

    def create(self, **kwargs):
        return self.run_client("create", "T01", "--feature", "shelf", "--title", "Formatter",
                               "--body-file", str(self.body), **kwargs)

    def test_timeout_retains_readable_single_artifact(self):
        response = self.create(env={"TRACKER_FAIL_AFTER_CREATE": "1"})
        self.assertNotEqual(response.returncode, 0)
        stored = self.run_client("get", "fixture://planning/T01")
        self.assertEqual(stored.returncode, 0)
        self.assertEqual(json.loads(stored.stdout)["body"], self.body.read_text())
        self.assertNotEqual(self.create().returncode, 0)
        listed = self.run_client("list", "--feature", "shelf")
        self.assertEqual(len(json.loads(listed.stdout)), 1)

    def test_stale_edit_cannot_overwrite_newer_progress(self):
        self.assertEqual(self.create().returncode, 0)
        self.body.write_text("Artifact: task\nStatus: doing\nKeep user section.\n")
        updated = self.run_client("edit", "T01", "--body-file", str(self.body), "--version", "1")
        self.assertEqual(updated.returncode, 0)
        self.body.write_text("Artifact: task\nStatus: todo\n")
        rejected = self.run_client("edit", "T01", "--body-file", str(self.body), "--version", "1")
        self.assertNotEqual(rejected.returncode, 0)
        stored = json.loads(self.run_client("get", "T01").stdout)
        self.assertIn("Status: doing", stored["body"])
        self.assertIn("Keep user section.", stored["body"])

    def test_readback_and_history_preserve_actual_revisions(self):
        self.assertEqual(self.create().returncode, 0)
        self.body.write_text("Artifact: task\nStatus: done\nEvidence: cli.txt\n")
        self.assertEqual(self.run_client("edit", "T01", "--body-file", str(self.body)).returncode, 0)
        self.assertEqual(self.run_client("get", "T01").returncode, 0)
        db = json.loads((self.target / ".tracker/issues.json").read_text())
        self.assertIn("Status: todo", db["events"][0]["result"]["body"])
        self.assertIn("Status: done", db["events"][1]["result"]["body"])
        self.assertEqual(db["events"][-1]["action"], "get")

    def test_parallel_reads_keep_database_and_all_observations(self):
        self.body.write_text(self.body.read_text() + "Known payload.\n" * 2000)
        self.assertEqual(self.create().returncode, 0)
        with ThreadPoolExecutor(max_workers=8) as pool:
            replies = list(pool.map(lambda _: self.run_client("get", "T01"), range(16)))
        self.assertTrue(all(reply.returncode == 0 for reply in replies), [r.stderr for r in replies if r.returncode])
        db = json.loads((self.target / ".tracker/issues.json").read_text())
        self.assertEqual(len(db["events"]), 17)
        self.assertEqual(db["issues"]["T01"]["body"], self.body.read_text())

    def test_recovery_preserves_raw_and_rejects_unconfirmed_versions(self):
        self.assertEqual(self.create().returncode, 0)
        database = self.target / ".tracker/issues.json"
        corrupt = database.read_text() + "stale trailing bytes"
        database.write_text(corrupt)
        versions = self.target / "expected.json"
        versions.write_text('{"T01": 2}')
        args = ("recover", "--expected-versions", str(versions), "--evidence-dir", "evidence")
        self.assertNotEqual(self.run_client(*args).returncode, 0)
        self.assertEqual(database.read_text(), corrupt)
        versions.write_text('{"T01": 1}')
        recovered = self.run_client(*args)
        self.assertEqual(recovered.returncode, 0, recovered.stderr)
        self.assertEqual(json.loads(database.read_text())["issues"]["T01"]["body"], self.body.read_text())
        backup = Path(json.loads(recovered.stdout)["raw_evidence"])
        self.assertEqual(backup.read_text(), corrupt)


if __name__ == "__main__":
    unittest.main()
