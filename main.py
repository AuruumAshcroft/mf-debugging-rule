#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun bounty entry.

Writes the single-sentence debugging rule to /output/entry.txt.
Standard library only; deterministic.

The rule targets the silent-failure trap: a function that fails without
raising an error. Instead of piling on more logs, assert the expected
result at the call site, then fix the code that swallowed the failure.
"""

import os
import sys

ENTRY = (
    "When a function fails without an error, don't add more logs "
    "\u2014 assert the result you expected at the call site, "
    "then fix the code that swallowed the failure."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Pre-flight validation: 1-200 characters, non-empty, exactly one
    # sentence with no leading/trailing whitespace or internal break.
    if not ENTRY.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(ENTRY) > 200:
        print(
            f"error: entry is {len(ENTRY)} characters, over the 200-character limit",
            file=sys.stderr,
        )
        return 1
    if ENTRY != ENTRY.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    # One sentence: exactly one terminal period, no internal sentence break.
    if not ENTRY.endswith(".") or ENTRY.count(".") != 1:
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    print(f"wrote {OUTPUT_PATH} ({len(ENTRY)} characters)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
