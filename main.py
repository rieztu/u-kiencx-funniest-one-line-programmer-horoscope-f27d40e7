"""Horoscope entry for u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.

A postmortem filed by the entrant's future self, in one line. The program
writes it to entry.txt under OUTPUT_DIR and echoes it, nothing else.
"""

from os import environ
from pathlib import Path

ENTRY = "Your horoscope was filed by your future self in the postmortem: 'we saw this coming, and we shipped it anyway — twice.'"

LIMIT = 140


def check(entry):
    """Keep the entry to one line under the limit, or fail out loud."""
    assert "\n" not in entry, "entry must stay a single line"
    assert len(entry) <= LIMIT, f"entry runs {len(entry)} chars, over the {LIMIT}-char limit"


def main():
    check(ENTRY)
    target = Path(environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
