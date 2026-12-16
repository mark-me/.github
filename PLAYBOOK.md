# Playbook

How a project of mark-me is run: its docs, its issues and its project board, and how an AI assistant works in it. One home for the method: change it here, raise the version, and bring each repository along (see [Bringing a repository along](#bringing-a-repository-along)).

**Version 1** · 2026-12-16

| Version | What changed |
| ------- | ------------ |
| 1 | First version, from Mixtape Society and Mnemosynce |

## 1. The docs say what the project does

The documentation is a Zensical (or MkDocs) site in `docs-site/docs`. It describes the project as it is now, checked against the code; plans have pages of their own.

- **Check every claim** against the code or a test before writing it. If you can't find it, don't write it.
- **One home per fact.** Each fact is explained in full on one page; other pages say it in a sentence and link there.
- **No plans in the guides.** No "currently", "coming soon" or "may be added later": plans go on the roadmap or the ideas page.
- **A strict build.** `zensical build --strict` in a copy without `docs-site/.cache`, which hides warnings.
- A project may write its own style guide (`project/style-guide.md`) on top of this.

## 2. The project pages

Under `docs-site/docs/project/`:

| Page | Holds |
| ---- | ----- |
| `roadmap.md` | What comes next: releases with a theme, `{#vXYZ}` anchors on their headings, and what is ruled out on purpose. Each line links to its design and issue: `… · [Design](features/<page>.md) · [#N](issue)`. ✅ marks a line on the main branch. The fixes for known issues planned in a release are listed under it. |
| `features/index.md` | The functional design: how to read a feature, the statuses, and a table of features by release with their issues |
| `features/<feature>.md` | One feature, in the parts below |
| `known-issues.md` | Problems found and not fixed yet, in sections by area, as rows of *Issue · Risk · Impact · More*. **Decision** in the Issue column marks one that waits for the owner's choice. *More* links to the developer page that names it under its known gaps, and to its issue. A fixed issue leaves the page. |
| `decisions.md` | The choices that shape the project, as `D1`, `D2`…: **Decided**, **Why**, **Rules out**, and **Checked by** when a test checks it. A change that clashes with one reconsiders it first. |
| `changelog.md` | What changed for the user, under **Unreleased** until a release: Added, Changed, Fixed, Security, Removed |
| `ideas.md` | Ideas not planned in a release yet |

### A feature page

```markdown
# <Feature>

| Release | Status | Issue | Related |
| ------- | ------ | ----- | ------- |
| [vX.Y.Z](../roadmap.md#vxyz) | Planned | [#N](…/issues/N) | links to guides or decisions |

## Why
The problem it solves.

## What you see
The feature as its user meets it.

## Rules
What it does in each case, including the awkward ones.

## Not included
What is left out on purpose.

## Open questions
Choices still to make. A clash with a decision is named here.

## Done when
- [ ] The checks that say the feature is finished
```

Statuses: **Planned**, **In progress**, **In review**, **Done** (on the main branch), **Released** (with the release; the page then describes what was released).

## 3. GitHub

### Labels

From `labels.json`: `bug`, `feature` and `decision`. `apply.sh` sets them, and renames `enhancement` to `feature`.

### Milestones

One per release on the roadmap, named `vX.Y.Z`, with the description `<Theme>. <docs site>/project/roadmap.html#vxyz` (or `roadmap/#vxyz` for a site with directory URLs).

### Issues

- **A feature** gets an issue labelled `feature`, with the release's milestone. Its body: `**Design:** [<Feature>](<page>) · release [vX.Y.Z](<roadmap anchor>)`, a sentence that the page holds the design and the issue the work, then `## Why` and `## Done when` from the page. The page stays the design; the checklist is ticked in the issue.
- **A known issue** gets an issue labelled `bug`, plus `decision` when it waits for a choice. Its body: what goes wrong and its impact, `**Risk:** <level> · [Known issues](<page>#<section>)`, and `**Decision:** <the question>` where there is one. It gets a milestone once it is planned in a release.
- Links from GitHub to the docs use the site's real addresses: a site with `use_directory_urls = false` ends them in `.html`.
- A repository without issue forms of its own uses the ones in this repository: Bug and Feature, and no blank issues.

### The project board

One public project per repository, linked to it, named after the project, described as "Roadmap: features, known issues and releases".

- **Status**: Backlog, Ready, In progress, In review, Done.
- **Views**: *Everything* (a table of all items), *Features* (a board, `label:feature`) and *Known issues* (a table, `label:bug`), each showing Title, Status, Labels, Milestone and Linked pull requests.
- **Workflows**, switched on by hand in the board's **⋯ → Workflows** (the API can't): Item added to project → Backlog; Pull request linked to issue → In review; Item closed → Done; Pull request merged → Done; Auto-add to project with `repo:<owner>/<repo> is:issue`.
- Grouping a view by milestone, and sorting, are set by hand as well.

## 4. The flow

- **A problem is found**: a row on `known-issues.md` and a `bug` issue, in the same change, also when it waits for a decision. It is never kept only in a private list.
- **It is planned**: a line under the release on the roadmap, and that milestone on its issue.
- **A feature is planned**: a design page, a `feature` issue with the milestone, and a line on the roadmap linking both.
- **It is fixed or built**: one branch per fix or feature, from the main branch. The pull request says `Closes #N`; it removes the known issue's row and its known-gap line, ticks the roadmap line, updates the feature page's status, and adds the change to the changelog under Unreleased. The board moves the issue to Done when it is merged.
- **A decision is made**: the choice goes in the issue; a lasting one goes on `decisions.md` too.

## 5. Working with an AI assistant

What holds in every repository, on top of the repository's own `CLAUDE.md`:

- The owner decides. Read `decisions.md` before a change; name a clash before building, and don't work around it.
- Commit, push or open a pull request only when the owner asks. Never merge, never force-push.
- Commit messages: each paragraph on one line, no Co-Authored-By trailer or other AI attribution. Pull requests: in English, following the pull request template, without a "Generated with" line.
- Code, docs, interface text and pull requests in English; replies to the owner in Dutch.
- A failing test is fixed, not retried until it passes.
- Every problem noticed along the way follows [the flow](#4-the-flow) at once.

## Bringing a repository along

1. Run `scripts/apply.sh <owner>/<repo> "<Project title>"` from this repository. It sets the labels, makes or updates the board (status, views, link to the repository) and lists the workflows that are still off. Running it again is safe.
2. Switch on the workflows it lists, by hand.
3. Add to the repository's `CLAUDE.md`: `Follows the playbook, version N: https://github.com/mark-me/.github/blob/main/PLAYBOOK.md`, with what is particular to the repository (its test commands, its docs pages).
4. Bring the docs in line with the version: the project pages above, the feature pages, the links to issues. The `playbook` skill does this with an assistant.

A repository that says it follows an older version is brought along by reading this page's version table from there on.
