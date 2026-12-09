"""Check the packaged diagnosis loop's terminal output in a disposable target."""

from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]


class HitlLoopTests(unittest.TestCase):
    def test_unexpected_input_is_discarded_before_reporting(self):
        cases = ROOT / "tests/cases"
        cases.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="vibe-hitl-", dir=cases) as directory:
            target = Path(directory)
            package = target / ".agents/skills/vibe"
            shutil.copytree(ROOT / "skills/vibe", package)
            result = subprocess.run(
                ["bash", str(package / "scripts/hitl-loop.template.sh")], cwd=target,
                input="\ny\nUNEXPECTED_DIAGNOSTIC_TEXT\n403\n",
                capture_output=True, text=True, timeout=5, check=True,
            )
        self.assertNotIn("UNEXPECTED_DIAGNOSTIC_TEXT", result.stdout + result.stderr)
        self.assertIn("ERRORED=y\n", result.stdout)
        self.assertIn("HTTP_STATUS=403\n", result.stdout)


if __name__ == "__main__":
    unittest.main()
