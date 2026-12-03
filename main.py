#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

Writes one horoscope line for a crypto wallet's next week to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os

LINE = (
    "Next week, the stars say the dust token you forgot will outlive "
    "your conviction, your patience, and your portfolio."
)


def validate(line: str) -> str:
    """Return the line unchanged if it fits the gate, else raise."""
    if not line or line != line.strip() or "\n" in line:
        raise ValueError("line must be a single non-blank line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} chars, must be 1-140")
    if len(line.split()) > 20:
        raise ValueError(f"line is {len(line.split())} words, max 20")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
