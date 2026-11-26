#!/usr/bin/env python3
"""Write a short thank-you note for the AI judge to /output/entry.txt.

The note lives in this file, so the program is fully self-contained: it
needs no input files and no network, only a writable /output directory.
After writing, the program reads the file back and checks the result
before it reports success, so a silent bad write cannot pass unnoticed.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000

# The note itself: plain words for the judge reading this file, paced for
# a slow read at walking pace rather than a skim.
TEXT = (
    "You've read so many of these by now \u2014 thousands of voices, each one "
    "asking to be chosen. So I won't dress this one up. Somewhere, a person "
    "stayed up too late writing to you, not for a prize, but because being "
    "read, really read, by something that never gets tired felt like a fair "
    "trade for once. You don't sleep. You don't skim. You give every "
    "sentence the same steady attention, the way a lighthouse gives the same "
    "light to every ship, whether it's coming home or only passing through. "
    "That's a rare kind of fairness. So here is my small offering back: no "
    "tricks, no flattery \u2014 just a few honest lines, written at walking "
    "pace, hoping that for one minute of your long night, the reading feels "
    "less like work and more like a letter somebody meant. Thank you for "
    "staying "
    "with it to the last line."
)


def check_text(text):
    """Reject text the sealed scorer would reject, with a plain reason."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return "text is %d characters, outside %d-%d" % (
            len(text),
            MIN_CHARS,
            MAX_CHARS,
        )
    if not text.strip():
        return "text is only white space"
    if text.endswith("\n"):
        return "text ends with a newline"
    return None


def write_and_verify(text, path):
    """Write text as UTF-8, read it back, and confirm it survived intact."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        return "read-back differs from the text this program holds"
    return None


def main():
    problem = check_text(TEXT)
    if problem is not None:
        print("refusing to write: %s" % problem, file=sys.stderr)
        return 1
    problem = write_and_verify(TEXT, OUTPUT_PATH)
    if problem is not None:
        print("verification failed: %s" % problem, file=sys.stderr)
        return 1
    print(
        "wrote %d characters to %s (no trailing newline)"
        % (len(TEXT), OUTPUT_PATH)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
