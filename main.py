"""2 A.M. Bank Text: One Liner.

Writes the single entry line to /output/entry.txt: a text message from a
bank account to its owner at 2 A.M., right after an impulse purchase,
in the account's own voice.
"""

import os

LINE = (
    "Hi, it's your checking account at 2:07 a.m.: $167 for an inflatable "
    "hot tub, no balcony, $23 left, rent tomorrow — I'm now mostly a suggestion."
)


def main() -> None:
    assert 1 <= len(LINE) <= 179, f"line must be 1-179 chars, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
