# duplicate-file-finder

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)

A high-performance CLI utility to discover and report exact duplicate files within a directory tree using cryptographic hashing (SHA-256).

## Why this is valuable
Managing large local storage pools (especially media or dataset directories) often leads to multiple copies of the exact same file scattered across different folders. Checking by file name is unsafe since identical files can be renamed. `duplicate-file-finder` performs actual content-level verification with optimizations (like chunk reading) to securely and accurately highlight redundancy so you can free up disk space.

## Features
- Deep recursive scanning of any provided directory.
- Fast SHA-256 hashing in buffered chunks to support gigantic files without hitting memory limits.
- Clear summary of exactly how many duplicates exist and where they are located.
- Pure Python and zero dependencies!

## Installation
Just grab the repository, no `pip install` required:
```bash
git clone https://github.com/gbvk312/duplicate-file-finder.git
cd duplicate-file-finder
```

## Usage

Provide the target directory you want to scan:
```bash
python3 duplicate_finder.py --dir /path/to/scan
```

Example result:
```text
🔍 Scanning: ~/Downloads/dataset
Hashing 412 discovered files...

⚠️  Found 2 groups of identical files!

Hash: e3b0c442...
  - ~/Downloads/dataset/image_001.jpg
  - ~/Downloads/dataset/backup/image_001_copy.jpg

Hash: 9f86d081...
  - ~/Downloads/dataset/dataset_b.csv
  - ~/Downloads/dataset/old/data.csv

✅ Scan complete. 2 unique files have duplicates taking up extra space.
```

## Development & Testing

Tests are written using the standard library. Run them directly:
```bash
python3 -m unittest test_duplicate_finder.py
```

## Roadmap
- [ ] Add an interactive mode to securely delete selected duplicates.
- [ ] Add pre-filtering by file extension (e.g., `--ext .jpg`).
- [ ] Implement multi-threading for large directory hashing.

## License
MIT License
