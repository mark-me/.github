"""Tests for the help: the user guide, built for the image and served by the app."""

import importlib.util
from pathlib import Path

import pytest

from my_app.app import create_app
from my_app.help import ONLINE

ROOT = Path(__file__).parent.parent


@pytest.fixture(scope="module")
def build_help():
    """docs-site/build_help.py as a module."""
    spec = importlib.util.spec_from_file_location("build_help", ROOT / "docs-site" / "build_help.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def built(build_help, tmp_path_factory):
    """The help, built as the image has it."""
    folder = tmp_path_factory.mktemp("help") / "help"
    build_help.build(folder, version="1.2.3+test", strict=True)
    return folder


def test_the_help_is_the_user_guide_alone_with_its_version(build_help, built):
    assert not (built / "developer").exists()
    assert not (built / "project").exists()
    assert "version 1.2.3+test" in (built / "user" / "index.html").read_text(encoding="utf-8")
    assert build_help.outside_resources(built) == []


def test_the_app_serves_the_help(monkeypatch, built):
    monkeypatch.setenv("MY_APP_HELP_DIR", str(built))
    client = create_app().test_client()

    assert client.get("/help/").headers["Location"] == "/help/user/"
    assert client.get("/help/user/installation/").status_code == 200
    assert client.get("/help/user/nothing/").status_code == 404
    assert client.get("/help/user/../../secret").status_code == 404


def test_without_a_built_help_it_comes_from_github_pages(monkeypatch):
    monkeypatch.delenv("MY_APP_HELP_DIR", raising=False)

    answer = create_app().test_client().get("/help/user/installation/")

    assert answer.headers["Location"] == ONLINE + "user/installation/"


def test_the_image_builds_its_help_with_its_version():
    dockerfile = (ROOT / "docker" / "Dockerfile").read_text(encoding="utf-8")
    assert 'python build_help.py --strict --version "${APP_VERSION}" /app/help' in dockerfile
