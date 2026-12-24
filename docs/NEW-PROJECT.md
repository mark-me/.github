# Starting a project

How to start a new project that follows the [playbook](../PLAYBOOK.md). You do this once per project. At the end you have a [repositoryⓘ](GLOSSARY.md#repository "The folder with all files of a project and their whole history, on GitHub and as a copy on your computer.") on GitHub with a small working app, a [docs siteⓘ](GLOSSARY.md#docs-site "The website with the documentation of a project, made from its Markdown files."), automatic [checksⓘ](GLOSSARY.md#check "The result of an automatic test on a pull request, which GitHub shows as green (passed) or red (failed)."), and a [Docker imageⓘ](GLOSSARY.md#image "A package with an app and everything it needs to run, which others start with Docker.") that others can run.

```mermaid
flowchart LR
    A["1 · Make it"] --> B["2 · Put it<br/>on GitHub"] --> C["3 · Set up<br/>GitHub"] --> D["4 · Make it<br/>yours"] --> E["5 · Required<br/>checks"] --> F["6 · First<br/>release planned"] --> G["7 · First image 🎉"]
```

The order matters in two places: step 3 closes the [main branchⓘ](GLOSSARY.md#main-branch "The branch with the approved code, called main or master. Releases are made from it.") for direct [pushesⓘ](GLOSSARY.md#push "Sending commits from your computer to GitHub."), so the project is pushed before it, and GitHub only knows the checks of step 5 after they have run in step 4.

New on this computer? First [set it up](SETUP-COMPUTER.md). Is there a repository already? Then [convert it](EXISTING-PROJECT.md).

## 🤝 Who does what

[Claude Codeⓘ](GLOSSARY.md#assistant "The AI program that works in the projects: Claude Code, which reads and changes files and runs commands when the owner asks.") can do most steps. You make the choices, [mergeⓘ](GLOSSARY.md#merge "Adding the changes of a pull request to the main branch.") the [pull requestsⓘ](GLOSSARY.md#pull-request "A proposal on GitHub to add the changes of a branch to the main branch, where they are checked and reviewed first."), and change two settings on GitHub that a [scriptⓘ](GLOSSARY.md#script "A small program that does a fixed series of steps, such as apply.sh.") can't change.

| Step | 🤖 Claude does | 🧑 You do |
| ---- | -------------- | --------- |
| 1 · Make it | Runs the script, and tries the result | Choose the name, and say in one sentence what the app does |
| 2 · Put it on GitHub | Makes the repository, and pushes the project | |
| 3 · Set up GitHub | Runs `apply.sh`, and sets up [GitHub Pagesⓘ](GLOSSARY.md#github-pages "The service of GitHub that publishes the docs site on the internet.") and [Dependabotⓘ](GLOSSARY.md#dependabot "A service of GitHub that opens pull requests with new versions of the packages, actions and base images a project uses.") | **Switch on the [workflows of the boardⓘ](GLOSSARY.md#workflow-of-the-board "A small rule of the project board that moves issues by itself, such as: a closed issue goes to Done.") by hand** |
| 4 · Make it yours | Fills in the pages and the forms, and opens the pull request | Say what only you know, such as what the project rules out; review and **merge** |
| 5 · Required checks | Adds them to the [rulesetⓘ](GLOSSARY.md#ruleset "Settings on GitHub that protect a branch, such as: no merge while a check is red."), and checks that nothing differs from the [playbookⓘ](GLOSSARY.md#playbook "The rules for running the projects of mark-me, in PLAYBOOK.md.") | |
| 6 · First [releaseⓘ](GLOSSARY.md#release "A numbered version for users, such as v1.2.0, with its own Docker image.") planned | Writes the [design pagesⓘ](GLOSSARY.md#functional-design "The pages that describe what each feature does for the user, written before it is built."), the [issuesⓘ](GLOSSARY.md#issue "An entry on GitHub for one problem or one feature, with a number such as #10.") and the [milestoneⓘ](GLOSSARY.md#milestone "The list on GitHub of the issues that belong to one release, such as v1.1.0.") | Choose what is in the release |
| 7 · First image | Pushes to the [branchⓘ](GLOSSARY.md#branch "A separate line of work in a repository, in which changes are made without touching the approved code.") `test` | **Make the image public by hand** |

- **By hand** means: you click it yourself on the website of GitHub, because a script can't do it.
- **Claude asks first** before it [commitsⓘ](GLOSSARY.md#commit "A saved set of changes in a repository, with a message that says what they are."), pushes, opens a pull request or changes settings on GitHub. It never merges.
- **Without Claude**: each step below has the commands to do it yourself.

Start Claude Code in `~/Development`, and ask for example:

> Start a new project with the playbook: follow docs/NEW-PROJECT.md in ~/Development/dot-github. The app is called My App and does … .

## 1. Make the project

The examples make **My App**, in the repository `my-app`:

```bash
cd ~/Development
git -C dot-github pull
python3 dot-github/scripts/new_project.py my-app "My App" "What it does, in one sentence"
```

The folder `my-app` now holds a small app that works: the [template](../template), with your names in it.

| What | Where |
| ---- | ----- |
| A Flask app with one page and its help, and the tests | `src/my_app/`, `tests/` |
| The user guide, the developer guide and the project pages | `docs-site/` |
| The image, and an example for [Docker Composeⓘ](GLOSSARY.md#docker "A program that runs an app from an image, separated from the rest of the computer.") | `docker/` |
| The [workflowsⓘ](GLOSSARY.md#workflow "A file with work that GitHub does by itself at a set moment, such as running the tests on every pull request."), Dependabot and the [issue formsⓘ](GLOSSARY.md#issue-form "The form with questions that GitHub shows to someone who opens an issue.") | `.github/` |
| What the assistant, a visitor and the finder of a security problem need to know | `CLAUDE.md`, `README.md`, `SECURITY.md` |

Try it, and open <http://127.0.0.1:5000>:

```bash
cd my-app
uv run python -m pytest
uv run python -m my_app
```

## 2. Put it on GitHub

This is your last chance to push straight to the main branch. After step 3 it only takes pull requests, from you too.

```bash
git add .
git commit -m "Start the project"
gh repo create mark-me/my-app --public --description "What it does, in one sentence" --source . --push
```

Public, because the [project boardⓘ](GLOSSARY.md#project-board "The page on GitHub that shows the issues of a project by their status, such as In progress or Done.") and the docs site are public too. The docs workflow fails on this first push: there is no site to publish to until step 3.

## 3. Set up GitHub

1. Run `apply.sh` with the repository and the title of the board:

    ```bash
    ~/Development/dot-github/scripts/apply.sh mark-me/my-app "My App"
    ```

    It prints the address of the board, which ends in its number. You need both in step 4. Two warnings are expected now: the ruleset has no `required_status_checks` and no `code_scanning` yet. They come in step 5.

2. Switch on the workflows it lists, in the board's **⋯ → Workflows**. The settings are under [The project board](../PLAYBOOK.md#the-project-board).

3. Let GitHub Pages publish what the docs workflow builds, publish it for the first time, and link the site from the repository:

    ```bash
    gh api -X POST repos/mark-me/my-app/pages -f build_type=workflow
    gh workflow run docs.yml --repo mark-me/my-app
    gh repo edit mark-me/my-app --homepage https://mark-me.github.io/my-app/
    ```

4. Switch on the warnings for vulnerable [packagesⓘ](GLOSSARY.md#package "Ready-made code of others that an app uses, such as Flask."), and the pull requests that fix them:

    ```bash
    gh api -X PUT repos/mark-me/my-app/vulnerability-alerts
    gh api -X PUT repos/mark-me/my-app/automated-security-fixes
    ```

## 4. Make it yours

On a branch, as every change from here on:

```bash
git switch -c docs/first-content
```

The script has filled in the names. What the app is about, you add yourself:

- **The board**, with the number at the end of its address (here 7). New issues then land on it by themselves:

    ```bash
    sed -i '/^labels:/a projects: ["mark-me/7"]' .github/ISSUE_TEMPLATE/{bug,feature}.yml
    ```

    And in `CLAUDE.md`, after the main branch: `Project board: [My App](https://github.com/users/mark-me/projects/7).`
- **The parts of the app**, in the list under **Where** of both issue forms.
- **`SECURITY.md`**: what is in scope, once the app holds something worth protecting.
- **The docs pages**: what the app is for in `index.md`, and what you have [decided](../PLAYBOOK.md#2-the-project-pages) or ruled out already. The rest can wait until there is something to say.
- **`.github/workflows/codeql.yml`**: add `javascript-typescript` to the languages once there is JavaScript.

Run the checks on your own computer first. GitHub runs them again, but that takes longer:

```bash
uv run python -m pytest
uv run python -m ruff check src tests
(cd docs-site && uv run python -m zensical build --strict)
```

Push the branch and open the pull request:

```bash
git add .
git commit -m "Say what the app is for"
git push -u origin docs/first-content
gh pr create
```

Merge it once every check is green, and have a look at `https://mark-me.github.io/my-app/`.

## 5. Require the checks

A required check has to pass before a pull request can be merged. You can only set this now: GitHub lists a check after it has run once. Under **Settings → Rules → Rulesets**, open the ruleset on the main branch:

1. Switch on **Require status checks to pass**, and add every check that ran on the pull request, by the name of its [jobⓘ](GLOSSARY.md#job "A part of a workflow that runs by itself and gives one check."). From the [templateⓘ](GLOSSARY.md#template "Files to start from, with names that are replaced by those of your own project.") these are `lint`, `changes-tests`, `tests`, `docs`, `changes-image`, `image-scan`, `packages`, `workflows`, `secrets` and one `analyze (…)` for each language.
2. Switch on **Require [code scanning resultsⓘ](GLOSSARY.md#code-scanning "The part of GitHub that shows what CodeQL found.")**, with the tool **[CodeQLⓘ](GLOSSARY.md#codeql "A scanner of GitHub that looks for unsafe code.")**.

Then see whether anything is left to do. This script lists what differs from the playbook, and changes nothing:

```bash
python3 ~/Development/dot-github/scripts/check_project.py mark-me/my-app
```

## 6. Plan the first release

1. Give the first release a heading on the [roadmapⓘ](GLOSSARY.md#roadmap "The page that says what is planned, per release."), with its version and in a few words what it brings, such as `v0.1.0 · First version`. Then make its milestone, the list on GitHub of the issues that belong to that release:

    ```bash
    gh api repos/mark-me/my-app/milestones -f title=v0.1.0 \
        -f description="First version. https://mark-me.github.io/my-app/project/roadmap/#v010"
    ```

2. Give each feature in it a design page, an issue and a line on the roadmap, as [the playbook](../PLAYBOOK.md#4-from-problem-or-idea-to-release) says.

## 7. Publish the first image

A push to the branch `test` builds the image with the [tagⓘ](GLOSSARY.md#tag "A name for one fixed commit or image, such as v1.2.0, or latest for the newest image.") `test`:

```bash
git push origin main:test
```

A tag such as `v0.1.0` on the main branch builds a release; see [the images](../PLAYBOOK.md#images). After the first image, look at its **Package settings** on GitHub and set its visibility to public, or nobody else can pull it.

## What next?

The project is set up. How to report a bug, build a feature or make a release is in [Daily work](DAILY-WORK.md).
