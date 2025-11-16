#!/usr/bin/env python3
"""
organizer.py
Professional file organizer for freelance clients.

Usage:
    # Provide folder path as argument
    python organizer.py "C:/Users/Hamza/Downloads"

    # Or run without path and the script will ask for it
    python organizer.py

    # Dry run (preview)
    python organizer.py /path/to/folder --dry-run

    # Save detailed log
    python organizer.py /path/to/folder --log

Author: Dellai Hamza
"""

import argparse
from pathlib import Path
import shutil
import hashlib
from datetime import datetime
import sys
import textwrap

# ---------------- configuration ----------------
EXT_MAP = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".tiff"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".flv", ".wmv"},
    "Audio":  {".mp3", ".wav", ".aac", ".flac", ".ogg"},
    "PDFs":   {".pdf"},
    "Docs":   {".doc", ".docx", ".odt", ".txt", ".rtf"},
    "Sheets": {".xls", ".xlsx", ".ods", ".csv"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code":   {".py", ".java", ".c", ".cpp", ".js", ".html", ".css", ".json", ".xml", ".sh"}
}
OTHER_FOLDER = "Others"
DUPLICATES_FOLDER = "Duplicates"
REPORT_PREFIX = "organizer_report_"
# ------------------------------------------------

def sha256_of_file(path: Path, chunk_size=8192) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()

def extension_to_folder(ext: str) -> str:
    ext = ext.lower()
    for folder, exts in EXT_MAP.items():
        if ext in exts:
            return folder
    return OTHER_FOLDER

def ensure_unique_filename(dst_dir: Path, name: str) -> Path:
    candidate = dst_dir / name
    if not candidate.exists():
        return candidate
    stem = candidate.stem
    suffix = candidate.suffix
    i = 1
    while True:
        new_name = f"{stem} ({i}){suffix}"
        candidate = dst_dir / new_name
        if not candidate.exists():
            return candidate
        i += 1

def get_yyyymm_from_mtime(path: Path) -> str:
    ts = path.stat().st_mtime
    dt = datetime.fromtimestamp(ts)
    return f"{dt.year:04d}-{dt.month:02d}"

def organize_folder(root: Path, dry_run=False, save_log=False):
    root = root.resolve()
    if not root.exists() or not root.is_dir():
        raise ValueError(f"Path not found or not a directory: {root}")


    duplicates_dir = root / DUPLICATES_FOLDER
    if not dry_run:
        duplicates_dir.mkdir(exist_ok=True)

    seen_hashes = {}  
    report_lines = []
    counts = {}
    moved_count = 0
    duplicate_count = 0

    items = [p for p in root.iterdir() if p.is_file()]
    total = len(items)
    report_lines.append(f"Organizing folder: {root}")
    report_lines.append(f"Total files found (top-level): {total}")
    report_lines.append("")

    for path in items:
        ext = path.suffix.lower()
        type_folder = extension_to_folder(ext)
        yyyymm = get_yyyymm_from_mtime(path)
        dest_dir = root / type_folder / yyyymm

        if dry_run:
            report_lines.append(f"[DRY] Would place: {path.name} -> {type_folder}/{yyyymm}/")
        else:
            dest_dir.mkdir(parents=True, exist_ok=True)

        
        try:
            file_hash = sha256_of_file(path)
        except Exception as e:
            report_lines.append(f"Error hashing {path}: {e}")
            continue

        if file_hash in seen_hashes:
            duplicate_count += 1
            target = duplicates_dir / path.name
            if not dry_run:
                target = ensure_unique_filename(duplicates_dir, path.name)
                shutil.move(str(path), str(target))
            report_lines.append(f"[DUPLICATE] {path.name} -> {DUPLICATES_FOLDER}/{target.name}")
            counts.setdefault(DUPLICATES_FOLDER, 0)
            counts[DUPLICATES_FOLDER] += 1
            continue
        else:
            seen_hashes[file_hash] = path

        if dry_run:
            report_lines.append(f"[DRY] Move {path.name} -> {type_folder}/{yyyymm}/")
            counts.setdefault(type_folder, 0)
            counts[type_folder] += 1
            continue

        target = ensure_unique_filename(dest_dir, path.name)
        try:
            shutil.move(str(path), str(target))
            moved_count += 1
            counts.setdefault(type_folder, 0)
            counts[type_folder] += 1
            report_lines.append(f"Moved: {path.name} -> {type_folder}/{yyyymm}/{target.name}")
        except Exception as e:
            report_lines.append(f"Error moving {path}: {e}")

    report_lines.append("")
    report_lines.append("=== SUMMARY ===")
    report_lines.append(f"Total files scanned: {total}")
    report_lines.append(f"Files moved: {moved_count}")
    report_lines.append(f"Duplicates found: {duplicate_count}")
    report_lines.append("Moved per folder:")
    for k, v in counts.items():
        report_lines.append(f"  {k}: {v}")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_name = f"{REPORT_PREFIX}{timestamp}.txt"
    report_path = root / report_name

    print("\n".join(report_lines))
    if save_log:
        try:
            report_path.write_text("\n".join(report_lines), encoding="utf-8")
            print(f"\nDetailed report saved to: {report_path}")
        except Exception as e:
            print(f"Could not save report: {e}")

    return report_lines

def main():
    parser = argparse.ArgumentParser(
        description="Professional file organizer (type & date based, duplicate detection)."
    )
    parser.add_argument("path", nargs="?", help="Path to the folder to organize")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without moving files")
    parser.add_argument("--log", action="store_true", help="Save a detailed log file in the target folder")
    args = parser.parse_args()

    if args.path:
        target = Path(args.path).expanduser()
    else:
        inp = input("Enter the path to organize (or press Enter to use current directory): ").strip()
        if inp == "":
            target = Path.cwd()
        else:
            target = Path(inp).expanduser()

    if not target.exists():
        print(f"Target path does not exist: {target}")
        sys.exit(1)
    if not target.is_dir():
        print(f"Target path is not a directory: {target}")
        sys.exit(1)

    print(f"Target folder: {target}")
    print(f"Dry run: {args.dry_run}")
    print("Starting...")

    try:
        organize_folder(target, dry_run=args.dry_run, save_log=args.log)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
