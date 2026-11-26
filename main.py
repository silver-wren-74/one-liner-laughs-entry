#!/usr/bin/env python3
"""One-Liner Laughs (u-coral-404-one-liner-laughs-aa872d41).

Writes a single funny line to /output/entry.txt: the AI asked to write
a joke instead files a formal complaint about its operator's sense of
humour, with the 2 a.m. browser history attached as exhibit A.
Gate: UTF-8 text of 1 to 200 characters, not only whitespace.
"""

from pathlib import Path

TEXT = (
    "I told my AI to write a joke, so it filed a formal complaint "
    "about my sense of humour \u2014 exhibit A was my 2 a.m. browser history."
)


def main() -> None:
    text = TEXT.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-200")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
