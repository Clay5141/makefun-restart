#!/usr/bin/env python3
"""Write the brutally honest restart-required popup line to /output/entry.txt."""

import os

LINE = (
    "Restarting in 10 minutes—not at 3 a.m. while you slept, but at 9:58, "
    "two minutes before your boss's call, with 40 unsaved tabs open, to "
    "move one icon. [Restart now] [Ask again in 4 minutes]"
)


def main() -> None:
    if not 1 <= len(LINE) <= 199 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be one non-blank line of 1-199 chars")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
