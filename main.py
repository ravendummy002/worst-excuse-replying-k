#!/usr/bin/env python3
"""Write the worst excuse for replying 'k' to a three-paragraph message."""

from pathlib import Path

ENTRY = (
    "Sorry, I was mid-negotiation with the goose that broke in, sat on my "
    "keyboard, and was holding my thumbs hostage in exchange for the Wi-Fi "
    "password."
)


def main() -> None:
    # Gate: one line, 1 to 280 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, "entry out of gate range"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
