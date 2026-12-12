#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins - make.fun entry.

Writes one single-sentence error message about an everyday human
problem to entry.txt in the output directory. The output directory
is $MAKEFUN_OUTPUT_DIR when set, otherwise /output, matching the
kit contract in RULES.txt.
"""

import os
from pathlib import Path

# The entry: a deadpan, realistic-looking error code naming the exact
# failure mode (a snooze loop), one concrete detail (seven snoozes),
# and a late twist - the morning itself was rescheduled, without you.
ENTRY = (
    "Error ERR_SNOOZE_LOOP: You have snoozed seven times; "
    "the morning has been rescheduled without you."
)


def output_dir() -> Path:
    """Return the directory the entry file belongs in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def validate(text: str) -> bytes:
    """Check the entry against the gate and brief; return its UTF-8 bytes.

    Gate (RULES.txt): UTF-8 text of 1-180 characters, not only white
    space. Brief: one sentence, at most 25 words, with a realistic
    error code. Returning the encoded bytes here means the caller
    writes exactly what was validated - no trailing newline is added,
    so repeated runs stay byte-identical.
    """
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, gate is 1-180"
    assert len(text.split()) <= 25, "entry must be at most 25 words"
    assert text.count(".") == 1 and text.endswith("."), "one sentence only"
    assert "ERR_" in text, "entry must carry a realistic error code"
    assert text == text.strip(), "no leading/trailing white space"
    return text.encode("utf-8")


def main() -> None:
    payload = validate(ENTRY)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    # Write via a sibling temp file and rename, so a grader never
    # observes a half-written entry.txt.
    target = destination / "entry.txt"
    staging = destination / ".entry.txt.tmp"
    staging.write_bytes(payload)
    staging.replace(target)


if __name__ == "__main__":
    main()
