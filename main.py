#!/usr/bin/env python3
"""Write one lazy one-liner joke (max 200 characters) to the output file."""

import os
import stat

ENTRY = (
    "I bought a book on procrastination three years ago; it's still in the "
    "shrink wrap, holding up my coffee \u2014 so technically it's the "
    "hardest-working thing I own."
)


def output_path():
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return entry_output
    output_dir = os.environ.get("OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    entry = ENTRY.strip()
    if not entry or len(entry) > 200 or "\n" in entry:
        raise ValueError("entry must be one non-blank line of at most 200 characters")
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    with open(path, encoding="utf-8", newline="") as handle:
        if handle.read() != entry + "\n":
            raise OSError("written entry failed read-back verification")


if __name__ == "__main__":
    main()
