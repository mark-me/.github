# Setting up a computer

Once per computer: the first time you work with the [playbook](PLAYBOOK.md) on it. It has nothing to do with any one project, and when it is done, you can forget about it.

This part is yours: Claude can't log in for you.

1. Install `git`, `uv`, `jq`, the [GitHub CLI](https://cli.github.com/) and [Claude Code](https://claude.com/claude-code).

2. Log in to GitHub, with access to projects and workflows:

    ```bash
    gh auth login --scopes project,workflow
    ```

3. Get this repository. It holds the playbook, and the script that sets up a repository on GitHub:

    ```bash
    mkdir -p ~/Development && cd ~/Development
    git clone https://github.com/mark-me/.github.git dot-github
    ```

4. Link the skill, so that Claude knows the playbook in every repository:

    ```bash
    mkdir -p ~/.claude/skills
    ln -s ~/Development/dot-github/skills/playbook ~/.claude/skills/playbook
    ```

The guides expect this repository in `~/Development/dot-github`.

## Where to next?

- [Starting a project](NEW-PROJECT.md): there is no repository yet.
- [Converting a repository](EXISTING-PROJECT.md): there is one, but it does not follow the playbook.
- [Daily work](DAILY-WORK.md): it follows the playbook already. Clone it, and go.
