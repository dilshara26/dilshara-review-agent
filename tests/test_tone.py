import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / "skills/dilshara-tone/scripts/select_mode.py"
SPEC = importlib.util.spec_from_file_location("select_mode", HELPER)
tone = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tone)


class BeastOnlyTests(unittest.TestCase):
    def test_legacy_heading_variants_cannot_activate_polite_mode(self):
        for marker in ("Codename=Warmth", "CODE NAME = WARTH", "codename = warmth", "CodeName=WARTH"):
            with self.subTest(marker=marker):
                self.assertEqual(tone.select_mode("# Review — " + marker), "beast")

    def test_inherited_values_cannot_restore_removed_mode(self):
        for inherited in (None, "warmth", "warm", "beast", "unknown"):
            with self.subTest(inherited=inherited):
                self.assertEqual(tone.resolve_mode("# Review", inherited), "beast")

    def test_document_structure_is_no_longer_configuration(self):
        for text in ("", "No heading", "---\nname: unfinished", '# Review\nCodename=Warmth'):
            with self.subTest(text=text):
                self.assertEqual(tone.select_mode(text), "beast")

    def test_every_shipped_skill_uses_beast(self):
        for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
            with self.subTest(skill=path.parent.name):
                self.assertEqual(tone.resolve_mode(path.read_text(), "warmth"), "beast")

    def test_cli_cannot_restore_legacy_mode(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "old-skill.md"
            path.write_text("# Review — Codename=Warmth\n")
            result = subprocess.run([sys.executable, str(HELPER), str(path)], capture_output=True, text=True, check=True)
            self.assertEqual(json.loads(result.stdout), {"mode": "beast"})

    def test_cli_reports_missing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run([sys.executable, str(HELPER), str(Path(directory) / "missing.md")], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
