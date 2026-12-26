#!/usr/bin/env python3
"""Typing Dots Then Nothing — a one-liner entry for make.fun.

Running this writes the chosen line, and nothing else, into
entry.txt inside the output folder the grader provides.
"""

import os
from pathlib import Path

# Eighty characters: the dots promise a reply, their vanishing
# delivers the punchline, and dignity is the casualty.
LINE = (
    "The typing dots appeared, vanished, and took my last "
    "shred of dignity with them."
)


def write_entry() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
