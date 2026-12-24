# Decisions

The choices that shape this [repositoryⓘ](GLOSSARY.md#repository "The folder with all files of a project and their whole history, on GitHub and as a copy on your computer."), with the reason for each. A change that goes against a [decisionⓘ](GLOSSARY.md#decision "A choice that shapes the project, written down with its reason and a number such as D1.") is possible, but then the owner reconsiders that decision first. The choices of a project are in its own `decisions.md`.

| | In short |
| --- | --- |
| [D1](#d1) | It is for Mark's own projects |
| [D2](#d2) | It is for one kind of project: Python apps with [Dockerⓘ](GLOSSARY.md#docker "A program that runs an app from an image, separated from the rest of the computer.") |
| [D3](#d3) | Projects may use shared parts of [workflowsⓘ](GLOSSARY.md#workflow "A file with work that GitHub does by itself at a set moment, such as running the tests on every pull request.") from here, each at a fixed version |
| [D4](#d4) | It follows its own [playbookⓘ](GLOSSARY.md#playbook "The rules for running the projects of mark-me, in PLAYBOOK.md."), except for the parts about an app |
| [D5](#d5) | A new project starts from a [templateⓘ](GLOSSARY.md#template "Files to start from, with names that are replaced by those of your own project.") that works by itself |

<a id="d1"></a>

## D1. For Mark's own projects

**Decided** (2026-12-24): this repository serves the owner, the [assistantⓘ](GLOSSARY.md#assistant "The AI program that works in the projects: Claude Code, which reads and changes files and runs commands when the owner asks.") and the contributors of his projects. Others may read it, but it is not made to be adopted.

**Why**: making the method fit other people's projects takes options, explanation and support, and gives these projects nothing.

**Rules out**: settings for other ways of working, support for organisations, and a [docs siteⓘ](GLOSSARY.md#docs-site "The website with the documentation of a project, made from its Markdown files.") to present the method.

<a id="d2"></a>

## D2. Only Python apps with Docker

**Decided** (2026-12-24): the playbook is written for one kind of project, a Python app in a [Docker imageⓘ](GLOSSARY.md#image "A package with an app and everything it needs to run, which others start with Docker.").

**Why**: the three projects that follow it are of that kind. Rules for one kind stay short and exact.

**Rules out**: profiles for other kinds of project, such as a library or a set of server configurations. A repository of another kind may borrow from the playbook, but does not say that it follows it. This repository is the one exception ([D4](#d4)).

<a id="d3"></a>

## D3. Projects may use shared parts of workflows from this repository

**Decided** (2026-12-24): steps that the workflows of several projects need may be kept here once, for all of them to use. A project [pinsⓘ](GLOSSARY.md#pinned "Fixed to one exact version, so that nothing changes until somebody updates it.") it to a [commitⓘ](GLOSSARY.md#commit "A saved set of changes in a repository, with a message that says what they are."): it names the exact version it uses, so a change here reaches the project only when it updates. The version is in a comment beside it, as with every [actionⓘ](GLOSSARY.md#action "A ready-made step that a workflow uses, such as installing a tool."). The shared actions have one version together, a [tagⓘ](GLOSSARY.md#tag "A name for one fixed commit or image, such as v1.2.0, or latest for the newest image.") `vX.Y.Z` that is not the playbook's. What differs per project stays in the project.

**Why**: each project has a copy of its own now, and an improvement to one does not reach the others. On 2026-12-24 only Mnemosynce's `install-trivy` retried a failed download, and only Mixtape Society's `changed-paths` noticed a file that was moved into the docs from the code. A new version of [Trivyⓘ](GLOSSARY.md#trivy "A scanner that looks for known vulnerabilities in packages and Docker images.") or [zizmorⓘ](GLOSSARY.md#zizmor "A scanner that looks for unsafe settings in workflows.") took three [pull requestsⓘ](GLOSSARY.md#pull-request "A proposal on GitHub to add the changes of a branch to the main branch, where they are checked and reviewed first.").

**Accepted**: a mistake here can break the [checksⓘ](GLOSSARY.md#check "The result of an automatic test on a pull request, which GitHub shows as green (passed) or red (failed).") of every project. The pin keeps that to the project that moves to the new version, where its pull request shows it.

**Rules out**: a project that uses the [main branchⓘ](GLOSSARY.md#main-branch "The branch with the approved code, called main or master. Releases are made from it.") of this repository, without a pin.

<a id="d4"></a>

## D4. This repository follows its own playbook, except for the parts about an app

**Decided** (2026-12-24): the rules of the playbook apply here too, where they fit a repository without an app. This is called the light form.

| Applies | Does not apply |
| ------- | -------------- |
| [Labelsⓘ](GLOSSARY.md#label "A word attached to an issue that says what kind it is: bug, feature or decision."), [mergeⓘ](GLOSSARY.md#merge "Adding the changes of a pull request to the main branch.") settings, the [rulesetⓘ](GLOSSARY.md#ruleset "Settings on GitHub that protect a branch, such as: no merge while a check is red."), the [project boardⓘ](GLOSSARY.md#project-board "The page on GitHub that shows the issues of a project by their status, such as In progress or Done.") | The docs site and the help in the app |
| Decisions, [roadmapⓘ](GLOSSARY.md#roadmap "The page that says what is planned, per release."), and an [issueⓘ](GLOSSARY.md#issue "An entry on GitHub for one problem or one feature, with a number such as #10.") for every problem and every line on the roadmap | [Design pagesⓘ](GLOSSARY.md#functional-design "The pages that describe what each feature does for the user, written before it is built."), and a page of [known issuesⓘ](GLOSSARY.md#known-issue "A problem that has been found and is not fixed yet, recorded on the known issues page and in an issue."): a problem is an issue and a line on the roadmap |
| [Branchesⓘ](GLOSSARY.md#branch "A separate line of work in a repository, in which changes are made without touching the approved code."), commits, pull requests, language, and how an assistant works | [Milestonesⓘ](GLOSSARY.md#milestone "The list on GitHub of the issues that belong to one release, such as v1.1.0."), [releasesⓘ](GLOSSARY.md#release "A numbered version for users, such as v1.2.0, with its own Docker image.") and [hotfixesⓘ](GLOSSARY.md#hotfix "An extra release with only the fix for a serious problem in a released version, such as v1.0.1 after v1.0.0."): the playbook has a version of its own |
| Checks on pull requests, for what is here: the [scriptⓘ](GLOSSARY.md#script "A small program that does a fixed series of steps, such as apply.sh."), the workflows and the links | The checks of an app, its image and its [packagesⓘ](GLOSSARY.md#package "Ready-made code of others that an app uses, such as Flask.") |
| | A [changelogⓘ](GLOSSARY.md#changelog "The page that says, per release, what has changed for the user."): the version table in the playbook says what changed |

**Why**: by following the rules here, we notice when one does not work.

**Rules out**: changing the playbook to fit this repository. It is written for the projects ([D2](#d2)); what differs here is in the table above.

<a id="d5"></a>

## D5. A new project starts from a template that works by itself

**Decided** (2026-12-24): [`template/`](../template) is a small app that runs, with its tests, docs, image and workflows. `new_project.py` copies it and changes the names, and nothing else. No other project is needed to start one.

**Why**: starting from a copy of Sleeve & Shelf meant finding everything that was about records and taking it out, by hand. A template that is itself a project can be tested: every pull request here makes a project from it, and runs, builds and scans that.

**Accepted**: an improvement to the workflows of a project does not reach the template by itself. Whoever makes one that fits every project brings it here too. [Dependabotⓘ](GLOSSARY.md#dependabot "A service of GitHub that opens pull requests with new versions of the packages, actions and base images a project uses.") keeps the versions up to date.

**Rules out**: options and questions in the script, and parts of an app that not every project needs.
