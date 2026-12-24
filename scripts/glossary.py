"""Mark the terms of GLOSSARY.md in the other pages, with a link that shows the definition.

    python3 scripts/glossary.py            # mark them
    python3 scripts/glossary.py --check    # only say which pages are not up to date

The first time a page uses a term, it becomes [termⓘ](GLOSSARY.md#term "definition"): the
definition shows when you point at it. In the playbook, which is read in parts, that is the
first time in each section. Headings, code, links and text to say to the assistant stay as
they are.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ("README.md", "SETUP-COMPUTER.md", "NEW-PROJECT.md", "EXISTING-PROJECT.md",
         "DAILY-WORK.md", "PLAYBOOK.md", "DECISIONS.md", "ROADMAP.md")
IN_PARTS = {"PLAYBOOK.md"}

ENTRY = re.compile(r"^## (.+)\n\n<!-- (.+) -->\n(.+)$", re.MULTILINE)
MARK = re.compile(r'\[([^\]\n]+)ⓘ\]\(GLOSSARY\.md#[^)"]* "[^"\n]*"\)')
# What is left alone: blocks of code, headings, quotes, code, links, tags and quoted text
SKIP = "|".join((
    r"^ *```(?s:.*?)^ *```$", r"^#+ .*$", r"^ *>.*$", r"`[^`\n]+`",
    r"\[(?:[^\[\]\n]|\[[^\]\n]*\])*\]\([^)\n]*\)", r"<[^>\n]+>", r'"[^"\n]*"',
))


def terms(glossary: str) -> dict[str, tuple[str, str]]:
    """Each form of each term, in small letters, with the term's anchor and definition."""
    return {
        form.lower(): (heading.lower().replace(" ", "-"), definition)
        for heading, forms, definition in ENTRY.findall(glossary)
        for form in forms.split("|")
    }


def mark(text: str, known: dict[str, tuple[str, str]], in_parts: bool = False) -> str:
    """The text with each term marked where it is first used."""
    forms = "|".join(re.escape(form) for form in sorted(known, key=len, reverse=True))
    pattern = re.compile(rf"(?P<skip>{SKIP})|(?<![\w./-])(?P<term>(?i:{forms}))(?![\w/-]|\.\w)", re.MULTILINE)
    seen: set[str] = set()

    def replace(found: re.Match[str]) -> str:
        if skipped := found["skip"]:
            if in_parts and skipped.startswith("## "):
                seen.clear()
            return skipped
        anchor, definition = known[found["term"].lower()]
        if anchor in seen:
            return found["term"]
        seen.add(anchor)
        return f'[{found["term"]}ⓘ](GLOSSARY.md#{anchor} "{definition}")'

    return pattern.sub(replace, MARK.sub(r"\1", text))


def main() -> None:
    """Mark the pages, or with --check say which are not up to date."""
    known = terms((ROOT / "GLOSSARY.md").read_text(encoding="utf-8"))
    changed = []
    for name in PAGES:
        page = ROOT / name
        text = page.read_text(encoding="utf-8")
        marked = mark(text, known, name in IN_PARTS)
        if marked != text:
            changed.append(name)
            if "--check" not in sys.argv:
                page.write_text(marked, encoding="utf-8")
    if changed and "--check" in sys.argv:
        sys.exit(f"Run python3 scripts/glossary.py: the terms are not marked in {', '.join(changed)}")
    print("Marked: " + ", ".join(changed) if changed else "Every term is marked.")


if __name__ == "__main__":
    main()
