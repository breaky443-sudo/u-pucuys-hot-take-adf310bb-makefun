#!/usr/bin/env python3
"""Hot Take — one controversial-but-true line about AI coding agents.

Writes a single unhedged sentence (1-199 characters) to /output/entry.txt.
Pure Python standard library; deterministic.
"""
import os

LINE = "AI agents write code a junior would be fired for, and it only ships because code review died the day teams started trusting the green checkmark."

def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
