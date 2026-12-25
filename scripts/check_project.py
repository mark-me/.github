"""Report where a repository differs from the playbook. It only reads, and changes nothing.

    python3 scripts/check_project.py                      # every project in the README, and this repository
    python3 scripts/check_project.py mark-me/my-app       # one or more by name

For each repository it lists what differs, with what to do about it, and what only the owner can
judge. It looks at GitHub, so not at work that is not merged yet. This repository itself is
compared with the light form (docs/DECISIONS.md, D4).

It ends with 0 when nothing differs, with 1 when something does, and with 2 when it could not
look. Needs gh, logged in as the owner with the project scope.
"""

import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIGHT = ".github"

PAGES = ("roadmap", "known-issues", "decisions", "changelog", "ideas", "features/index")
WORKFLOWS = ("tests.yml", "security.yml", "codeql.yml", "image-scan.yml", "docs.yml", "docker-image.yml")
FORMS = ("bug.yml", "feature.yml", "config.yml")
SHARED = ("install-trivy", "install-gitleaks", "changed-paths")
RULES = ("deletion", "non_fast_forward", "pull_request", "required_status_checks")

STATUSES = ["Backlog", "Ready", "In progress", "In review", "Done"]
FIELDS = {
    "Title", "Assignees", "Status", "Labels", "Linked pull requests", "Milestone", "Repository", "Reviewers",
    "Parent issue", "Sub-issues progress", "Created", "Updated", "Closed", "Issue type",
}
VIEWS = {
    "Everything": ("TABLE_LAYOUT", ""),
    "Features": ("BOARD_LAYOUT", "label:feature"),
    "Known issues": ("TABLE_LAYOUT", "label:bug"),
}
BOARD_WORKFLOWS = (
    "Item added to project", "Pull request linked to issue", "Item closed", "Pull request merged", "Auto-add to project",
)

QUERY = """query($owner: String!, $name: String!) { repository(owner: $owner, name: $name) {
  defaultBranchRef { name }
  mergeCommitAllowed squashMergeAllowed rebaseMergeAllowed deleteBranchOnMerge homepageUrl
  labels(first: 100) { nodes { name color description } }
  issues(first: 100, states: OPEN) { pageInfo { hasNextPage } nodes {
    number title milestone { title } labels(first: 20) { nodes { name } }
    parent { number title state milestone { title } }
    projectItems(first: 10) { nodes { project { number } } } } }
  refs(refPrefix: "refs/heads/", first: 100) { nodes { name
    associatedPullRequests(first: 1, states: OPEN) { totalCount } } }
  pullRequests(last: 1, states: MERGED) { nodes { number headRefOid } }
  projectsV2(first: 10) { nodes { number title closed public readme
    fields(first: 50) { nodes { ... on ProjectV2FieldCommon { name } ... on ProjectV2SingleSelectField { options { name } } } }
    views(first: 50) { nodes { name layout filter } }
    workflows(first: 20) { nodes { name enabled } } } }
} }"""


# --- Reading ---------------------------------------------------------------------------------


class CannotLook(Exception):
    """GitHub did not give what was asked for, so nothing can be said about it."""


def gh(*arguments: str) -> str | None:
    """What gh answers, or None when GitHub says that it does not exist."""
    done = subprocess.run(["gh", "api", *arguments], capture_output=True, text=True, timeout=60)
    if done.returncode == 0:
        return done.stdout
    if "HTTP 404" in done.stderr:
        return None
    raise CannotLook(done.stderr.strip() or done.stdout.strip())


def get(path: str):
    """The answer to a GET request; None when it does not exist, {} when it is empty."""
    answer = gh("--method", "GET", path)
    return None if answer is None else json.loads(answer or "{}")


