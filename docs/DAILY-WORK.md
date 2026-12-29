# Daily work

How to report a bug, plan a feature, have something built and make a [releaseⓘ](GLOSSARY.md#release "A numbered version for users, such as v1.2.0, with its own Docker image."), in a project that follows the [playbook](../PLAYBOOK.md). For each it says what you ask [Claudeⓘ](GLOSSARY.md#assistant "The AI program that works in the projects: Claude Code, which reads and changes files and runs commands when the owner asks."), what Claude does, and what you do. The exact rules are in [From problem or idea to release](../PLAYBOOK.md#4-from-problem-or-idea-to-release).

New on this computer? First [set it up](SETUP-COMPUTER.md). Does the [repositoryⓘ](GLOSSARY.md#repository "The folder with all files of a project and their whole history, on GitHub and as a copy on your computer.") not follow the [playbookⓘ](GLOSSARY.md#playbook "The rules for running the projects of mark-me, in PLAYBOOK.md.") yet? Then [convert it](EXISTING-PROJECT.md).

## 🔁 From question to merge

```mermaid
flowchart LR
    A["🧑 You ask"] --> B["🤖 Claude builds<br/>on a branch"] --> C["🧑 You say yes"] --> D["🤖 Pull request,<br/>with green checks"] --> E["🧑 You merge"] --> F["🤖 Cleans up"]
```

Claude asks first before it [commitsⓘ](GLOSSARY.md#commit "A saved set of changes in a repository, with a message that says what they are."), [pushesⓘ](GLOSSARY.md#push "Sending commits from your computer to GitHub.") or opens a [pull requestⓘ](GLOSSARY.md#pull-request "A proposal on GitHub to add the changes of a branch to the main branch, where they are checked and reviewed first."). It never [mergesⓘ](GLOSSARY.md#merge "Adding the changes of a pull request to the main branch.").

## 💬 What you can ask

| You want to… | Say something like | Claude does | You do |
| ------------ | ------------------ | ----------- | ------ |
| report a problem | "The logo is missing from the QR codes" | Records it: an [issueⓘ](GLOSSARY.md#issue "An entry on GitHub for one problem or one feature, with a number such as #10."), the [known issuesⓘ](GLOSSARY.md#known-issue "A problem that has been found and is not fixed yet, recorded on the known issues page and in an issue.") page and the [roadmapⓘ](GLOSSARY.md#roadmap "The page that says what is planned, per release."). Suggests a [milestoneⓘ](GLOSSARY.md#milestone "The list on GitHub of the issues that belong to one release, such as v1.1.0.") | Choose the milestone |
| plan a feature | "I want to copy a mixtape" | Writes the [design pageⓘ](GLOSSARY.md#functional-design "The pages that describe what each feature does for the user, written before it is built."), the issue and the line on the roadmap. Splits a large feature into tasks, each one pull request | Answer its open questions, choose the release |
| have something built or fixed | "Build #445" | Works on a [branchⓘ](GLOSSARY.md#branch "A separate line of work in a repository, in which changes are made without touching the approved code."), with tests, docs and the [changelogⓘ](GLOSSARY.md#changelog "The page that says, per release, what has changed for the user."), and opens the pull request | Try it, review it, merge it |
| make a release | "Prepare v1.1.0" | [Reviews the code](../PLAYBOOK.md#the-review-before-a-release) that changed since the last release and says what it found. Then prepares [a release](../PLAYBOOK.md#a-release) in a pull request. After your merge: the [tagⓘ](GLOSSARY.md#tag "A name for one fixed commit or image, such as v1.2.0, or latest for the newest image."), the GitHub release, and closing the milestone | Merge, and say that it may be released |
| fix a serious bug in a released version now | "This can't wait for v1.1.0" | Makes [a hotfix](../PLAYBOOK.md#a-hotfix): an extra release, such as v1.0.1, with only that fix | Decide that it is needed, and merge |
| know where things stand | "What is left for v1.1.0?" | Looks at the milestone, [the boardⓘ](GLOSSARY.md#project-board "The page on GitHub that shows the issues of a project by their status, such as In progress or Done.") and the open pull requests | |
| know whether the projects still follow the playbook | "Check the projects against the playbook" | Runs a [scriptⓘ](GLOSSARY.md#script "A small program that does a fixed series of steps, such as apply.sh.") that changes nothing, and tells you what differs | Say what to fix |

## 📬 What happens without you asking

- **Every Monday, [Dependabotⓘ](GLOSSARY.md#dependabot "A service of GitHub that opens pull requests with new versions of the packages, actions and base images a project uses.")** (a GitHub service) opens pull requests that update the [packagesⓘ](GLOSSARY.md#package "Ready-made code of others that an app uses, such as Flask.") the project uses. Merge them when the [checksⓘ](GLOSSARY.md#check "The result of an automatic test on a pull request, which GitHub shows as green (passed) or red (failed).") are green. For a new [major versionⓘ](GLOSSARY.md#version-number "The three numbers of a version: in 2.5.1, major is 2, minor is 5 and patch is 1."), such as 2.x to 3.0, read first what changed: it can break something.
- **Every Monday, the published [Docker imageⓘ](GLOSSARY.md#image "A package with an app and everything it needs to run, which others start with Docker.") is renewed and scanned.** The newest release is built again with the latest security fixes of Debian, and the image is checked for known [vulnerabilitiesⓘ](GLOSSARY.md#vulnerability "A mistake in software that somebody can use to do harm."). When one of these fails, GitHub sends an email; ask Claude to look at it.
- **The project board** moves an issue to *In review* when a pull request is linked to it, and to *Done* when that is merged. Claude sets it to *In progress* when it starts on it.

## 🆙 Moving to a new version of the playbook

The playbook changes now and then. A project keeps following its old version until you decide to update it. Its `CLAUDE.md` says which version that is, and the [version table](../PLAYBOOK.md#versions) says what each newer version asks of a project. Ask:

> Update this repository to the newest version of the playbook.
