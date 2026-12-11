#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry.

Writes the one-line expired-session notice to entry.txt in MAKEFUN_OUTPUT_DIR.
"""
import os

ENTRY = "Your session has expired — please log in again, and retype the password you changed this morning because that one expired too."


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    line = ENTRY.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be exactly one line")
    if not line:
        raise ValueError("Entry must not be empty")
    # The brief requires the line to rewrite the expired-session notice.
    lowered = line.lower()
    if "session" not in lowered or "log in" not in lowered:
        raise ValueError("Entry must rewrite the expired-session log-in notice")
    # The gate allows at most 199 characters.
    if len(line) > 199:
        raise ValueError("Entry is too long for one line")

    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    # Verify the written file round-trips byte-identically.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != (line + "\n").encode("utf-8"):
        raise ValueError("entry.txt does not match the entry line")

    print(f"Wrote {out_path} ({len(line)} characters)")


if __name__ == "__main__":
    main()
