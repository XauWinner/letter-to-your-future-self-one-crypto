#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to /output/entry.txt. The letter is a fixed,
deterministic text: a father writes to his future self about the piano
recital he missed while checking a price — the lesson that the real
loss is not measured in dollars.

Gate enforced here (mirrors the sealed scorer): the output must be
UTF-8 text of 1-500 characters and not only whitespace. Anything
outside that range fails hard instead of writing a bad entry.
"""

import os
import sys

LETTER = (
    "Dear future me, You checked the price during your daughter's piano "
    "recital \u2014 she was eight, third row, your phone hidden under the "
    "program \u2014 and missed the piece she'd practiced all spring, for "
    "a $37 red candle that meant nothing by morning. When she finished, "
    "she scanned the third row for your face and found the top of your "
    "head, lit blue by the screen. The coin recovered. The recital "
    "didn't replay. The loss wasn't the money. Now the phone stays in "
    "the car at recitals. Look up. \u2014 Me"
)

MIN_CHARS = 1
MAX_CHARS = 500


def main() -> int:
    text = LETTER
    # Guard: mirror the sealed gate exactly. Fail hard, write nothing.
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"error: letter is {len(text)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} gate",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: letter is only whitespace", file=sys.stderr)
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: letter is not UTF-8: {exc}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    # Read back and verify: what landed on disk must be byte-identical
    # to the guarded text, or the run fails instead of passing silently.
    with open(path, "rb") as fh:
        written = fh.read().decode("utf-8")
    if written != text:
        print("error: written entry differs from the guarded text",
              file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
