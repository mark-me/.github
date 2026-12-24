"""Make a new project from the template: a folder that works, tests and builds from the start.

    python3 scripts/new_project.py my-app "My App" "What it does, in one sentence" [<folder>]

It copies template/ into <folder>, by default a folder with the name of the repository next to
this one, and puts the names in. It asks nothing and touches nothing on GitHub;
docs/NEW-PROJECT.md says what comes next. Needs git, and uv for the lock file.
"""

import argparse
import datetime
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
TEMPLATE = HERE / "template"


def names(repository: str, title: str, description: str) -> dict[str, str]:
    """What the template says, and what the project says instead.

    The names end up in Python, YAML, TOML, HTML and shell, so what would need quoting in one
    of them is refused.
    """
    if not re.fullmatch(r"[a-z][a-z0-9]*(-[a-z0-9]+)*", repository):
        sys.exit("The repository: small letters, digits and single hyphens, starting with a letter.")
    for what, text in (("title", title), ("description", description)):
        if not text.strip() or re.search(r"[\"\\<>{}$`|#\n]|: ", text):
            sys.exit(f"The {what}: one line, without a colon and a space, or any of \" \\ < > {{ }} $ ` | #")
    package = repository.replace("-", "_")
    return {
        "What it does, in one sentence": description.strip(),
        "what it does, in one sentence": description.strip(),
        "My App": title.strip(),
        "MY_APP": package.upper(),
        "my_app": package,
        "my-app": repository,
        "YEAR": str(datetime.date.today().year),
    }


def make(folder: Path, replace: dict[str, str]) -> None:
    """Copy the template into the folder, with the names in the files and in their paths."""
    # In one pass, so a name that is put in is never taken for one of the template's
    pattern = re.compile("|".join(map(re.escape, replace)))

    def fill(text: str) -> str:
        return pattern.sub(lambda found: replace[found[0]], text)

    # What git knows of the template, so without a virtual environment or a built site
    listed = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=TEMPLATE, check=True, capture_output=True, text=True,
    ).stdout
    for name in filter(None, listed.split("\0")):
        target = folder / fill(name)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(fill((TEMPLATE / name).read_text(encoding="utf-8")), encoding="utf-8")


def main() -> None:
    """Read the command line, make the project, and say what comes next."""
    parser = argparse.ArgumentParser(description="Make a new project from the template.")
    parser.add_argument("repository", help="the name of the repository, such as my-app")
    parser.add_argument("title", help='the name of the app, such as "My App"')
    parser.add_argument("description", help="what it does, in one sentence")
    parser.add_argument("folder", nargs="?", type=Path, help="where it goes; next to this repository by default")
    arguments = parser.parse_args()
    folder = (arguments.folder or HERE.parent / arguments.repository).resolve()
    if folder.exists():
        sys.exit(f"{folder} exists already.")
    make(folder, names(arguments.repository, arguments.title, arguments.description))
    # The package has another name now, and its place in the lock file goes with it
    subprocess.run(["uv", "lock", "--quiet"], cwd=folder, check=True)
    subprocess.run(["git", "init", "--quiet", "--initial-branch=main"], cwd=folder, check=True)
    print(f"{arguments.title} is in {folder}. Next: docs/NEW-PROJECT.md, step 2.")


if __name__ == "__main__":
    main()
