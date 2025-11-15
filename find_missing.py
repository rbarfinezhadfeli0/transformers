#!/usr/bin/env python3
"""Find missing documentation files."""

import os
from pathlib import Path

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


def find_missing():
    """Find missing documentation."""

    repo_files = []
    for root, dirs, files in os.walk('.'):
        root_path = Path(root)
        if should_ignore(root_path):
            dirs.clear()
            continue
        dirs[:] = [d for d in dirs if not should_ignore(root_path / d)]

        for file in files:
            file_path = root_path / file
            if not should_ignore(file_path):
                repo_files.append(file_path.relative_to('.'))

    print("Missing documentation for these files:")
    for file_path in repo_files:
        docs_path = DOCS_DIR / file_path
        docs_file = docs_path.parent / f"{file_path.name}_docs.md"
        kw_file = docs_path.parent / f"{file_path.name}_kw.md"

        if not docs_file.exists() or not kw_file.exists():
            print(f"  - {file_path}")
            if not docs_file.exists():
                print(f"    Missing: {docs_file}")
            if not kw_file.exists():
                print(f"    Missing: {kw_file}")


if __name__ == '__main__':
    find_missing()
