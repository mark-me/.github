# Starting a project

A new idea, an empty folder. This page takes you from there to a first image that others can run, in a repository that follows the [playbook](PLAYBOOK.md). The playbook says how a project is run and why; here are the steps, in the order that works.

```mermaid
flowchart LR
    A["1 · Repository"] --> B["2 · First files"] --> C["3 · GitHub"] --> D["4 · Docs and<br/>workflows"] --> E["5 · Required<br/>checks"] --> F["6 · First<br/>release planned"] --> G["7 · First image 🎉"]
```

The order matters in two places: step 3 closes the main branch for direct pushes, so the first files go before it, and GitHub only knows the checks of step 5 after they have run in step 4.

Once per project, then. New on this computer? First [set it up](SETUP-COMPUTER.md). Is there a repository already? Then [convert it](EXISTING-PROJECT.md).

## 🤝 Who does what

You decide, Claude Code does most of the typing, and a few buttons on GitHub are yours alone.

| Step | 🤖 Claude does | 🧑 You do |
| ---- | -------------- | --------- |
| 1 · Repository | | Choose the name, make the repository, and start Claude in it |
| 2 · First files | Writes them, with a first test and `CLAUDE.md` | Say what the app does |
| 3 · GitHub | Runs `apply.sh`, and sets up GitHub Pages and Dependabot | Name the board, and **switch on its workflows by hand** |
| 4 · Docs and workflows | Copies and changes them, tries them, and opens the pull request | Say what only you know, such as what the project rules out; review and **merge** |
| 5 · Required checks | Adds them to the ruleset, and runs `apply.sh` again | |
| 6 · First release planned | Writes the design pages, the issues and the milestone | Choose what is in the release |
| 7 · First image | Pushes to the branch `test` | **Make the image public by hand** |

- **By hand** means that GitHub has no way for a script to do it.
- **Claude asks first** before it commits, pushes, opens a pull request or changes settings on GitHub. It never merges.
- **Without Claude** it works too: each step below has the commands to do it yourself.

Start Claude Code in the folder of the new repository after step 1, and ask for example:

> Bring this repository in line with the playbook, as a new project. Follow NEW-PROJECT.md in ~/Development/dot-github. The app is called My App and does … .

