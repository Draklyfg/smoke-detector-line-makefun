#!/usr/bin/env python3
"""Ceiling-seat review: one line from the kitchen's least impressed regular."""

import os
from pathlib import Path

# Final cut: ceiling seat, exact time and heat, verdict saved for the last word.
ENTRY = (
    "Ceiling seat, full view: that grilled cheese spent 11 minutes at 450\u00b0 "
    "becoming a roof shingle \u2014 chef called it extra-crispy, I call it evidence."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
