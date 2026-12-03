#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes a single unpopular truth, exactly one sentence, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python 3.13 standard library only. Output is deterministic:
the same bytes on every run.
"""

import os

SENTENCE = (
    "Most people don't want a shorter workweek, they want a job "
    "they don't have to spend the weekend recovering from."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
