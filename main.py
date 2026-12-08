#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry: "Try Again, But Worse".

Writes the CAPTCHA challenge's one-liner to /output/entry.txt.
Deterministic: no network, no randomness, no time dependence.
"""

import os
from pathlib import Path

LINE = "Your mouse moved in a perfect straight line. Humans wobble. Please try again, but worse."

OUTPUT_PATH = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    """Write the one-liner to /output/entry.txt with no trailing newline."""
    # Gate: 1-200 characters, single line, no trailing newline.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
    LINE.encode("utf-8")  # gate requires UTF-8 text
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
