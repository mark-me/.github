"""Tests for the action changed-paths, run on real merge commits.

python3 -m unittest discover tests
"""

import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ACTION = Path(__file__).resolve().parent.parent / "actions" / "changed-paths"
# The default patterns, read from the action itself
DEFAULT = re.search(r"default: \|\n((?: {6}.+\n)+)", (ACTION / "action.yml").read_text())[1]


def answer(change: str, event: str = "pull_request", documentation: str = DEFAULT) -> str:
    """What the action says about a pull request that makes a change, given as shell commands."""
    with tempfile.TemporaryDirectory() as folder:
        def run(script: str) -> None:
            subprocess.run(["bash", "-ec", script], cwd=folder, check=True, capture_output=True)

        run("""git init -q -b main; git config user.name test; git config user.email test@example.com
            git config commit.gpgsign false
            mkdir -p src docs-site/docs; seq 50 > src/page.md; echo a > docs-site/build_help.py
            git add .; git commit -qm base; git switch -qc change""")
        run(change + "\ngit add -A; git commit -q --allow-empty -m change")
        # The main branch has moved on with code, which is not the pull request's
        run("""git switch -q main; echo b > main.py; git add .; git commit -qm other
            git merge -q --no-ff --no-edit change""")
        output = Path(folder, ".git", "output")
        subprocess.run(
            ["bash", str(ACTION / "changed-paths.sh")], cwd=folder, check=True, capture_output=True,
            env={**os.environ, "EVENT_NAME": event, "DOCUMENTATION": documentation,
                 "GITHUB_OUTPUT": str(output)},
        )
        return output.read_text().strip()


class ChangedPaths(unittest.TestCase):
    def test_documentation_only(self):
        for change in (
            "mkdir docs-site/docs/user; echo x > docs-site/docs/user/page.md",
            "echo x > docs-site/zensical.toml",
            "echo x > README.md",
            "echo x > 'docs-site/docs/a page.md'",
        ):
            with self.subTest(change):
                self.assertEqual(answer(change), "code=false")

    def test_code(self):
        for change in (
            "echo x > src/app.py",
            "echo x > src/README.md",
            "echo x > docs-site/build_help.py",
            "echo x > pyproject.toml",
            "mkdir -p .github/workflows; echo x > .github/workflows/tests.yml",
            "echo x > README.md; echo x > src/app.py",
            "git rm -q src/page.md",
        ):
            with self.subTest(change):
                self.assertEqual(answer(change), "code=true")

    def test_file_moved_from_the_code_to_the_documentation(self):
        self.assertEqual(answer("git mv src/page.md docs-site/docs/page.md"), "code=true")

    def test_patterns_of_the_project(self):
        self.assertEqual(answer("echo x > docs-site/build_help.py", documentation="docs-site/*\n"), "code=false")
        self.assertEqual(answer("echo x > src/app.py", documentation="\n"), "code=true")

    def test_any_doubt_runs_everything(self):
        self.assertEqual(answer("echo x > README.md", event="push"), "code=true")
        self.assertEqual(answer("true"), "code=true")


if __name__ == "__main__":
    unittest.main()
