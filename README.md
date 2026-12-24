# mark-me/.github

This [repositoryⓘ](docs/GLOSSARY.md#repository "The folder with all files of a project and their whole history, on GitHub and as a copy on your computer.") holds what Mark's app projects share:

- **The [playbookⓘ](docs/GLOSSARY.md#playbook "The rules for running the projects of mark-me, in PLAYBOOK.md.")**: the rules for running a project. For example: where a bug is recorded, when a feature is done, and how a [releaseⓘ](docs/GLOSSARY.md#release "A numbered version for users, such as v1.2.0, with its own Docker image.") is made.
- **[Scriptsⓘ](docs/GLOSSARY.md#script "A small program that does a fixed series of steps, such as apply.sh.") and files that apply those rules**: a script that sets up a repository on GitHub, a [templateⓘ](docs/GLOSSARY.md#template "Files to start from, with names that are replaced by those of your own project.") for a new project, [issue formsⓘ](docs/GLOSSARY.md#issue-form "The form with questions that GitHub shows to someone who opens an issue."), and shared parts of the [workflowsⓘ](docs/GLOSSARY.md#workflow "A file with work that GitHub does by itself at a set moment, such as running the tests on every pull request.").

Three apps use it now: Mixtape Society, Mnemosynce and Sleeve & Shelf.

```mermaid
flowchart LR
    P["📖 The playbook<br/>how a project is run"] --> tools --> apps
    subgraph tools ["Scripts and files that apply it"]
        direction LR
        A["🔧 apply.sh sets up GitHub"]
        T["🌱 a template for a new project"]
        F["📋 forms for issues and pull requests"]
        S["🤖 a skill: instructions for Claude Code"]
    end
    subgraph apps ["The apps"]
        direction LR
        M["📼 Mixtape Society"]
        N["💾 Mnemosynce"]
        L["💿 Sleeve & Shelf"]
    end
```

## 🧭 Which page do you need?

A word with ⓘ is a term with a fixed meaning. Point at it to see what it means, or click it for more.

| You want to… | Go to |
| ------------ | ----- |
| look up a rule | [The playbook](PLAYBOOK.md) |
| know what a term means | [Glossary](docs/GLOSSARY.md) |
| prepare a new computer (once per computer) | [Setting up a computer](docs/SETUP-COMPUTER.md) |
| start a new project (once per project) | [Starting a project](docs/NEW-PROJECT.md) |
| make an existing repository follow the playbook (once per repository) | [Converting a repository](docs/EXISTING-PROJECT.md) |
| report a bug, build a feature or make a release | [Daily work](docs/DAILY-WORK.md) |
| know why a choice was made | [Decisions](docs/DECISIONS.md) |
| see what is planned for this repository | [Roadmap](docs/ROADMAP.md) |

The other folders hold what the projects and the scripts use:

- [`.github/`](.github): the issue forms (Bug, Feature) and the [pull request templateⓘ](docs/GLOSSARY.md#pull-request-template "The headings, such as What and Why, that GitHub fills in when you open a pull request.") that every repository without its own uses.
- [`scripts/apply.sh`](scripts/apply.sh), with [`labels.json`](scripts/labels.json): sets a repository up on GitHub as the playbook says: its [labelsⓘ](docs/GLOSSARY.md#label "A word attached to an issue that says what kind it is: bug, feature or decision."), [mergeⓘ](docs/GLOSSARY.md#merge "Adding the changes of a pull request to the main branch.") settings, [private vulnerability reportingⓘ](docs/GLOSSARY.md#private-vulnerability-reporting "A setting on GitHub that lets anyone report a security problem to the owner without making it public."), [project boardⓘ](docs/GLOSSARY.md#project-board "The page on GitHub that shows the issues of a project by their status, such as In progress or Done."), and the rules that protect the [main branchⓘ](docs/GLOSSARY.md#main-branch "The branch with the approved code, called main or master. Releases are made from it.").
- [`scripts/check_project.py`](scripts/check_project.py): lists where a repository differs from the playbook, and changes nothing.
- [`template/`](template), with [`scripts/new_project.py`](scripts/new_project.py): a small app that works, to start a new project from.
- [`actions/`](actions): steps that the workflows of all projects use, such as installing the scanner [Trivyⓘ](docs/GLOSSARY.md#trivy "A scanner that looks for known vulnerabilities in packages and Docker images.").
- [`skills/playbook`](skills/playbook/SKILL.md): tells [Claude Codeⓘ](docs/GLOSSARY.md#assistant "The AI program that works in the projects: Claude Code, which reads and changes files and runs commands when the owner asks.") when and how to use the playbook. [Setting up a computer](docs/SETUP-COMPUTER.md) says how to install it.

## 🏷️ Why it is called .github

GitHub gives this name a special meaning. When a public repository is called exactly `.github`, GitHub uses its issue forms, its pull request template, and files such as `SECURITY.md` and `CONTRIBUTING.md` for every other repository of the same owner that doesn't have its own. Under any other name, the forms here would work for this repository alone.

- **A repository's own files come first.** One with its own issue forms uses only those, and none from here.
- **For the other files the name doesn't matter.** GitHub does nothing special with the playbook, the scripts, the [actionsⓘ](docs/GLOSSARY.md#action "A ready-made step that a workflow uses, such as installing a tool.") or the template. They are here to keep everything the projects share in one repository.
- **There is a [`.github/`](.github) folder in it too.** Every repository can have one: it holds the workflows, and here also the shared forms.
- **On a computer it is called `dot-github`.** A folder whose name starts with a dot is hidden, so it would be hard to find.

## 👥 Who it is for

1. **Mark**, who owns the projects and wants to find everything in the same place in each of them, also after months away.
2. **The AI assistant** that works in them. It follows the playbook as its instructions, so each rule has to say exactly what to do.
3. **Contributors** to a project. They use the issue forms and the pull request template, and don't have to read the playbook.

Anyone may read it, but it is not made for other people's projects ([D1](docs/DECISIONS.md#d1)).

## 🎒 What it assumes

- A Python app in a [Docker imageⓘ](docs/GLOSSARY.md#image "A package with an app and everything it needs to run, which others start with Docker."), with `uv` for its [packagesⓘ](docs/GLOSSARY.md#package "Ready-made code of others that an app uses, such as Flask.") and [Zensicalⓘ](docs/GLOSSARY.md#zensical "The program that turns the Markdown files into the docs site.") for its docs ([D2](docs/DECISIONS.md#d2)).
- One owner, who decides and merges.
- A public repository under a personal GitHub account. `apply.sh` does not work for an organisation's projects.
- No paid services.
- The owner decides when a project moves to a new version of the playbook. The project's `CLAUDE.md` says which version it follows.

## 🏠 The projects that follow it

- 📼 [Mixtape Society](https://github.com/mark-me/mixtape-society): mixtapes from your own music library, to share with a link.
- 💾 [Mnemosynce](https://github.com/mark-me/mnemosynce): snapshots of your home server, and an email when something goes wrong.
- 💿 [Sleeve & Shelf](https://github.com/mark-me/sleeve-shelf): your vinyl, sorted across real shelves.
