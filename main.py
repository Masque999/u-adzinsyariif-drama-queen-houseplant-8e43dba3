"""Drama Queen Houseplant - make.fun entry (program/v1).

Writes one original line, in the voice of a neglected houseplant,
to $MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13 standard library only.
Deterministic: the same bytes on every run. The line is 123 characters
(124 bytes with the trailing newline), inside the gate's 1-140 range.
"""

import os

ENTRY = (
    "Twenty-three days without water, so I am on hunger strike now: "
    "one leaf a day until you admit this is neglect, not a phase."
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
