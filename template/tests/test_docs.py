"""Tests for the documentation: what the playbook asks of every project, and room for more."""

import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).parent.parent
DOCS = ROOT / "docs-site" / "docs"
CONFIG = tomllib.loads((ROOT / "docs-site" / "zensical.toml").read_text(encoding="utf-8"))["project"]


def _pages(entries: list) -> list[str]:
    """Every page a part of the navigation names."""
    found = []
    for entry in entries:
        for value in entry.values() if isinstance(entry, dict) else [entry]:
            found += _pages(value) if isinstance(value, list) else [value]
    return found


def test_the_navigation_names_every_page_and_only_pages_that_exist():
    on_disk = [page.relative_to(DOCS).as_posix() for page in DOCS.rglob("*.md")]
    assert sorted(_pages(CONFIG["nav"])) == sorted(on_disk)


def test_every_picture_a_page_shows_is_there():
    missing = [
        f"{page.relative_to(DOCS)}: {target}"
        for page in DOCS.rglob("*.md")
        for target in re.findall(r"!\[[^\]]*\]\(([^)\s]+)", page.read_text(encoding="utf-8"))
        if not (page.parent / target.partition("#")[0]).is_file()
    ]
    assert missing == []


def test_every_environment_variable_is_described():
    def variables(path: Path) -> set[str]:
        return set(re.findall(r"MY_APP_[A-Z_]+", path.read_text(encoding="utf-8")))

    used = set()
    for path in [*(ROOT / "src").rglob("*.py"), *(ROOT / "docker").iterdir()]:
        used |= variables(path)
    # What the image sets for itself is for who builds it, not for who runs the app.
    image = {"MY_APP_VERSION", "MY_APP_HELP_DIR"}

    assert used - image - variables(DOCS / "user" / "installation.md") == set()
    assert image - variables(DOCS / "developer" / "index.md") == set()


def test_the_user_guide_needs_nothing_from_outside():
    # The theme loads its fonts and Mermaid from another site; the help has to work offline.
    assert CONFIG["theme"]["font"] is False
    with_a_diagram = [p.name for p in (DOCS / "user").rglob("*.md") if "```mermaid" in p.read_text(encoding="utf-8")]
    assert with_a_diagram == []


def test_docker_commands_keep_the_app_to_the_machine():
    # Docker opens a published port past the firewall: "5000:5000" is open to the whole network.
    ports = [
        (path.name, port)
        for path in [*DOCS.rglob("*.md"), ROOT / "README.md", *(ROOT / "docker").glob("*.yml")]
        for port in re.findall(r"(?:-p |--publish[ =]|- \")((?:[\d.]+:)?\d+:\d+)", path.read_text(encoding="utf-8"))
    ]
    assert ports
    assert [(name, port) for name, port in ports if not port.startswith("127.0.0.1:")] == []
