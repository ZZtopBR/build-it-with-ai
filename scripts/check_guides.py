"""Checks that every guide keeps the shape the README and AGENTS.md promise.

Run from the repository root: python scripts/check_guides.py
Exit code 0 when everything passes, 1 otherwise.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDES = ROOT / "guides"

# Sections every guide must have, in this order.
REQUIRED = [
    "## What you will build",
    "## Who uses this in the market",
    "## Why it works",
    "## What you need to have",
    "## Where it goes wrong",
    "## For the AI that will guide you",
    "## Template to copy",
]
# Words that must not reach a published guide.
FORBIDDEN = ["DRAFT", "rascunho", "TODO", "lorem ipsum"]
# Secret-looking strings: long runs of letters and digits, or common key prefixes.
SECRET = re.compile(r"\b(?:[A-Za-z0-9_\-]{40,}|sk-[A-Za-z0-9]{10,}|EAA[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,})\b")
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def check_guide(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    if not text.startswith("# DIY "):
        errors.append("title must start with '# DIY '")
    position = -1
    for heading in REQUIRED:
        found = text.find("\n" + heading)
        if found < 0:
            errors.append(f"missing section: {heading}")
        elif found < position:
            errors.append(f"section out of order: {heading}")
        else:
            position = found
    ai_block = text.split("## For the AI that will guide you", 1)[-1]
    if "0. First ask me who this is for" not in ai_block:
        errors.append("AI block must start its rules with '0. First ask me who this is for'")
    if "Done when:" not in ai_block:
        errors.append("AI block must end with a 'Done when:' line")
    if "Sold as a service:" not in text:
        errors.append("market section must say how it is 'Sold as a service:'")
    for word in FORBIDDEN:
        if word.lower() in text.lower():
            errors.append(f"forbidden word: {word}")
    if SECRET.search(text):
        errors.append("secret-looking string found")
    if text.count("```") % 2:
        errors.append("unbalanced code fences")
    return errors


def check_links(path: Path) -> list[str]:
    errors: list[str] = []
    for target in LINK.findall(path.read_text(encoding="utf-8")):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if not (path.parent / target).resolve().exists():
            errors.append(f"broken link: {target}")
    return errors


def main() -> int:
    guides = sorted(GUIDES.glob("diy-*.md"))
    failures = 0
    if not guides:
        print("FAIL no guides found in guides/")
        return 1
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for guide in guides:
        errors = check_guide(guide) + check_links(guide)
        if f"guides/{guide.name}" not in readme:
            errors.append("not listed in README.md")
        status = "ok  " if not errors else "FAIL"
        print(f"{status} {guide.relative_to(ROOT)}")
        for error in errors:
            print(f"     - {error}")
        failures += bool(errors)
    for doc in [ROOT / "README.md", ROOT / "AGENTS.md", ROOT / "docs" / "SETUP.md"]:
        errors = check_links(doc)
        print(f"{'ok  ' if not errors else 'FAIL'} {doc.relative_to(ROOT)} (links)")
        for error in errors:
            print(f"     - {error}")
        failures += bool(errors)
    print(f"\n{len(guides)} guides, {failures} with problems")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
