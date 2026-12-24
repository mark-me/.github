# Roadmap

What comes next for this repository, the most useful first. There are no releases here, so nothing has to wait for anything else to be finished, unless it says so. A line that is done leaves this page. What has changed in the method is in the version table of the [playbook](PLAYBOOK.md).

## 🗺️ Planned

1. **Fix it once, not three times** · [#9](https://github.com/mark-me/.github/issues/9). The [shared actions](PLAYBOOK.md#shared-actions) are here, as [D3](DECISIONS.md#d3) allows, and the three projects use them. When that has worked well for a while: whole workflows that are nearly the same, such as `codeql.yml`.
2. **Look, don't touch** · [#10](https://github.com/mark-me/.github/issues/10). A script that says where a repository differs from the playbook. Besides what `apply.sh` warns about, it looks at the version in `CLAUDE.md`, Dependabot's alerts and security updates, the source of GitHub Pages, merged branches that are still there, known issues that are not on the roadmap, and problems without a milestone.

## 🚫 Ruled out

Tempting, but no:

- **Profiles** for other kinds of project ([D2](DECISIONS.md#d2)).
- **A docs site** for this repository ([D1](DECISIONS.md#d1)): the files read well on GitHub.
- **A generator** that asks what you want and makes a project to match: too much to maintain for the few times a project starts. [`new_project.py`](scripts/new_project.py) asks nothing: there is one template, and it only fills in the names ([D5](DECISIONS.md#d5)).
