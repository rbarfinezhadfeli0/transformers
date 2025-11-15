#!/usr/bin/env python3
"""
Verification script for documentation completeness.

Checks that all required documentation files were created.
"""

import os
from pathlib import Path
from collections import defaultdict

DOCS_DIR = Path("docs")
IGNORE_DIRS = {'.git', '__pycache__', 'node_modules', '.pytest_cache',
               '.mypy_cache', '.tox', 'venv', '.venv', 'env', '.env',
               'build', 'dist', 'docs'}


def should_ignore(path: Path) -> bool:
    """Check if a path should be ignored."""
    parts = path.parts
    for part in parts:
        if part.startswith('.') and part not in {'.github', '.vscode'}:
            return True
        if part in IGNORE_DIRS:
            return True
    return False


def verify_documentation():
    """Verify all documentation files exist."""

    print("=" * 80)
    print("DOCUMENTATION VERIFICATION REPORT")
    print("=" * 80)
    print()

    # Scan repository
    repo_files = []
    repo_folders = []

    for root, dirs, files in os.walk('.'):
        root_path = Path(root)

        if should_ignore(root_path):
            dirs.clear()
            continue

        dirs[:] = [d for d in dirs if not should_ignore(root_path / d)]

        rel_folder = root_path.relative_to('.')
        repo_folders.append(rel_folder)

        for file in files:
            file_path = root_path / file
            if not should_ignore(file_path):
                repo_files.append(file_path.relative_to('.'))

    print(f"Repository contains:")
    print(f"  - {len(repo_files):,} files")
    print(f"  - {len(repo_folders):,} folders")
    print()

    # Check file documentation
    missing_file_docs = []
    missing_file_kws = []

    for file_path in repo_files:
        docs_path = DOCS_DIR / file_path

        docs_file = docs_path.parent / f"{file_path.name}_docs.md"
        kw_file = docs_path.parent / f"{file_path.name}_kw.md"

        if not docs_file.exists():
            missing_file_docs.append(file_path)

        if not kw_file.exists():
            missing_file_kws.append(file_path)

    # Check folder documentation
    missing_folder_index = []
    missing_folder_doc = []
    missing_folder_sub = []

    for folder_path in repo_folders:
        docs_folder = DOCS_DIR / folder_path

        index_file = docs_folder / "index.md"
        doc_file = docs_folder / "doc.md"
        sub_file = docs_folder / "sub.md"

        if not index_file.exists():
            missing_folder_index.append(folder_path)

        if not doc_file.exists():
            missing_folder_doc.append(folder_path)

        if not sub_file.exists():
            missing_folder_sub.append(folder_path)

    # Check global files
    global_files_status = {}
    for filename in ['index.md', 'keywords.md', 'comprehensive_book.md']:
        global_files_status[filename] = (DOCS_DIR / filename).exists()

    # Report results
    print("FILE DOCUMENTATION:")
    print(f"  ✓ Files with _docs.md: {len(repo_files) - len(missing_file_docs):,}")
    print(f"  ✓ Files with _kw.md: {len(repo_files) - len(missing_file_kws):,}")

    if missing_file_docs:
        print(f"  ✗ Missing _docs.md: {len(missing_file_docs)}")
    if missing_file_kws:
        print(f"  ✗ Missing _kw.md: {len(missing_file_kws)}")
    print()

    print("FOLDER DOCUMENTATION:")
    print(f"  ✓ Folders with index.md: {len(repo_folders) - len(missing_folder_index):,}")
    print(f"  ✓ Folders with doc.md: {len(repo_folders) - len(missing_folder_doc):,}")
    print(f"  ✓ Folders with sub.md: {len(repo_folders) - len(missing_folder_sub):,}")

    if missing_folder_index:
        print(f"  ✗ Missing index.md: {len(missing_folder_index)}")
    if missing_folder_doc:
        print(f"  ✗ Missing doc.md: {len(missing_folder_doc)}")
    if missing_folder_sub:
        print(f"  ✗ Missing sub.md: {len(missing_folder_sub)}")
    print()

    print("GLOBAL DOCUMENTATION:")
    for filename, exists in global_files_status.items():
        status = "✓" if exists else "✗"
        print(f"  {status} {filename}: {'exists' if exists else 'MISSING'}")
    print()

    # Count total docs
    total_docs = sum(1 for _ in DOCS_DIR.rglob('*.md'))
    print(f"TOTAL DOCUMENTATION FILES: {total_docs:,}")
    print()

    # Calculate completeness
    expected_file_docs = len(repo_files) * 2  # _docs.md + _kw.md
    expected_folder_docs = len(repo_folders) * 3  # index.md + doc.md + sub.md
    expected_global_docs = 3
    expected_total = expected_file_docs + expected_folder_docs + expected_global_docs

    completeness = (total_docs / expected_total * 100) if expected_total > 0 else 0

    print(f"COMPLETENESS: {completeness:.1f}%")
    print(f"  Expected: {expected_total:,} files")
    print(f"  Actual: {total_docs:,} files")
    print()

    # Summary
    all_complete = (
        len(missing_file_docs) == 0 and
        len(missing_file_kws) == 0 and
        len(missing_folder_index) == 0 and
        len(missing_folder_doc) == 0 and
        len(missing_folder_sub) == 0 and
        all(global_files_status.values())
    )

    if all_complete:
        print("✓ VERIFICATION PASSED: All documentation is complete!")
    else:
        print("⚠ VERIFICATION WARNING: Some documentation may be missing")
        print()
        print("This may be expected if new files were added after generation.")
        print("Run generate_docs.py again to update documentation.")

    print()
    print("=" * 80)

    # File size analysis
    total_size = sum(f.stat().st_size for f in DOCS_DIR.rglob('*.md'))
    avg_size = total_size / total_docs if total_docs > 0 else 0

    print("DOCUMENTATION SIZE ANALYSIS:")
    print(f"  Total size: {total_size / 1024 / 1024:.1f} MB")
    print(f"  Average file size: {avg_size / 1024:.1f} KB")
    print(f"  Estimated word count: ~{total_size / 5:,.0f} words")
    print()
    print("=" * 80)

    return all_complete


if __name__ == '__main__':
    verify_documentation()
