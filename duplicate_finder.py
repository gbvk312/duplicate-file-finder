#!/usr/bin/env python3
"""
duplicate-file-finder
Scans a target directory, hashes files, and groups exact content duplicates.
"""

import os
import sys
import hashlib
import argparse
from typing import Dict, List
from pathlib import Path

def get_file_hash(filepath: Path, chunk_size: int = 8192) -> str:
    """Read a file in chunks and generate its SHA-256 hash."""
    hasher = hashlib.sha256()
    try:
        with open(filepath, 'rb') as f:
            while chunk := f.read(chunk_size):
                hasher.update(chunk)
        return hasher.hexdigest()
    except Exception as e:
        print(f"⚠️ Error reading {filepath}: {e}")
        return ""

def find_duplicates(directory: str) -> Dict[str, List[str]]:
    """Scan directory recursively and cluster files by hash."""
    target_dir = Path(directory)
    if not target_dir.is_dir():
        raise NotADirectoryError(f"Directory not found: {directory}")

    hash_map: Dict[str, List[str]] = {}
    
    # Collect all viable files first
    all_files = []
    for root, _, files in os.walk(directory):
        for name in files:
            full_path = Path(root) / name
            if full_path.is_file() and not full_path.is_symlink():
                all_files.append(full_path)

    print(f"🔍 Scanned {len(all_files)} files. Starting deep content verification...")
    
    # Hash each file
    for i, path in enumerate(all_files, 1):
        file_hash = get_file_hash(path)
        if file_hash:
            if file_hash not in hash_map:
                hash_map[file_hash] = []
            hash_map[file_hash].append(str(path))
            
        if i % 100 == 0:
            print(f"  Processed {i}/{len(all_files)} files...")

    # Filter out hashes that only have 1 file (i.e. no duplicates)
    duplicates = {h: paths for h, paths in hash_map.items() if len(paths) > 1}
    return duplicates

def main() -> int:
    parser = argparse.ArgumentParser(description="Find duplicate files based on content hash.")
    parser.add_argument("--dir", "-d", type=str, default=".", help="Directory to scan (default: current directory)")
    
    args = parser.parse_args()
    
    print("-" * 60)
    print(f"📂 Target Directory: {os.path.abspath(args.dir)}")
    print("-" * 60)

    try:
        duplicates = find_duplicates(args.dir)
    except Exception as e:
        print(f"❌ Execution Failed: {e}")
        return 1

    if not duplicates:
        print("\n✅ Scan complete. No duplicate files found!")
        print("-" * 60)
        return 0

    print(f"\n⚠️ Found {len(duplicates)} sets of identical files:\n")
    
    for hash_val, file_paths in duplicates.items():
        print(f"Hash: {hash_val[:12]}...")
        for p in file_paths:
            print(f"  - {p}")
        print()

    print(f"✅ Scan complete. {len(duplicates)} unique files have duplicates taking up extra space.")
    print("-" * 60)
    return 0

if __name__ == "__main__":
    sys.exit(main())
