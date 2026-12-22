import importlib.util
import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/validate_skill.py"
SPEC = importlib.util.spec_from_file_location("validate_skill", SCRIPT)
validate_skill = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validate_skill)

ROOT = validate_skill.ROOT
PLUGIN = validate_skill.CAREER_PLUGIN
SKILL = validate_skill.CAREER_SKILL
REFERENCES = SKILL / "references"
MARKETPLACE = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())

EXPECTED_IDS = {
    "CAREER-INPUTS", "CAREER-CLAIM", "CAREER-VERBATIM", "CAREER-SUBMIT", "CAREER-ELIGIBILITY",
    "CAREER-ATTEST", "CAREER-PRIVACY", "CAREER-PREFS", "CAREER-COUNTRY", "CAREER-FACTS",
    "CAREER-SOURCE", "CAREER-FRESH", "CAREER-SCORE", "CAREER-DEDUP", "CAREER-TRACKER",
    "CAREER-PREFILL", "CAREER-TAILOR", "CAREER-CORRECT", "CAREER-READONLY", "CAREER-OUTREACH",
    "CAREER-PHASE", "CAREER-FOLLOWUP", "CAREER-POST",
}

PERSONAL_MARKERS = {
    "email": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "web link": r"https?://",
    "absolute path": r"/Users/|/home/|~/",
    "phone": r"\+\d[\d ()-]{7,}",
    "currency": r"[€£$₹]|\b(?:EUR|GBP|USD|AED|INR)\s?\d",
}


def career_markdown(plugin=PLUGIN):
    return sorted(plugin.rglob("*.md"))


class CareerTest(unittest.TestCase):
    def test_career_package_has_no_errors(self):
        self.assertEqual(validate_skill.career_errors(), [])

    def test_career_ids_are_defined_once_with_prefix(self):
        defined = []
        for path in sorted(SKILL.rglob("*.md")):
            defined.extend(validate_skill.defined_rule_ids(path))
        self.assertTrue(all(rule_id.startswith("CAREER-") for rule_id in defined), defined)
        self.assertEqual(sorted(set(defined)), sorted(EXPECTED_IDS))
        self.assertEqual(len(defined), len(set(defined)), "a career rule ID is defined more than once")

    def test_career_cites_no_outside_ids(self):
        for path in career_markdown():
            for rule_id in validate_skill.referenced_rule_ids(path):
                self.assertTrue(rule_id.startswith("CAREER-"), f"{path.name} cites {rule_id}")
                self.assertTrue(validate_skill.rule_is_defined(rule_id, SKILL), f"{path.name} cites undefined {rule_id}")

    def test_caps(self):
        entry_lines = len((SKILL / "SKILL.md").read_text().splitlines())
        self.assertLessEqual(entry_lines, validate_skill.CAREER_ENTRY_CAP)
        for path in REFERENCES.glob("*.md"):
            lines = len(path.read_text().splitlines())
            self.assertLessEqual(lines, validate_skill.CAREER_REFERENCE_CAP, f"{path.name} has {lines} lines")

    def test_manifests_agree(self):
        names = [item["name"] for item in MARKETPLACE["plugins"]]
        self.assertEqual(names, ["craft", "career"])
        entry = MARKETPLACE["plugins"][1]
        manifest = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(entry["source"], "./plugins/career")
        self.assertEqual(entry["description"], manifest["description"])
        self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")
        self.assertNotIn("version", entry)

    def test_root_skills_hold_only_craft(self):
        directories = sorted(path.name for path in (ROOT / "skills").iterdir() if path.is_dir())
        self.assertEqual(directories, ["craft"])

    def test_undefined_id_is_reported(self):
        with tempfile.TemporaryDirectory() as scratch:
            copy = Path(scratch) / "career"
            shutil.copytree(PLUGIN, copy)
            search = copy / "skills/career/references/search.md"
            search.write_text(search.read_text() + "\nA stray citation of `CAREER-FAKE` here.\n")
            errors = validate_skill.career_errors(copy)
            matches = [error for error in errors if "undefined rule ID CAREER-FAKE" in error]
            self.assertEqual(len(matches), 1, errors)

    def test_unrouted_reference_is_reported(self):
        with tempfile.TemporaryDirectory() as scratch:
            copy = Path(scratch) / "career"
            shutil.copytree(PLUGIN, copy)
            (copy / "skills/career/references/extra.md").write_text("# Extra\n")
            errors = validate_skill.career_errors(copy)
            self.assertTrue(any("reference has no trigger: extra.md" in error for error in errors), errors)

    def test_runtime_text_has_no_personal_markers(self):
        for path in career_markdown():
            text = path.read_text()
            for label, pattern in PERSONAL_MARKERS.items():
                match = re.search(pattern, text)
                self.assertIsNone(match, f"{path.relative_to(ROOT)} has a {label}: {match and match.group(0)}")

    def test_duplicate_and_unprefixed_ids_are_reported(self):
        with tempfile.TemporaryDirectory() as scratch:
            copy = Path(scratch) / "career"
            shutil.copytree(PLUGIN, copy)
            search = copy / "skills/career/references/search.md"
            search.write_text(search.read_text() + "\n**CAREER-SUBMIT — again.**\n\n## OTHER-RULE — no prefix\n")
            errors = validate_skill.career_errors(copy)
            self.assertIn("career: rule ID CAREER-SUBMIT defined more than once", errors)
            self.assertIn("career: rule ID OTHER-RULE must start with CAREER-", errors)

    def test_craft_may_not_define_or_cite_career_ids(self):
        with tempfile.TemporaryDirectory() as scratch:
            craft = Path(scratch) / "craft"
            shutil.copytree(validate_skill.SKILL, craft)
            self.assertEqual(validate_skill.craft_career_id_errors(craft), [])
            entry = craft / "SKILL.md"
            entry.write_text(entry.read_text() + "\nSee `CAREER-SUBMIT`.\n")
            self.assertEqual(validate_skill.craft_career_id_errors(craft),
                             ["SKILL.md: CAREER- rule IDs belong to the career plugin"])


if __name__ == "__main__":
    unittest.main()
