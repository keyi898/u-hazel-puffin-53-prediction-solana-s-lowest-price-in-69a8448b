#!/usr/bin/env python3
"""Write one bold SOL lowest-price call for the next 24 hours."""

import os
import sys

ENTRY = (
    "$56.84 is SOL's 24-hour low: the $60 reclaim failed after a 3.8% slide, "
    "$58.58 breaks, stops run to December 6's $56.49 floor."
)


def validate(text: str) -> None:
    """Enforce the gate: UTF-8 text, 1-180 characters, not only whitespace."""
    assert 1 <= len(text) <= 180, f"entry length {len(text)} outside 1-180"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")


def main() -> int:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    validate(ENTRY)
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
