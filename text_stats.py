#!/usr/bin/env python3
"""Get basic statistics from a text file."""

import argparse
import sys
from pathlib import Path


def compute_stats(text):
    return {
        "lines": len(text.splitlines()),
        "words": len(text.split()),
        "characters": len(text),
    }


def read_text(filepath):
    path = Path(filepath)
    if not path.is_file():
        raise FileNotFoundError(f"{filepath} not found")
    try:
        return path.name, path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"{filepath} is not valid UTF-8") from exc


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print line, word, and character counts.")
    parser.add_argument("file", help="Text file to summarize")
    args = parser.parse_args(argv)

    try:
        name, content = read_text(args.file)
    except (FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    stats = compute_stats(content)
    print(f"File: {name}")
    print(f"Lines: {stats['lines']}")
    print(f"Words: {stats['words']}")
    print(f"Characters: {stats['characters']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
