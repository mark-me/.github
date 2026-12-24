# Daily work

The project follows the [playbook](PLAYBOOK.md), and there is something to do. This page is about that: what you say, what Claude does with it, and what comes back to you. The rules behind it are in [the flow](PLAYBOOK.md#4-the-flow).

New on this computer? First [set it up](SETUP-COMPUTER.md). Does the repository not follow the playbook yet? Then [convert it](EXISTING-PROJECT.md).

## 🔁 The usual round

```mermaid
flowchart LR
    A["🧑 You ask"] --> B["🤖 Claude builds<br/>on a branch"] --> C["🧑 You say yes"] --> D["🤖 Pull request,<br/>with green checks"] --> E["🧑 You merge"] --> F["🤖 Cleans up"]
```

Claude asks first before it commits, pushes or opens a pull request. It never merges.

## 💬 What you can ask

| You want to… | Say something like | Claude does | You do |
| ------------ | ------------------ | ----------- | ------ |
| report a problem | "The logo is missing from the QR codes" | Records it: an issue, the known issues page and the roadmap. Suggests a milestone | Choose the milestone |
| plan a feature | "I want to copy a mixtape" | Writes the design page, the issue and the line on the roadmap | Answer its open questions, choose the release |
| have something built or fixed | "Build #445" | Works on a branch, with tests, docs and the changelog, and opens the pull request | Try it, review it, merge it |
| make a release | "Prepare v1.1.0" | Prepares [a release](PLAYBOOK.md#a-release) in a pull request. After your merge: the tag, the GitHub release, and closing the milestone | Merge, and say that it may go out |
| repair a release now | "This can't wait for v1.1.0" | [A hotfix](PLAYBOOK.md#a-hotfix) with only the fix | Decide that it is one, and merge |
| know where things stand | "What is left for v1.1.0?" | Looks at the milestone, the board and the open pull requests | |

## 📬 What comes by itself

- **Dependabot** opens pull requests for new versions, every Monday. Merge them when the checks are green; a new major version deserves a look at what changed.
- **The weekly scan** looks at the published image every Monday, and the newest release is built again with the security fixes of that day. Did one fail? GitHub sends an email; ask Claude to look at it.
- **The board** moves an issue along when its pull request is opened and merged.

## 🆙 A new version of the playbook

Once in a while, when it suits you. The first line of `CLAUDE.md` that names the playbook says which version the project follows; the [version table](PLAYBOOK.md) says what has changed since then, and what to do to come along. Ask:

> Bring this repository along to the newest version of the playbook.
