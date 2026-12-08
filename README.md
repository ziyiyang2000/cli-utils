# CLI Utils

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/)
[![CI](https://github.com/ziyiyang2000/cli-utils/actions/workflows/ci.yml/badge.svg)](https://github.com/ziyiyang2000/cli-utils/actions/workflows/ci.yml)

A small collection of Python command-line utilities. No third-party dependencies.

## Tools

### File organizer (`file_organizer.py`)

Organize files in a directory into subfolders by file extension.

```bash
python file_organizer.py /path/to/directory
python file_organizer.py /path/to/directory --dry-run
python file_organizer.py /path/to/directory --include-hidden
```

Existing files are never overwritten. If `pdf/doc.pdf` already exists, the incoming file is saved as `pdf/doc-1.pdf`. `--dry-run` previews the moves and does not create folders. Dotfiles are skipped unless `--include-hidden` is passed. An invalid directory exits with status 1.

### Text stats (`text_stats.py`)

Print line, word, and character counts for a UTF-8 text file.

```bash
python text_stats.py file.txt
```

A missing file, or a file that is not valid UTF-8, is reported on stderr and exits with status 1. Invalid bytes are not silently dropped.

## Installation

```bash
git clone https://github.com/ziyiyang2000/cli-utils.git
cd cli-utils
```

Then run the scripts with Python 3.6 or later.

## Tests

```bash
pip install pytest
pytest
```

## License

[MIT](LICENSE)
