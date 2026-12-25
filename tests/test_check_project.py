"""Tests for scripts/check_project.py: what it says about a repository, without asking GitHub."""

import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("check_project", ROOT / "scripts" / "check_project.py")
check_project = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_project)

LABELS = json.loads((ROOT / "scripts" / "labels.json").read_text(encoding="utf-8"))
LINK = "[#{0}](https://github.com/mark-me/my-app/issues/{0})"

ROADMAP = f"""# Roadmap

## v1.1.0 {{#v110}}

- ✅ A feature that is done · {LINK.format(1)}
- A bug that is planned · {LINK.format(2)}

## Not planned yet {{#not-planned}}

- A bug that waits · {LINK.format(3)}

## Ruled out
"""
KNOWN = f"""# Known issues

| Issue | Risk | Impact | More |
| ----- | ---- | ------ | ---- |
| One | Low | None | {LINK.format(2)} |
| Two | Low | None | {LINK.format(3)} |
"""


def issue(number: int, label: str = "bug", milestone: str | None = "v1.1.0", board: int = 7) -> dict:
    return {
        "number": number, "title": "A title", "milestone": milestone and {"title": milestone},
        "labels": {"nodes": [{"name": label}] if label else []}, "parent": None, "projectItems": {"nodes": [{"project": {"number": board}}]},
    }


def task(number: int, state: str = "OPEN", of: str | None = "v1.1.0", **kwargs) -> dict:
    """A part of feature #9, which has the milestone *of*."""
    feature = {"number": 9, "title": "A feature", "state": state, "milestone": of and {"title": of}}
    return {**issue(number, label="", **kwargs), "parent": feature}


def branch(name: str, pulls: int = 0) -> dict:
    return {"name": name, "associatedPullRequests": {"totalCount": pulls}}


def as_the_playbook_says() -> dict:
    """What read() gives for a repository in which nothing differs."""
    check = check_project
    rules = [{"type": name, "parameters": {}} for name in ("deletion", "non_fast_forward", "code_scanning")]
    rules.append({"type": "pull_request", "parameters": {"allowed_merge_methods": ["merge"]}})
    rules.append({"type": "required_status_checks", "parameters": {"required_status_checks": [{"context": "tests"}]}})
    return {
        "defaultBranchRef": {"name": "main"},
        "mergeCommitAllowed": True, "squashMergeAllowed": False, "rebaseMergeAllowed": False,
        "deleteBranchOnMerge": True, "homepageUrl": "https://mark-me.github.io/my-app/",
        "private_reporting": True, "alerts": True, "security_updates": True, "pages": "workflow",
        "labels": {"nodes": copy.deepcopy(LABELS)},
        "issues": {"nodes": [issue(2), issue(3, milestone=None)]},
        "closed": {1},
        "refs": {"nodes": [branch("main"), branch("test"), branch("feature/new", pulls=1)]},
        "merged": {"test"},
        "checks": {"tests": {"tests.yml"}},
        "rulesets": [{"enforcement": "active", "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"]}}, "rules": rules}],
        "files": {
            "SECURITY.md", "CLAUDE.md", *(f".github/workflows/{name}" for name in check.WORKFLOWS),
            *(f".github/ISSUE_TEMPLATE/{name}" for name in check.FORMS),
            *(f"docs-site/docs/project/{page}.md" for page in check.PAGES),
        },
        "texts": {
            "CLAUDE.md": "Follows the playbook, version 9.1 (x).\n- Branches that stay: `main` and `test`. Others, such as `old`, go.",
            "docs-site/docs/project/roadmap.md": ROADMAP, "docs-site/docs/project/known-issues.md": KNOWN,
        },
        "projectsV2": {"nodes": [{
            "number": 7, "closed": False, "public": True,
            "readme": "project/roadmap/ project/known-issues/ project/changelog/",
            "fields": {"nodes": [{"name": "Title"}, {"name": "Status", "options": [{"name": name} for name in check.STATUSES]}]},
            "views": {"nodes": [{"name": name, "layout": view[0], "filter": view[1]} for name, view in check.VIEWS.items()]},
            "workflows": {"nodes": [{"name": name, "enabled": True} for name in check.BOARD_WORKFLOWS]},
        }]},
    }


