"""Sorry, I Heard That Wrong -- make.fun entry program.

Writes a single one-line apology (at most 140 characters) from a smart
speaker that misheard its owner, to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Deterministic: the same text on every run. No network, no randomness,
no input files. The entry is never written into this repository.
"""

import os
from pathlib import Path

ENTRY = "Sorry, I heard 'alarm for 7am' as 'alarm for 7am sharp,' so I ordered 700 alarm clocks. They arrive at 7am. Sharp."

MAX_CHARS = 140


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over the 140 limit"
    # Written exactly as-is: no trailing newline, so the file holds only
    # the one line the judge reads (114 characters, well inside the cap).
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)}-character entry to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