def checks(texts: dict[str, str], ran: dict[str, set[str]]) -> dict[str, set[str]]:
    """Each check of a pull request, with the names of the workflows that have it.

    The workflows on the main branch say which jobs there are. Whether one with a condition runs on
    a pull request, and what the jobs of a matrix are called, shows in what ran on the last pull
    request that was merged. That may be from before a job got another name, so what ran counts
    only when the workflow still has it.
    """
    found: dict[str, set[str]] = {}
    for path, text in texts.items():
        if not path.startswith(".github/workflows/") or not re.search(r"^(on:.*\bpull_request\b|  pull_request\b)", text, re.MULTILINE):
            continue
        always, names = set(), set()
        # Each job is a key two spaces in, and its own keys are four spaces in
        parts = re.split(r"^  ([\w-]+):", text.partition("\njobs:")[2], flags=re.MULTILINE)
        for job, body in zip(parts[1::2], parts[2::2], strict=True):
            named = re.search(r"^    name: *[\"']?(.*?)[\"']? *$", body, re.MULTILINE)
            name = named[1] if named else job
            names.add(name.split(" (")[0])
            if not re.search(r"^    (if|strategy):", body, re.MULTILINE):
                always.add(name)
        for name in always | {name for name, paths in ran.items() if path in paths and name.split(" (")[0] in names}:
            found.setdefault(name, set()).add(path.rsplit("/", 1)[-1])
    return found


def read(repository: str) -> dict:
    """Everything on GitHub that is compared with the playbook."""
    owner, name = repository.split("/")
    base = f"repos/{repository}"
    answer = gh("graphql", "-f", f"query={QUERY}", "-f", f"owner={owner}", "-f", f"name={name}")
    if answer is None or not (facts := json.loads(answer)["data"]["repository"]):
        raise CannotLook("no such repository")
    if facts["issues"]["pageInfo"]["hasNextPage"]:
        raise CannotLook("it has more than 100 open issues, and this script reads only that many")
    branch = facts["defaultBranchRef"]["name"]

    tree = get(f"{base}/git/trees/{branch}?recursive=1")
    facts["files"] = {entry["path"] for entry in tree["tree"]}
    wanted = {"CLAUDE.md", "docs/ROADMAP.md", *(f"docs-site/docs/project/{page}.md" for page in ("roadmap", "known-issues"))}
    facts["texts"] = {
        path: gh("--method", "GET", "-H", "Accept: application/vnd.github.raw", f"{base}/contents/{path}?ref={branch}")
        for path in facts["files"] if path in wanted or re.fullmatch(r"\.github/workflows/[^/]+\.ya?ml", path)
    }
    facts["alerts"] = get(f"{base}/vulnerability-alerts") is not None
    facts["security_updates"] = bool((get(f"{base}/automated-security-fixes") or {}).get("enabled"))
    facts["private_reporting"] = bool((get(f"{base}/private-vulnerability-reporting") or {}).get("enabled"))
    facts["pages"] = (get(f"{base}/pages") or {}).get("build_type")
    facts["rulesets"] = [
        get(f"{base}/rulesets/{ruleset['id']}") for ruleset in get(f"{base}/rulesets") if ruleset["target"] == "branch"
    ]
    facts["merged"] = {
        ref["name"] for ref in facts["refs"]["nodes"]
        if ref["name"] != branch and get(f"{base}/compare/{branch}...{ref['name']}?per_page=1")["ahead_by"] == 0
    }
    ran: dict[str, set[str]] = {}
    for pull in facts["pullRequests"]["nodes"]:
        runs = get(f"{base}/actions/runs?event=pull_request&head_sha={pull['headRefOid']}&per_page=100")
        for run in runs["workflow_runs"]:
            jobs = get(f"{base}/actions/runs/{run['id']}/jobs?per_page=100")["jobs"]
            # A skipped job may be one that never runs on a pull request, such as publishing the docs
            for job in jobs:
                if job["conclusion"] != "skipped":
                    ran.setdefault(job["name"], set()).add(run["path"])
    facts["checks"] = checks(facts["texts"], ran)

    linked = set(re.findall(r"/issues/(\d+)\)", "".join(facts["texts"].values())))
    open_issues = {str(issue["number"]) for issue in facts["issues"]["nodes"]}
    facts["closed"] = {
        int(number) for number in linked - open_issues if (get(f"{base}/issues/{number}") or {}).get("state") == "closed"
    }
    return facts


# --- Comparing -------------------------------------------------------------------------------


def playbook_version(text: str) -> str:
    """The version of the playbook, as its own page says."""
    return re.search(r"^\*\*Version ([\d.]+)\*\*", text, re.MULTILINE)[1]


def issues_in(text: str) -> set[int]:
    """The numbers of the issues a text links to."""
    return {int(number) for number in re.findall(r"/issues/(\d+)\)", text)}


