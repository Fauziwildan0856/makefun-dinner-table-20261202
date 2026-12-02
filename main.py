"""The Dinner Table Argument Line — make.fun entry.

Writes one sharp, funny sentence stating an unpopular food opinion
to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only.
"""

import os
import sys

ENTRY = (
    "The last slice of pizza belongs to whoever reaches it first, "
    "not whoever cooked it \u2014 and I will fight the cook for it."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # Read back and verify the gate: 1-180 chars, not whitespace-only.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY or not 1 <= len(written) <= 180 or not written.strip():
        print("entry.txt failed verification", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
