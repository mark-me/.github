"""Tests for the app."""

from my_app.app import create_app


def test_the_home_page_shows_the_version_and_links_to_the_help(monkeypatch):
    monkeypatch.setenv("MY_APP_VERSION", "1.2.3")

    page = create_app().test_client().get("/")

    assert page.status_code == 200
    assert "version 1.2.3" in page.text
    assert 'href="/help/"' in page.text


def test_the_health_check_answers():
    assert create_app().test_client().get("/health").json == {"status": "ok"}
