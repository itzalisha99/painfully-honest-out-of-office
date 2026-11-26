#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office — make.fun entry.

Writes one brutally honest but still polite out-of-office auto-reply to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

ENTRY = ("I am out of the office until Monday, and honestly I have been out of "
         "it since Tuesday; your email will be read in the order I feel brave "
         "enough to open it.")


def validate(text):
    """Mirror the bounty gate: UTF-8 text, 1-200 chars, not only whitespace,
    one sentence (a single sentence-ending mark, at the very end)."""
    if not text or text.strip() == "":
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} chars, gate needs 1-200")
    endings = [i for i, ch in enumerate(text) if ch in ".!?"]
    if len(endings) != 1 or endings[0] != len(text) - 1:
        raise ValueError("entry must be exactly one sentence")
    return True


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read it back and confirm the file holds exactly the entry, byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("read-back mismatch: entry.txt differs from ENTRY")
    print(f"wrote {path} ({len(ENTRY)} chars, read-back identical)")


if __name__ == "__main__":
    main()
