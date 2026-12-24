# mark-me/.github

Three apps: one shares mixtapes, one keeps backups, one finds every record its place on the shelf. Behind them sits one way of working, and this is where it lives.

It answers the questions that come back in every project. Where does a bug go? When is a feature done? How do you fix a release while the next one is half finished? Answered once, written down, and then back to building.

```mermaid
flowchart LR
    P["📖 The playbook<br/>how a project is run"] --> tools --> apps
    subgraph tools ["What puts it to work"]
        direction LR
        A["🔧 apply.sh sets up GitHub"]
        T["🌱 a template for a new project"]
        F["📋 forms for issues and pull requests"]
        S["🤖 a skill for the assistant"]
    end
    subgraph apps ["The apps"]
        direction LR
        M["📼 Mixtape Society"]
        N["💾 Mnemosynce"]
        L["💿 Sleeve & Shelf"]
    end
```

## 🧭 Where do you want to go?

| You want to… | Go to |
| ------------ | ----- |
| know how things are done around here | [The playbook](PLAYBOOK.md) |
| get a new computer ready, once | [Setting up a computer](SETUP-COMPUTER.md) |
| start a new project | [Starting a project](NEW-PROJECT.md) |
| have an existing repository follow the playbook | [Converting a repository](EXISTING-PROJECT.md) |
| get on with it, day by day | [Daily work](DAILY-WORK.md) |
| know why it is like this | [Decisions](DECISIONS.md) |
| see what comes next | [Roadmap](ROADMAP.md) |

And for the machinery:

- [`.github/`](.github): the issue forms (Bug, Feature) and the pull request template that every repository without its own uses.
- [`scripts/apply.sh`](scripts/apply.sh), with [`labels.json`](labels.json): brings a repository's labels, merge settings, private vulnerability reporting, ruleset and project board in line with the playbook.
- [`template/`](template), with [`scripts/new_project.py`](scripts/new_project.py): a small app that works, to start a new project from.
- [`actions/`](actions): the actions that the workflows of the projects share.
- [`skills/playbook`](skills/playbook/SKILL.md): a Claude Code skill that applies the playbook; link it into `~/.claude/skills/`.

## 🏷️ Why it is called .github

GitHub gives this name a special meaning. When a public repository is called exactly `.github`, GitHub uses its issue forms, its pull request template, and files such as `SECURITY.md` and `CONTRIBUTING.md` for every other repository of the same owner that doesn't have its own. Under any other name, the forms here would work for this repository alone.

- **A repository's own files win.** One with its own issue forms uses only those, and none from here.
- **The rest came along.** GitHub does nothing with the playbook, the scripts, the actions or the template. They live here because this was already the place for what the projects share.
- **There is a [`.github/`](.github) folder in it too.** Every repository can have one: it holds the workflows, and here also the shared forms.
- **On a computer it is called `dot-github`.** A folder whose name starts with a dot is hidden, which is a pity for something you want to find.

## 👥 Who it is for

1. **Mark**, who owns the projects and would like to find everything in the same place in each of them, also after half a year away.
2. **The AI assistant** that works in them. It reads the playbook as its instructions, and it can't read minds: a rule is written so that it can be followed without guessing.
3. **Contributors** to a project. They meet the issue forms and the pull request template, and don't have to read the playbook. They may, of course.

Just looking around? Welcome. It is not made for others to run their own projects with ([D1](DECISIONS.md#d1)), but nobody minds you reading along.

## 🎒 What it assumes

- A Python app in a Docker image, with `uv` for its packages and Zensical for its docs ([D2](DECISIONS.md#d2)).
- One owner, who decides and merges.
- A public repository under a personal GitHub account. `apply.sh` does not work for an organisation's projects.
- No paid services.
- No hurry: a repository comes along with a new version of the playbook when the owner wants it to. Its `CLAUDE.md` says which version it follows.

## 🏠 Who follows it

- 📼 [Mixtape Society](https://github.com/mark-me/mixtape-society): mixtapes from your own music library, to share with a link.
- 💾 [Mnemosynce](https://github.com/mark-me/mnemosynce): snapshots of your home server, and an email when something goes wrong.
- 💿 [Sleeve & Shelf](https://github.com/mark-me/sleeve-shelf): your vinyl, sorted across real shelves.
