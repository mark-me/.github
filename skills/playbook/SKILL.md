---
name: playbook
description: Mark's way of running a project (docs, roadmap, functional design, known issues, decisions, GitHub labels, milestones, issues and project board, and how an assistant works in it). Use when setting up or bringing a repository in line with the playbook, when its CLAUDE.md says it follows the playbook, when adding a feature to a roadmap, recording a known issue, or planning a release.
---

# The playbook

The method lives in one place: `PLAYBOOK.md` in the repository `mark-me/.github`, checked out at `~/Development/dot-github`. Read it first, whole: this skill only says how to use it.

```bash
git -C ~/Development/dot-github pull --ff-only
cat ~/Development/dot-github/PLAYBOOK.md
```

## Bringing a repository in line

For a new project, follow `~/Development/dot-github/docs/NEW-PROJECT.md` instead of the steps below. For a repository that exists and does not follow the playbook yet, follow `EXISTING-PROJECT.md` there; it starts with showing the owner what differs.

1. Find the version the repository follows: a line `Follows the playbook, version N` in its `CLAUDE.md`. None means it follows none yet. Read the playbook's version table from there on: that is what to do.
2. GitHub: run `~/Development/dot-github/scripts/apply.sh <owner>/<repo> "<Project title>"`. It is safe to run again. Pass on to the owner, in your reply, the workflows it lists as off: only they can switch them on.
3. Docs: go through section 2 of the playbook against `docs-site/docs/project/`. Where a page is missing, say so and propose it; write a page with content of the owner's (such as decisions) only from what the repository already says, and ask for the rest.
4. Issues: every feature on the roadmap and every known issue has its issue, as section 3 says; every roadmap line and known-issue row links to it.
5. Set or raise the version line in `CLAUDE.md`.

To see what differs, before you start and when you are done: `python3 ~/Development/dot-github/scripts/check_project.py <owner>/<repo>`. It only reads. Tell the owner what it finds, also what it lists for them to judge.

Changes to the repository's files follow its own rules: a branch from its main branch, and a commit, push or pull request only when the owner asks.

## Changing the method

When the owner changes how projects are run, change `PLAYBOOK.md` (and the templates, `scripts/labels.json` or `apply.sh` where needed), raise the version, and add a line to its version table saying what to do in a project. Then update the repositories one by one, as above.
