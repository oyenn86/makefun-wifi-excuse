#!/usr/bin/env python3
"""make.fun entry: The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes exactly one line — the router's own excuse, in its own voice —
to /output/entry.txt, UTF-8, no trailing newline, well under 200 chars.
Deterministic: same output on every run.
"""

LINE = (
    "I didn't drop you; your 27 devices had a meeting without you "
    "and voted me off. The smart fridge abstained."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 200, "line must be 1-200 characters"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    text.encode("utf-8")  # gate: UTF-8

    out_path = "/output/entry.txt"
    try:
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(text)  # no trailing newline
    except OSError:
        # Fallback for local runs where /output is not writable.
        import os

        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(text)

    # Echo the exact bytes to stdout (no trailing newline), so stdout
    # matches the file byte for byte.
    import sys

    sys.stdout.write(text)
    sys.stdout.flush()


if __name__ == "__main__":
    main()
