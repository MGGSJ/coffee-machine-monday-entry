"""Entry for the make.fun coffee machine Monday excuse competition.

Writes the one-liner to /output/entry.txt (override the directory
with MAKEFUN_OUTPUT_DIR for local testing).
"""

import os
from pathlib import Path

# Voice: the office coffee machine, grieving its unthanked labour.
ENTRY = (
    "I'm not slow, I'm in mourning: yesterday I made 40 espressos for "
    "people who thanked the meeting, and not one of them thanked me."
)
MAX_CHARS = 160


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} characters, limit is {MAX_CHARS}"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt written: {len(ENTRY)} characters (limit {MAX_CHARS})")


if __name__ == "__main__":
    main()
