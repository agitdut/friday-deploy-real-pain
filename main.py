#!/usr/bin/env python3
"""Write one funny line about deploying on a Friday to /output/entry.txt.

Deterministic, standard library only. The output path defaults to
/output/entry.txt; ENTRY_OUTPUT may override it for local testing.
"""

import os
from pathlib import Path

# Tightened after mock-judging six candidates against the brief:
# the calm/respect setup makes the 3 a.m. page land harder, and
# dropping "that" keeps the punchline arriving a beat sooner.
LINE = (
    "I deployed on Friday so calmly my on-call phone started "
    "charging itself out of respect—then rang at 3 a.m."
)


def render() -> str:
    """Return the entry text, guaranteed to be one line within the cap."""
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    return LINE + "\n"


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
