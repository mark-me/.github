"""Check the links between the Markdown files of this repository.

A link to a file has to lead to one that exists, and a link to a heading or an anchor to one
that is there, named as GitHub names it, or as the page names it itself (`{#name}`, in the docs
of the template). Links to other sites are not followed, and what stands
in a code block or between backticks is not a link.

    python3 scripts/check_links.py [<folder>]
"""

import re
import sys
from pathlib import Path

FENCE = re.compile(r"^( *)(```+|~~~+).*?^\1\2 *$", re.MULTILINE | re.DOTALL)
CODE = re.compile(r"`[^`\n]+`")
LINK = re.compile(r"\]\(([^)\s]+)(?: \"[^\"\n]*\")?\)")
HEADING = re.compile(r"^#+ +(.+?) *$", re.MULTILINE)
NAMED = re.compile(r" *\{#([\w-]+)\}$")
# What building and testing leave behind
GENERATED = {".git", ".venv", ".cache", "site"}
ANCHOR = re.compile(r'<a id="([^"]+)"')


def anchors(text: str) -> set[str]:
    """The names a link can lead to in a page: its headings and its own anchors."""
    text = FENCE.sub("", text)
    names: set[str] = set(ANCHOR.findall(text))
    seen: dict[str, int] = {}
    for heading in HEADING.findall(text):
        if named := NAMED.search(heading):
            names.add(named[1])
            continue
        heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
        name = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        count = seen.get(name, 0)
        seen[name] = count + 1
        names.add(f"{name}-{count}" if count else name)
    return names


def broken_links(root: Path) -> list[str]:
    """Every link that leads nowhere, as ``file: link (reason)``."""
    broken = []
    for page in sorted(root.rglob("*.md")):
        if GENERATED & set(page.relative_to(root).parts):
            continue
        for link in LINK.findall(CODE.sub("", FENCE.sub("", page.read_text(encoding="utf-8")))):
            if re.match(r"[a-z][a-z0-9+.-]*:", link):
                continue
            path, _, anchor = link.partition("#")
            target = page.parent / path if path else page
            if not target.exists():
                broken.append(f"{page.relative_to(root)}: {link} (no such file)")
            elif anchor and target.suffix == ".md":
                if anchor not in anchors(target.read_text(encoding="utf-8")):
                    broken.append(f"{page.relative_to(root)}: {link} (no such heading)")
    return broken


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    if found := broken_links(folder):
        sys.exit("Links that lead nowhere:\n" + "\n".join(found))
    print("Every link between the files leads somewhere.")
