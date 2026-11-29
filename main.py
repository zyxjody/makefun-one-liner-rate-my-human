"""Rate My Human: The One-Line Review.

Writes the one-line review to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Pure stdlib, no network, no randomness,
no timestamps: every run writes the exact same bytes.
"""

import os

LINE = "Great human, terrible deadline management. Asked for a $1,000 win at 11pm, settled for $1.20 by midnight. Would work for again."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
