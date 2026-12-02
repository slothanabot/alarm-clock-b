"""The Alarm Clock's Funniest Excuse -- make.fun one-liner entry (account B: keen-panda-72).

The entry is one line spoken by the alarm clock itself, excusing the
missed wake-up, written to entry.txt. The clock did its job -- it rang
three times -- but the owner hit snooze so hard the clock filed for
early retirement. The clock is the wronged employee here, not a broken
gadget: it has a grievance, a union's worth of patience, and a punch
that fits inside the tight 100-character cap.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ENTRY = "I rang three times. You hit snooze so hard I filed for early retirement."
LIMIT = 100


def check(line: str) -> str:
    """Return the entry line after enforcing the sealed gate."""
    text = line.strip()
    if not text:
        raise ValueError("entry is empty")
    if any(ch in text for ch in "\r\n"):
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")
    return text


def write_entry(line: str) -> Path:
    """Write the line to entry.txt in the make.fun output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> int:
    line = check(ENTRY)
    target = write_entry(line)
    print(f"wrote {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
