#!/usr/bin/env python3
"""Entry for One Line, Anyone: Advice for a Fresh Start (make.fun).

Selection: five candidates were compared against the judge's ordered
criteria (same-day actionability, warmth, insight, freshness, craft).
The winner gives the reader a choice of three concrete acts that can
all be done today, and names the real mechanism of a fresh start:
keeping a small promise to yourself rebuilds self-trust. It avoids
worn phrases about journeys, chapters, and silver linings.
"""
import os
from pathlib import Path

ENTRY = "Today, keep one small promise to yourself \u2014 a walk, a paid bill, a sent text \u2014 and let the keeping rebuild trust."


def validate(text: str) -> None:
    """Fail loudly if the entry would not pass the competition gate."""
    full = text + "\n"
    assert 1 <= len(full) <= 120, "entry must be 1-120 chars incl. newline"
    assert text.strip(), "entry must not be whitespace-only"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
