#!/usr/bin/env python3
"""Duskline Gold or Bitcoin - Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text answering one question: a year from
today, will gold or Bitcoin be the better store of value, and why?

The pick is Bitcoin. The case is supply: Bitcoin's new issuance runs
about 0.8% a year after the 2024 halving, against roughly 1.7% a year of
new mined gold added to the above-ground stock, so in a year of falling
real yields the scarcer asset has the stronger claim - provided risk
appetite holds, which is the honest risk in the pick.

Python 3.13, standard library only, deterministic, no network.
Writes to $MAKEFUN_OUTPUT_DIR/entry.txt only. If that directory cannot
be written, it falls back to a temporary directory outside the repo and
never crashes; it never writes into the repository directory.
"""

import os
import sys
import tempfile
from pathlib import Path

ENTRY = (
    "Bitcoin: new supply grows 0.8% a year versus 1.7% for mined gold, "
    "so as real yields fall the scarcer asset wins, if risk appetite holds."
)

MAX_CHARS = 140


def validate(text: str) -> str:
    """Validate the entry before and after writing.

    The line must be non-empty, a single line, within the 140-character
    gate, and exactly the text we intended - no trailing whitespace, no
    accidental edits.
    """
    assert text, "entry must not be empty"
    assert text.strip() == text, "entry must not have leading/trailing whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert text == ENTRY, "entry text mismatch"
    return text


def write_entry(text: str) -> Path | None:
    """Write entry.txt, falling back to a temp dir, never crashing."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.append(Path(tempfile.gettempdir()) / "duskline-gold-or-bitcoin-out")
    last_error = None
    for out_dir in candidates:
        try:
            out_dir.mkdir(parents=True, exist_ok=True)
            target = out_dir / "entry.txt"
            target.write_text(text, encoding="utf-8")
            written = target.read_text(encoding="utf-8")
            validate(written)
            return target
        except OSError as exc:  # directory unwritable: try the next one
            last_error = exc
    print(f"warning: could not write entry.txt ({last_error})", file=sys.stderr)
    return None


def main() -> None:
    text = validate(ENTRY)
    write_entry(text)


if __name__ == "__main__":
    main()
