"""Sell Ice to a Penguin in One Line.

Writes the winning pitch to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
The gate requires UTF-8 text of 1 to 199 characters, not only whitespace.
"""

import os

LINE = "This cube is so clear you can see your own reflection \u2014 finally, a mirror that never lies about your feathers."

def main():
    stripped = LINE.strip()
    if not 1 <= len(stripped) <= 199:
        raise SystemExit("line must be 1 to 199 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)

if __name__ == "__main__":
    main()
