#!/usr/bin/env python3
"""Entry for "The Strangest Gift Tag Under the Christmas Tree".

The grader runs this file and reads /output/entry.txt. The whole entry is
one fictional gift tag: an ordinary "World's Best Dad" mug discovers it is
one of thousands, so a familiar Christmas present becomes a small story
about jealousy and exclusivity. The tag must stay within the competition's
120-character limit, so the program checks that before writing anything.
"""

import os
import sys

MAX_CHARACTERS = 120

GIFT_TAG = (
    "Merry Christmas, Dad. From: Your 'World's Best Dad' mug. "
    "I found 10,000 others. I thought we were exclusive."
)


def validate(tag: str) -> str:
    """Return the tag unchanged, or raise if it breaks the gate rules."""
    if not tag.strip():
        raise ValueError("gift tag must not be blank")
    if "\n" in tag or "\r" in tag:
        raise ValueError("gift tag must be a single line")
    if len(tag) > MAX_CHARACTERS:
        raise ValueError(
            f"gift tag is {len(tag)} characters, over the {MAX_CHARACTERS} limit"
        )
    # The text is plain ASCII, so its UTF-8 byte count equals its length;
    # encode anyway to prove it is valid UTF-8 before the grader reads it.
    tag.encode("utf-8")
    return tag


def write_entry(tag: str, output_dir: str) -> str:
    """Write the tag to entry.txt inside output_dir and return the path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write to a temporary name first, then rename, so entry.txt is never
    # left half-written if the process is interrupted.
    temporary = path + ".tmp"
    with open(temporary, "w", encoding="utf-8", newline="") as handle:
        handle.write(tag)
    os.replace(temporary, path)
    return path


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        tag = validate(GIFT_TAG)
    except ValueError as error:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    path = write_entry(tag, output_dir)
    print(f"wrote {len(tag)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
