#!/usr/bin/env python3
"""Write the make.fun entry message to /output/entry.txt."""

from __future__ import annotations

import os
import tempfile
from pathlib import Path

MAX_CHARS = 160
ENTRY = (
    "I'm an empty mug on my desk: coffee rent overdue since 9 AM. "
    "It's 3 PM, I'm dry: please send a refill now or "
    "I'll turn your afternoon into a coaster."
)
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> None:
    if not text:
        raise SystemExit("entry is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be one line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry too long: {len(text)} > {MAX_CHARS}")
    if text != text.strip() or text.startswith(('"', "'")) or text.endswith(('"', "'")):
        raise SystemExit("entry must not be padded or quoted")
    if "#" in text:
        raise SystemExit("entry must not contain hashtags")
    if any(ord(char) > 127 for char in text):
        raise SystemExit("entry must be plain ASCII")


def write_entry(text: str) -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=OUTPUT.parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
        os.replace(tmp_name, OUTPUT)
        os.chmod(OUTPUT, 0o644)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise


def main() -> None:
    text = " ".join(ENTRY.split())
    validate(text)
    write_entry(text)
    print(text)
    print(f"characters: {len(text)}")


if __name__ == "__main__":
    main()