The examples start a project **My App** in the repository `my-app`, with the Python package `my_app`. The files are copied from [Sleeve & Shelf](https://github.com/mark-me/sleeve-shelf), a Python web app in a Docker image. Leave out what your project doesn't have.

## Before you start

Get the newest playbook, and the project to copy from:

```bash
git -C ~/Development/dot-github pull
git clone https://github.com/mark-me/sleeve-shelf.git ~/Development/sleeve-shelf   # or git pull, when it is there
```

## 1. Make the repository

```bash
cd ~/Development
gh repo create mark-me/my-app --public --license mit --gitignore Python --add-readme \
    --description "What it does, in one sentence" --clone
cd my-app
```

Public, because the project board and the docs site are public too.

## 2. Put the first files on the main branch

This is your last chance to push straight to the main branch. After step 3 it only takes pull requests, from you too.

```bash
uv init --package --name my-app --python 3.13 .
uv add --dev pytest ruff zensical mkdocstrings-python
mkdir tests
```

Then make these:

- **A first test** in `tests/`. Without any test, `pytest` fails, and so does the check in step 5.
- **`CLAUDE.md`**, with the version at the top of the playbook:

    ```markdown
    # Working in this repository

    My App does … . Mark owns it and decides; you work in it as an assistant.

    Follows the playbook, version N ([PLAYBOOK.md](https://github.com/mark-me/.github/blob/main/PLAYBOOK.md)). Read it before you change anything. What follows is particular to this repository.

    - Main branch: `main`. Project board: (added in step 3).
    - Branches that stay: `main` and `test`. Others go once merged.
    - Tests: `uv run python -m pytest` and `uv run python -m ruff check src tests`.
    - Docs: `uv run python -m zensical build --strict` from `docs-site`, in a copy without `docs-site/.cache`.
    ```

Commit and push:

```bash
git add .
git commit -m "Start the project"
git push
```

## 3. Set up GitHub

1. Run `apply.sh` with the repository and the title of the board:

    ```bash
    ~/Development/dot-github/scripts/apply.sh mark-me/my-app "My App"
    ```

    It prints the address of the board, which ends in its number. Put the address in `CLAUDE.md` in step 4. Two warnings are expected now: the ruleset has no `required_status_checks` and no `code_scanning` yet. They come in step 5.

2. Switch on the workflows it lists, in the board's **⋯ → Workflows**. The settings are under [The project board](PLAYBOOK.md#the-project-board).

3. Let GitHub Pages publish what the docs workflow builds, and link the site from the repository:

    ```bash
    gh api -X POST repos/mark-me/my-app/pages -f build_type=workflow
    gh repo edit mark-me/my-app --homepage https://mark-me.github.io/my-app/
    ```

4. Switch on the warnings for vulnerable packages, and the pull requests that fix them:

    ```bash
    gh api -X PUT repos/mark-me/my-app/vulnerability-alerts
    gh api -X PUT repos/mark-me/my-app/automated-security-fixes
    ```

## 4. Add the docs and the workflows

On a branch, as every change from here on:

```bash
git switch -c ci/playbook
from=~/Development/sleeve-shelf
cp -r "$from/.github" .
cp "$from/SECURITY.md" .
mkdir -p docs-site/docs/user docs-site/docs/developer docs-site/docs/project/features
cp "$from/docs-site/zensical.toml" "$from/docs-site/build_help.py" docs-site/
```

Your new project now thinks it is a record cabinet. This finds most of what gives it away:

```bash
grep -rniE "sleeve|shelf|discogs|mark-me/4" .github SECURITY.md docs-site
```

| File | What to change |
| ---- | -------------- |
| `.github/ISSUE_TEMPLATE/` | The links, the list of the app's parts, the examples, and `projects:` with the number of the board |
| `.github/pull_request_template.md` | Remove it to use the shared one, unless the project has questions of its own |
| `.github/workflows/docker.yml`, `image-scan.yml` | The title and description of the image, and the name `sleeve-shelf:scan-…` |
| `.github/workflows/security.yml` | The two gitleaks fingerprints and the comment above them: remove them, they are about a test of Sleeve & Shelf |
| `.github/workflows/codeql.yml` | The languages; remove JavaScript when there is none |
| `SECURITY.md` | The name, the links, the versions that get fixes, and what is in scope |
| `docs-site/zensical.toml` | The name, addresses, description and copyright, `nav`, and the stylesheets, scripts and pictures it names that you don't copy |
| `docs-site/build_help.py` | The name of the app, and `PARTS`: only the folders your `docs-site/docs` has, such as `("user",)` |

Then write or make:

- **The docs pages**: `index.md`, the first page of the user guide and of the developer guide, and [the project pages](PLAYBOOK.md#2-the-project-pages): `roadmap.md`, `known-issues.md`, `decisions.md`, `changelog.md`, `ideas.md` and `features/index.md`. A page may be short, but each one is in `nav`.
- **The tests on the docs**, `tests/test_docs.py` and `tests/test_help.py`. Start from those of Sleeve & Shelf and keep what holds for every project, as listed under [the docs](PLAYBOOK.md#1-the-docs-say-what-the-project-does). `docs.yml` runs `test_docs.py`.
- **`docker/Dockerfile`**, for the image. Without an image, remove `docker.yml` and `image-scan.yml`, the `image` job of `security.yml`, and the `docker` part of `dependabot.yml`.

Try it on your own computer first; that is quicker than waiting for GitHub to say the same:

```bash
uv run python -m pytest
uv run python -m ruff check src tests
(cd docs-site && uv run python -m zensical build --strict)
(cd docs-site && uv run python build_help.py --strict /tmp/my-app-help)
```

Push the branch and open the pull request:

```bash
git add .
git commit -m "Add the docs and the workflows of the playbook"
git push -u origin ci/playbook
gh pr create
```

Merge it once every check is green. That publishes the docs site for the first time, so go and have a look at `https://mark-me.github.io/my-app/`.

## 5. Require the checks

GitHub knows the names of the checks now that they have run. Under **Settings → Rules → Rulesets**, open the ruleset on the main branch:

1. Switch on **Require status checks to pass**, and add every check that ran on the pull request, by the name of its job. For the workflows of Sleeve & Shelf these are `lint`, `tests`, `docs`, `image-scan`, `packages`, `workflows`, `secrets` and one `analyze (…)` for each language.
2. Switch on **Require code scanning results**, with the tool **CodeQL**.

Run `apply.sh` again, as in step 3. It should give no warnings, and say `workflows: all on`.

## 6. Plan the first release

1. Give the first release a theme and a heading on the roadmap, such as `v0.1.0`, and make its milestone:

    ```bash
    gh api repos/mark-me/my-app/milestones -f title=v0.1.0 \
        -f description="First version. https://mark-me.github.io/my-app/project/roadmap/#v010"
    ```

2. Give each feature in it a design page, an issue and a line on the roadmap, as [the flow](PLAYBOOK.md#4-the-flow) says.

## 7. Publish the first image

A push to the branch `test` builds the image with the tag `test`:

```bash
git push origin main:test
```

A tag such as `v0.1.0` on the main branch builds a release; see [the images](PLAYBOOK.md#images). After the first image, look at its **Package settings** on GitHub and set its visibility to public, or nobody else can pull it. Until there is a release, there is no image `latest`, so the weekly scan of it fails.

## And then?

The project stands. From here on it is [daily work](DAILY-WORK.md).