def look(facts: dict, name: str = "mark-me/my-app") -> tuple[list[str], list[str]]:
    return check_project.compare(name, facts, "9.1", LABELS)


class CheckProject(unittest.TestCase):
    def setUp(self):
        self.facts = as_the_playbook_says()
        self.board = self.facts["projectsV2"]["nodes"][0]

    def assert_one(self, *words: str):
        """One difference is reported, and it has these words."""
        differs, _ = look(self.facts)
        self.assertEqual(len(differs), 1, differs)
        for word in words:
            self.assertIn(word, differs[0])

    def test_nothing_differs(self):
        differs, owner = look(self.facts)
        self.assertEqual(differs, [])
        self.assertEqual(len(owner), 1)  # The bug that waits: is it still right to wait?
        self.assertIn("#3", owner[0])

    def test_one_setting_that_differs(self):
        for key, value, word in (
            ("squashMergeAllowed", True, "merge commit"), ("deleteBranchOnMerge", False, "not deleted"),
            ("private_reporting", False, "Private vulnerability"), ("alerts", False, "alerts"),
            ("security_updates", False, "security updates"), ("pages", "legacy", "docs.yml"), ("pages", None, "Pages is off"),
            ("homepageUrl", "", "docs site"), ("rulesets", [], "No active ruleset"),
        ):
            with self.subTest(key, value=value):
                self.facts = as_the_playbook_says() | {key: value}
                self.assert_one(word)

    def test_the_version(self):
        self.facts["texts"]["CLAUDE.md"] = self.facts["texts"]["CLAUDE.md"].replace("9.1", "9.0")
        self.assert_one("9.0", "9.1")

    def test_a_missing_file_and_an_own_copy_of_an_action(self):
        self.facts["files"].remove("SECURITY.md")
        self.assert_one("SECURITY.md")
        self.facts["files"] |= {"SECURITY.md", ".github/actions/install-trivy/action.yml"}
        self.assert_one("install-trivy")

    def test_a_page_may_be_a_folder(self):
        self.facts["files"].remove("docs-site/docs/project/ideas.md")
        self.facts["files"].add("docs-site/docs/project/ideas/index.md")
        self.assertEqual(look(self.facts)[0], [])

    def test_a_check_that_is_not_required(self):
        self.facts["checks"]["changes"] = {"tests.yml"}
        self.assert_one('"changes"', "not required")

    def test_a_check_in_two_workflows(self):
        self.facts["checks"]["tests"].add("other.yml")
        self.assert_one('"tests"', "more than one workflow")

    def test_the_checks_come_from_the_workflows_on_the_main_branch(self):
        path = ".github/workflows/tests.yml"
        texts = {
            path: """on:
  pull_request:

jobs:
  # Whether to run the tests
  changes:
    name: changes-tests
    runs-on: x

  tests:
    needs: changes
    if: needs.changes.outputs.code == 'true'
    steps:
      - name: Not the name of a job

  publish:
    if: github.event_name == 'push'

  browser:
    strategy:
      matrix:
        browser: [one]
""",
            ".github/workflows/release.yml": "on:\n  push:\n\njobs:\n  build:\n    runs-on: x\n",
            "CLAUDE.md": "x",
        }
        ran = {name: {path} for name in ("changes", "tests", "browser (one)", "removed")}

        # "changes" is the old name of a job, and "removed" is not there any more
        self.assertEqual(
            check_project.checks(texts, ran),
            {name: {"tests.yml"} for name in ("changes-tests", "tests", "browser (one)")},
        )

    def test_a_ruleset_that_misses_a_rule_or_is_off(self):
        self.facts["rulesets"][0]["rules"] = [rule for rule in self.facts["rulesets"][0]["rules"] if rule["type"] != "deletion"]
        self.assert_one("deletion")
        self.facts["rulesets"][0]["enforcement"] = "disabled"
        self.assert_one("No active ruleset")

    def test_branches(self):
        self.facts["refs"]["nodes"] += [branch("old"), branch("unfinished")]
        self.facts["merged"].add("old")
        self.assert_one("branch old")
        self.assertIn("branch unfinished", " ".join(look(self.facts)[1]))

    def test_a_bug_that_is_nowhere(self):
        self.facts["issues"]["nodes"].append(issue(4, milestone=None, board=99))
        differs, _ = look(self.facts)
        self.assertEqual(len(differs), 4, differs)
        for word, line in zip(("board", "roadmap", "known issues", "milestone"), differs, strict=True):
            self.assertIn("#4", line)
            self.assertIn(word, line)

    def test_a_bug_with_a_milestone_that_is_not_planned(self):
        self.facts["issues"]["nodes"][1] = issue(3)
        self.assert_one("#3", "Not planned yet", "v1.1.0")

    def test_a_task_of_a_feature_is_only_on_github(self):
        self.facts["issues"]["nodes"] += [task(4), task(5, of=None, milestone=None)]
        self.test_nothing_differs()

    def test_a_task_that_differs(self):
        for wrong, words in (
            (task(4, board=99), ("#4", "#9", "board")),
            (task(4, milestone=None), ("#4", "milestone v1.1.0")),
            (task(4, of=None), ("#4", "no milestone")),
            (task(4, state="CLOSED"), ("#4", "the feature is closed")),
        ):
            with self.subTest(words):
                self.facts = as_the_playbook_says()
                self.facts["issues"]["nodes"].append(wrong)
                self.assert_one(*words)

    def test_a_known_issue_below_a_feature_is_still_a_known_issue(self):
        self.facts["issues"]["nodes"].append({**task(4), "labels": {"nodes": [{"name": "bug"}]}})
        differs, _ = look(self.facts)
        self.assertEqual(len(differs), 2, differs)  # Not on the roadmap, nor on the known issues page

    def test_a_closed_issue_that_still_shows_as_open(self):
        self.facts["issues"]["nodes"].pop(0)
        self.facts["closed"].add(2)
        differs, _ = look(self.facts)
        self.assertEqual(len(differs), 2, differs)
        self.assertIn("roadmap", differs[0])
        self.assertIn("still on the page", differs[1])

    def test_a_known_issue_without_an_issue(self):
        self.facts["texts"]["docs-site/docs/project/known-issues.md"] += "| Three | Low | None | |\n"
        self.assert_one("no link", "Three")

    def test_labels(self):
        self.facts["labels"]["nodes"][0]["color"] = "000000"
        self.assert_one("bug", "color")

    def test_the_board(self):
        self.board["workflows"]["nodes"][0]["enabled"] = False
        self.assert_one("Item added to project")
        self.board["workflows"]["nodes"][0]["enabled"] = True
        self.board["fields"]["nodes"].append({"name": "Size"})
        self.assert_one("Size")
        self.facts["projectsV2"]["nodes"] = []
        self.assert_one("no project board")

    def test_this_repository_is_compared_with_the_light_form(self):
        self.facts |= {"files": {"CLAUDE.md"}, "alerts": False, "pages": None, "homepageUrl": ""}
        self.facts["texts"]["docs/ROADMAP.md"] = f"1. One · {LINK.format(2)}\n2. Two · {LINK.format(3)}"
        self.board["readme"] = "docs/ROADMAP.md docs/DECISIONS.md"
        self.assertEqual(look(self.facts, "mark-me/.github"), ([], []))

    def test_the_template_has_the_files_it_asks_for(self):
        wanted = as_the_playbook_says()["files"]
        self.assertEqual([path for path in sorted(wanted) if not (ROOT / "template" / path).is_file()], [])

    def test_the_version_of_the_playbook_is_found(self):
        self.assertRegex(check_project.playbook_version((ROOT / "PLAYBOOK.md").read_text(encoding="utf-8")), r"^\d+\.\d+$")

    def test_it_only_reads(self):
        source = (ROOT / "scripts" / "check_project.py").read_text(encoding="utf-8")
        self.assertNotIn("mutation", source)
        for method in ("POST", "PUT", "PATCH", "DELETE"):
            self.assertNotIn(method, source)


if __name__ == "__main__":
    unittest.main()
