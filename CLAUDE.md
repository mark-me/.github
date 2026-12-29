# Working in this repository

This repository holds the playbook, the rules for running the projects of mark-me, and the scripts and files that apply it. The [README](README.md) says who it is for and what it assumes. Mark owns it and decides; you work in it as an assistant.

Follows the playbook, version 2.10 ([PLAYBOOK.md](PLAYBOOK.md)), in the light form: without the parts about an app ([D4](docs/DECISIONS.md#d4)). Read both before you change anything. What follows is particular to this repository.

## The repository

- Main branch: `main`; it is the only branch that stays. Project board: [Playbook](https://github.com/users/mark-me/projects/5).
- What people read is in [`docs/`](docs), except what has to be in the root: the README, this file, and `PLAYBOOK.md`, to which every project links.
- Decisions: [DECISIONS.md](docs/DECISIONS.md). What comes next: [ROADMAP.md](docs/ROADMAP.md). A line that is done leaves the roadmap, in the pull request that finishes it.
- There are no milestones: a problem gets an issue and a line on the roadmap, and the owner is asked where on it.
- What is under `.github/ISSUE_TEMPLATE/`, and the pull request template, is used by every repository of mark-me without its own. A `SECURITY.md` or `CONTRIBUTING.md` here would be too.

## Changing the playbook

- A change to a rule raises the version, with a line in the version table that says what to do in a project. A change that only words something better does not. The version above goes along.
- Write plainly. A title and the first sentence say literally what the thing does or what the page is for. No imagery or wordplay in place of an explanation, and a term with a fixed meaning is in the [glossary](docs/GLOSSARY.md), above all one that looks like an ordinary word, such as *skill*. After a change to a page or the glossary, `python3 scripts/glossary.py` marks the terms. A friendly tone and an icon are fine in the guides; the rules of the playbook are instructions for an assistant too, so they are exact.
- The guides in `docs/` (`SETUP-COMPUTER.md`, `NEW-PROJECT.md`, `EXISTING-PROJECT.md`, `DAILY-WORK.md`) follow the playbook, `apply.sh` and the template: change them together. Each is for one situation; what they share is in one of them, and the others link to it.

## The template

- [`template/`](template) is a working project called My App, in the repository `my-app` with the package `my_app`. `scripts/new_project.py` replaces those names, the description and the year; write nothing in it that needs more than that ([D5](docs/DECISIONS.md#d5)).
- A rule of the playbook that shows in the files of a project goes into the template too, and so does the version of the playbook in its `CLAUDE.md`.
- Work in it as in any project: `uv run python -m pytest` in `template/`. What that leaves behind is ignored by git, and not copied.

## The shared actions

- Every project uses them, so a change here reaches all three: keep a default as it is, or raise the first number of the version.
- A new version, once its pull request is merged and the owner agrees: a tag `vX.Y.Z` on the main branch with a GitHub release that says what changed. Dependabot does the rest. It does not see the versions of Trivy and gitleaks in the actions: raise those by hand.

## Checks

These run on every pull request ([checks.yml](.github/workflows/checks.yml), which has the versions):

- `uvx --from shellcheck-py shellcheck scripts/*.sh actions/*.sh actions/*/*.sh`
- `python3 scripts/check_links.py`, and `python3 scripts/glossary.py --check`: every term is marked
- `uvx zizmor --offline --min-severity low .github/workflows actions`
- `python3 -m unittest discover tests`, for `changed-paths` and the Python scripts; the check also uses each shared action
- A project made from the template: its tests, linter, docs, workflows and image, as the job `template` does

`check_project.py` and `apply.sh` both know the rules of the playbook that show on GitHub, such as the names of the workflows and the fields of the board. A change to such a rule goes into both.

`apply.sh` changes settings on GitHub and has no test of its own. For this repository: `scripts/apply.sh --light mark-me/.github "Playbook"`.
