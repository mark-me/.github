"""The web app."""

import os

from flask import Flask, render_template

from my_app import help as help_pages


def create_app() -> Flask:
    """Build the app, with its settings from the environment.

    Returns:
        The app.
    """
    app = Flask(__name__)
    app.config["VERSION"] = os.environ.get("MY_APP_VERSION", "dev")
    app.config["HELP_DIR"] = os.environ.get("MY_APP_HELP_DIR")
    app.register_blueprint(help_pages.blueprint)

    @app.get("/")
    def home():
        return render_template("home.html", version=app.config["VERSION"])

    @app.get("/health")
    def health():
        # For the health check of the Docker image
        return {"status": "ok"}

    return app
