# Converting a repository

Once per repository: there is a project already, with its own history and habits, and from now on it follows the [playbook](PLAYBOOK.md).

New on this computer? First [set it up](SETUP-COMPUTER.md). No repository yet? Then [start a project](NEW-PROJECT.md).

It has to be a public repository under your own account, with a Python app in a Docker image ([what the playbook assumes](README.md#-what-it-assumes)).

## 🤝 Who does what

| Step | 🤖 Claude does | 🧑 You do |
| ---- | -------------- | --------- |
| 1 · Look | Compares the repository with the playbook, and lists what differs | Say what stays as it is, and why |
| 2 · GitHub | Runs `apply.sh`, and fixes what it warns about | Give the title of the board, and **switch on its workflows by hand** |
| 3 · Pull requests | Brings the workflows, the docs and the issue forms in line, one subject at a time | Answer what the repository doesn't say, such as the reasons behind old decisions; review and **merge** |
| 4 · Required checks | Adds them to the ruleset | |
| 5 · Old problems | Puts every known problem in an issue, on the known issues page and on the roadmap | Choose the milestone of each |
| 6 · The version | Writes in `CLAUDE.md` which version it follows | **Merge**: from here on it is [daily work](DAILY-WORK.md) |

Claude asks first before it commits, pushes, opens a pull request or changes settings on GitHub. It never merges.

## Before you start

Get the newest playbook, and make a [new project](NEW-PROJECT.md#1-make-the-project) with the names of yours, to copy from:

```bash
git -C ~/Development/dot-github pull
python3 ~/Development/dot-github/scripts/new_project.py my-app "My App" "What it does, in one sentence" /tmp/my-app
```

Then start Claude Code in the folder of the repository, and ask:

> Bring this repository in line with the playbook. It exists already: follow EXISTING-PROJECT.md in ~/Development/dot-github. First show me what differs.

## The steps

1. **Look first.** Go through the playbook and note what differs. Nothing changes yet.
2. **Set up GitHub**, as in [step 3 of a new project](NEW-PROJECT.md#3-set-up-github). `apply.sh` keeps what is there, with these exceptions and warnings:
    - It changes the labels, the merge settings and the views of the board: `enhancement` becomes `feature`, and only merge commits are allowed.
    - It only warns about a ruleset that exists, the statuses of a board with items, and fields and views the playbook doesn't have.
    - Give it the exact title of a board that exists, or it makes a second one.
3. **Bring the files in line**, one subject per pull request: the workflows, the docs, the issue forms. Copy what is missing from `/tmp/my-app`, and change it where your project differs; [step 4 of a new project](NEW-PROJECT.md#4-make-it-yours) says what the script can't fill in. Switch off CodeQL's default setup under **Settings → Advanced Security** before you add `codeql.yml`; the two don't go together.
4. **Require the checks**, as in [step 5 of a new project](NEW-PROJECT.md#5-require-the-checks).
5. **Record the old problems**, as [the flow](PLAYBOOK.md#4-the-flow) says.
6. **Raise the version in `CLAUDE.md` last.** Before that, the repository does not follow the playbook yet.

Does it follow an older version of the playbook already? Then this page is not for you: see [a new version of the playbook](DAILY-WORK.md#-a-new-version-of-the-playbook).
