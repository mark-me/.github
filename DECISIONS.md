# Decisions

The choices that shape this repository, so that nobody has to have the same discussion twice. A change that clashes with one is not forbidden: it reconsiders the decision first, in the open. The choices of a project are in its own `decisions.md`.

| | In short |
| --- | --- |
| [D1](#d1) | It is for Mark's own projects |
| [D2](#d2) | It is for one kind of project: Python apps with Docker |
| [D3](#d3) | Projects may share workflows from here, pinned to a commit |
| [D4](#d4) | It takes its own medicine, in a small dose |
| [D5](#d5) | A new project starts from a template that works by itself |

<a id="d1"></a>

## D1. For Mark's own projects

**Decided** (2026-12-24): this repository serves the owner, the assistant and the contributors of his projects. Others may read it, but it is not made to be adopted.

**Why**: making the method fit other people's projects takes options, explanation and support, and gives these projects nothing.

**Rules out**: settings for other ways of working, support for organisations, and a docs site to present the method.

<a id="d2"></a>

## D2. Only Python apps with Docker

**Decided** (2026-12-24): the playbook is written for one kind of project, a Python app in a Docker image.

**Why**: the three projects that follow it are of that kind. Rules for one kind stay short and exact.

**Rules out**: profiles for other kinds of project, such as a library or a set of server configurations. A repository of another kind may borrow from the playbook, but does not say that it follows it. This repository is the one exception ([D4](#d4)).

<a id="d3"></a>

## D3. Projects may depend on this repository for their workflows

**Decided** (2026-12-24): what the workflows of the projects have in common may live here, once, for the projects to use. A project pins it to a commit, with its version in a comment, as it does with every action. The shared actions have one version together, a tag `vX.Y.Z` that is not the playbook's. What differs per project stays in the project.

**Why**: each project has a copy of its own now, and an improvement to one does not reach the others. On 2026-12-24 only Mnemosynce's `install-trivy` retried a failed download, and only Mixtape Society's `changed-paths` noticed a file that was moved into the docs from the code. A new version of Trivy or zizmor took three pull requests.

**Accepted**: a mistake here can break the checks of every project. The pin keeps that to the project that moves to the new version, where its pull request shows it.

**Rules out**: a project that uses the main branch of this repository, without a pin.

<a id="d4"></a>

## D4. This repository takes its own medicine, in a small dose

**Decided** (2026-12-24): it follows its own playbook, in a light form. The parts that fit a repository without an app apply here too.

| Applies | Does not apply |
| ------- | -------------- |
| Labels, merge settings, the ruleset, the project board | The docs site and the help in the app |
| Decisions, roadmap, and an issue for every problem and every line on the roadmap | Design pages, and a page of known issues: a problem is an issue and a line on the roadmap |
| Branches, commits, pull requests, language, and how an assistant works | Milestones, releases and hotfixes: the playbook has a version of its own |
| Checks on pull requests, for what is here: the script, the workflows and the links | The checks of an app, its image and its packages |
| | A changelog: the version table in the playbook says what changed |

**Why**: a rule that does not work is noticed first by who has to follow it, and the projects are not asked for what this repository doesn't do itself.

**Rules out**: bending the playbook to fit this repository. It is written for the projects ([D2](#d2)); what differs here is in the table above.

<a id="d5"></a>

## D5. A new project starts from a template that works by itself

**Decided** (2026-12-24): [`template/`](template) is a small app that runs, with its tests, docs, image and workflows. `new_project.py` copies it and changes the names, and nothing else. No other project is needed to start one.

**Why**: starting from a copy of Sleeve & Shelf meant finding everything that was about records and taking it out, by hand. A template that is itself a project can be tested: every pull request here makes a project from it, and runs, builds and scans that.

**Accepted**: an improvement to the workflows of a project does not reach the template by itself. Whoever makes one that fits every project brings it here too. Dependabot keeps the versions up to date.

**Rules out**: options and questions in the script, and parts of an app that not every project needs.
