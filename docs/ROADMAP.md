# Roadmap

What is planned for this [repositoryⓘ](GLOSSARY.md#repository "The folder with all files of a project and their whole history, on GitHub and as a copy on your computer."), the most useful first. This repository has no [releasesⓘ](GLOSSARY.md#release "A numbered version for users, such as v1.2.0, with its own Docker image."), so each line can be done separately. A line that is done is removed from this page. What has changed in the rules is in the [version table](../PLAYBOOK.md#versions) of the [playbookⓘ](GLOSSARY.md#playbook "The rules for running the projects of mark-me, in PLAYBOOK.md.").

## 🗺️ Planned

1. **Share whole [workflowsⓘ](GLOSSARY.md#workflow "A file with work that GitHub does by itself at a set moment, such as running the tests on every pull request.") between the projects** · [#9](https://github.com/mark-me/.github/issues/9). Each project has its own copy of workflows that are nearly the same, such as `codeql.yml`, so an improvement has to be made three times. The [shared actions](../PLAYBOOK.md#shared-actions) solved this for three steps of those workflows. When that has worked well for a while, the owner decides whether whole workflows follow ([D3](DECISIONS.md#d3)).
2. **A [scriptⓘ](GLOSSARY.md#script "A small program that does a fixed series of steps, such as apply.sh.") that reports where a repository differs from the playbook** · [#10](https://github.com/mark-me/.github/issues/10). It changes nothing. Besides what `apply.sh` warns about, it looks at the version in `CLAUDE.md`, [Dependabotⓘ](GLOSSARY.md#dependabot "A service of GitHub that opens pull requests with new versions of the packages, actions and base images a project uses.")'s alerts and security updates, the source of [GitHub Pagesⓘ](GLOSSARY.md#github-pages "The service of GitHub that publishes the docs site on the internet."), [mergedⓘ](GLOSSARY.md#merge "Adding the changes of a pull request to the main branch.") [branchesⓘ](GLOSSARY.md#branch "A separate line of work in a repository, in which changes are made without touching the approved code.") that are still there, [known issuesⓘ](GLOSSARY.md#known-issue "A problem that has been found and is not fixed yet, recorded on the known issues page and in an issue.") that are not on the [roadmapⓘ](GLOSSARY.md#roadmap "The page that says what is planned, per release."), and problems without a [milestoneⓘ](GLOSSARY.md#milestone "The list on GitHub of the issues that belong to one release, such as v1.1.0.").

## 🚫 Ruled out

These will not be made:

- **Profiles** for other kinds of project ([D2](DECISIONS.md#d2)).
- **A [docs siteⓘ](GLOSSARY.md#docs-site "The website with the documentation of a project, made from its Markdown files.")** for this repository ([D1](DECISIONS.md#d1)): the files read well on GitHub.
- **A generator** that asks what you want and makes a project to match: too much to maintain for the few times a project starts. [`new_project.py`](../scripts/new_project.py) asks nothing: there is one [templateⓘ](GLOSSARY.md#template "Files to start from, with names that are replaced by those of your own project."), and it only fills in the names ([D5](DECISIONS.md#d5)).
