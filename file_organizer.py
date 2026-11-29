#!/usr/bin/env python3
"""Organize files in a directory by their extension."""

import os
import sys
import shutil
from pathlib import Path

def organize_by_extension(directory):
    path = Path(directory)
    if not path.is_dir():
        print(f"Error: {directory} is not a valid directory")
        return

    for item in path.iterdir():
        if item.is_file():
            ext = item.suffix.lower() or "no_extension"
            ext_folder = path / ext[1:] if ext != "no_extension" else path / "no_extension"
            ext_folder.mkdir(exist_ok=True)
            shutil.move(str(item), str(ext_folder / item.name))
            print(f"Moved: {item.name} -> {ext_folder.name}/")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python file_organizer.py <directory>")
        sys.exit(1)
    organize_by_extension(sys.argv[1])
