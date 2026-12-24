# Playbook

How a project of mark-me is run: its docs, its issues and its project board, and how an AI assistant works in it. The idea behind all of it: whoever opens a project after half a year, person or assistant, can see what it does, what is wrong with it and what comes next, without having to ask.

In a hurry? [The flow](#4-the-flow) is the heart of it. The rest says where things go.

One home for the method: change it here, raise the version, and bring each repository along (see [Bringing a repository along](#bringing-a-repository-along)).

**Version 2.6** · 2026-12-24

| Version | What changed |
| ------- | ------------ |
| 1 | First version, from Mixtape Society and Mnemosynce |
| 2 | From the three repositories side by side. **Docs**: directory URLs with `site_url`, published on every merge, the help in the app is the user guide alone with its version, the tests on the docs, one changelog format. **GitHub**: merge commits only, branches deleted after merging, a ruleset on the main branch with every check of a pull request required; the board has only the playbook's fields and views, and a readme. **CI**: the workflows and the rules for them in [Workflows](#workflows), and [the images](#images). To come along: run `apply.sh` again, set the required checks, and bring the docs and workflows in line, one pull request per subject. |
| 2.1 | Corrections from bringing Sleeve & Shelf along. CodeQL runs on every pull request, documentation only too, so its checks can be required. The ruleset applies to the default branch and allows merge commits only. Each repository has issue forms of its own, the shared ones with its links, a `config.yml` that links to the private report of a vulnerability and to the docs, a `SECURITY.md`, and private vulnerability reporting switched on. To come along: run `apply.sh` again, and add what is missing. |
| 2.2 | The heading for fixes in a changelog is 🩹 Fixed, no longer 🐛 Fixed. To come along: change the heading in `changelog.md`, in every release, and wherever the repository names it, such as its `CLAUDE.md`. |
| 2.3 | Unused branches are cleaned up, on GitHub and in the local clone. To come along: delete the branches that are merged, and name the ones that stay in the repository's `CLAUDE.md`. |
| 2.4 | A problem found along the way goes on the roadmap too, next to the known issues page, its issue and the board, and the owner is asked for its milestone, with a suggestion. A serious problem in a released version can be fixed in [a hotfix](#a-hotfix). To come along: put every open known issue on the roadmap, and ask the owner for the milestone of each that has none. |
| 2.5 | The actions `install-trivy`, `install-gitleaks` and `changed-paths` are [shared](#shared-actions): they live in this repository, once. To come along: use them in the workflows, pinned to the commit of their newest version, give `changed-paths` the files that count as documentation where they differ from its default, and remove the repository's own copies and the gitleaks version in `security.yml`. |
| 2.6 | How [a release](#a-release) is made, as the projects did it already. To come along: nothing to change; the next release follows it. |

## 1. The docs say what the project does

The documentation is a Zensical (or MkDocs) site in `docs-site/docs`. It describes the project as it is now, checked against the code; plans have pages of their own.

- **Check every claim** against the code or a test before writing it. If you can't find it, don't write it.
- **One home per fact.** Each fact is explained in full on one page; other pages say it in a sentence and link there.
- **No plans in the guides.** No "currently", "coming soon" or "may be added later": plans go on the roadmap or the ideas page.
- **A strict build.** `zensical build --strict` in a copy without `docs-site/.cache`, which hides warnings.
- A project may write its own style guide (`project/style-guide.md`) on top of this.
- **Directory URLs**: `use_directory_urls` is left on, and `site_url` is the GitHub Pages address, so a page is at `…/user/installation/`.
- **Published on every merge**: `docs.yml` builds the site strictly on every pull request, and publishes it to GitHub Pages on a push to the main branch. The site may then describe what is not released yet; the help in the app is what describes the version that runs.
- **The help in the app**: the image carries the user guide alone (`docs-site/docs/user/`), not the project and developer pages, built strictly. It loads nothing from outside, so it works without internet, and says at the foot of each page which version it belongs to.
- **Tests on the docs** check at least: the navigation names every page and only pages that exist; every picture a page shows is there; the help loads nothing from outside; the version is at the foot of the help; every environment variable the app reads is described. A project adds checks of its own.
- **Screenshots** in the user guide are made by a script from the app with demo data, not by hand, so they can be made again when a screen changes.

## 2. The project pages

Under `docs-site/docs/project/`:

| Page | Holds |
| ---- | ----- |
| `roadmap.md` | What comes next: releases with a theme, `{#vXYZ}` anchors on their headings, and what is ruled out on purpose. Each line links to its design and issue: `… · [Design](features/<page>.md) · [#N](issue)`. ✅ marks a line on the main branch. The fixes for known issues planned in a release are listed under it; the known issues without a release are listed under **Not planned yet** (`{#not-planned}`), after the releases, so every known issue is on this page. |
| `features/index.md` | The functional design: how to read a feature, the statuses, and a table of features by release with their issues |
| `features/<feature>.md` | One feature, in the parts below |
| `known-issues.md` | Problems found and not fixed yet, in sections by area, as rows of *Issue · Risk · Impact · More*. **Decision** in the Issue column marks one that waits for the owner's choice. *More* links to the developer page that names it under its known gaps, and to its issue. A fixed issue leaves the page. |
| `decisions.md` | The choices that shape the project, as `D1`, `D2`…: **Decided**, **Why**, **Rules out**, and **Checked by** when a test checks it. A change that clashes with one reconsiders it first. |
| `changelog.md` | What changed for the user, under **Unreleased** until a release. See [the changelog](#the-changelog) |
| `ideas.md` | Ideas not planned in a release yet |

### A feature page

```markdown
# <Feature>

| Release | Status | Issue | Related |
| ------- | ------ | ----- | ------- |
| [vX.Y.Z](../roadmap.md#vxyz) | Planned | [#N](…/issues/N) | links to guides or decisions |

## Why
The problem it solves.

## What you see
The feature as its user meets it.

## Rules
What it does in each case, including the awkward ones.

## Not included
What is left out on purpose.

## Open questions
Choices still to make. A clash with a decision is named here.

## Done when
- [ ] The checks that say the feature is finished
```

Statuses: **Planned**, **In progress**, **In review**, **Done** (on the main branch), **Released** (with the release; the page then describes what was released).

### The changelog

The newest first; each release a level-2 heading with an anchor of its digits, and under it the kinds of change that are there, in this order:

```markdown
## 🚧 Unreleased

## 📦 v1.2.0 {#v120}

<span class="md-tag">Release</span>

**🗓️** 2027-03-01

### ⚠️ Update notes
### ✨ Added
### 🔄 Changed
### 🩹 Fixed
### 🔒 Security
### 🗑️ Removed
```

**⚠️ Update notes** comes first and only when the release changes something that stays stable, with what to do. Each entry is one bullet, for the user, linking its issue where there is one.

## 3. GitHub

### Labels

From `labels.json`: `bug`, `feature` and `decision`. `apply.sh` sets them, and renames `enhancement` to `feature`.

### Milestones

One per release on the roadmap, a hotfix too, named `vX.Y.Z`, with the description `<Theme>. <docs site>/project/roadmap.html#vxyz` (or `roadmap/#vxyz` for a site with directory URLs).

### Issues

- **A feature** gets an issue labelled `feature`, with the release's milestone. Its body: `**Design:** [<Feature>](<page>) · release [vX.Y.Z](<roadmap anchor>)`, a sentence that the page holds the design and the issue the work, then `## Why` and `## Done when` from the page. The page stays the design; the checklist is ticked in the issue.
- **A known issue** gets an issue labelled `bug`, plus `decision` when it waits for a choice. Its body: what goes wrong and its impact, `**Risk:** <level> · [Known issues](<page>#<section>)`, and `**Decision:** <the question>` where there is one. It is on the project board, and gets the milestone the owner chooses (see [the flow](#4-the-flow)).
- Links from GitHub to the docs use the site's real addresses, ending in `/` (see [directory URLs](#1-the-docs-say-what-the-project-does)).
- **Issue forms**: each repository has its own Bug and Feature forms, made from the ones in this repository: the same questions, with links to its own known issues, decisions, roadmap and functional design, a list of its parts, where its version is shown, and `projects:` for its board. Its `config.yml` switches blank issues off and links to the private report of a vulnerability and to the docs. The forms here cannot link to a project; the ones in the [template](template) do, and are the starting point.
- **The pull request template** in this repository is used by every repository without its own. A repository has its own only for what is particular to it, such as browser tests or translations, and keeps the shared questions.
- **Security**: private vulnerability reporting is switched on, and `SECURITY.md` says which versions get fixes, how to report privately, what to expect, and what is in scope.

### The repository

- **Merge commits only**: no squash or rebase merging, so each commit of a pull request stays on the main branch as it was reviewed. A branch is deleted when its pull request is merged; a pull request built on it then moves to the main branch by itself.
- **No unused branches**: a branch goes once its pull request is merged, on GitHub and in the local clone. What stays is the main branch, the branches a workflow or GitHub Pages uses (such as `test`), and branches with work that is not merged; the repository's `CLAUDE.md` names the ones that stay.
- **A ruleset on the main branch** (the default branch, `~DEFAULT_BRANCH`), allowing merge commits only: it cannot be deleted or force-pushed, a change comes only through a pull request, and every check that runs on a pull request is required, by its job name, together with the results of code scanning. A job name is unique across the workflows, so a required check names one job. A check that a pull request may skip reports success when skipped instead of not running, so it can be required.
- `apply.sh` sets the merge settings, private vulnerability reporting and the ruleset; the required checks are set by hand, as they differ per repository.

### Workflows

| Workflow | Runs on | Does |
| -------- | ------- | ---- |
| `tests.yml` | pull request; called by `docker-image.yml` | the linter and the tests |
| `security.yml` | pull request; Monday 06:00; by hand; called by `docker-image.yml` | the packages that go into the image, with Trivy; libraries the pages load from a CDN, where there are any; the workflows, with zizmor; the history, with gitleaks. The weekly run also scans the published `latest` |
| `codeql.yml` | pull request; push to the main branch; weekly | CodeQL for the languages of the repository and for the workflows; on every pull request, documentation only too, as a matrix job skipped by a condition does not report the names of its checks |
| `image-scan.yml` | pull request | builds the image for amd64 and scans it as the Docker workflow does, without publishing it |
| `docs.yml` | pull request; push to the main branch; by hand | builds the site and the help strictly; on the main branch, publishes the site |
| `docker-image.yml` | push to `test`; a tag `vX.Y.Z`; Monday 04:00 | see [the images](#images) |

- A pull request that changes only documentation skips the tests and the image scan: a job `changes` asks the shared action `changed-paths`, and the skipped jobs report success.
- Every action is pinned to a commit, with its version in a comment; Dependabot updates the Python packages, the actions and the base images weekly, minor and patch updates grouped.
- The workflow's default permission is `contents: read`; a job that needs more asks for it. A checkout sets `persist-credentials: false`. A value from outside the repository, such as a branch name, reaches a script through `env:`, never through `${{ }}` in the script.
- A tool the workflows install has its version pinned in one place: Trivy and gitleaks in their shared action, another tool, such as zizmor, in the workflow that uses it.

### Shared actions

What the workflows of the projects have in common is in [`actions/`](actions) of this repository. A project keeps no copy of its own.

| Action | Does | Inputs |
| ------ | ---- | ------ |
| `install-trivy` | Installs a fixed version of Trivy, checked against its checksum | `version`, to differ from the shared one |
| `install-gitleaks` | The same for gitleaks | `version`, as above |
| `changed-paths` | Says in its output `code` whether a pull request changes more than documentation. Any doubt gives `true` | `documentation`: the patterns that count as documentation, one per line. By default `docs-site/docs/*` and `docs-site/zensical.toml`; the Markdown files in the root always count |

- **Use one** as any other action, pinned to the commit of a version: `uses: mark-me/.github/actions/install-trivy@<commit> # v1.0.0`. Dependabot proposes a new version in each project.
- **Their version** is a tag `vX.Y.Z` on this repository, with a GitHub release that says what changed. It is one number for all of them, and not the version of this playbook. A new `X` means that a project has to change something in its workflows; a new version of a tool is a new `Y`.

### Images

- Published to `ghcr.io/<owner>/<repo>` for a release tag, for the `test` branch, and in a weekly rebuild of the newest release; never for a merge to the main branch. A release tag is built only when its commit is on the main branch.
- **Tags**: a release `vX.Y.Z` gets `X.Y.Z` when it is pushed, and `X.Y`, `X` (from 1.0.0 on) and `latest` while it is the newest release of each; a patch for an older version moves only its own `X.Y`. The `test` branch gets `test`. A pre-release such as `v2.0.0-rc.1` gets only its own version.
- **The weekly rebuild** builds the newest release again with the security fixes of the base image of that day, and moves `X.Y`, `X` and `latest` to it; `X.Y.Z` stays the image it was released as. It runs on the main branch, so it writes the build cache that pull requests and release tags can read.
- Built for amd64 and arm64 (`test` for amd64 only). Each platform's image is scanned before anything is published; a HIGH or CRITICAL vulnerability that has a fix stops it.

### The project board

One public project per repository, linked to it, named after the project, described as "Roadmap: features, known issues and releases", with a readme that links to the roadmap, the known issues and the changelog on the docs site.

- **Status**: Backlog, Ready, In progress, In review, Done.
- **Views**: *Everything* (a table of all items), *Features* (a board, `label:feature`) and *Known issues* (a table, `label:bug`), each showing Title, Status, Labels, Milestone and Linked pull requests.
- **No other fields or views**: what a release holds is its milestone, and the order of work is the roadmap's.
- **Workflows**, switched on by hand in the board's **⋯ → Workflows** (the API can't): Item added to project → Backlog; Pull request linked to issue → In review; Item closed → Done; Pull request merged → Done; Auto-add to project with `repo:<owner>/<repo> is:issue`.
- Grouping a view by milestone, and sorting, are set by hand as well.

## 4. The flow

What happens to a problem, from the moment someone frowns at the screen:

```mermaid
flowchart TD
    F["🐛 A problem is found"] --> R["Record it: issue, known issues, roadmap"]
    R --> Q1{"Only on the<br/>main branch?"}
    Q1 -- yes --> N["The release being built"]
    Q1 -- no --> Q2{"Serious?"}
    Q2 -- yes --> H["🚑 A hotfix"]
    Q2 -- no --> Q3{"Waiting for something<br/>outside the project?"}
    Q3 -- yes --> W["Not planned yet"]
    Q3 -- no --> P["The next release,<br/>or a later one that fits better"]
    N & H & W & P --> O["The owner chooses the milestone"]
```

The picture shows how the suggestion for the milestone is made; the rules below are what counts.

- **A problem is found**, also in the middle of other work: a `bug` issue on the project board, a row on `known-issues.md` and a line on the roadmap, in the same change, also when it waits for a decision. It is never kept only in a private list.
- **Its milestone is chosen**: the owner is asked which milestone it gets, with a suggestion and the reason for it. Problems found together are asked about together. The suggestion is the first of these that fits:
    1. It is not in a released version, only on the main branch: the release that is being built.
    2. It is in a released version, and its risk is High, or it loses data, opens a security hole or keeps the app from starting: [a hotfix](#a-hotfix).
    3. The fix waits for something outside the project, such as a new version of a package: no milestone yet.
    4. Anything else: the next planned release, or a later one whose theme it fits better.
- **It is planned**: the milestone on its issue, and its line on the roadmap under that release. Until the owner has chosen, or when the choice is no milestone yet, the line is under **Not planned yet**.
- **A feature is planned**: a design page, a `feature` issue with the milestone, and a line on the roadmap linking both.
- **It is fixed or built**: one branch per fix or feature, from the main branch (a hotfix starts [from a release](#a-hotfix)). The pull request says `Closes #N`; it removes the known issue's row and its known-gap line, ticks the roadmap line, updates the feature page's status, and adds the change to the changelog under Unreleased. The board moves the issue to Done when it is merged.
- **A decision is made**: the choice goes in the issue; a lasting one goes on `decisions.md` too.

### A release

What is on the main branch goes out, when every line of the release on the roadmap is ticked and its milestone has no open issue. An issue that is not done moves to another milestone first, and the owner chooses which.

1. **Prepare it** on a branch `release/vX.Y.Z`, in one pull request that changes no behaviour:
    - `changelog.md`: what stands under **Unreleased** goes under the version, with its date. Check whether it needs **⚠️ Update notes**.
    - The feature pages of the release are **Released**, in `features/index.md` too.
    - `roadmap.md`: the section of the release goes away. Links to its anchor go to the changelog.
    - The version number, wherever the repository keeps one, and what else its `CLAUDE.md` asks for, such as the data for an upgrade test.
2. **Run all the tests** on that branch. The checks of the pull request skip the tests when only documentation changes, as it often does here.
3. **The owner merges it**, and says that it may go out.
4. **Tag the merge commit** with `vX.Y.Z` and push the tag. That runs every test again, builds and scans [the image](#images), and publishes it. When it fails, nothing is published: fix it on the main branch first.
5. **Finish it** when the image is there: the GitHub release, with the text of the changelog, and the milestone is closed.

A version that is out stays as it is. If something is wrong with it, a new version follows: the next release, or [a hotfix](#a-hotfix).

### A hotfix

A release with only the fix for a serious problem in a version that is out, without what is on the main branch and not released yet. The owner decides on it. It is made for the newest release; for an older one only when the owner asks.

1. **Plan it**: the next patch version, such as `v1.0.1` after `v1.0.0`, as a milestone and as a heading on the roadmap with the theme *Hotfix*.
2. **Branch from the release's tag**, not from the main branch: `git switch -c hotfix/v1.0.1 v1.0.0`. If the main branch has the fix already, bring its commits over with `git cherry-pick -x`.
3. **Make the release commit**: the fix with its test, the version number, and a section for the version in the changelog, not under Unreleased. Nothing else. Run all the tests on this commit: the checks of the pull request test it merged with the main branch, not by itself.
4. **Bring it to the main branch**: merge the main branch into the hotfix branch, then remove the known issue's row and tick the roadmap line, in a commit after the release commit. Open the pull request, with `Closes #N`. The fix is then in the next release as well.
5. **Release it** once the pull request is merged: the tag goes on the release commit, not on the merge commit, which holds the unreleased work too. The merge has put the release commit on the main branch, so [its image](#images) is built. Then the GitHub release, and the milestone is closed.

## 5. Working with an AI assistant

What holds in every repository, on top of the repository's own `CLAUDE.md`:

- The owner decides. Read `decisions.md` before a change; name a clash before building, and don't work around it.
- Commit, push or open a pull request only when the owner asks. Never merge, never force-push.
- Commit messages: each paragraph on one line, no Co-Authored-By trailer or other AI attribution. Pull requests: in English, following the pull request template, without a "Generated with" line.
- Code, docs, interface text and pull requests in English; replies to the owner in Dutch.
- A failing test is fixed, not retried until it passes.
- Clean up merged branches, without asking: at the start of new work, `git fetch --prune`, then `git branch -d` for each local branch whose branch on GitHub is gone. Never `-D`: a branch that `-d` refuses, or that has no pull request, is named to the owner, who decides. A branch checked out in another worktree is left alone.
- Every problem noticed along the way follows [the flow](#4-the-flow) at once: record it, then ask the owner for its milestone, with a suggestion. Never choose the milestone or start a hotfix without that answer. The work in hand goes on meanwhile, unless the problem stands in its way.

## Bringing a repository along

These are the steps in short. The guides go through them in the order that works: [Starting a project](NEW-PROJECT.md) for a new one, made from the [template](template), [Converting a repository](EXISTING-PROJECT.md) for one that exists.

1. Run `scripts/apply.sh <owner>/<repo> "<Project title>"` from this repository. It sets the labels, the merge settings and private vulnerability reporting, makes the ruleset on the main branch if there is none, makes or updates the board (status, views, readme, link to the repository), and lists what it cannot do itself: the board's workflows that are still off, rules missing from the ruleset, and fields and views the playbook does not have. Running it again is safe.
2. Do by hand what it lists, and set the required checks of the ruleset: every check that runs on a pull request.
3. Bring the workflows in line with [Workflows](#workflows) and [the images](#images).
4. Add to the repository's `CLAUDE.md`: `Follows the playbook, version N: https://github.com/mark-me/.github/blob/main/PLAYBOOK.md`, with what is particular to the repository (its test commands, its docs pages).
5. Bring the docs in line with the version: the project pages above, the feature pages, the links to issues. The `playbook` skill does this with an assistant.

A repository that says it follows an older version is brought along by reading this page's version table from there on.