def compare(repository: str, facts: dict, newest: str, labels: list[dict]) -> tuple[list[str], list[str]]:
    """What differs from the playbook, and what only the owner can judge."""
    light = repository.endswith(f"/{LIGHT}")
    differs: list[str] = []
    owner: list[str] = []
    for part in (_files, _settings, _ruleset, _branches, _board):
        part(facts, light, differs, owner)
    _version(facts, newest, differs)
    _labels(facts, labels, differs)
    _issues(facts, light, differs, owner)
    return differs, owner


def _version(facts: dict, newest: str, differs: list[str]) -> None:
    found = re.search(r"[Ff]ollows the playbook, version ([\d.]*\d)", facts["texts"].get("CLAUDE.md") or "")
    if not found:
        differs.append("CLAUDE.md does not say which version of the playbook it follows.")
    elif found[1] != newest:
        differs.append(f"It follows version {found[1]} of the playbook, and the newest is {newest}. "
                       "The version table in PLAYBOOK.md says what to do.")


def _files(facts: dict, light: bool, differs: list[str], owner: list[str]) -> None:
    if light:
        return
    wanted = [
        "SECURITY.md",
        *(f".github/workflows/{name}" for name in WORKFLOWS),
        *(f".github/ISSUE_TEMPLATE/{name}" for name in FORMS),
        *(f"docs-site/docs/project/{page}.md" for page in PAGES),
    ]
    for path in wanted:
        # A page may also be a folder: project/ideas/index.md has the same address as project/ideas.md
        if not {path, path.removesuffix(".md") + "/index.md"} & facts["files"]:
            differs.append(f"The file {path} is missing.")
    for action in SHARED:
        if any(path.startswith(f".github/actions/{action}/") for path in facts["files"]):
            differs.append(f"It has a copy of its own of the action {action}: use the shared one.")


def _labels(facts: dict, labels: list[dict], differs: list[str]) -> None:
    have = {label["name"]: label for label in facts["labels"]["nodes"]}
    for label in labels:
        if label["name"] not in have:
            differs.append(f"The label {label['name']} is missing: run apply.sh.")
        elif any((have[label["name"]][key] or "").lower() != label[key].lower() for key in ("color", "description")):
            differs.append(f"The label {label['name']} has another color or description: run apply.sh.")
    if "enhancement" in have:
        differs.append("There is a label enhancement: the playbook uses feature.")


def _settings(facts: dict, light: bool, differs: list[str], owner: list[str]) -> None:
    if not facts["mergeCommitAllowed"] or facts["squashMergeAllowed"] or facts["rebaseMergeAllowed"]:
        differs.append("Pull requests can be merged in another way than with a merge commit: run apply.sh.")
    if not facts["deleteBranchOnMerge"]:
        differs.append("A branch is not deleted when its pull request is merged: run apply.sh.")
    if not facts["private_reporting"]:
        differs.append("Private vulnerability reporting is off: run apply.sh.")
    if light:
        return
    if not facts["alerts"]:
        differs.append("Dependabot's alerts for vulnerable packages are off: see step 3 of docs/NEW-PROJECT.md.")
    if not facts["security_updates"]:
        differs.append("Dependabot's security updates are off: see step 3 of docs/NEW-PROJECT.md.")
    if facts["pages"] != "workflow":
        differs.append("GitHub Pages does not publish what docs.yml builds: see step 3 of docs/NEW-PROJECT.md."
                       if facts["pages"] else "GitHub Pages is off: see step 3 of docs/NEW-PROJECT.md.")
    if not facts["homepageUrl"]:
        differs.append("The repository does not link to its docs site: see step 3 of docs/NEW-PROJECT.md.")


def _ruleset(facts: dict, light: bool, differs: list[str], owner: list[str]) -> None:
    branch = facts["defaultBranchRef"]["name"]
    protecting = [
        ruleset for ruleset in facts["rulesets"] if ruleset["enforcement"] == "active"
        and {"~DEFAULT_BRANCH", "~ALL", f"refs/heads/{branch}"} & set(ruleset["conditions"]["ref_name"]["include"])
    ]
    if not protecting:
        differs.append(f"No active ruleset protects the branch {branch}: run apply.sh.")
        return
    rules = [rule for ruleset in protecting for rule in ruleset["rules"]]
    for wanted in (*RULES, *(() if light else ("code_scanning",))):
        if not any(rule["type"] == wanted for rule in rules):
            differs.append(f"The ruleset has no rule {wanted}: add it by hand.")
    methods = [set(rule["parameters"].get("allowed_merge_methods") or ()) for rule in rules if rule["type"] == "pull_request"]
    if methods and {"merge"} not in methods:
        differs.append("The ruleset allows other ways to merge than a merge commit: change it by hand.")
    required = {
        check["context"] for rule in rules if rule["type"] == "required_status_checks"
        for check in rule["parameters"]["required_status_checks"]
    }
    for check, workflows in sorted(facts["checks"].items()):
        if len(workflows) > 1:
            differs.append(f'The check "{check}" is in more than one workflow ({", ".join(sorted(workflows))}): give each its own name.')
        if check not in required:
            differs.append(f'The check "{check}" runs on a pull request and is not required: add it to the ruleset.')


