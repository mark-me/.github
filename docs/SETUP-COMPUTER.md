# Setting up a computer

Do this once on each computer, before you work on a project that follows the [playbook](../PLAYBOOK.md). It installs the programs you need, and gives [Claude Codeⓘ](GLOSSARY.md#assistant "The AI program that works in the projects: Claude Code, which reads and changes files and runs commands when the owner asks.") access to the [playbookⓘ](GLOSSARY.md#playbook "The rules for running the projects of mark-me, in PLAYBOOK.md.").

Do these steps yourself: Claude can't log in for you.

1. Install `git`, `uv`, `jq`, the [GitHub CLI](https://cli.github.com/) and [Claude Code](https://claude.com/claude-code).

2. Log in to GitHub, with access to projects and [workflowsⓘ](GLOSSARY.md#workflow "A file with work that GitHub does by itself at a set moment, such as running the tests on every pull request."):

    ```bash
    gh auth login --scopes project,workflow
    ```

3. Get this [repositoryⓘ](GLOSSARY.md#repository "The folder with all files of a project and their whole history, on GitHub and as a copy on your computer."). It holds the playbook, and the [scriptⓘ](GLOSSARY.md#script "A small program that does a fixed series of steps, such as apply.sh.") that sets up a repository on GitHub:

    ```bash
    mkdir -p ~/Development && cd ~/Development
    git clone https://github.com/mark-me/.github.git dot-github
    ```

4. Install the [skillⓘ](GLOSSARY.md#skill "A file with instructions that Claude Code reads by itself when a task calls for it."). That is a file with instructions, which tells Claude Code where the playbook is and when to use it:

    ```bash
    mkdir -p ~/.claude/skills
    ln -s ~/Development/dot-github/skills/playbook ~/.claude/skills/playbook
    ```

The guides expect this repository in `~/Development/dot-github`.

## What next?

- No repository yet: [start a project](NEW-PROJECT.md).
- A repository that does not follow the playbook: [convert it](EXISTING-PROJECT.md).
- A repository that follows it already: [cloneⓘ](GLOSSARY.md#clone "A copy of a repository on your own computer, or making one.") it, and see [daily work](DAILY-WORK.md).
