"""Write the houseplant's one-line complaint to entry.txt.

The bounty asks for a single text message from a houseplant that has
gone a week without water: one line, at most 20 words, inside the
gate's 1-to-140 character window. This program writes that one line
and nothing else, deterministically, using only the standard library.
"""

import os

LINE = (
    "Seven days dry: I've reclassified the dust on my leaves "
    "as emergency rations, landlord."
)

MAX_CHARS = 140
MAX_WORDS = 20


def check_line(line):
    """Refuse to ship a line the gate or the brief would reject."""
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line:
        raise ValueError("line is empty")
    # The gate reads the whole file, so count the closing newline too.
    if len(line) + 1 > MAX_CHARS:
        raise ValueError("line is over the character cap")
    if len(line.split()) > MAX_WORDS:
        raise ValueError("line is over the word cap")
    return line


def output_path():
    """Place entry.txt where the grader reads it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    line = check_line(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
