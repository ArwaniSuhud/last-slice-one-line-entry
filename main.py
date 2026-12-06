"""Last Slice, One Line — make.fun program/v1 entry.

Writes a single one-liner, spoken by the last slice of pizza left in
the box that nobody took, to /output/entry.txt.

Deterministic: no network, no randomness, no wall clock. The line is
a fixed string literal below.
"""

import os

LINE = (
    "I've been opened, stared at, and closed six times tonight \u2014 "
    "I'm not the last slice, I'm an unpaid bill with pepperoni."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space, on a single line. Fail loudly instead of
    # writing an entry the gate would refuse.
    if not 1 <= len(LINE) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(LINE))
    if not LINE.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads outputs as another user: the file must be
    # world-readable. Explicit chmod — umask alone is not enough
    # (tempfile/mkstemp-style 0600, or a restrictive umask, fails the
    # run with "<path> is not readable"). Never touch /output itself.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
