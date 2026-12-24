---
icon: lucide/code
---

# Developer guide

A Flask app, served by Waitress, in a Docker image.

| Path | What it holds |
| ---- | ------------- |
| `src/my_app/app.py` | The app and its pages |
| `src/my_app/help.py` | The help: the user guide, served under `/help/` |
| `docs-site/` | This site, and `build_help.py`, which builds the user guide for the image |
| `docker/` | The Dockerfile and an example for Docker Compose |

## Working on it

With [uv](https://docs.astral.sh/uv/):

```bash
uv run python -m my_app                    # run it on http://127.0.0.1:5000
uv run python -m pytest                    # the tests
uv run python -m ruff check src tests      # the linter
cd docs-site && uv run python -m zensical serve   # this site, while writing
```

## The image

```bash
docker build -f docker/Dockerfile -t my-app .
```

It sets two variables for itself: `MY_APP_VERSION`, the version shown at the foot of the pages, from the build argument `APP_VERSION`; and `MY_APP_HELP_DIR`, the folder with the built help. Without that folder, `/help/` leads to this site.

## The checks

Every pull request is checked by the workflows in `.github/workflows/`; [the playbook](https://github.com/mark-me/.github/blob/main/PLAYBOOK.md#workflows) says what each does.