def _branches(facts: dict, light: bool, differs: list[str], owner: list[str]) -> None:
    stays = {facts["defaultBranchRef"]["name"]}
    for line in (facts["texts"].get("CLAUDE.md") or "").splitlines():
        if "ranches that stay" in line:
            # Only the sentence that names them, up to the first full stop
            stays |= set(re.findall(r"`([^`]+)`", line.split(". ")[0]))
    for ref in facts["refs"]["nodes"]:
        name = ref["name"]
        if name in stays or ref["associatedPullRequests"]["totalCount"]:
            continue
        if name in facts["merged"]:
            differs.append(f"The branch {name} has nothing that is not merged: delete it, or name it in CLAUDE.md.")
        else:
            owner.append(f"The branch {name} has work that is not merged, and no open pull request.")


def _task(issue: dict, feature: dict, on_board: bool, differs: list[str]) -> None:
    """A part of a feature: a sub-issue without a label, which is not on the roadmap by itself."""
    name = f"#{issue['number']} ({issue['title']}), a task of #{feature['number']},"
    if not on_board:
        differs.append(f"{name} is not on the project board.")
    if issue["milestone"] != feature["milestone"]:
        wanted = f"the milestone {feature['milestone']['title']}" if feature["milestone"] else "no milestone"
        differs.append(f"{name} does not have the milestone of its feature: {wanted}.")
    if feature["state"] == "CLOSED":
        differs.append(f"{name} is open, while the feature is closed.")


def _issues(facts: dict, light: bool, differs: list[str], owner: list[str]) -> None:
    texts = facts["texts"]
    roadmap = texts.get("docs/ROADMAP.md" if light else "docs-site/docs/project/roadmap.md") or ""
    known = texts.get("docs-site/docs/project/known-issues.md") or ""
    not_planned = re.split(r"^#+ .*\{#not-planned\}.*$", roadmap, maxsplit=1, flags=re.MULTILINE)
    # Up to the next heading
    waiting = issues_in(re.split(r"^#+ ", not_planned[1], maxsplit=1, flags=re.MULTILINE)[0]) if len(not_planned) > 1 else set()
    boards = {board["number"] for board in facts["projectsV2"]["nodes"] if not board["closed"]}

    for issue in facts["issues"]["nodes"]:
        number, kinds = issue["number"], {label["name"] for label in issue["labels"]["nodes"]}
        name = f"#{number} ({issue['title']})"
        on_board = not boards or bool(boards & {item["project"]["number"] for item in issue["projectItems"]["nodes"]})
        feature = issue["parent"]
        if feature and not kinds & {"bug", "feature"}:
            _task(issue, feature, on_board, differs)
            continue
        if not kinds & {"bug", "feature"}:
            owner.append(f"{name} has neither the label bug nor feature.")
            continue
        if not on_board:
            differs.append(f"{name} is not on the project board.")
        if number not in issues_in(roadmap):
            differs.append(f"{name} is not on the roadmap.")
        if light:
            continue
        if "bug" in kinds and number not in issues_in(known):
            differs.append(f"{name} is not on the known issues page.")
        if not issue["milestone"]:
            if number in waiting:
                owner.append(f"{name} has no milestone, and is under Not planned yet. Is that still right?")
            else:
                differs.append(f"{name} has no milestone: ask the owner, or put it under Not planned yet.")
        elif number in waiting:
            differs.append(f"{name} is under Not planned yet, and has the milestone {issue['milestone']['title']}.")

    for line in roadmap.splitlines():
        if re.match(r"\s*(-|\d+\.) ", line) and "✅" not in line:
            for number in sorted(issues_in(line) & facts["closed"]):
                differs.append(f"The roadmap does not show that #{number} is done: the issue is closed.")
    in_table = False
    for line in known.splitlines():
        if not line.startswith("|"):
            in_table = False
        elif re.match(r"\| *Issue *\|", line):
            in_table = True
        elif in_table and not re.match(r"\|[ :|-]+$", line):
            row = line.strip("| ")[:60]
            if not issues_in(line):
                differs.append(f"A known issue has no link to an issue on GitHub: {row}…")
            elif issues_in(line) <= facts["closed"]:
                differs.append(f"A known issue is still on the page, and its issue is closed: {row}…")


