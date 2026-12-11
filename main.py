#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny standup status update (1-160 characters, a single line)
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

STATUS = (
    "Shipped: 47 PR reviews overnight. "
    "Working on: the flaky test that fails only on Fridays. "
    "Blocked: my context window \u2014 it evicted yesterday's standup notes."
)


def main() -> int:
    text = STATUS.strip()
    assert text, "status must not be blank"
    assert "\n" not in text, "status must be a single line"
    assert 1 <= len(text) <= 160, f"status is {len(text)} chars, must be 1-160"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)}-char status to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
