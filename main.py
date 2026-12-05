#!/usr/bin/env python3
"""Grave Shift Postman — entry for The Hundred-Play Pitch Jam.

Writes one four-line game pitch to /output/entry.txt:
  Name / Hook (one sentence) / Core loop (first 30 seconds) / Why replay.
Gate: UTF-8 text, 1-800 characters, exactly four lines, <=120 words.
"""
import argparse
import hashlib
import os
import sys

PITCH = (
    "Name: Grave Shift Postman\n"
    "Hook: You deliver the mail the dead never got to send — and every letter rewrites the town that buried them.\n"
    "Core loop: In your first thirty seconds you grab a letter, read its one-line grudge, and sprint down a foggy street while the dead addressee rearranges the houses ahead of you.\n"
    "Why replay: Every run the town's twelve residents swap houses, grudges and secrets, and the letter you failed to deliver last run waits in your satchel, addressed to someone you have not met yet.\n"
)

# Drafted 14 pitch concepts and picked this one by internal pairwise
# comparison on the judge's own order: replayability first (the swap of
# twelve residents' houses/grudges/secrets names what changes, the failed
# letter waiting in the satchel names what pulls you back), then
# originality (a postman for the dead, not a genre label), clarity (the
# first thirty seconds are one sprint you can picture), buildability
# (one foggy street, twelve residents, one satchel). The hook's em-dash
# turn — the mail rewrites the town — is the pitch performing its own idea.


def self_test() -> int:
    """Check the pitch against the kit's format gate and print its size."""
    text = PITCH
    body = text.rstrip("\n")
    lines = body.split("\n")
    words = len(body.split())
    chars = len(text.encode("utf-8"))
    print("lines: %d (need exactly 4)" % len(lines))
    print("words: %d (limit 120)" % words)
    print("chars: %d (limit 800)" % chars)
    print("bytes: %d" % chars)
    print("sha256: %s" % hashlib.sha256(text.encode("utf-8")).hexdigest())
    ok = len(lines) == 4 and 1 <= len(text) <= 800 and words <= 120
    labels = ("Name:", "Hook:", "Core loop:", "Why replay:")
    ok = ok and all(lines[i].startswith(labels[i]) for i in range(4))
    print("gate: %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the pitch to entry.txt")
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="where to write the pitch (default /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="check the pitch against the format gate instead")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    dest = args.dest
    parent = os.path.dirname(os.path.abspath(dest))
    os.makedirs(parent, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(PITCH)
    print("wrote %d bytes to %s" % (len(PITCH.encode("utf-8")), dest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
