"""Tests for scripts/glossary.py."""

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("glossary", ROOT / "scripts" / "glossary.py")
glossary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(glossary)

KNOWN = {"skill": ("skill", "A file."), "skills": ("skill", "A file.")}
MARKED = '[Skillsⓘ](GLOSSARY.md#skill "A file.")'


class Glossary(unittest.TestCase):
    def test_only_the_first_use_is_marked(self):
        self.assertEqual(glossary.mark("Skills, a skill.", KNOWN), f"{MARKED}, a skill.")

    def test_marking_again_changes_nothing(self):
        once = glossary.mark("**Skills** and a skill.", KNOWN)
        self.assertEqual(glossary.mark(once, KNOWN), once)

    def test_a_new_definition_replaces_the_old_one(self):
        self.assertIn('"New."', glossary.mark(MARKED, {"skills": ("skill", "New.")}))

    def test_what_is_left_alone(self):
        for text in ("# A skill", "`skill`", "[a skill](x.md)", "```\nskill\n```", "> Use the skill",
                     '"a skill"', "skills/playbook", "skillful", "<a skill>"):
            with self.subTest(text):
                self.assertEqual(glossary.mark(text, KNOWN), text)

    def test_each_section_starts_again_in_a_page_read_in_parts(self):
        text = "Skills\n\n## Next\n\nSkills"
        self.assertEqual(glossary.mark(text, KNOWN, in_parts=True), f"{MARKED}\n\n## Next\n\n{MARKED}")

    def test_the_link_leads_from_the_page_to_the_glossary(self):
        marked = glossary.mark(MARKED, KNOWN, "docs/GLOSSARY.md")
        self.assertIn("(docs/GLOSSARY.md#skill ", marked)
        self.assertEqual(glossary.mark(marked, KNOWN), MARKED)

    def test_every_entry_of_the_glossary_is_read(self):
        text = glossary.GLOSSARY.read_text(encoding="utf-8")
        self.assertEqual(len(glossary.ENTRY.findall(text)), text.count("\n## "))


if __name__ == "__main__":
    unittest.main()
