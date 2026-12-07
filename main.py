#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line — emit the entry text.

Reads nothing, writes one file. The line lives below as a single
constant; the script checks it against the bounty gate (UTF-8, one line,
1-280 characters) and drops it into the directory named by
MAKEFUN_OUTPUT_DIR (or /output when that variable is unset).
"""

import os
from pathlib import Path

LINE = (
    "His name is Chairman Meow, because he showed up, sat on my laptop "
    "during a job interview, and has been running the household ever since."
)

LOWER = 1
UPPER = 280


def check_gate(line):
    """Refuse any line the bounty gate would refuse."""
    if not line.strip():
        raise ValueError("entry is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry spans more than one line")
    size = len(line)
    if size < LOWER or size > UPPER:
        raise ValueError(f"entry is {size} chars, gate wants {LOWER}-{UPPER}")
    blob = line.encode("utf-8")
    if blob.decode("utf-8") != line:
        raise ValueError("entry is not valid UTF-8")
    if len(blob) > UPPER:
        raise ValueError("entry is too long in bytes")
    return line


def run():
    """Gate-check, write entry.txt (mode 0644), read it back and re-check."""
    line = check_gate(LINE)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    target.chmod(0o644)
    # Read-back: the file on disk must be exactly the gated line.
    if check_gate(target.read_text(encoding="utf-8").rstrip("\n")) != line:
        raise ValueError("read-back entry differs from the gated line")


if __name__ == "__main__":
    run()
