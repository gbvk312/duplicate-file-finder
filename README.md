# Duplicate File Finder 🔍

![License](https://img.shields.io/badge/license-MIT-blue.svg?style=for-the-badge)
![Python](https://img.shields.io/badge/python-3.8%2B-blue?style=for-the-badge)

A high-performance Python utility to identify exact duplicate files across your system using cryptographically secure hashing.

## ✨ Why Choose This?

Checking duplicates by name is unreliable. This tool performs **content-level verification** using SHA-256, ensuring that even renamed files are correctly identified. It uses buffered chunk reading to handle gigabyte-scale files without straining your system's memory.

## 🛠️ Features

- **Recursive Scanning**: Deep scan any directory tree.
- **Secure Hashing**: Uses SHA-256 to guarantee file identity.
- **Memory Efficient**: Optimized for large files (ISO, databases, media).
- **Dependency Free**: Built entirely with Python's standard library.

## 🚀 Quick Start

```bash
# Clone the repo
git clone https://github.com/gbvk312/duplicate-file-finder.git
cd duplicate-file-finder

# Scan a directory
python3 duplicate_finder.py --dir /path/to/scan
```

## 🧪 Testing

```bash
python3 -m unittest test_duplicate_finder.py
```

## 📜 License

MIT License.
