import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("select_mode", ROOT / "skills/dilshara-tone/scripts/select_mode.py")
tone = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tone)


class HeadingModeTests(unittest.TestCase):
    def test_canonical_and_requested_aliases(self):
        for marker in ("Codename=Warmth", "CODE NAME = WARTH", "codename = warmth", "CodeName=WARTH"):
            with self.subTest(marker=marker):
                self.assertEqual(tone.select_mode("# Review — " + marker), "warmth")

    def test_documentation_and_body_are_not_configuration(self):
        text = '---\nname: review\ndescription: "Codename=Warmth"\n---\n# Review\n\nExample: Codename=Warmth\n## Codename=Warmth\n'
        self.assertEqual(tone.select_mode(text), "beast")

    def test_fenced_example_before_real_heading_is_ignored(self):
        text = '```markdown\n# Example — Codename=Warmth\n```\n# Review\n'
        self.assertEqual(tone.select_mode(text), "beast")

    def test_only_first_level_one_heading_controls(self):
        self.assertEqual(tone.select_mode('# Review\n# Later — Codename=Warmth\n'), "beast")

    def test_marker_requires_complete_value(self):
        self.assertEqual(tone.select_mode('# Review — Codename=Warmthful'), "beast")

    def test_feature_heading_cannot_reset_inherited_warmth(self):
        self.assertEqual(tone.resolve_mode('# Unmarked feature', 'warmth'), 'warmth')

    def test_real_master_defaults_to_beast(self):
        text = (ROOT / 'skills/dilshara-review/SKILL.md').read_text()
        self.assertEqual(tone.select_mode(text), 'beast')

    def test_customized_master_is_warm_despite_body_examples(self):
        text = (ROOT / 'skills/dilshara-review/SKILL.md').read_text()
        text = text.replace('# Dilshara Review\n', '# Dilshara Review — Codename=Warmth\n', 1)
        self.assertEqual(tone.select_mode(text), 'warmth')

    def test_invalid_document_is_not_silently_accepted(self):
        for text in ('No heading', '---\nname: unfinished\n# Review'):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    tone.select_mode(text)


if __name__ == '__main__':
    unittest.main()
