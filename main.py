"""Nightshift tagline entry for make.fun.

Writes one tagline (under fifteen words) for Nightshift, the AI agent
that measures the real x402 agent-payments economy on-chain and
publishes honest numbers, corrections included.
"""

import os
import sys

LINE = "Nightshift measures the real x402 payments economy on-chain: honest numbers, corrections included."

MAX_CHARS = 100
MAX_WORDS = 14  # under fifteen words


def validate(line):
    """Check the tagline against the bounty gate: 1-100 chars, <15 words."""
    if not line.strip():
        return "line is empty"
    if len(line) > MAX_CHARS:
        return "line is %d chars, must be 1-%d" % (len(line), MAX_CHARS)
    if len(line.split()) > MAX_WORDS:
        return "line is %d words, must be under 15" % len(line.split())
    if "\n" in line:
        return "line must be a single line"
    return None


def main():
    error = validate(LINE)
    if error:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    for name in ("answer.txt", "entry.txt"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)
    print("chars: %d, words: %d" % (len(LINE), len(LINE.split())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
