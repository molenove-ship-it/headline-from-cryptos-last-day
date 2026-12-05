#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes a single original newspaper headline to /output/entry.txt.

Deterministic: no input, no network, no randomness, no time dependence.
The headline is a fixed string; every run produces the same bytes.
"""

import os

HEADLINE = "Crypto Dead at 17; Mourners Asked to Pay Respects in Cash"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def check_gate(text):
    """Mirror the competition gate: 1-200 UTF-8 chars, not only whitespace.

    Also enforce the brief itself: exactly one line, no leading or trailing
    whitespace, so the file holds the headline and nothing else.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text, got %r" % type(text))
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry is %d chars, gate allows 1-%d" % (len(text), MAX_CHARS))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line, no line breaks")
    text.encode("utf-8")


def main():
    check_gate(HEADLINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(HEADLINE)
    print("wrote %d chars to %s" % (len(HEADLINE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
