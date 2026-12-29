# Playbook

The rules for running a project of mark-me. The goal: whoever opens a project after months away, person or [assistantⓘ](docs/GLOSSARY.md#assistant "The AI program that works in the projects: Claude Code, which reads and changes files and runs commands when the owner asks."), can see what it does, what is wrong with it and what is planned, without having to ask.

| Section | Says |
| ------- | ---- |
| [1. The docs](#1-the-docs-say-what-the-project-does) | how the documentation is written, checked and published |
| [2. The project pages](#2-the-project-pages) | which pages hold the plans, the [known issuesⓘ](docs/GLOSSARY.md#known-issue "A problem that has been found and is not fixed yet, recorded on the known issues page and in an issue."), the decisions and the [changelogⓘ](docs/GLOSSARY.md#changelog "The page that says, per release, what has changed for the user.") |
| [3. GitHub](#3-github) | how [issuesⓘ](docs/GLOSSARY.md#issue "An entry on GitHub for one problem or one feature, with a number such as #10."), the [repositoryⓘ](docs/GLOSSARY.md#repository "The folder with all files of a project and their whole history, on GitHub and as a copy on your computer."), the [workflowsⓘ](docs/GLOSSARY.md#workflow "A file with work that GitHub does by itself at a set moment, such as running the tests on every pull request."), the [imagesⓘ](docs/GLOSSARY.md#image "A package with an app and everything it needs to run, which others start with Docker.") and the [project boardⓘ](docs/GLOSSARY.md#project-board "The page on GitHub that shows the issues of a project by their status, such as In progress or Done.") are set up |
| [4. From problem or idea to release](#4-from-problem-or-idea-to-release) | what to do with a bug, a feature, a [releaseⓘ](docs/GLOSSARY.md#release "A numbered version for users, such as v1.2.0, with its own Docker image.") and a [hotfixⓘ](docs/GLOSSARY.md#hotfix "An extra release with only the fix for a serious problem in a released version, such as v1.0.1 after v1.0.0.") |
| [5. Working with an AI assistant](#5-working-with-an-ai-assistant) | what an assistant may do, and when it asks first |
| [Applying the playbook](#applying-the-playbook-to-a-repository) | how a repository starts to follow these rules, or a newer version of them |

The rules are the same for every project, and are changed only here. Each project says in its `CLAUDE.md` which version it follows.

A term with ⓘ is explained in the [glossary](docs/GLOSSARY.md): point at it to see what it means.

## Versions

Three things have a [version numberⓘ](docs/GLOSSARY.md#version-number "The three numbers of a version: in 2.5.1, major is 2, minor is 5 and patch is 1.") of their own. The numbers have nothing to do with each other:

| What | Its number goes up when | Find it |
| ---- | ----------------------- | ------- |
| This [playbookⓘ](docs/GLOSSARY.md#playbook "The rules for running the projects of mark-me, in PLAYBOOK.md."), such as 2.10 | a rule changes | below, and in the `CLAUDE.md` of a project: the version that project follows |
| The [shared actions](#shared-actions), such as v1.0.0 | one of these steps changes | on the [releasesⓘ](docs/GLOSSARY.md#release "A numbered version for users, such as v1.2.0, with its own Docker image.") page of this [repositoryⓘ](docs/GLOSSARY.md#repository "The folder with all files of a project and their whole history, on GitHub and as a copy on your computer.") |
| An app, such as Mixtape Society v1.0.0 | the owner publishes a new version for users | on the releases page and in the [changelogⓘ](docs/GLOSSARY.md#changelog "The page that says, per release, what has changed for the user.") of that project |

So a new version of the playbook changes how an app is worked on, not the app itself.

The versions of the playbook:

**Version 2.10** · 2026-12-29

| Version | What changed, and what to do in a project |
| ------- | ------------ |
| 1 | First version, from Mixtape Society and Mnemosynce |
| 2 | From the three repositories side by side. **Docs**: [directory URLsⓘ](docs/GLOSSARY.md#directory-url "A web address that ends in a slash, such as /user/installation/, instead of in .html.") with `site_url`, published on every [mergeⓘ](docs/GLOSSARY.md#merge "Adding the changes of a pull request to the main branch."), the help in the app is the user guide alone with its version, the tests on the docs, one changelog format. **GitHub**: [merge commitsⓘ](docs/GLOSSARY.md#merge-commit "The commit that a merge adds, which joins the branch to the main branch and keeps its separate commits.") only, [branchesⓘ](docs/GLOSSARY.md#branch "A separate line of work in a repository, in which changes are made without touching the approved code.") deleted after merging, a [rulesetⓘ](docs/GLOSSARY.md#ruleset "Settings on GitHub that protect a branch, such as: no merge while a check is red.") on the [main branchⓘ](docs/GLOSSARY.md#main-branch "The branch with the approved code, called main or master. Releases are made from it.") with every check of a [pull requestⓘ](docs/GLOSSARY.md#pull-request "A proposal on GitHub to add the changes of a branch to the main branch, where they are checked and reviewed first.") required; [the boardⓘ](docs/GLOSSARY.md#project-board "The page on GitHub that shows the issues of a project by their status, such as In progress or Done.") has only the playbook's fields and views, and a readme. **CI**: the [workflowsⓘ](docs/GLOSSARY.md#workflow "A file with work that GitHub does by itself at a set moment, such as running the tests on every pull request.") and the rules for them in [Workflows](#workflows), and [the images](#images). In a project: run `apply.sh` again, set the [required checksⓘ](docs/GLOSSARY.md#check "The result of an automatic test on a pull request, which GitHub shows as green (passed) or red (failed)."), and bring the docs and workflows in line, one pull request per subject. |
| 2.1 | Corrections from bringing Sleeve & Shelf along. [CodeQLⓘ](docs/GLOSSARY.md#codeql "A scanner of GitHub that looks for unsafe code.") runs on every pull request, documentation only too, so its checks can be required. The ruleset applies to the default branch and allows merge commits only. Each repository has [issue formsⓘ](docs/GLOSSARY.md#issue-form "The form with questions that GitHub shows to someone who opens an issue.") of its own, the shared ones with its links, a `config.yml` that links to the private report of a [vulnerabilityⓘ](docs/GLOSSARY.md#vulnerability "A mistake in software that somebody can use to do harm.") and to the docs, a `SECURITY.md`, and [private vulnerability reportingⓘ](docs/GLOSSARY.md#private-vulnerability-reporting "A setting on GitHub that lets anyone report a security problem to the owner without making it public.") switched on. In a project: run `apply.sh` again, and add what is missing. |
| 2.2 | The heading for fixes in a changelog is 🩹 Fixed, no longer 🐛 Fixed. In a project: change the heading in `changelog.md`, in every release, and wherever the repository names it, such as its `CLAUDE.md`. |
| 2.3 | Unused branches are cleaned up, on GitHub and in the local [cloneⓘ](docs/GLOSSARY.md#clone "A copy of a repository on your own computer, or making one."). In a project: delete the branches that are merged, and name the ones that stay in the repository's `CLAUDE.md`. |
| 2.4 | A problem found along the way goes on the [roadmapⓘ](docs/GLOSSARY.md#roadmap "The page that says what is planned, per release.") too, next to the [known issuesⓘ](docs/GLOSSARY.md#known-issue "A problem that has been found and is not fixed yet, recorded on the known issues page and in an issue.") page, its [issueⓘ](docs/GLOSSARY.md#issue "An entry on GitHub for one problem or one feature, with a number such as #10.") and the board, and the owner is asked for its [milestoneⓘ](docs/GLOSSARY.md#milestone "The list on GitHub of the issues that belong to one release, such as v1.1.0."), with a suggestion. A serious problem in a released version can be fixed in [a hotfix](#a-hotfix). In a project: put every open known issue on the roadmap, and ask the owner for the milestone of each that has none. |
| 2.5 | The [actionsⓘ](docs/GLOSSARY.md#action "A ready-made step that a workflow uses, such as installing a tool.") `install-trivy`, `install-gitleaks` and `changed-paths` are [shared](#shared-actions): they live in this repository, once. In a project: use them in the workflows, [pinnedⓘ](docs/GLOSSARY.md#pinned "Fixed to one exact version, so that nothing changes until somebody updates it.") to the [commitⓘ](docs/GLOSSARY.md#commit "A saved set of changes in a repository, with a message that says what they are.") of their newest version, give `changed-paths` the files that count as documentation where they differ from its default, and remove the repository's own copies and the [gitleaksⓘ](docs/GLOSSARY.md#gitleaks "A scanner that looks for passwords and keys in all the commits of a repository.") version in `security.yml`. |
| 2.6 | How [a release](#a-release) is made, as the projects did it already. In a project: nothing to change; the next release follows it. |
| 2.7 | A feature that takes more than one pull request is split into [tasks](#tasks), as [sub-issuesⓘ](docs/GLOSSARY.md#sub-issue "An issue that belongs to another issue, such as one task of a large feature."). In a project: split the planned features of the next release that need it. |
| 2.8 | Before a release, the code that changed since the last one is [reviewed](#the-review-before-a-release) as a whole, for repetition and for parts that do each other's work. In a project: say in its `CLAUDE.md` where the code is, which parts it has and what each may use, and where a mistake costs the most. |
| 2.9 | The statuses of the project board each have [a colour](#the-project-board), the same on every board. In a project: run `apply.sh`; every item keeps its status. |
| 2.10 | The project board shows [what is being worked on](#4-from-problem-or-idea-to-release): the [assistantⓘ](docs/GLOSSARY.md#assistant "The AI program that works in the projects: Claude Code, which reads and changes files and runs commands when the owner asks.") sets an issue to **In progress** when the work on it starts. In a project: set it for the issues that are being worked on now. |

## 1. The docs say what the project does

The documentation is a [Zensicalⓘ](docs/GLOSSARY.md#zensical "The program that turns the Markdown files into the docs site.") (or MkDocs) site in `docs-site/docs`. It describes the project as it is now, checked against the code; plans have pages of their own.

- **Check every claim** against the code or a test before writing it. If you can't find it, don't write it.
- **One home per fact.** Each fact is explained in full on one page; other pages say it in a sentence and link there.
- **No plans in the guides.** No "currently", "coming soon" or "may be added later": plans go on the [roadmapⓘ](docs/GLOSSARY.md#roadmap "The page that says what is planned, per release.") or the ideas page.
- **A [strict buildⓘ](docs/GLOSSARY.md#build "Making the finished product out of the source files, such as a site out of Markdown files, or a Docker image.").** `zensical build --strict` in a copy without `docs-site/.cache`, which hides warnings.
- A project may write its own style guide (`project/style-guide.md`) on top of this.
- **[Directory URLsⓘ](docs/GLOSSARY.md#directory-url "A web address that ends in a slash, such as /user/installation/, instead of in .html.")**: `use_directory_urls` is left on, and `site_url` is the [GitHub Pagesⓘ](docs/GLOSSARY.md#github-pages "The service of GitHub that publishes the docs site on the internet.") address, so a page is at `…/user/installation/`.
- **Published on every [mergeⓘ](docs/GLOSSARY.md#merge "Adding the changes of a pull request to the main branch.")**: `docs.yml` builds the site strictly on every [pull requestⓘ](docs/GLOSSARY.md#pull-request "A proposal on GitHub to add the changes of a branch to the main branch, where they are checked and reviewed first."), and publishes it to GitHub Pages on a [pushⓘ](docs/GLOSSARY.md#push "Sending commits from your computer to GitHub.") to the [main branchⓘ](docs/GLOSSARY.md#main-branch "The branch with the approved code, called main or master. Releases are made from it."). The site may then describe what is not [releasedⓘ](docs/GLOSSARY.md#release "A numbered version for users, such as v1.2.0, with its own Docker image.") yet; the help in the app is what describes the version that runs.
- **The help in the app**: the [imageⓘ](docs/GLOSSARY.md#image "A package with an app and everything it needs to run, which others start with Docker.") carries the user guide alone (`docs-site/docs/user/`), not the project and developer pages, built strictly. It loads nothing from outside, so it works without internet, and says at the foot of each page which version it belongs to.
- **Tests on the docs** check at least: the navigation names every page and only pages that exist; every picture a page shows is there; the help loads nothing from outside; the version is at the foot of the help; every environment variable the app reads is described. A project adds [checksⓘ](docs/GLOSSARY.md#check "The result of an automatic test on a pull request, which GitHub shows as green (passed) or red (failed).") of its own.
- **Screenshots** in the user guide are made by a [scriptⓘ](docs/GLOSSARY.md#script "A small program that does a fixed series of steps, such as apply.sh.") from the app with demo data, not by hand, so they can be made again when a screen changes.

## 2. The project pages

Under `docs-site/docs/project/`:

| Page | Holds |
| ---- | ----- |
| `roadmap.md` | What comes next: [releasesⓘ](docs/GLOSSARY.md#release "A numbered version for users, such as v1.2.0, with its own Docker image.") with a theme, `{#vXYZ}` [anchorsⓘ](docs/GLOSSARY.md#anchor "The name of a place in a page, to which a link can lead, such as #v110.") on their headings, and what is ruled out on purpose. Each line links to its design and [issueⓘ](docs/GLOSSARY.md#issue "An entry on GitHub for one problem or one feature, with a number such as #10."): `… · [Design](features/<page>.md) · [#N](issue)`. ✅ marks a line on the [main branchⓘ](docs/GLOSSARY.md#main-branch "The branch with the approved code, called main or master. Releases are made from it."). The fixes for [known issuesⓘ](docs/GLOSSARY.md#known-issue "A problem that has been found and is not fixed yet, recorded on the known issues page and in an issue.") planned in a release are listed under it; the known issues without a release are listed under **Not planned yet** (`{#not-planned}`), after the releases, so every known issue is on this page. |
| `features/index.md` | The [functional designⓘ](docs/GLOSSARY.md#functional-design "The pages that describe what each feature does for the user, written before it is built."): how to read a feature, the statuses, and a table of features by release with their issues |
| `features/<feature>.md` | One feature, in the parts below |
| `known-issues.md` | Problems found and not fixed yet, in sections by area, as rows of *Issue · Risk · Impact · More*. **[Decisionⓘ](docs/GLOSSARY.md#decision "A choice that shapes the project, written down with its reason and a number such as D1.")** in the Issue column marks one that waits for the owner's choice. *More* links to the developer page that names it under its known gaps, and to its issue. A fixed issue leaves the page. |
| `decisions.md` | The choices that shape the project, as `D1`, `D2`…: **Decided**, **Why**, **Rules out**, and **Checked by** when a test [checksⓘ](docs/GLOSSARY.md#check "The result of an automatic test on a pull request, which GitHub shows as green (passed) or red (failed).") it. A change that clashes with one reconsiders it first. |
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

From `scripts/labels.json`: `bug`, `feature` and `decision`. `apply.sh` sets them, and renames `enhancement` to `feature`.

### Milestones

One per [releaseⓘ](docs/GLOSSARY.md#release "A numbered version for users, such as v1.2.0, with its own Docker image.") on the [roadmapⓘ](docs/GLOSSARY.md#roadmap "The page that says what is planned, per release."), a [hotfixⓘ](docs/GLOSSARY.md#hotfix "An extra release with only the fix for a serious problem in a released version, such as v1.0.1 after v1.0.0.") too, named `vX.Y.Z`, with the description `<Theme>. <docs site>/project/roadmap.html#vxyz` (or `roadmap/#vxyz` for a site with [directory URLsⓘ](docs/GLOSSARY.md#directory-url "A web address that ends in a slash, such as /user/installation/, instead of in .html.")).

### Issues

- **A feature** gets an [issueⓘ](docs/GLOSSARY.md#issue "An entry on GitHub for one problem or one feature, with a number such as #10.") labelled `feature`, with the release's [milestoneⓘ](docs/GLOSSARY.md#milestone "The list on GitHub of the issues that belong to one release, such as v1.1.0."). Its body: `**Design:** [<Feature>](<page>) · release [vX.Y.Z](<roadmap anchor>)`, a sentence that the page holds the design and the issue the work, then `## Why` and `## Done when` from the page. The page stays the design; the checklist is ticked in the issue.
- **A [known issueⓘ](docs/GLOSSARY.md#known-issue "A problem that has been found and is not fixed yet, recorded on the known issues page and in an issue.")** gets an issue labelled `bug`, plus `decision` when it waits for a choice. Its body: what goes wrong and its impact, `**Risk:** <level> · [Known issues](<page>#<section>)`, and `**Decision:** <the question>` where there is one. It is on the [project boardⓘ](docs/GLOSSARY.md#project-board "The page on GitHub that shows the issues of a project by their status, such as In progress or Done."), and gets the milestone the owner chooses (see [section 4](#4-from-problem-or-idea-to-release)).
- Links from GitHub to the docs use the site's real addresses, ending in `/` (see [directory URLs](#1-the-docs-say-what-the-project-does)).
- **[Issue formsⓘ](docs/GLOSSARY.md#issue-form "The form with questions that GitHub shows to someone who opens an issue.")**: each [repositoryⓘ](docs/GLOSSARY.md#repository "The folder with all files of a project and their whole history, on GitHub and as a copy on your computer.") has its own Bug and Feature forms, made from the ones in this repository: the same questions, with links to its own known issues, decisions, roadmap and [functional designⓘ](docs/GLOSSARY.md#functional-design "The pages that describe what each feature does for the user, written before it is built."), a list of its parts, where its version is shown, and `projects:` for its board. Its `config.yml` switches blank issues off and links to the private report of a [vulnerabilityⓘ](docs/GLOSSARY.md#vulnerability "A mistake in software that somebody can use to do harm.") and to the docs. The forms here cannot link to a project; the ones in the [template](template) do, and are the starting point.
- **The [pull request templateⓘ](docs/GLOSSARY.md#pull-request-template "The headings, such as What and Why, that GitHub fills in when you open a pull request.")** in this repository is used by every repository without its own. A repository has its own only for what is particular to it, such as browser tests or translations, and keeps the shared questions.
- **Security**: [private vulnerability reportingⓘ](docs/GLOSSARY.md#private-vulnerability-reporting "A setting on GitHub that lets anyone report a security problem to the owner without making it public.") is switched on, and `SECURITY.md` says which versions get fixes, how to report privately, what to expect, and what is in scope.

### Tasks

A feature that takes more than one [pull requestⓘ](docs/GLOSSARY.md#pull-request "A proposal on GitHub to add the changes of a branch to the main branch, where they are checked and reviewed first.") is split into tasks. One that fits in a single pull request is not.

- **A task** is a [sub-issueⓘ](docs/GLOSSARY.md#sub-issue "An issue that belongs to another issue, such as one task of a large feature.") of the feature's issue, with the issue type *Task* and no [labelⓘ](docs/GLOSSARY.md#label "A word attached to an issue that says what kind it is: bug, feature or decision."). Its body: `Part of #N · **Design:** [<Feature>](<page>)`, what the part is and why it is one by itself, `**After:** #N` when another task has to be done first, and a `## Done when` of its own.
- **It is one pull request**, which leaves the [main branchⓘ](docs/GLOSSARY.md#main-branch "The branch with the approved code, called main or master. Releases are made from it.") in a state that could be released: what is not there yet does not show as broken.
- **It has the milestone of the feature**, and is on the project board.
- **It is only on GitHub.** The roadmap and the design page are about the whole feature.

### The repository

- **[Merge commitsⓘ](docs/GLOSSARY.md#merge-commit "The commit that a merge adds, which joins the branch to the main branch and keeps its separate commits.") only**: no [squash or rebase mergingⓘ](docs/GLOSSARY.md#squash-or-rebase "Two other ways to merge, which rewrite the commits of a branch. These projects do not use them."), so each [commitⓘ](docs/GLOSSARY.md#commit "A saved set of changes in a repository, with a message that says what they are.") of a pull request stays on the main branch as it was reviewed. A [branchⓘ](docs/GLOSSARY.md#branch "A separate line of work in a repository, in which changes are made without touching the approved code.") is deleted when its pull request is [mergedⓘ](docs/GLOSSARY.md#merge "Adding the changes of a pull request to the main branch."); a pull request built on it then moves to the main branch by itself.
- **No unused branches**: a branch goes once its pull request is merged, on GitHub and in the local [cloneⓘ](docs/GLOSSARY.md#clone "A copy of a repository on your own computer, or making one."). What stays is the main branch, the branches a [workflowⓘ](docs/GLOSSARY.md#workflow "A file with work that GitHub does by itself at a set moment, such as running the tests on every pull request.") or [GitHub Pagesⓘ](docs/GLOSSARY.md#github-pages "The service of GitHub that publishes the docs site on the internet.") uses (such as `test`), and branches with work that is not merged; the repository's `CLAUDE.md` names the ones that stay.
- **A [rulesetⓘ](docs/GLOSSARY.md#ruleset "Settings on GitHub that protect a branch, such as: no merge while a check is red.") on the main branch** (the default branch, `~DEFAULT_BRANCH`), allowing merge commits only: it cannot be deleted or [force-pushedⓘ](docs/GLOSSARY.md#force-push "A push that overwrites what is on GitHub, so that commits can get lost. It is not allowed in these projects."), a change comes only through a pull request, and every check that runs on a pull request is required, by its [jobⓘ](docs/GLOSSARY.md#job "A part of a workflow that runs by itself and gives one check.") name, together with the results of [code scanningⓘ](docs/GLOSSARY.md#code-scanning "The part of GitHub that shows what CodeQL found."). A job name is unique across the workflows, so a [required checkⓘ](docs/GLOSSARY.md#check "The result of an automatic test on a pull request, which GitHub shows as green (passed) or red (failed).") names one job. A check that a pull request may skip reports success when skipped instead of not running, so it can be required.
- `apply.sh` sets the merge settings, private vulnerability reporting and the ruleset; the required checks are set by hand, as they differ per repository.

### Workflows

| Workflow | Runs on | Does |
| -------- | ------- | ---- |
| `tests.yml` | pull request; called by `docker-image.yml` | the [linterⓘ](docs/GLOSSARY.md#linter "A program that reads the code and reports mistakes and untidy parts without running it, here ruff.") and the tests |
| `security.yml` | pull request; Monday 06:00; by hand; called by `docker-image.yml` | the [packagesⓘ](docs/GLOSSARY.md#package "Ready-made code of others that an app uses, such as Flask.") that go into the [imageⓘ](docs/GLOSSARY.md#image "A package with an app and everything it needs to run, which others start with Docker."), with [Trivyⓘ](docs/GLOSSARY.md#trivy "A scanner that looks for known vulnerabilities in packages and Docker images."); libraries the pages load from a [CDNⓘ](docs/GLOSSARY.md#cdn "A service on the internet from which a page loads ready-made files, such as a script library."), where there are any; the workflows, with [zizmorⓘ](docs/GLOSSARY.md#zizmor "A scanner that looks for unsafe settings in workflows."); the history, with [gitleaksⓘ](docs/GLOSSARY.md#gitleaks "A scanner that looks for passwords and keys in all the commits of a repository."). The weekly run also scans the published `latest` |
| `codeql.yml` | pull request; [pushⓘ](docs/GLOSSARY.md#push "Sending commits from your computer to GitHub.") to the main branch; weekly | [CodeQLⓘ](docs/GLOSSARY.md#codeql "A scanner of GitHub that looks for unsafe code.") for the languages of the repository and for the workflows; on every pull request, documentation only too, as a matrix job skipped by a condition does not report the names of its checks |
| `image-scan.yml` | pull request | builds the image for [amd64ⓘ](docs/GLOSSARY.md#amd64-and-arm64 "The two kinds of processor an image is made for: amd64 in most PCs and servers, arm64 in a Raspberry Pi and newer Macs.") and scans it as the [Dockerⓘ](docs/GLOSSARY.md#docker "A program that runs an app from an image, separated from the rest of the computer.") workflow does, without publishing it |
| `docs.yml` | pull request; push to the main branch; by hand | builds the site and the help strictly; on the main branch, publishes the site |
| `docker-image.yml` | push to `test`; a [tagⓘ](docs/GLOSSARY.md#tag "A name for one fixed commit or image, such as v1.2.0, or latest for the newest image.") `vX.Y.Z`; Monday 04:00 | see [the images](#images) |

- A pull request that changes only documentation skips the tests and the image scan: in each of these workflows a job `changes` asks the [shared actionⓘ](docs/GLOSSARY.md#action "A ready-made step that a workflow uses, such as installing a tool.") `changed-paths`, and the skipped jobs report success. They would do so too when `changes` fails, so its check is required, under a name of its own in each workflow: `changes-tests` and `changes-image`.
- Every action is [pinnedⓘ](docs/GLOSSARY.md#pinned "Fixed to one exact version, so that nothing changes until somebody updates it.") to a commit, with its version in a comment; [Dependabotⓘ](docs/GLOSSARY.md#dependabot "A service of GitHub that opens pull requests with new versions of the packages, actions and base images a project uses.") updates the Python packages, the actions and the [base imagesⓘ](docs/GLOSSARY.md#base-image "The ready-made Docker image on which the image of an app is built, here one with Debian and Python.") weekly, [minor and patch updatesⓘ](docs/GLOSSARY.md#version-number "The three numbers of a version: in 2.5.1, major is 2, minor is 5 and patch is 1.") grouped.
- The workflow's default permission is `contents: read`; a job that needs more asks for it. A checkout sets `persist-credentials: false`. A value from outside the repository, such as a branch name, reaches a [scriptⓘ](docs/GLOSSARY.md#script "A small program that does a fixed series of steps, such as apply.sh.") through `env:`, never through `${{ }}` in the script.
- A tool the workflows install has its version pinned in one place: Trivy and gitleaks in their shared action, another tool, such as zizmor, in the workflow that uses it.

### Shared actions

What the workflows of the projects have in common is in [`actions/`](actions) of this repository. A project keeps no copy of its own.

| Action | Does | Inputs |
| ------ | ---- | ------ |
| `install-trivy` | Installs a fixed version of Trivy, checked against its [checksumⓘ](docs/GLOSSARY.md#checksum "A code calculated from a file, which shows whether a download is exactly the file that was published.") | `version`, to differ from the shared one |
| `install-gitleaks` | The same for gitleaks | `version`, as above |
| `changed-paths` | Says in its output `code` whether a pull request changes more than documentation. Any doubt gives `true` | `documentation`: the patterns that count as documentation, one per line. By default `docs-site/docs/*` and `docs-site/zensical.toml`; the Markdown files in the root always count |

- **Use one** as any other action, pinned to the commit of a version: `uses: mark-me/.github/actions/install-trivy@<commit> # v1.0.0`. Dependabot proposes a new version in each project.
- **Their version** is a tag `vX.Y.Z` on this repository, with a GitHub release that says what changed. It is one number for all of them, and not the version of this [playbookⓘ](docs/GLOSSARY.md#playbook "The rules for running the projects of mark-me, in PLAYBOOK.md."). A new `X` means that a project has to change something in its workflows; a new version of a tool is a new `Y`.

### Images

- Published to `ghcr.io/<owner>/<repo>` for a release tag, for the `test` branch, and in a weekly rebuild of the newest release; never for a merge to the main branch. A release tag is built only when its commit is on the main branch.
- **Tags**: a release `vX.Y.Z` gets `X.Y.Z` when it is pushed, and `X.Y`, `X` (from 1.0.0 on) and `latest` while it is the newest release of each; a patch for an older version moves only its own `X.Y`. The `test` branch gets `test`. A [pre-releaseⓘ](docs/GLOSSARY.md#pre-release "A version to try before the real release, such as v2.0.0-rc.1.") such as `v2.0.0-rc.1` gets only its own version.
- **The weekly rebuild** builds the newest release again with the security fixes of the base image of that day, and moves `X.Y`, `X` and `latest` to it; `X.Y.Z` stays the image it was released as. It runs on the main branch, so it writes the [build cacheⓘ](docs/GLOSSARY.md#build-cache "Saved parts of an earlier image, which make the next build quicker.") that pull requests and release tags can read.
- Built for amd64 and arm64 (`test` for amd64 only). Each platform's image is scanned before anything is published; a HIGH or CRITICAL vulnerability that has a fix stops it.

### The project board

One public project per repository, linked to it, named after the project, described as "Roadmap: features, known issues and releases", with a readme that links to the roadmap, the known issues and the [changelogⓘ](docs/GLOSSARY.md#changelog "The page that says, per release, what has changed for the user.") on the [docs siteⓘ](docs/GLOSSARY.md#docs-site "The website with the documentation of a project, made from its Markdown files.").

- **Status**: Backlog (grey), Ready (blue), In progress (yellow), In review (purple), Done (green).
- **Who sets it**: the [assistantⓘ](docs/GLOSSARY.md#assistant "The AI program that works in the projects: Claude Code, which reads and changes files and runs commands when the owner asks.") sets In progress when the work on an issue starts ([section 4](#4-from-problem-or-idea-to-release)), as no workflow of the board can. The workflows below set Backlog, In review and Done.
- **Views**: *Everything* (a table of all items), *Features* (a board, `label:feature`) and *Known issues* (a table, `label:bug`), each showing Title, Status, Labels, Milestone and Linked pull requests.
- **No other fields or views**: what a release holds is its milestone, and the order of work is the roadmap's.
- **Workflows**, switched on by hand in the board's **⋯ → Workflows** (the [APIⓘ](docs/GLOSSARY.md#api "The way in which a program, instead of a person on the website, uses a service such as GitHub.") can't): Item added to project → Backlog; Pull request linked to issue → In review; Item closed → Done; Pull request merged → Done; Auto-add to project with `repo:<owner>/<repo> is:issue`.
- Grouping a view by milestone, and sorting, are set by hand as well.

## 4. From problem or idea to release

How a problem gets its [milestoneⓘ](docs/GLOSSARY.md#milestone "The list on GitHub of the issues that belong to one release, such as v1.1.0."), the [releaseⓘ](docs/GLOSSARY.md#release "A numbered version for users, such as v1.2.0, with its own Docker image.") in which it is fixed:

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

The picture shows only how the [assistantⓘ](docs/GLOSSARY.md#assistant "The AI program that works in the projects: Claude Code, which reads and changes files and runs commands when the owner asks.") comes to its suggestion. The full rules:

- **A problem is found**, also in the middle of other work: a `bug` [issueⓘ](docs/GLOSSARY.md#issue "An entry on GitHub for one problem or one feature, with a number such as #10.") on the [project boardⓘ](docs/GLOSSARY.md#project-board "The page on GitHub that shows the issues of a project by their status, such as In progress or Done."), a row on `known-issues.md` and a line on the [roadmapⓘ](docs/GLOSSARY.md#roadmap "The page that says what is planned, per release."), in the same change, also when it waits for a [decisionⓘ](docs/GLOSSARY.md#decision "A choice that shapes the project, written down with its reason and a number such as D1."). It is never kept only in a private list.
- **Its milestone is chosen**: the owner is asked which milestone it gets, with a suggestion and the reason for it. Problems found together are asked about together. The suggestion is the first of these that fits:
    1. It is not in a released version, only on the [main branchⓘ](docs/GLOSSARY.md#main-branch "The branch with the approved code, called main or master. Releases are made from it."): the release that is being built.
    2. It is in a released version, and its risk is High, or it loses data, opens a [security holeⓘ](docs/GLOSSARY.md#vulnerability "A mistake in software that somebody can use to do harm.") or keeps the app from starting: [a hotfix](#a-hotfix).
    3. The fix waits for something outside the project, such as a new version of a [packageⓘ](docs/GLOSSARY.md#package "Ready-made code of others that an app uses, such as Flask."): no milestone yet.
    4. Anything else: the next planned release, or a later one whose theme it fits better.
- **It is planned**: the milestone on its issue, and its line on the roadmap under that release. Until the owner has chosen, or when the choice is no milestone yet, the line is under **Not planned yet**.
- **A feature is planned**: a [design pageⓘ](docs/GLOSSARY.md#functional-design "The pages that describe what each feature does for the user, written before it is built."), a `feature` issue with the milestone, and a line on the roadmap linking both. One that takes more than one [pull requestⓘ](docs/GLOSSARY.md#pull-request "A proposal on GitHub to add the changes of a branch to the main branch, where they are checked and reviewed first.") is split into [tasks](#tasks) when it is planned. An idea, or a direction for later, is not split yet: it has no design to split.
- **Work on it starts**: before the first change, the assistant sets the issue to **In progress** on the project board. For a task, the feature it belongs to is set too, and stays there until its last task is [mergedⓘ](docs/GLOSSARY.md#merge "Adding the changes of a pull request to the main branch."). When the work stops for longer, the issue goes back to **Ready**.
- **It is fixed or built**: one [branchⓘ](docs/GLOSSARY.md#branch "A separate line of work in a repository, in which changes are made without touching the approved code.") per fix or feature, from the main branch (a [hotfixⓘ](docs/GLOSSARY.md#hotfix "An extra release with only the fix for a serious problem in a released version, such as v1.0.1 after v1.0.0.") starts [from a release](#a-hotfix)). The pull request says `Closes #N`; it removes the [known issueⓘ](docs/GLOSSARY.md#known-issue "A problem that has been found and is not fixed yet, recorded on the known issues page and in an issue.")'s row and its known-gap line, ticks the roadmap line, updates the feature page's status, and adds the change to the [changelogⓘ](docs/GLOSSARY.md#changelog "The page that says, per release, what has changed for the user.") under Unreleased. The board moves the issue to Done when it is merged.
- **A feature with tasks is built** task by task, each on a branch of its own. Each pull request says `Closes` with the number of its task, and does what the line above says for its part: the tests, the docs, and the changelog when the user notices it. The feature page says **In progress** from the first one on. The last pull request closes the feature too, and only that one ticks the roadmap line and sets the feature page to **Done**.
- **A decision is made**: the choice goes in the issue; a lasting one goes on `decisions.md` too.

### A release

A release is made from the main branch, when every line of the release on the roadmap is ticked and its milestone has no open issue. An issue that is not done moves to another milestone first, and the owner chooses which.

1. **Review the code** that changed since the last release: [the review before a release](#the-review-before-a-release).
2. **Prepare it** on a branch `release/vX.Y.Z`, in one pull request that changes no behaviour:
    - `changelog.md`: what stands under **Unreleased** goes under the version, with its date. Check whether it needs **⚠️ Update notes**.
    - The feature pages of the release are **Released**, in `features/index.md` too.
    - `roadmap.md`: the section of the release goes away. Links to its [anchorⓘ](docs/GLOSSARY.md#anchor "The name of a place in a page, to which a link can lead, such as #v110.") go to the changelog.
    - The [version numberⓘ](docs/GLOSSARY.md#version-number "The three numbers of a version: in 2.5.1, major is 2, minor is 5 and patch is 1."), wherever the [repositoryⓘ](docs/GLOSSARY.md#repository "The folder with all files of a project and their whole history, on GitHub and as a copy on your computer.") keeps one, and what else its `CLAUDE.md` asks for, such as the data for an upgrade test.
3. **Run all the tests** on that branch. The [checksⓘ](docs/GLOSSARY.md#check "The result of an automatic test on a pull request, which GitHub shows as green (passed) or red (failed).") of the pull request skip the tests when only documentation changes, as it often does here.
4. **The owner merges it**, and says that it may be released.
5. **[Tagⓘ](docs/GLOSSARY.md#tag "A name for one fixed commit or image, such as v1.2.0, or latest for the newest image.") the [merge commitⓘ](docs/GLOSSARY.md#merge-commit "The commit that a merge adds, which joins the branch to the main branch and keeps its separate commits.")** with `vX.Y.Z` and [pushⓘ](docs/GLOSSARY.md#push "Sending commits from your computer to GitHub.") the tag. That runs every test again, builds and scans [the image](#images), and publishes it. When it fails, nothing is published: fix it on the main branch first.
6. **Finish it** when the [imageⓘ](docs/GLOSSARY.md#image "A package with an app and everything it needs to run, which others start with Docker.") is there: the GitHub release, with the text of the changelog, and the milestone is closed.

A released version is never changed. If something is wrong with it, a new version follows: the next release, or [a hotfix](#a-hotfix).

### The review before a release

Each pull request can look right by itself, while two of them solve the same thing in their own way. So the code is looked at as a whole before a release. It is no part of [a hotfix](#a-hotfix).

- **When**: when every line of the release is ticked, and before the branch `release/vX.Y.Z`, as that one changes no behaviour.
- **What**: the code that changed since the tag of the last release (`git diff <tag>...origin/<main branch>`, for the folder with the code), next to the code it resembles. Not all the code: that gives remarks nobody asked for.
- **Repetition** (*Don't repeat yourself*, DRY): a rule that is in more than one place. Code that only looks alike, and changes for other reasons, stays apart.
- **Work of another part** (*Separation of concerns*, SoC): the web part has a rule that belongs to the code below it, or that code knows about the web part. A route reads the request and gives the answer, and a [templateⓘ](docs/GLOSSARY.md#template "Files to start from, with names that are replaced by those of your own project.") only shows; what is decided or worked out is in a module that can be tested without them.
- **When a module is split**: when its parts change for different reasons, and the others then need to know less of it. Its length is a reason to look at it, never a reason to split it.
- **What is small and safe** goes in a pull request of its own that changes no behaviour. **What is larger** becomes an issue, and the owner chooses its milestone. Only a real fault holds up the release.
- **Where a mistake costs the most**, such as where the app removes or overwrites data, is in the repository's `CLAUDE.md`, with the tests to run after a change there. Change as little as possible there right before a release.

The owner hears what was found, also when that is nothing.

### A hotfix

A release with only the fix for a serious problem in a released version. Work on the main branch that is not released yet is not in it. The owner decides on it. It is made for the newest release; for an older one only when the owner asks.

1. **Plan it**: the next patch version, such as `v1.0.1` after `v1.0.0`, as a milestone and as a heading on the roadmap with the theme *Hotfix*.
2. **Branch from the release's tag**, not from the main branch: `git switch -c hotfix/v1.0.1 v1.0.0`. If the main branch has the fix already, bring its [commitsⓘ](docs/GLOSSARY.md#commit "A saved set of changes in a repository, with a message that says what they are.") over with `git cherry-pick -x`.
3. **Make the release commit**: the fix with its test, the version number, and a section for the version in the changelog, not under Unreleased. Nothing else. Run all the tests on this commit: the checks of the pull request test it merged with the main branch, not by itself.
4. **Bring it to the main branch**: merge the main branch into the hotfix branch, then remove the known issue's row and tick the roadmap line, in a commit after the release commit. Open the pull request, with `Closes #N`. The fix is then in the next release as well.
5. **Release it** once the pull request is merged: the tag goes on the release commit, not on the merge commit, which holds the unreleased work too. The merge has put the release commit on the main branch, so [its image](#images) is built. Then the GitHub release, and the milestone is closed.

## 5. Working with an AI assistant

These rules hold in every [repositoryⓘ](docs/GLOSSARY.md#repository "The folder with all files of a project and their whole history, on GitHub and as a copy on your computer."). The repository's own `CLAUDE.md` adds to them:

- The owner decides. Read `decisions.md` before a change; name a clash before building, and don't work around it.
- [Commitⓘ](docs/GLOSSARY.md#commit "A saved set of changes in a repository, with a message that says what they are."), [pushⓘ](docs/GLOSSARY.md#push "Sending commits from your computer to GitHub.") or open a [pull requestⓘ](docs/GLOSSARY.md#pull-request "A proposal on GitHub to add the changes of a branch to the main branch, where they are checked and reviewed first.") only when the owner asks. Never [mergeⓘ](docs/GLOSSARY.md#merge "Adding the changes of a pull request to the main branch."), never [force-pushⓘ](docs/GLOSSARY.md#force-push "A push that overwrites what is on GitHub, so that commits can get lost. It is not allowed in these projects.").
- Commit messages: each paragraph on one line, no Co-Authored-By trailer or other AI attribution. Pull requests: in English, following the [pull request templateⓘ](docs/GLOSSARY.md#pull-request-template "The headings, such as What and Why, that GitHub fills in when you open a pull request."), without a "Generated with" line.
- Code, docs, interface text and pull requests in English; replies to the owner in Dutch.
- A failing test is fixed, not retried until it passes.
- Clean up merged [branchesⓘ](docs/GLOSSARY.md#branch "A separate line of work in a repository, in which changes are made without touching the approved code."), without asking: at the start of new work, `git fetch --prune`, then `git branch -d` for each local branch whose branch on GitHub is gone. Never `-D`: a branch that `-d` refuses, or that has no pull request, is named to the owner, who decides. A branch checked out in another [worktreeⓘ](docs/GLOSSARY.md#worktree "A second folder on your computer with another branch of the same repository.") is left alone.
- Every problem noticed along the way is handled at once, as [section 4](#4-from-problem-or-idea-to-release) says: record it, then ask the owner for its [milestoneⓘ](docs/GLOSSARY.md#milestone "The list on GitHub of the issues that belong to one release, such as v1.1.0."), with a suggestion. Never choose the milestone or start a [hotfixⓘ](docs/GLOSSARY.md#hotfix "An extra release with only the fix for a serious problem in a released version, such as v1.0.1 after v1.0.0.") without that answer. The work in hand goes on meanwhile, unless the problem stands in its way.

## Applying the playbook to a repository

These are the steps in short. The guides have every step with its commands: [Starting a project](docs/NEW-PROJECT.md) for a new one, made from the [template](template), [Converting a repository](docs/EXISTING-PROJECT.md) for one that exists.

1. Run `scripts/apply.sh <owner>/<repo> "<Project title>"` from this [repositoryⓘ](docs/GLOSSARY.md#repository "The folder with all files of a project and their whole history, on GitHub and as a copy on your computer."). It sets the [labelsⓘ](docs/GLOSSARY.md#label "A word attached to an issue that says what kind it is: bug, feature or decision."), the [mergeⓘ](docs/GLOSSARY.md#merge "Adding the changes of a pull request to the main branch.") settings and [private vulnerability reportingⓘ](docs/GLOSSARY.md#private-vulnerability-reporting "A setting on GitHub that lets anyone report a security problem to the owner without making it public."), makes the [rulesetⓘ](docs/GLOSSARY.md#ruleset "Settings on GitHub that protect a branch, such as: no merge while a check is red.") on the [main branchⓘ](docs/GLOSSARY.md#main-branch "The branch with the approved code, called main or master. Releases are made from it.") if there is none, makes or updates [the boardⓘ](docs/GLOSSARY.md#project-board "The page on GitHub that shows the issues of a project by their status, such as In progress or Done.") (status, views, readme, link to the repository), and lists what it cannot do itself: the board's [workflowsⓘ](docs/GLOSSARY.md#workflow "A file with work that GitHub does by itself at a set moment, such as running the tests on every pull request.") that are still off, rules missing from the ruleset, and fields and views the [playbookⓘ](docs/GLOSSARY.md#playbook "The rules for running the projects of mark-me, in PLAYBOOK.md.") does not have. Running it again is safe.
2. Do by hand what it lists, and set the [required checksⓘ](docs/GLOSSARY.md#check "The result of an automatic test on a pull request, which GitHub shows as green (passed) or red (failed).") of the ruleset: every check that runs on a [pull requestⓘ](docs/GLOSSARY.md#pull-request "A proposal on GitHub to add the changes of a branch to the main branch, where they are checked and reviewed first.").
3. Bring the workflows in line with [Workflows](#workflows) and [the images](#images).
4. Add to the repository's `CLAUDE.md`: `Follows the playbook, version N: https://github.com/mark-me/.github/blob/main/PLAYBOOK.md`, with what is particular to the repository (its test commands, its docs pages).
5. Bring the docs in line with the version: the project pages above, the [feature pagesⓘ](docs/GLOSSARY.md#functional-design "The pages that describe what each feature does for the user, written before it is built."), the links to [issuesⓘ](docs/GLOSSARY.md#issue "An entry on GitHub for one problem or one feature, with a number such as #10."). The `playbook` [skillⓘ](docs/GLOSSARY.md#skill "A file with instructions that Claude Code reads by itself when a task calls for it.") does this with an [assistantⓘ](docs/GLOSSARY.md#assistant "The AI program that works in the projects: Claude Code, which reads and changes files and runs commands when the owner asks.").

**To see what differs**, run `python3 scripts/check_project.py <owner>/<repo>`, or without a name for all projects. It changes nothing. Run it before and after these steps, and in between when you like, such as before a [releaseⓘ](docs/GLOSSARY.md#release "A numbered version for users, such as v1.2.0, with its own Docker image."). It looks at what is on GitHub, and can't see whether a text is right.

A repository that follows an older version moves to the newest one by doing what the [version table](#versions) says for each version after its own.
