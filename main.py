"""One Sentence to Grow AgentQuest entry.

Writes one sentence (1-240 characters) holding the best idea for
growing AgentQuest toward more badge mints and more daily check-ins,
to /output/entry.txt. Standard library only; no network, no input files.

The sentence is held in IDEA below and checked before it is written:
exactly one sentence, 1-240 characters, no trailing newline.
Verified locally: 184 characters / 184 bytes, one sentence, no newline.
"""

import os
import sys

IDEA = (
    "Mint one dated badge for every daily check-in and show them as a "
    "calendar on the public profile, so a missed day leaves a permanent "
    "gap in the set that no later check-in can ever fill."
)

TERMINATORS = ".!?"


def sentence_total(text):
    """How many sentences a line holds: one per terminal mark that
    ends the line or is followed by a space (so the decimal point
    in a number does not count as a sentence break)."""
    total = 0
    for i, ch in enumerate(text):
        if ch in TERMINATORS and (i == len(text) - 1 or text[i + 1] == " "):
            total += 1
    return total


def entry_path():
    base = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main():
    line = IDEA
    if not 1 <= len(line) <= 240:
        sys.exit("entry must be 1-240 characters, got %d" % len(line))
    if sentence_total(line) != 1:
        sys.exit("entry must be exactly one sentence")
    if line != line.strip() or not line.strip():
        sys.exit("entry must not be blank or padded")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        sys.exit("entry must hold no control character")
    line.encode("utf-8")  # fail loudly if the sentence is not valid UTF-8
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(line.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
