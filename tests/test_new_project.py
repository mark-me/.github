"""Tests for scripts/new_project.py. That the project itself works, checks.yml tries."""

import importlib.util
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("new_project", ROOT / "scripts" / "new_project.py")
new_project = importlib.util.module_from_spec(spec)
spec.loader.exec_module(new_project)


class NewProject(unittest.TestCase):
    def test_every_name_is_put_in(self):
        with tempfile.TemporaryDirectory() as parent:
            folder = Path(parent) / "record-player"
            new_project.make(folder, new_project.names("record-player", "Record & Player", "Plays the record you choose"))
            files = [path for path in folder.rglob("*") if path.is_file()]
            text = "\n".join(path.read_text(encoding="utf-8") for path in files)

            self.assertEqual(re.findall(r"(?i)my.?app|in one sentence|YEAR", text), [])
            self.assertTrue((folder / "src" / "record_player" / "app.py").is_file())
            self.assertTrue((folder / ".github" / "workflows" / "tests.yml").is_file())
            self.assertIn("RECORD_PLAYER_VERSION", text)

    def test_a_name_that_holds_one_of_the_templates(self):
        with tempfile.TemporaryDirectory() as parent:
            folder = Path(parent) / "x"
            new_project.make(folder, new_project.names("my-app-two", "My App Two", "Does it twice"))

            self.assertIn('name = "my-app-two"', (folder / "pyproject.toml").read_text())

    def test_the_template_follows_this_playbook(self):
        version = re.search(r"[Vv]ersion \**(\d+\.\d+)", (ROOT / "PLAYBOOK.md").read_text())[1]

        self.assertIn(f"playbook, version {version} ", (ROOT / "template" / "CLAUDE.md").read_text())

    def test_names_that_would_break_a_file_are_refused(self):
        for arguments in (
            ("My-App", "A", "b"), ("my_app", "A", "b"), ("-app", "A", "b"), ("a--b", "A", "b"), ("../a", "A", "b"),
            ("app", 'A "B"', "b"), ("app", "", "b"), ("app", "A", "b: c"), ("app", "A", "b\nc"), ("app", "A", "$(b)"),
        ):
            with self.subTest(arguments), self.assertRaises(SystemExit):
                new_project.names(*arguments)


if __name__ == "__main__":
    unittest.main()