def _board(facts: dict, light: bool, differs: list[str], owner: list[str]) -> None:
    boards = [board for board in facts["projectsV2"]["nodes"] if not board["closed"]]
    if len(boards) != 1:
        differs.append(f"It has {len(boards) or 'no'} project board{'s' if boards else ''} linked to it, and should have one.")
        return
    board = boards[0]
    if not board["public"]:
        differs.append("The project board is not public: run apply.sh.")
    fields = {field["name"]: field for field in board["fields"]["nodes"]}
    statuses = [option["name"] for option in fields["Status"].get("options", [])] if "Status" in fields else []
    if statuses != STATUSES:
        differs.append(f"The statuses of the project board are {', '.join(statuses) or 'missing'}; change them to {', '.join(STATUSES)}.")
    for name in sorted(set(fields) - FIELDS):
        differs.append(f"The project board has a field {name}, which the playbook does not have.")
    views = {view["name"]: (view["layout"], view["filter"] or "") for view in board["views"]["nodes"]}
    for name, wanted in VIEWS.items():
        if views.get(name) != wanted:
            differs.append(f"The view {name} of the project board is {'different' if name in views else 'missing'}: run apply.sh.")
    for name in sorted(set(views) - set(VIEWS)):
        differs.append(f"The project board has a view {name}, which the playbook does not have.")
    pages = ("docs/ROADMAP.md", "docs/DECISIONS.md") if light else ("project/roadmap", "project/known-issues", "project/changelog")
    for page in pages:
        if page not in (board["readme"] or ""):
            differs.append(f"The description of the project board does not link to {page}.")
    on = {workflow["name"] for workflow in board["workflows"]["nodes"] if workflow["enabled"]}
    if off := [name for name in BOARD_WORKFLOWS if name not in on]:
        differs.append(f"The project board does not do these by itself: {', '.join(off)}. "
                       "The owner switches them on by hand, in the board's ⋯ → Workflows.")


# --- Reporting -------------------------------------------------------------------------------


def report(repository: str, differs: list[str], owner: list[str]) -> str:
    """The findings of one repository, as text."""
    count = f"{len(differs)} difference{'' if len(differs) == 1 else 's'}" if differs else "as the playbook says"
    lines = [f"{repository}: {count}", *(f"  - {line}" for line in differs)]
    if owner:
        lines += ["  For the owner to judge:", *(f"  - {line}" for line in owner)]
    return "\n".join(lines)


def main() -> None:
    """Look at each repository, and say what differs."""
    names = sys.argv[1:]
    if any(name.startswith("-") for name in names):
        sys.exit(__doc__)
    if wrong := [name for name in names if not re.fullmatch(r"[\w.-]+/[\w.-]+", name)]:
        print(f"Not <owner>/<repository>: {', '.join(wrong)}", file=sys.stderr)
        sys.exit(2)
    if not names:
        section = (ROOT / "README.md").read_text(encoding="utf-8").split("The projects that follow it")[1]
        names = [*re.findall(r"\]\(https://github\.com/([\w-]+/[\w.-]+)\)", section), f"mark-me/{LIGHT}"]
    newest = playbook_version((ROOT / "PLAYBOOK.md").read_text(encoding="utf-8"))
    labels = json.loads((ROOT / "scripts" / "labels.json").read_text(encoding="utf-8"))

    def look(name: str) -> tuple[int, str]:
        try:
            differs, owner = compare(name, read(name), newest, labels)
        except (CannotLook, subprocess.TimeoutExpired) as error:
            return 2, f"{name}: could not look: {error}"
        return int(bool(differs)), report(name, differs, owner)

    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(look, names))
    print("\n\n".join(text for _, text in results))
    sys.exit(max(code for code, _ in results))


if __name__ == "__main__":
    main()
