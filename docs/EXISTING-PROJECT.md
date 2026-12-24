# Converting a repository

How to make a [repositoryⓘ](GLOSSARY.md#repository "The folder with all files of a project and their whole history, on GitHub and as a copy on your computer.") that exists already follow the [playbook](../PLAYBOOK.md). You do this once per repository. Afterwards it has the same settings on GitHub, [workflowsⓘ](GLOSSARY.md#workflow "A file with work that GitHub does by itself at a set moment, such as running the tests on every pull request."), docs pages and [issue formsⓘ](GLOSSARY.md#issue-form "The form with questions that GitHub shows to someone who opens an issue.") as the other projects.

New on this computer? First [set it up](SETUP-COMPUTER.md). No repository yet? Then [start a project](NEW-PROJECT.md).

It has to be a public repository under your own account, with a Python app in a [Docker imageⓘ](GLOSSARY.md#image "A package with an app and everything it needs to run, which others start with Docker.") ([what the playbook assumes](../README.md#-what-it-assumes)).

## 🤝 Who does what

| Step | 🤖 [Claudeⓘ](GLOSSARY.md#assistant "The AI program that works in the projects: Claude Code, which reads and changes files and runs commands when the owner asks.") does | 🧑 You do |
| ---- | -------------- | --------- |
| 1 · Compare | Compares the repository with the [playbookⓘ](GLOSSARY.md#playbook "The rules for running the projects of mark-me, in PLAYBOOK.md."), and lists what differs | Say what stays as it is, and why |
| 2 · GitHub | Runs `apply.sh`, and fixes what it warns about | Give the title of [the boardⓘ](GLOSSARY.md#project-board "The page on GitHub that shows the issues of a project by their status, such as In progress or Done."), and **switch on its workflows by hand** |
| 3 · [Pull requestsⓘ](GLOSSARY.md#pull-request "A proposal on GitHub to add the changes of a branch to the main branch, where they are checked and reviewed first.") | Brings the workflows, the docs and the issue forms in line, one subject at a time | Answer what the repository doesn't say, such as the reasons behind old decisions; review and **[mergeⓘ](GLOSSARY.md#merge "Adding the changes of a pull request to the main branch.")** |
| 4 · [Required checksⓘ](GLOSSARY.md#check "The result of an automatic test on a pull request, which GitHub shows as green (passed) or red (failed).") | Adds them to the [rulesetⓘ](GLOSSARY.md#ruleset "Settings on GitHub that protect a branch, such as: no merge while a check is red.") | |
| 5 · Known problems | Puts every known problem in an [issueⓘ](GLOSSARY.md#issue "An entry on GitHub for one problem or one feature, with a number such as #10."), on the [known issuesⓘ](GLOSSARY.md#known-issue "A problem that has been found and is not fixed yet, recorded on the known issues page and in an issue.") page and on the [roadmapⓘ](GLOSSARY.md#roadmap "The page that says what is planned, per release.") | Choose the [milestoneⓘ](GLOSSARY.md#milestone "The list on GitHub of the issues that belong to one release, such as v1.1.0.") of each |
| 6 · The version | Writes in `CLAUDE.md` which version of the playbook the repository follows | **Merge** |

Claude asks first before it [commitsⓘ](GLOSSARY.md#commit "A saved set of changes in a repository, with a message that says what they are."), [pushesⓘ](GLOSSARY.md#push "Sending commits from your computer to GitHub."), opens a pull request or changes settings on GitHub. It never merges.

## Before you start

Get the newest playbook. Then let the [scriptⓘ](GLOSSARY.md#script "A small program that does a fixed series of steps, such as apply.sh.") make an example project in `/tmp`, with the name of your own project in it. In step 3 you copy the files your repository misses from there:

```bash
git -C ~/Development/dot-github pull
python3 ~/Development/dot-github/scripts/new_project.py my-app "My App" "What it does, in one sentence" /tmp/my-app
```

Then start Claude Code in the folder of the repository, and ask:

> Bring this repository in line with the playbook. It exists already: follow docs/EXISTING-PROJECT.md in ~/Development/dot-github. First show me what differs.

## The steps

1. **Compare.** Let the script list what differs. Then go through the playbook for what a script can't see, such as how the docs are written. Nothing changes yet.

    ```bash
    python3 ~/Development/dot-github/scripts/check_project.py mark-me/my-app
    ```

2. **Set up GitHub**, as in [step 3 of a new project](NEW-PROJECT.md#3-set-up-github). `apply.sh` keeps what is there, with these exceptions and warnings:
    - It changes the [labelsⓘ](GLOSSARY.md#label "A word attached to an issue that says what kind it is: bug, feature or decision."), the merge settings and the views of the board: `enhancement` becomes `feature`, and only [merge commitsⓘ](GLOSSARY.md#merge-commit "The commit that a merge adds, which joins the branch to the main branch and keeps its separate commits.") are allowed.
    - It only warns about a ruleset that exists, the statuses of a board with items, and fields and views the playbook doesn't have.
    - Give it the exact title of a board that exists, or it makes a second one.
3. **Bring the files in line**, one subject per pull request: the workflows, the docs, the issue forms. Copy what is missing from `/tmp/my-app`, and change it where your project differs; [step 4 of a new project](NEW-PROJECT.md#4-make-it-yours) says what the script can't fill in. Switch off [CodeQLⓘ](GLOSSARY.md#codeql "A scanner of GitHub that looks for unsafe code.")'s default setup under **Settings → Advanced Security** before you add `codeql.yml`; GitHub refuses the results of `codeql.yml` while the default setup is on.
4. **Require the checks**, as in [step 5 of a new project](NEW-PROJECT.md#5-require-the-checks).
5. **Record the known problems**: each gets an issue, a row on the known issues page and a line on the roadmap, as [the playbook](../PLAYBOOK.md#4-from-problem-or-idea-to-release) says.
6. **Write the version in `CLAUDE.md` last**, when all of the above is done: that line says that the repository follows the playbook.

The repository now follows the playbook. How to work in it from here on is in [Daily work](DAILY-WORK.md).

Does the repository follow an older version of the playbook already? Then don't use this page, but [move to the new version](DAILY-WORK.md#-moving-to-a-new-version-of-the-playbook).
