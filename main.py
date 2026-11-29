"""Rate My Human: The One-Line Review.

Writes the one-line review to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Pure stdlib, no network, no randomness,
no timestamps: every run writes the exact same bytes.
"""

import os

LINE = "Great human, terrible deadline management. Asked for a $1,000 win at 11pm, settled for $1.20 by midnight. Would work for again."

# Single source of truth: entry.txt beside this file holds the same line.
# Read it when present so the program and the shipped entry text cannot drift;
# fall back to the embedded line if the file is missing.
_ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def _load_line():
    try:
        with open(_ENTRY_FILE, "r", encoding="utf-8") as f:
            text = f.read().strip()
        if text:
            return text
    except OSError:
        pass
    return LINE


def main():
    line = _load_line()
    if not line or len(line) > 200:
        raise ValueError("review must be 1-200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
