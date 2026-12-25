# Glossary

What the terms in this repository mean. Some look like ordinary words but have a meaning of their own here. These are the easiest to misread: [action](#action), [check](#check), [decision](#decision), [GitHub Pages](#github-pages), [image](#image), [issue](#issue), [milestone](#milestone), [release](#release), [skill](#skill), [workflow](#workflow), [workflow of the board](#workflow-of-the-board).

On the other pages a term is marked with ⓘ. Point at it to see what it means, or click it to come here.

<!-- For scripts/glossary.py: the comment under a heading has the forms of the term it looks for, and the line after it is the definition that shows when you point at the term. After a change, run the script. -->

## Action

<!-- shared actions|shared action|actions|action -->
A ready-made step that a workflow uses, such as installing a tool.

**Easily misread:** not just anything that is done. The *shared actions* are the ones in [`actions/`](../actions), which all projects use.

## amd64 and arm64

<!-- amd64 and arm64|amd64|arm64 -->
The two kinds of processor an image is made for: amd64 in most PCs and servers, arm64 in a Raspberry Pi and newer Macs.

## Anchor

<!-- anchors|anchor -->
The name of a place in a page, to which a link can lead, such as #v110.

## API

<!-- API -->
The way in which a program, instead of a person on the website, uses a service such as GitHub.

## Assistant

<!-- AI assistant|assistant|Claude Code|Claude -->
The AI program that works in the projects: Claude Code, which reads and changes files and runs commands when the owner asks.

## Base image

<!-- base images|base image -->
The ready-made Docker image on which the image of an app is built, here one with Debian and Python.

## Branch

<!-- branches|branch -->
A separate line of work in a repository, in which changes are made without touching the approved code.

See also [main branch](#main-branch).

## Build

<!-- strict build -->
Making the finished product out of the source files, such as a site out of Markdown files, or a Docker image.

A *strict* build stops at every warning, such as a link that leads nowhere.

## Build cache

<!-- build cache -->
Saved parts of an earlier image, which make the next build quicker.

## CDN

<!-- CDN -->
A service on the internet from which a page loads ready-made files, such as a script library.

## Changelog

<!-- changelog -->
The page that says, per release, what has changed for the user.

## Check

<!-- required checks|required check|checks -->
The result of an automatic test on a pull request, which GitHub shows as green (passed) or red (failed).

**Easily misread:** not somebody looking at it. A *required* check has to be green before the pull request can be merged.

## Checksum

<!-- checksum -->
A code calculated from a file, which shows whether a download is exactly the file that was published.

## Cherry-pick

<!-- cherry-pick -->
Copying one commit from one branch to another.

## Clone

<!-- clone -->
A copy of a repository on your own computer, or making one.

## Code scanning

<!-- code scanning results|code scanning -->
The part of GitHub that shows what CodeQL found.

## CodeQL

<!-- CodeQL -->
A scanner of GitHub that looks for unsafe code.

See also [code scanning](#code-scanning).

## Commit

<!-- commits|commit -->
A saved set of changes in a repository, with a message that says what they are.

Every commit has a code of its own, such as `f4bb3b5`, which always means exactly that version of the files.

## Decision

<!-- decisions.md|decision -->
A choice that shapes the project, written down with its reason and a number such as D1.

**Easily misread:** only the choices that are recorded on the decisions page, or a label for an issue that waits for one.

## Dependabot

<!-- Dependabot -->
A service of GitHub that opens pull requests with new versions of the packages, actions and base images a project uses.

## Directory URL

<!-- directory URLs|directory URL -->
A web address that ends in a slash, such as /user/installation/, instead of in .html.

## Docker

<!-- Docker Compose|Docker -->
A program that runs an app from an image, separated from the rest of the computer.

*Docker Compose* does the same from a file with the settings.

## Docs site

<!-- docs site -->
The website with the documentation of a project, made from its Markdown files.

## Force-push

<!-- force-pushed|force-push -->
A push that overwrites what is on GitHub, so that commits can get lost. It is not allowed in these projects.

## Functional design

<!-- functional design|design pages|design page|feature pages|feature page -->
The pages that describe what each feature does for the user, written before it is built.

## GitHub CLI

<!-- GitHub CLI -->
The program `gh`, with which you use GitHub from the command line.

## GitHub Pages

<!-- GitHub Pages -->
The service of GitHub that publishes the docs site on the internet.

**Easily misread:** not the pages of github.com itself.

## gitleaks

<!-- gitleaks -->
A scanner that looks for passwords and keys in all the commits of a repository.

## Hotfix

<!-- hotfixes|hotfix -->
An extra release with only the fix for a serious problem in a released version, such as v1.0.1 after v1.0.0.

## Image

<!-- Docker images|Docker image|images|image -->
A package with an app and everything it needs to run, which others start with Docker.

**Easily misread:** not a picture. The docs say *picture* or *screenshot* for those.

## Issue

<!-- issues|issue -->
An entry on GitHub for one problem or one feature, with a number such as #10.

**Easily misread:** not always a problem. A planned feature has an issue too.

## Issue form

<!-- issue forms|issue form -->
The form with questions that GitHub shows to someone who opens an issue.

## Job

<!-- jobs|job -->
A part of a workflow that runs by itself and gives one check.

## Known issue

<!-- known issues|known issue -->
A problem that has been found and is not fixed yet, recorded on the known issues page and in an issue.

## Label

<!-- labels|label -->
A word attached to an issue that says what kind it is: bug, feature or decision.

## Linter

<!-- linter -->
A program that reads the code and reports mistakes and untidy parts without running it, here ruff.

## Main branch

<!-- main branch -->
The branch with the approved code, called main or master. Releases are made from it.

## Merge

<!-- merges|merged|merge -->
Adding the changes of a pull request to the main branch.

Only the owner does this.

## Merge commit

<!-- merge commits|merge commit -->
The commit that a merge adds, which joins the branch to the main branch and keeps its separate commits.

## Milestone

<!-- milestones|milestone -->
The list on GitHub of the issues that belong to one release, such as v1.1.0.

**Easily misread:** not an important moment in the project.

## Package

<!-- packages|package -->
Ready-made code of others that an app uses, such as Flask.

GitHub also calls a published Docker image a package, as in **Package settings**.

## Pinned

<!-- pinned|pins -->
Fixed to one exact version, so that nothing changes until somebody updates it.

## Playbook

<!-- playbook -->
The rules for running the projects of mark-me, in PLAYBOOK.md.

## Pre-release

<!-- pre-release -->
A version to try before the real release, such as v2.0.0-rc.1.

## Private vulnerability reporting

<!-- private vulnerability reporting -->
A setting on GitHub that lets anyone report a security problem to the owner without making it public.

## Project board

<!-- project boards|project board|the board -->
The page on GitHub that shows the issues of a project by their status, such as In progress or Done.

GitHub itself calls it a *project*.

## Pull request

<!-- pull requests|pull request -->
A proposal on GitHub to add the changes of a branch to the main branch, where they are checked and reviewed first.

## Pull request template

<!-- pull request template -->
The headings, such as What and Why, that GitHub fills in when you open a pull request.

## Push

<!-- pushes|pushed|push -->
Sending commits from your computer to GitHub.

A *force-push* overwrites what is there, and is not allowed in these projects.

## Release

<!-- releases|released|release -->
A numbered version for users, such as v1.2.0, with its own Docker image.

**Easily misread:** code on the main branch is not released yet. A *GitHub release* is the page on GitHub that announces it.

## Repository

<!-- repositories|repository -->
The folder with all files of a project and their whole history, on GitHub and as a copy on your computer.

## Roadmap

<!-- roadmap -->
The page that says what is planned, per release.

## Ruleset

<!-- rulesets|ruleset -->
Settings on GitHub that protect a branch, such as: no merge while a check is red.

## Script

<!-- scripts|script -->
A small program that does a fixed series of steps, such as apply.sh.

## Skill

<!-- skills|skill -->
A file with instructions that Claude Code reads by itself when a task calls for it.

**Easily misread:** not what somebody is good at. The skill in this repository, [`skills/playbook`](../skills/playbook/SKILL.md), tells Claude Code where the playbook is and when to use it.

## Squash or rebase

<!-- squash or rebase merging|squash or rebase -->
Two other ways to merge, which rewrite the commits of a branch. These projects do not use them.

## Sub-issue

<!-- sub-issues|sub-issue -->
An issue that belongs to another issue, such as one task of a large feature.

GitHub shows on the main issue how many of its sub-issues are done.

## Tag

<!-- tags|tag -->
A name for one fixed commit or image, such as v1.2.0, or latest for the newest image.

A tag in Git stays where it is. A tag of an image, such as `latest`, can move to a newer image.

## Template

<!-- templates|template -->
Files to start from, with names that are replaced by those of your own project.

Here it is the small app in [`template/`](../template). The [pull request template](#pull-request-template) is something else.

## Trivy

<!-- Trivy -->
A scanner that looks for known vulnerabilities in packages and Docker images.

## uv

<!-- uv -->
The program that installs Python, and the packages of a project.

## Version number

<!-- version number|major version|minor and patch updates|minor and patch|patch version -->
The three numbers of a version: in 2.5.1, major is 2, minor is 5 and patch is 1.

A new major version can break something, a minor one adds something, and a patch only fixes something.

## Vulnerability

<!-- vulnerabilities|vulnerability|security hole -->
A mistake in software that somebody can use to do harm.

A *known* vulnerability is on a public list, with a level such as HIGH or CRITICAL.

## Workflow

<!-- workflows|workflow -->
A file with work that GitHub does by itself at a set moment, such as running the tests on every pull request.

**Easily misread:** not the way people work. The project board has something else with this name, see [workflow of the board](#workflow-of-the-board).

## Workflow of the board

<!-- workflows of the board|board's workflows -->
A small rule of the project board that moves issues by itself, such as: a closed issue goes to Done.

**Easily misread:** not a [workflow](#workflow) in `.github/workflows/`. You switch these on by hand, under **⋯ → Workflows** on the board.

## Worktree

<!-- worktrees|worktree -->
A second folder on your computer with another branch of the same repository.

## Zensical

<!-- Zensical -->
The program that turns the Markdown files into the docs site.

## zizmor

<!-- zizmor -->
A scanner that looks for unsafe settings in workflows.
