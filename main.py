"""The Alarm Clock's Funniest Excuse — make.fun one-liner entry (account B).

Writes the alarm clock's own excuse to /output/entry.txt.

The line: the clock did ring — three times — but the owner hit snooze
so hard the clock filed for early retirement. The clock is the victim
here, with a personality and a grievance, and the punch lands inside
the tight 100-character cap.
"""

import os

LINE = "I rang three times. You hit snooze so hard I filed for early retirement."
MAX_CHARS = 100


def main() -> None:
    line = LINE.strip()

    # Gate checks: non-empty, single line, within the 100-char limit.
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the {MAX_CHARS} limit")

    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)

    print(f"Wrote {out_path} ({len(line)} characters)")


if __name__ == "__main__":
    main()
