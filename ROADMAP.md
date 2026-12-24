# Roadmap

What comes next for this repository, the most useful first. There are no releases here, so nothing has to wait for anything else to be finished, unless it says so. A line that is done leaves this page. What has changed in the method is in the version table of the [playbook](PLAYBOOK.md).

## 🗺️ Planned

1. **Fix it once, not three times** · [#9](https://github.com/mark-me/.github/issues/9). Shared actions, as [D3](DECISIONS.md#d3) allows. First the small ones that the projects have copies of: `install-trivy`, `install-gitleaks` and `changed-paths`, each with the best of the three copies. Then, when that works well, whole workflows that are nearly the same, such as `codeql.yml`.
    - Open: how the shared actions get a version, so that Dependabot proposes a new one in each project.
    - Open: how `changed-paths` is told which files count as documentation, as that differs per project.
2. **Look, don't touch** · [#10](https://github.com/mark-me/.github/issues/10). A script that says where a repository differs from the playbook. Besides what `apply.sh` warns about, it looks at the version in `CLAUDE.md`, Dependabot's alerts and security updates, the source of GitHub Pages, merged branches that are still there, known issues that are not on the roadmap, and problems without a milestone.
3. **A running start** · [#11](https://github.com/mark-me/.github/issues/11). The workflows, the docs setup and a `CLAUDE.md` for a new project, in place of copying them from Sleeve & Shelf as [Starting a project](NEW-PROJECT.md) does now. After the shared actions, which leave less to copy.

## 🚫 Ruled out

Tempting, but no:

- **Profiles** for other kinds of project ([D2](DECISIONS.md#d2)).
- **A docs site** for this repository ([D1](DECISIONS.md#d1)): the files read well on GitHub.
- **A generator** that makes a project from questions: too much to maintain for the few times a project starts.
