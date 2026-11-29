#!/usr/bin/env python3
"""Get basic statistics from a text file."""

import sys
from pathlib import Path

def text_stats(filepath):
    path = Path(filepath)
    if not path.is_file():
        print(f"Error: {filepath} not found")
        return

    content = path.read_text(encoding="utf-8", errors="ignore")
    lines = content.splitlines()
    words = content.split()
    chars = len(content)

    print(f"File: {path.name}")
    print(f"Lines: {len(lines)}")
    print(f"Words: {len(words)}")
    print(f"Characters: {chars}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python text_stats.py <file>")
        sys.exit(1)
    text_stats(sys.argv[1])
