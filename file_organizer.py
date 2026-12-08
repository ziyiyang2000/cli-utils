#!/usr/bin/env python3
"""Organize files in a directory by their extension."""

import argparse
import shutil
import sys
from pathlib import Path


def unique_destination(target):
    """Return target, or the same name with a numeric suffix if it already exists."""
    if not target.exists():
        return target
    stem, suffix = target.stem, target.suffix
    n = 1
    while True:
        candidate = target.with_name(f"{stem}-{n}{suffix}")
        if not candidate.exists():
            return candidate
        n += 1


def organize_by_extension(directory, dry_run=False, include_hidden=False):
    """Move top-level files into folders named after their extension.

    Returns a list of planned or completed move descriptions.
    Raises ValueError if directory is not a directory.
    """
    path = Path(directory)
    if not path.is_dir():
        raise ValueError(f"{directory} is not a valid directory")

    moved = []
    for item in sorted(path.iterdir(), key=lambda p: p.name):
        if not item.is_file():
            continue
        if item.name.startswith(".") and not include_hidden:
            continue
        ext = item.suffix.lower().lstrip(".") or "no_extension"
        target_dir = path / ext
        dest = unique_destination(target_dir / item.name)
        rel = dest.relative_to(path).as_posix()
        if dry_run:
            moved.append(f"[DRY] {item.name} -> {rel}")
            continue
        target_dir.mkdir(exist_ok=True)
        shutil.move(str(item), str(dest))
        moved.append(f"{item.name} -> {rel}")
    return moved


def main(argv=None):
    parser = argparse.ArgumentParser(description="Organize files in a directory by extension.")
    parser.add_argument("directory", help="Directory to organize")
    parser.add_argument("--dry-run", action="store_true", help="Preview moves without creating folders")
    parser.add_argument(
        "--include-hidden",
        action="store_true",
        help="Also organize dotfiles (skipped by default)",
    )
    args = parser.parse_args(argv)

    try:
        moved = organize_by_extension(
            args.directory, dry_run=args.dry_run, include_hidden=args.include_hidden
        )
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if not moved:
        print("No files to organize.")
        return 0
    label = " (dry run)" if args.dry_run else ""
    print(f"Organized {len(moved)} files{label}:")
    for line in moved:
        print(f"  {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
