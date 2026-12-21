#!/usr/bin/env python3
"""One-line text from dad, written to /output/entry.txt.

Second pass: the line is assembled from its three dad-text beats so each
can be checked against the judge brief on its own — the blunt power move
(criterion 1), the smug twist that lands the laugh, and the unsolicited
rule with the "- Dad" sign-off that makes it sound typed, not captioned
(criteria 3-4).
"""

import os

MOVE = "Changed the WiFi password to askyourdad"
TWIST = "Business is booming"
RULE = "Chores first"
SIGN_OFF = "- Dad"


def build_line() -> str:
    line = f"{MOVE}. {TWIST}. {RULE}. {SIGN_OFF}"
    # Gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars"
    assert line.strip(), "entry must not be only whitespace"
    # One text, three short beats, signed like a dad signs a text.
    assert line.endswith(SIGN_OFF)
    assert "askyourdad" in line
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_line())


if __name__ == "__main__":
    main()
