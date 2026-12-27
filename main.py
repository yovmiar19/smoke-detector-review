"""Smoke detector restaurant review entry for make.fun.

The kitchen smoke detector reviews dinner it watched happen:
the cook's 'blackened chicken' was, to the alarm that went
off, a fire drill the whole street got to hear. Writes the
single line to /output/entry.txt, the path the grader reads.
"""

import os
from pathlib import Path

LINE = (
    "One star: he called it blackened chicken, I called it a "
    "fire drill — and the whole street heard my review."
)


def check(line: str) -> None:
    """Mirror the bounty gate: one line, 1 to 180 characters."""
    assert 1 <= len(line) <= 180, f"length {len(line)} out of range"
    assert "\n" not in line, "entry must be a single line"
    assert line == line.strip(), "no leading or trailing whitespace"
    assert line.strip(), "entry must not be only whitespace"


def main() -> None:
    check(LINE)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
