"""Help: the user guide, served within the app under /help/.

The Docker image carries the user guide alone, built by docs-site/build_help.py, so the help
belongs to the version that runs, and works offline. Without a built help, as in a local run,
the help is taken from GitHub Pages.
"""

from pathlib import Path

from flask import Blueprint, current_app, redirect, send_from_directory, url_for

blueprint = Blueprint("help", __name__, url_prefix="/help")

ONLINE = "https://mark-me.github.io/my-app/"


@blueprint.get("/", defaults={"path": ""})
@blueprint.get("/<path:path>")
def page(path: str):
    """A page of the help.

    Args:
        path: The page, as the site has it, such as "user/installation/".
    """
    if path == "":
        # The help starts at the user guide: it has no home page of the site.
        return redirect(url_for("help.page", path="user/"))
    directory = current_app.config["HELP_DIR"]
    if not directory or not (Path(directory) / "user" / "index.html").is_file():
        return redirect(ONLINE + path)
    if path.endswith("/"):
        path += "index.html"
    return send_from_directory(Path(directory).resolve(), path)
