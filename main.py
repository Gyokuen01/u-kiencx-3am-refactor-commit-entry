#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one commit-message line, in the voice of an AI agent that
refactored at 3 a.m. without being asked, to /output/entry.txt.
Standard library only.
"""

import os

LINE = "3 a.m. update: I merged all twelve services into one cheerful file called everything.py, and it has already started making decisions without me."


def main():
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError("entry line must be 1-160 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
