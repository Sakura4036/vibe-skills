"""Exercise the public checker against isolated installed copies."""

from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]


class PackageTests(unittest.TestCase):
    def setUp(self):
        parent = ROOT / "tests/cases"
        parent.mkdir(parents=True, exist_ok=True)
        case = tempfile.TemporaryDirectory(dir=parent)
        self.addCleanup(case.cleanup)
        self.package = Path(case.name) / "vibe"
        self.package.mkdir()
        self.entry = self.package / "SKILL.md"
        self.entry.write_text("# Entry\n")

    def run_check(self, expected=0):
        run = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("check_package.py")), str(self.package)],
            text=True, capture_output=True, timeout=10,
        )
        self.assertEqual(run.returncode, expected, run.stdout + run.stderr)
        self.assertNotIn("Traceback", run.stderr)
        return run.stderr.splitlines()

    def test_installed_copy_and_removed_command_link(self):
        shutil.copytree(ROOT / "skills/vibe", self.package, dirs_exist_ok=True, symlinks=True)
        self.run_check()
        self.entry.write_text(self.entry.read_text().replace("(references/no-prose.md)", ""))
        self.assertEqual(self.run_check(1), [
            "Unreachable from SKILL.md: references/no-prose-eval.md",
            "Unreachable from SKILL.md: references/no-prose.md",
        ])

    def test_documented_commands_match_installed_routes(self):
        shutil.copytree(ROOT / "skills/vibe", self.package, dirs_exist_ok=True)
        self.run_check()
        documented = re.findall(r"^\|\s*`\$vibe ([a-z-]+)`\s*\|", (ROOT / "README.md").read_text(), re.M)
        routes = re.findall(r"^\|\s*`([a-z-]+)`\s*\|(.+)$", self.entry.read_text(), re.M)
        self.assertTrue(documented)
        self.assertCountEqual(documented, [name for name, _ in routes])
        self.assertEqual(len(routes), len(dict(routes)))
        for name, action in routes:
            if name != "auto":
                self.assertRegex(action, r"\]\((?:references/|#)[^)]+\)", name)

    def test_alternate_path_and_disconnected_cycle(self):
        self.entry.write_text("[one](one.md) [two](two.md)")
        (self.package / "one.md").write_text("[two](two.md) [helper](run.py)")
        (self.package / "two.md").write_text("[one](one.md)")
        (self.package / "run.py").write_text("")
        self.run_check()
        self.entry.write_text("[two](two.md)")
        self.run_check()
        self.entry.write_text("```md\n[one](one.md)\n```\n")
        self.assertEqual(self.run_check(1), [
            f"Unreachable from SKILL.md: {name}" for name in ("one.md", "run.py", "two.md")
        ])

    def test_escape_missing_and_duplicate_anchors(self):
        (self.package / "a b.md").write_text("# Name\n# Name\n")
        self.entry.write_text("[ok](a%20b.md#name-1) [bad](a%20b.md#name-2) [x](../out) [y](missing)")
        self.assertEqual(self.run_check(1), [
            "SKILL.md: missing anchor a%20b.md#name-2",
            "SKILL.md: escapes installed package: ../out",
            "SKILL.md: missing missing",
        ])

    def test_external_broken_and_cyclic_symlinks(self):
        (self.package.parent / "outside.md").write_text("outside")
        link = self.package / "alias.md"
        self.entry.write_text("[guide](alias.md)")
        for target in ("../outside.md", "missing.md", "alias.md"):
            with self.subTest(target=target):
                link.symlink_to(target)
                try:
                    self.assertIn("alias.md", self.run_check(1)[0])
                finally:
                    link.unlink()
        (self.package / "guide.md").write_text("# Guide\n")
        link.symlink_to("guide.md")
        self.run_check()


if __name__ == "__main__":
    unittest.main()
