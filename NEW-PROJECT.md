# Starting a project

A new idea, and nothing else yet. This page takes you from there to a first image that others can run, in a repository that follows the [playbook](PLAYBOOK.md). The playbook says how a project is run and why; here are the steps, in the order that works.

```mermaid
flowchart LR
    A["1 · Make it"] --> B["2 · Put it<br/>on GitHub"] --> C["3 · Set up<br/>GitHub"] --> D["4 · Make it<br/>yours"] --> E["5 · Required<br/>checks"] --> F["6 · First<br/>release planned"] --> G["7 · First image 🎉"]
```

The order matters in two places: step 3 closes the main branch for direct pushes, so the project is pushed before it, and GitHub only knows the checks of step 5 after they have run in step 4.

Once per project, then. New on this computer? First [set it up](SETUP-COMPUTER.md). Is there a repository already? Then [convert it](EXISTING-PROJECT.md).

## 🤝 Who does what

You decide, Claude Code does most of the typing, and a few buttons on GitHub are yours alone.

| Step | 🤖 Claude does | 🧑 You do |
| ---- | -------------- | --------- |
| 1 · Make it | Runs the script, and tries the result | Choose the name, and say in one sentence what the app does |
| 2 · Put it on GitHub | Makes the repository, and pushes the project | |
| 3 · Set up GitHub | Runs `apply.sh`, and sets up GitHub Pages and Dependabot | **Switch on the workflows of the board by hand** |
| 4 · Make it yours | Fills in the pages and the forms, and opens the pull request | Say what only you know, such as what the project rules out; review and **merge** |
| 5 · Required checks | Adds them to the ruleset, and runs `apply.sh` again | |
| 6 · First release planned | Writes the design pages, the issues and the milestone | Choose what is in the release |
| 7 · First image | Pushes to the branch `test` | **Make the image public by hand** |

- **By hand** means that GitHub has no way for a script to do it.
- **Claude asks first** before it commits, pushes, opens a pull request or changes settings on GitHub. It never merges.
- **Without Claude** it works too: each step below has the commands to do it yourself.

Start Claude Code in `~/Development`, and ask for example:

> Start a new project with the playbook: follow NEW-PROJECT.md in ~/Development/dot-github. The app is called My App and does … .

## 1. Make the project

The examples make **My App**, in the repository `my-app`:

```bash
cd ~/Development
git -C dot-github pull
python3 dot-github/scripts/new_project.py my-app "My App" "What it does, in one sentence"
```

The folder `my-app` now holds a small app that works: the [template](template), with your names in it.

| What | Where |
| ---- | ----- |
| A Flask app with one page and its help, and the tests | `src/my_app/`, `tests/` |
| The user guide, the developer guide and the project pages | `docs-site/` |
| The image, and an example for Docker Compose | `docker/` |
| The workflows, Dependabot and the issue forms | `.github/` |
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

Public, because the project board and the docs site are public too. The docs workflow fails on this first push: there is no site to publish to until step 3.

## 3. Set up GitHub

1. Run `apply.sh` with the repository and the title of the board:

    ```bash
    ~/Development/dot-github/scripts/apply.sh mark-me/my-app "My App"
    ```

    It prints the address of the board, which ends in its number. You need both in step 4. Two warnings are expected now: the ruleset has no `required_status_checks` and no `code_scanning` yet. They come in step 5.

2. Switch on the workflows it lists, in the board's **⋯ → Workflows**. The settings are under [The project board](PLAYBOOK.md#the-project-board).

3. Let GitHub Pages publish what the docs workflow builds, publish it for the first time, and link the site from the repository:

    ```bash
    gh api -X POST repos/mark-me/my-app/pages -f build_type=workflow
    gh workflow run docs.yml --repo mark-me/my-app
    gh repo edit mark-me/my-app --homepage https://mark-me.github.io/my-app/
    ```

4. Switch on the warnings for vulnerable packages, and the pull requests that fix them:

    ```bash
    gh api -X PUT repos/mark-me/my-app/vulnerability-alerts
    gh api -X PUT repos/mark-me/my-app/automated-security-fixes
    ```

## 4. Make it yours

On a branch, as every change from here on:

```bash
git switch -c docs/first-content
```

The script knows the names, not what the app is about. Fill in:

- **The board**, with the number at the end of its address (here 7). New issues then land on it by themselves:

    ```bash
    sed -i '/^labels:/a projects: ["mark-me/7"]' .github/ISSUE_TEMPLATE/{bug,feature}.yml
    ```

    And in `CLAUDE.md`, after the main branch: `Project board: [My App](https://github.com/users/mark-me/projects/7).`
- **The parts of the app**, in the list under **Where** of both issue forms.
- **`SECURITY.md`**: what is in scope, once the app holds something worth protecting.
- **The docs pages**: what the app is for in `index.md`, and what you have [decided](PLAYBOOK.md#2-the-project-pages) or ruled out already. The rest can wait until there is something to say.
- **`.github/workflows/codeql.yml`**: add `javascript-typescript` to the languages once there is JavaScript.

Try it on your own computer first; that is quicker than waiting for GitHub to say the same:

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

GitHub knows the names of the checks now that they have run. Under **Settings → Rules → Rulesets**, open the ruleset on the main branch:

1. Switch on **Require status checks to pass**, and add every check that ran on the pull request, by the name of its job. From the template these are `lint`, `tests`, `docs`, `image-scan`, `packages`, `workflows`, `secrets` and one `analyze (…)` for each language.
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

A tag such as `v0.1.0` on the main branch builds a release; see [the images](PLAYBOOK.md#images). After the first image, look at its **Package settings** on GitHub and set its visibility to public, or nobody else can pull it.

## And then?

The project stands. From here on it is [daily work](DAILY-WORK.md).
