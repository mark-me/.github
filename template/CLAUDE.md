# Working in this repository

My App: what it does, in one sentence. Mark owns it and decides; you work in it as an assistant.

Follows the playbook, version 2.10 ([PLAYBOOK.md](https://github.com/mark-me/.github/blob/main/PLAYBOOK.md)). Read it before you change anything: it holds the docs, the roadmap and functional design, the known issues and decisions, the issues and the project board, and how to work here. What follows is particular to this repository.

- Main branch: `main`.
- Branches that stay: `main`, and `test` when there is one (its push builds the `test` image). Others go once merged, as the playbook says.
- Decisions: [docs-site/docs/project/decisions.md](docs-site/docs/project/decisions.md).
- Tests: `uv run python -m pytest` and `uv run python -m ruff check src tests`.
- For the review before a release: the code is in `src/my_app`. Say here which parts it has and what each may use, and where a mistake costs the most, once there are any.
- Docs: `docs-site/docs`, built with Zensical. Check a change with `uv run python -m zensical build --strict` from `docs-site`, in a copy without `docs-site/.cache`. The image serves the user guide alone as its help: `uv run python build_help.py --strict` from `docs-site` builds it the same way.
- Its own issue forms are in [.github/ISSUE_TEMPLATE](.github/ISSUE_TEMPLATE). The pull request template comes from `mark-me/.github`.
