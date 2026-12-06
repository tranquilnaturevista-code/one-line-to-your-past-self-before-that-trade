#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade — entry program.

Writes one original line to /output/entry.txt (or
$OUTPUT_DIR/entry.txt). The line is fixed and hand-written for this
bounty; the program checks it against the competition gate before
writing: UTF-8 text of 1-280 characters, not only whitespace, a single
line.
"""

import os
import sys

LINE = (
    "Past me, that $2,000 frog-coin buy is worth $47 by dinner. "
    "Don't click buy."
)


def check_gate(text):
    """Return a list of gate failures; empty means the entry is valid."""
    problems = []
    if not text.strip():
        problems.append("entry is blank")
    size = len(text)
    if not 1 <= size <= 280:
        problems.append(
            "entry is %d characters, gate needs 1-280" % size
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    # After stripping, the entry must still be exactly one line: a
    # line break smuggled in behind surrounding whitespace must fail.
    if text.strip() and len(text.strip().splitlines()) != 1:
        problems.append("entry must be a single line after strip")
    # Reject invisible/zero-width characters that could hide content
    # the judge never sees (U+200B, U+200C, U+200D, U+FEFF, U+00AD,
    # U+2060, U+180E).
    invisible = [c for c in text if c in "\u200b\u200c\u200d\ufeff\u00ad\u2060\u180e"]
    if invisible:
        problems.append(
            "entry contains %d invisible/zero-width character(s)"
            % len(invisible)
        )
    return problems


def main():
    problems = check_gate(LINE)
    if problems:
        for problem in problems:
            print("gate failure: " + problem, file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)
    # Re-check the gate against what actually landed on disk, so a
    # write that silently changed the text can never pass quietly.
    problems = check_gate(written)
    if problems:
        for problem in problems:
            print("gate failure on disk: " + problem, file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
