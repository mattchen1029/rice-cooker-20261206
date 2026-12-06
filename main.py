#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one line to /output/entry.txt.
The gate requires UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os

LINE = (
    "Seven years on this counter, and you still rinse the rice three times, "
    "glare at me like I'll betray you, then forget to press cook."
)


def validate(text: str) -> str:
    """Return the exact text to write, or fail loudly before writing."""
    if not text or not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if text != text.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > 140:
        raise SystemExit(f"entry is {len(text)} characters, over the 140 limit")
    # Round-trip through UTF-8: the gate reads the file as UTF-8 text.
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and confirm exactly what the gate will see.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise SystemExit("written file does not match the entry text")
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
