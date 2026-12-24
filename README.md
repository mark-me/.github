# mark-me/.github

What the repositories of mark-me share: one way to run a project, and the files and scripts that go with it.

- [`PLAYBOOK.md`](PLAYBOOK.md): how a project is run, its docs, its issues and its project board, and how an assistant works in it.
- [`NEW-PROJECT.md`](NEW-PROJECT.md): how to start a project that follows the playbook, step by step.
- [`DECISIONS.md`](DECISIONS.md): the choices behind this repository, with their reasons.
- [`ROADMAP.md`](ROADMAP.md): what comes next.
- [`.github/`](.github): the issue forms (Bug, Feature) and the pull request template that every repository without its own uses.
- [`labels.json`](labels.json) and [`scripts/apply.sh`](scripts/apply.sh): bring a repository's labels, merge settings, private vulnerability reporting, ruleset and project board in line with the playbook.
- [`skills/playbook`](skills/playbook/SKILL.md): a Claude Code skill that applies the playbook; link it into `~/.claude/skills/`.

## Who it is for

1. **Mark**, who owns the projects: to run each of them the same way, and to know where things are.
2. **The AI assistant** that works in them, and reads the playbook as its instructions. A rule is therefore written so that it can be followed without guessing.
3. **Contributors** to a project. They meet the issue forms and the pull request template, and don't have to read the playbook.

It is not made for others to run their own projects with ([D1](DECISIONS.md#d1)).

## What it assumes

- A Python app in a Docker image, with `uv` for its packages and Zensical for its docs ([D2](DECISIONS.md#d2)).
- One owner, who decides and merges.
- A public repository under a personal GitHub account. `apply.sh` does not work for an organisation's projects.
- No paid services.
- A repository comes along with a new version of the playbook when the owner wants it to; its `CLAUDE.md` says which version it follows.

The repositories that follow it: [Mixtape Society](https://github.com/mark-me/mixtape-society), [Mnemosynce](https://github.com/mark-me/mnemosynce) and [Sleeve & Shelf](https://github.com/mark-me/sleeve-shelf).
