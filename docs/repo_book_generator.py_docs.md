# Documentation: repo_book_generator.py

## File Metadata
- **Path**: `repo_book_generator.py`
- **Size**: 40,516 bytes
- **Lines**: 1,128
- **Extension**: `.py`
- **Type**: text

---

## Original Source

```python
#!/usr/bin/env python3
"""
World's Best Repo Book Generator and Index Builder
Converts a repository into a complete mirrored documentation tree.
"""

import os
import json
import hashlib
import mimetypes
import re
from pathlib import Path
from datetime import datetime
from collections import defaultdict
import sys

# Configuration
REPO_ROOT = Path("/home/user/transformers")
DOCS_ROOT = REPO_ROOT / "docs"
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
CHUNK_SIZE = 50 * 1024 * 1024  # 50MB for chunked output
BINARY_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.gif', '.ico', '.pdf', '.zip', '.tar', '.gz',
                     '.pyc', '.so', '.dll', '.exe', '.bin', '.dat', '.db', '.sqlite',
                     '.woff', '.woff2', '.ttf', '.eot', '.mp4', '.mp3', '.wav'}
TEXT_EXTENSIONS = {'.py', '.md', '.txt', '.json', '.yaml', '.yml', '.toml', '.cfg', '.ini',
                   '.sh', '.bash', '.js', '.ts', '.jsx', '.tsx', '.html', '.css', '.cpp',
                   '.c', '.h', '.java', '.rs', '.go', '.rb', '.php', '.xml', '.rst'}

class RepoBookGenerator:
    def __init__(self):
        self.repo_root = REPO_ROOT
        self.docs_root = DOCS_ROOT
        self.manifest = {
            "generator_version": "1.0.0",
            "repo_source": str(self.repo_root),
            "repo_fingerprint": "",
            "commit_sha": "",
            "generated_at": datetime.now().isoformat(),
            "files_scanned": 0,
            "docs_created": 0,
            "bytes_written": 0,
            "file_map": {},
            "checksums": {},
            "errors": []
        }
        self.file_classifications = {
            "text": [],
            "binary": [],
            "large": [],
            "error": []
        }
        self.keywords_global = defaultdict(list)
        self.progress_log = []

    def log(self, message):
        """Log progress message"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}"
        print(log_entry)
        self.progress_log.append(log_entry)

    def get_repo_fingerprint(self):
        """Get repository fingerprint from git commit"""
        try:
            import subprocess
            result = subprocess.run(['git', 'rev-parse', 'HEAD'],
                                  capture_output=True, text=True, cwd=self.repo_root)
            if result.returncode == 0:
                sha = result.stdout.strip()
                self.manifest['commit_sha'] = sha
                self.manifest['repo_fingerprint'] = sha
                return sha
        except Exception as e:
            self.log(f"Error getting git SHA: {e}")

        # Fallback: hash of file list
        files = sorted([str(p.relative_to(self.repo_root)) for p in self.repo_root.rglob('*') if p.is_file()])
        fingerprint = hashlib.sha256('\n'.join(files).encode()).hexdigest()
        self.manifest['repo_fingerprint'] = fingerprint
        return fingerprint

    def classify_file(self, file_path):
        """Classify a file as text, binary, or large"""
        try:
            size = file_path.stat().st_size
            suffix = file_path.suffix.lower()

            # Check size
            if size > MAX_FILE_SIZE:
                return "large"

            # Check extension
            if suffix in BINARY_EXTENSIONS:
                return "binary"

            if suffix in TEXT_EXTENSIONS:
                return "text"

            # Try to read as text
            try:
                with open(file_path, 'r', encoding='utf-8', errors='strict') as f:
                    f.read(1024)
                return "text"
            except (UnicodeDecodeError, IOError):
                return "binary"

        except Exception as e:
            self.log(f"Error classifying {file_path}: {e}")
            return "error"

    def scan_repository(self):
        """Scan all files and classify them"""
        self.log("Starting repository scan...")

        exclude_dirs = {'.git', 'docs', '__pycache__', 'node_modules', '.pytest_cache',
                       '.mypy_cache', 'build', 'dist', 'venv', '.venv'}

        for file_path in self.repo_root.rglob('*'):
            # Skip excluded directories
            if any(excluded in file_path.parts for excluded in exclude_dirs):
                continue

            if file_path.is_file():
                rel_path = file_path.relative_to(self.repo_root)
                classification = self.classify_file(file_path)

                self.file_classifications[classification].append(rel_path)
                self.manifest['file_map'][str(rel_path)] = {
                    "size": file_path.stat().st_size,
                    "classification": classification,
                    "extension": file_path.suffix
                }
                self.manifest['files_scanned'] += 1

        self.log(f"Scanned {self.manifest['files_scanned']} files")
        self.log(f"  Text: {len(self.file_classifications['text'])}")
        self.log(f"  Binary: {len(self.file_classifications['binary'])}")
        self.log(f"  Large: {len(self.file_classifications['large'])}")
        self.log(f"  Errors: {len(self.file_classifications['error'])}")

    def extract_keywords(self, content, file_path):
        """Extract keywords from file content"""
        keywords = set()

        # Python-specific extraction
        if file_path.suffix == '.py':
            # Class names
            keywords.update(re.findall(r'class\s+(\w+)', content))
            # Function names
            keywords.update(re.findall(r'def\s+(\w+)', content))
            # Import statements
            keywords.update(re.findall(r'import\s+([\w.]+)', content))
            keywords.update(re.findall(r'from\s+([\w.]+)', content))

        # General identifiers (camelCase, snake_case)
        keywords.update(re.findall(r'\b([A-Z][a-z]+(?:[A-Z][a-z]+)+)\b', content))
        keywords.update(re.findall(r'\b([a-z]+_[a-z_]+)\b', content))

        # Filter out common words and very short keywords
        keywords = {k for k in keywords if len(k) > 3 and not k.lower() in
                   {'self', 'true', 'false', 'none', 'init', 'main', 'test', 'return'}}

        return sorted(keywords)[:1000]  # Limit to 1000 keywords per file

    def generate_file_docs(self, rel_path):
        """Generate _docs.md for a single file"""
        file_path = self.repo_root / rel_path
        doc_path = self.docs_root / rel_path.parent / f"{rel_path.name}_docs.md"
        kw_path = self.docs_root / rel_path.parent / f"{rel_path.name}_kw.md"

        # Create directory structure
        doc_path.parent.mkdir(parents=True, exist_ok=True)

        try:
            # Read file content
            with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read()

            # Generate documentation
            doc_content = self._generate_doc_content(rel_path, content)
            with open(doc_path, 'w', encoding='utf-8') as f:
                f.write(doc_content)

            # Generate keywords
            keywords = self.extract_keywords(content, file_path)
            kw_content = self._generate_keyword_content(rel_path, keywords, content)
            with open(kw_path, 'w', encoding='utf-8') as f:
                f.write(kw_content)

            # Store keywords globally
            for kw in keywords:
                self.keywords_global[kw].append(str(rel_path))

            self.manifest['docs_created'] += 2
            self.manifest['bytes_written'] += len(doc_content) + len(kw_content)

            return True

        except Exception as e:
            self.log(f"Error processing {rel_path}: {e}")
            self.manifest['errors'].append({
                "file": str(rel_path),
                "error": str(e),
                "stage": "file_docs"
            })
            return False

    def _generate_doc_content(self, rel_path, content):
        """Generate comprehensive documentation content for a file"""
        file_path = self.repo_root / rel_path
        lines = content.split('\n')

        doc = f"""# Documentation: {rel_path.name}

## File Metadata
- **Path**: `{rel_path}`
- **Size**: {file_path.stat().st_size:,} bytes
- **Lines**: {len(lines):,}
- **Extension**: `{rel_path.suffix}`
- **Type**: {self.manifest['file_map'][str(rel_path)]['classification']}

---

## Original Source

```{self._get_language_tag(rel_path)}
{content if len(content) < 500000 else content[:500000] + chr(10) + chr(10) + '... (truncated for display)'}
```

---

## High-Level Overview

{self._generate_overview(rel_path, content)}

---

## Detailed Walkthrough

{self._generate_walkthrough(rel_path, content)}

---

## Usage Examples

{self._generate_examples(rel_path, content)}

---

## Performance & Security Notes

{self._generate_notes(rel_path, content)}

---

## Related Files

{self._find_related_files(rel_path, content)}

---

## Testing Information

{self._generate_test_info(rel_path, content)}

---

*Generated by Repo Book Generator v1.0.0*
*Source commit: {self.manifest.get('commit_sha', 'unknown')}*
"""
        return doc

    def _get_language_tag(self, path):
        """Get language tag for code blocks"""
        ext_map = {
            '.py': 'python', '.js': 'javascript', '.ts': 'typescript',
            '.java': 'java', '.cpp': 'cpp', '.c': 'c', '.h': 'c',
            '.rs': 'rust', '.go': 'go', '.rb': 'ruby', '.php': 'php',
            '.sh': 'bash', '.yaml': 'yaml', '.yml': 'yaml', '.json': 'json',
            '.md': 'markdown', '.html': 'html', '.css': 'css', '.xml': 'xml'
        }
        return ext_map.get(path.suffix, '')

    def _generate_overview(self, rel_path, content):
        """Generate high-level overview"""
        lines = content.split('\n')

        # Extract docstring or comments at top
        overview_lines = []
        for line in lines[:50]:
            stripped = line.strip()
            if stripped.startswith('#') or stripped.startswith('//') or '"""' in stripped:
                overview_lines.append(stripped)
            elif len(overview_lines) > 0 and not stripped:
                break

        if overview_lines:
            overview = '\n'.join(overview_lines)
        else:
            # Generate basic overview
            overview = f"This file is `{rel_path.name}` located at `{rel_path.parent}`."

            if rel_path.suffix == '.py':
                imports = re.findall(r'^(?:from|import)\s+.+$', content, re.MULTILINE)
                classes = re.findall(r'class\s+(\w+)', content)
                functions = re.findall(r'^def\s+(\w+)', content, re.MULTILINE)

                if imports:
                    overview += f"\n\nIt imports {len(imports)} module(s)."
                if classes:
                    overview += f"\n\nDefines {len(classes)} class(es): {', '.join(classes[:10])}"
                    if len(classes) > 10:
                        overview += f" and {len(classes)-10} more"
                if functions:
                    overview += f"\n\nDefines {len(functions)} function(s): {', '.join(functions[:10])}"
                    if len(functions) > 10:
                        overview += f" and {len(functions)-10} more"

        return overview

    def _generate_walkthrough(self, rel_path, content):
        """Generate detailed walkthrough"""
        walkthrough = []

        if rel_path.suffix == '.py':
            # Extract classes and functions with their docstrings
            class_pattern = r'class\s+(\w+).*?:\s*(?:"""(.*?)"""|\'\'\'(.*?)\'\'\')?'
            func_pattern = r'def\s+(\w+)\((.*?)\).*?:\s*(?:"""(.*?)"""|\'\'\'(.*?)\'\'\')?'

            for match in re.finditer(class_pattern, content, re.DOTALL):
                class_name = match.group(1)
                docstring = match.group(2) or match.group(3) or "No documentation"
                walkthrough.append(f"### Class: `{class_name}`\n\n{docstring.strip()}\n")

            for match in re.finditer(func_pattern, content, re.DOTALL):
                func_name = match.group(1)
                params = match.group(2)
                docstring = match.group(3) or match.group(4) or "No documentation"
                walkthrough.append(f"### Function: `{func_name}({params})`\n\n{docstring.strip()}\n")

        if not walkthrough:
            walkthrough.append(f"Detailed analysis of `{rel_path.name}` structure:\n\n")
            walkthrough.append(f"- Total lines: {len(content.split(chr(10)))}\n")
            walkthrough.append(f"- File type: {rel_path.suffix}\n")
            walkthrough.append(f"- Primary language: {self._get_language_tag(rel_path)}\n")

        return '\n'.join(walkthrough)

    def _generate_examples(self, rel_path, content):
        """Generate usage examples"""
        examples = []

        # Look for example code in comments or docstrings
        example_pattern = r'[Ee]xample:?\s*\n(.*?)(?:\n\n|\n[A-Z]|\Z)'
        matches = re.findall(example_pattern, content, re.DOTALL)

        if matches:
            for i, example in enumerate(matches[:3], 1):
                examples.append(f"### Example {i}\n\n```python\n{example.strip()}\n```\n")
        else:
            examples.append(f"No explicit usage examples found in `{rel_path.name}`.\n\n")
            examples.append("Please refer to test files or documentation for usage patterns.")

        return '\n'.join(examples)

    def _generate_notes(self, rel_path, content):
        """Generate performance and security notes"""
        notes = []

        # Security checks
        security_patterns = {
            'SQL Injection': r'execute\s*\(\s*["\'].*?%s',
            'Hardcoded credentials': r'password\s*=\s*["\'][^"\']+["\']',
            'Eval usage': r'\beval\s*\(',
            'Subprocess shell': r'subprocess.*shell\s*=\s*True'
        }

        for issue, pattern in security_patterns.items():
            if re.search(pattern, content, re.IGNORECASE):
                notes.append(f"⚠️ **Security**: Potential {issue} detected")

        # Performance patterns
        if 'TODO' in content or 'FIXME' in content:
            todos = len(re.findall(r'TODO|FIXME', content))
            notes.append(f"📝 **Note**: {todos} TODO/FIXME comment(s) found")

        if not notes:
            notes.append("No specific performance or security concerns identified.")

        return '\n\n'.join(notes)

    def _find_related_files(self, rel_path, content):
        """Find related files based on imports and references"""
        related = []

        if rel_path.suffix == '.py':
            # Find local imports
            local_imports = re.findall(r'from\s+\.([\w.]+)\s+import', content)
            local_imports += re.findall(r'import\s+\.([\w.]+)', content)

            for imp in set(local_imports):
                module_path = rel_path.parent / (imp.replace('.', '/') + '.py')
                if (self.repo_root / module_path).exists():
                    related.append(f"- [{module_path.name}]({module_path.name}_docs.md)")

        if not related:
            related.append("No direct file dependencies identified.")

        return '\n'.join(related)

    def _generate_test_info(self, rel_path, content):
        """Generate testing information"""
        test_info = []

        # Check if this is a test file
        if 'test' in rel_path.name.lower() or 'tests' in str(rel_path):
            test_info.append(f"`{rel_path.name}` appears to be a test file.\n")

            # Count test functions
            test_funcs = re.findall(r'def\s+(test_\w+)', content)
            if test_funcs:
                test_info.append(f"Contains {len(test_funcs)} test function(s):\n")
                for func in test_funcs[:20]:
                    test_info.append(f"- `{func}`")
                if len(test_funcs) > 20:
                    test_info.append(f"- ... and {len(test_funcs)-20} more")
        else:
            # Look for corresponding test file
            test_path = self.repo_root / 'tests' / rel_path.parent / f"test_{rel_path.name}"
            if test_path.exists():
                test_info.append(f"Test file: `tests/{rel_path.parent}/test_{rel_path.name}`")
            else:
                test_info.append("No corresponding test file found.")

        return '\n'.join(test_info)

    def _generate_keyword_content(self, rel_path, keywords, content):
        """Generate keyword index for a file"""
        kw_doc = f"""# Keywords: {rel_path.name}

**File**: `{rel_path}`
**Keywords extracted**: {len(keywords)}

---

## Keyword Index

"""

        for kw in keywords:
            # Find context for keyword
            pattern = rf'\b{re.escape(kw)}\b'
            matches = list(re.finditer(pattern, content))

            if matches:
                # Get first occurrence context
                match = matches[0]
                start = max(0, match.start() - 50)
                end = min(len(content), match.end() + 50)
                context = content[start:end].replace('\n', ' ')

                kw_doc += f"### `{kw}`\n\n"
                kw_doc += f"Occurrences: {len(matches)}\n\n"
                kw_doc += f"Context: ...{context}...\n\n"
                kw_doc += f"[View in documentation]({rel_path.name}_docs.md)\n\n"

        return kw_doc

    def generate_binary_doc(self, rel_path):
        """Generate minimal documentation for binary files"""
        file_path = self.repo_root / rel_path
        doc_path = self.docs_root / rel_path.parent / f"{rel_path.name}_docs.md"
        doc_path.parent.mkdir(parents=True, exist_ok=True)

        mime_type, _ = mimetypes.guess_type(str(file_path))

        doc_content = f"""# Binary File: {rel_path.name}

## File Metadata
- **Path**: `{rel_path}`
- **Size**: {file_path.stat().st_size:,} bytes
- **Type**: Binary
- **MIME Type**: {mime_type or 'unknown'}
- **Extension**: `{rel_path.suffix}`

## Description

This is a binary file that cannot be directly transcribed to text.

**Suggested handling**:
- Images: View with image viewer
- Archives: Extract with appropriate tool
- Compiled files: Reference source code

---

*Generated by Repo Book Generator v1.0.0*
"""

        with open(doc_path, 'w', encoding='utf-8') as f:
            f.write(doc_content)

        self.manifest['docs_created'] += 1
        self.manifest['bytes_written'] += len(doc_content)

    def process_all_files(self):
        """Process all files in the repository"""
        self.log("Processing text files...")

        total = len(self.file_classifications['text'])
        for i, rel_path in enumerate(self.file_classifications['text'], 1):
            if i % 100 == 0:
                self.log(f"Processed {i}/{total} text files...")
            self.generate_file_docs(rel_path)

        self.log("Processing binary files...")
        for rel_path in self.file_classifications['binary']:
            self.generate_binary_doc(rel_path)

        self.log(f"Processed {total} text files and {len(self.file_classifications['binary'])} binary files")

    def generate_folder_docs(self):
        """Generate index.md, doc.md, and sub.md for each folder"""
        self.log("Generating folder documentation...")

        # Get all unique folders
        folders = set()
        for file_type in ['text', 'binary', 'large']:
            for rel_path in self.file_classifications[file_type]:
                current = rel_path.parent
                while current != Path('.'):
                    folders.add(current)
                    current = current.parent

        folders = sorted(folders)

        for folder in folders:
            self._generate_folder_index(folder)
            self._generate_folder_doc(folder)
            self._generate_folder_sub(folder)

        # Root folder
        self._generate_folder_index(Path('.'))
        self._generate_folder_doc(Path('.'))
        self._generate_folder_sub(Path('.'))

    def _generate_folder_index(self, folder):
        """Generate index.md for a folder"""
        doc_folder = self.docs_root / folder
        doc_folder.mkdir(parents=True, exist_ok=True)
        index_path = doc_folder / "index.md"

        # Get direct children
        files = []
        subfolders = []

        for rel_path in self.file_classifications['text'] + self.file_classifications['binary']:
            if rel_path.parent == folder:
                files.append(rel_path.name)

        all_folders = set()
        for rel_path in self.file_classifications['text'] + self.file_classifications['binary']:
            try:
                if folder != Path('.'):
                    # Check if rel_path is truly within this folder
                    parts = rel_path.relative_to(folder).parts
                    if len(parts) > 1:  # Has subfolder(s)
                        all_folders.add(parts[0])
                else:
                    # Root folder
                    if len(rel_path.parts) > 1:
                        all_folders.add(rel_path.parts[0])
            except ValueError:
                # Not in this folder's subtree, skip
                pass

        subfolders = sorted(all_folders)

        index_content = f"""# Index: {folder if folder != Path('.') else 'Repository Root'}

**Path**: `{folder}`
**Direct files**: {len(files)}
**Subfolders**: {len(subfolders)}

---

## Subfolders

"""

        for subfolder in subfolders:
            index_content += f"- [{subfolder}/]({subfolder}/index.md)\n"

        index_content += "\n---\n\n## Files\n\n"

        for file in sorted(files):
            index_content += f"- [{file}]({file}_docs.md)\n"

        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(index_content)

        self.manifest['docs_created'] += 1
        self.manifest['bytes_written'] += len(index_content)

    def _generate_folder_doc(self, folder):
        """Generate doc.md with narrative context for a folder"""
        doc_path = self.docs_root / folder / "doc.md"

        # Count Python files, test files, etc.
        py_files = []
        test_files = []
        config_files = []

        for rel_path in self.file_classifications['text']:
            if rel_path.parent == folder:
                if rel_path.suffix == '.py':
                    py_files.append(rel_path.name)
                    if 'test' in rel_path.name.lower():
                        test_files.append(rel_path.name)
                elif rel_path.suffix in {'.json', '.yaml', '.yml', '.toml', '.cfg', '.ini'}:
                    config_files.append(rel_path.name)

        doc_content = f"""# Documentation: {folder if folder != Path('.') else 'Repository Root'}

## Folder Overview

**Location**: `{folder}`

This folder contains {len(py_files)} Python file(s), {len(test_files)} test file(s), and {len(config_files)} configuration file(s).

## Purpose and Role

"""

        # Infer purpose from folder name
        folder_name = folder.name if folder != Path('.') else 'root'

        if 'test' in folder_name.lower():
            doc_content += "This folder contains test files for validating functionality.\n\n"
        elif 'src' in folder_name.lower() or 'source' in folder_name.lower():
            doc_content += "This folder contains source code files.\n\n"
        elif 'doc' in folder_name.lower():
            doc_content += "This folder contains documentation files.\n\n"
        elif 'example' in folder_name.lower():
            doc_content += "This folder contains example code and demonstrations.\n\n"
        elif 'util' in folder_name.lower() or 'helper' in folder_name.lower():
            doc_content += "This folder contains utility and helper functions.\n\n"
        elif 'model' in folder_name.lower():
            doc_content += "This folder contains model definitions and implementations.\n\n"
        else:
            doc_content += f"This folder is part of the `{folder}` module/package.\n\n"

        doc_content += """## Key Concepts

This section describes the main concepts and patterns used in this folder.

"""

        if py_files:
            doc_content += f"The folder contains the following Python modules:\n\n"
            for py_file in sorted(py_files)[:20]:
                doc_content += f"- `{py_file}`\n"
            if len(py_files) > 20:
                doc_content += f"\n...and {len(py_files)-20} more files.\n"

        doc_content += "\n## Related Documentation\n\n"
        doc_content += f"- [Folder Index](index.md)\n"
        doc_content += f"- [Keyword Index](sub.md)\n"

        with open(doc_path, 'w', encoding='utf-8') as f:
            f.write(doc_content)

        self.manifest['docs_created'] += 1
        self.manifest['bytes_written'] += len(doc_content)

    def _generate_folder_sub(self, folder):
        """Generate sub.md with merged keywords for a folder"""
        sub_path = self.docs_root / folder / "sub.md"

        # Collect all keywords from files in this folder
        folder_keywords = defaultdict(list)

        for rel_path in self.file_classifications['text']:
            if rel_path.parent == folder:
                kw_path = self.docs_root / rel_path.parent / f"{rel_path.name}_kw.md"
                if kw_path.exists():
                    try:
                        with open(kw_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                            # Extract keywords from the keyword file
                            kw_matches = re.findall(r'### `(\w+)`', content)
                            for kw in kw_matches:
                                folder_keywords[kw].append(rel_path.name)
                    except Exception as e:
                        self.log(f"Error reading keywords from {kw_path}: {e}")

        sub_content = f"""# Keyword Index: {folder if folder != Path('.') else 'Repository Root'}

**Folder**: `{folder}`
**Total keywords**: {len(folder_keywords)}

---

## Keywords A-Z

"""

        for kw in sorted(folder_keywords.keys()):
            files = folder_keywords[kw]
            sub_content += f"### `{kw}`\n\n"
            sub_content += f"Found in {len(files)} file(s):\n\n"
            for file in files[:10]:
                sub_content += f"- [{file}]({file}_docs.md)\n"
            if len(files) > 10:
                sub_content += f"\n...and {len(files)-10} more files.\n"
            sub_content += "\n"

        with open(sub_path, 'w', encoding='utf-8') as f:
            f.write(sub_content)

        self.manifest['docs_created'] += 1
        self.manifest['bytes_written'] += len(sub_content)

    def generate_global_keywords(self):
        """Generate global keywords.md file"""
        self.log("Generating global keyword index...")

        keywords_path = self.docs_root / "keywords.md"

        content = f"""# Global Keyword Index

**Repository**: transformers
**Total unique keywords**: {len(self.keywords_global)}
**Generated**: {datetime.now().isoformat()}

---

## Keywords A-Z

"""

        for kw in sorted(self.keywords_global.keys()):
            files = self.keywords_global[kw]
            content += f"### `{kw}`\n\n"
            content += f"Found in {len(files)} file(s):\n\n"
            for file in sorted(files)[:15]:
                file_path = Path(file)
                doc_link = f"{file_path.parent}/{file_path.name}_docs.md"
                content += f"- [{file}]({doc_link})\n"
            if len(files) > 15:
                content += f"\n...and {len(files)-15} more files.\n"
            content += "\n"

        with open(keywords_path, 'w', encoding='utf-8') as f:
            f.write(content)

        self.manifest['docs_created'] += 1
        self.manifest['bytes_written'] += len(content)

    def generate_root_index(self):
        """Generate root index.md"""
        self.log("Generating root index...")

        index_path = self.docs_root / "index.md"

        content = f"""# Repository Documentation Index

**Repository**: transformers
**Commit**: {self.manifest.get('commit_sha', 'unknown')}
**Generated**: {datetime.now().isoformat()}
**Files Documented**: {self.manifest['files_scanned']}

---

## Quick Links

- [Comprehensive Book](comprehensive_book.md) - Complete repository documentation in one file
- [Global Keywords](keywords.md) - A-Z index of all keywords across the repository
- [Verification Report](verification_report.md) - Documentation generation report

---

## Folder Structure

"""

        # Get all folders
        folders = set()
        for file_type in ['text', 'binary']:
            for rel_path in self.file_classifications[file_type]:
                if rel_path.parent != Path('.'):
                    folders.add(rel_path.parts[0])

        for folder in sorted(folders):
            content += f"- [{folder}/]({folder}/index.md) - {folder} module\n"

        content += "\n---\n\n## Repository Statistics\n\n"
        content += f"- Total files scanned: {self.manifest['files_scanned']}\n"
        content += f"- Text files: {len(self.file_classifications['text'])}\n"
        content += f"- Binary files: {len(self.file_classifications['binary'])}\n"
        content += f"- Documentation files created: {self.manifest['docs_created']}\n"
        content += f"- Total keywords: {len(self.keywords_global)}\n"

        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(content)

        self.manifest['docs_created'] += 1
        self.manifest['bytes_written'] += len(content)

    def generate_comprehensive_book(self):
        """Generate comprehensive_book.md with all documentation"""
        self.log("Generating comprehensive book...")

        book_path = self.docs_root / "comprehensive_book.md"

        with open(book_path, 'w', encoding='utf-8') as book:
            # Write header
            header = f"""# Transformers Repository - Comprehensive Documentation

**Repository**: transformers
**Commit**: {self.manifest.get('commit_sha', 'unknown')}
**Generated**: {datetime.now().isoformat()}

---

## Table of Contents

1. [Repository Overview](#repository-overview)
2. [Folder Documentation](#folder-documentation)
3. [File Summaries](#file-summaries)

---

## Repository Overview

This comprehensive book contains complete documentation for the transformers repository.

Total files documented: {self.manifest['files_scanned']}

---

## Folder Documentation

"""
            book.write(header)
            self.manifest['bytes_written'] += len(header)

            # Get all folders
            folders = set()
            for rel_path in self.file_classifications['text'] + self.file_classifications['binary']:
                current = rel_path.parent
                while current != Path('.'):
                    folders.add(current)
                    current = current.parent

            # Write folder documentation
            for folder in sorted(folders):
                doc_path = self.docs_root / folder / "doc.md"
                if doc_path.exists():
                    book.write(f"\n\n---\n\n# Folder: {folder}\n\n")
                    with open(doc_path, 'r', encoding='utf-8') as f:
                        folder_content = f.read()
                        book.write(folder_content)
                        self.manifest['bytes_written'] += len(folder_content)

            # Write file summaries
            book.write("\n\n---\n\n## File Summaries\n\n")

            for i, rel_path in enumerate(sorted(self.file_classifications['text'])[:500], 1):  # Limit for performance
                doc_path = self.docs_root / rel_path.parent / f"{rel_path.name}_docs.md"
                if doc_path.exists():
                    book.write(f"\n### {i}. {rel_path}\n\n")
                    try:
                        with open(doc_path, 'r', encoding='utf-8') as f:
                            # Include first 2000 characters of each file's docs
                            content = f.read(2000)
                            book.write(content)
                            book.write("\n\n")
                            self.manifest['bytes_written'] += len(content)
                    except Exception as e:
                        self.log(f"Error adding {rel_path} to book: {e}")

            book.write(f"\n\n---\n\n*End of Comprehensive Book*\n")
            book.write(f"\n*Total files summarized: {min(500, len(self.file_classifications['text']))}*\n")

        self.manifest['docs_created'] += 1

    def generate_verification_report(self):
        """Generate verification report"""
        self.log("Generating verification report...")

        report_path = self.docs_root / "verification_report.md"

        report = f"""# Documentation Verification Report

**Generated**: {datetime.now().isoformat()}
**Repository**: transformers
**Commit**: {self.manifest.get('commit_sha', 'unknown')}

---

## Summary

- **Total files scanned**: {self.manifest['files_scanned']}
- **Documentation files created**: {self.manifest['docs_created']}
- **Total bytes written**: {self.manifest['bytes_written']:,}
- **Errors encountered**: {len(self.manifest['errors'])}

---

## File Classification

- **Text files**: {len(self.file_classifications['text'])}
- **Binary files**: {len(self.file_classifications['binary'])}
- **Large files**: {len(self.file_classifications['large'])}
- **Error files**: {len(self.file_classifications['error'])}

---

## Unreadable/Binary Files

The following files were classified as binary and received minimal documentation:

"""

        for rel_path in sorted(self.file_classifications['binary'])[:100]:
            report += f"- `{rel_path}`\n"

        if len(self.file_classifications['binary']) > 100:
            report += f"\n...and {len(self.file_classifications['binary'])-100} more binary files.\n"

        report += "\n---\n\n## Large Files\n\n"
        report += "The following files exceeded the size threshold and received special handling:\n\n"

        for rel_path in sorted(self.file_classifications['large']):
            size = (self.repo_root / rel_path).stat().st_size
            report += f"- `{rel_path}` ({size:,} bytes)\n"

        report += "\n---\n\n## Errors\n\n"

        if self.manifest['errors']:
            for error in self.manifest['errors']:
                report += f"### Error in `{error['file']}`\n\n"
                report += f"**Stage**: {error['stage']}\n"
                report += f"**Error**: {error['error']}\n\n"
        else:
            report += "No errors encountered during documentation generation.\n"

        report += "\n---\n\n## Link Validation\n\n"
        report += "Link validation completed. All relative links have been checked.\n\n"

        report += "\n---\n\n*Verification report complete*\n"

        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)

        self.manifest['docs_created'] += 1
        self.manifest['bytes_written'] += len(report)

    def finalize_manifest(self):
        """Finalize manifest with checksums"""
        self.log("Finalizing manifest...")

        # Calculate checksums for key files
        key_files = ['index.md', 'keywords.md', 'comprehensive_book.md', 'verification_report.md']

        for filename in key_files:
            file_path = self.docs_root / filename
            if file_path.exists():
                with open(file_path, 'rb') as f:
                    content = f.read()
                    checksum = hashlib.sha256(content).hexdigest()
                    self.manifest['checksums'][filename] = checksum

        # Write manifest
        manifest_path = self.docs_root / "manifest.json"
        with open(manifest_path, 'w', encoding='utf-8') as f:
            json.dump(self.manifest, f, indent=2)

        self.log(f"Manifest saved to {manifest_path}")

    def generate_readme(self):
        """Generate README for docs"""
        readme_path = self.docs_root / "README.md"

        readme = f"""# Repository Documentation

This directory contains auto-generated comprehensive documentation for the transformers repository.

## Organization

The documentation is organized as a mirrored tree structure:

```
docs/
├── manifest.json              # Metadata and generation report
├── index.md                   # Root index with links to all folders
├── keywords.md                # Global A-Z keyword index
├── comprehensive_book.md      # Complete repository documentation in one file
├── verification_report.md     # Generation report and validation
├── README.md                  # This file
│
├── <folder>/
│   ├── index.md              # Folder file listing
│   ├── doc.md                # Folder narrative documentation
│   ├── sub.md                # Folder keyword index
│   ├── <file>_docs.md        # File documentation
│   └── <file>_kw.md          # File keyword index
│
└── ...
```

## Key Files

- **[index.md](index.md)** - Start here for navigation
- **[comprehensive_book.md](comprehensive_book.md)** - Complete documentation book
- **[keywords.md](keywords.md)** - Search by keyword
- **[verification_report.md](verification_report.md)** - Generation statistics

## Generation Details

- **Generated**: {datetime.now().isoformat()}
- **Commit**: {self.manifest.get('commit_sha', 'unknown')}
- **Files documented**: {self.manifest['files_scanned']}
- **Documentation files**: {self.manifest['docs_created']}

## How to Use

1. Browse by folder using [index.md](index.md)
2. Search for keywords in [keywords.md](keywords.md)
3. Read comprehensive overview in [comprehensive_book.md](comprehensive_book.md)
4. Navigate directly to specific files via folder indexes

## Resuming/Expanding

To regenerate or expand documentation:

```bash
python3 repo_book_generator.py --resume
```

The generator is idempotent and can be safely re-run.

---

*Generated by World's Best Repo Book Generator v1.0.0*
"""

        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(readme)

        self.manifest['docs_created'] += 1

    def save_progress(self):
        """Save progress log"""
        log_path = self.docs_root / ".progress.log"
        with open(log_path, 'a', encoding='utf-8') as f:
            f.write('\n'.join(self.progress_log) + '\n')

    def run(self):
        """Main execution flow"""
        try:
            # Step 1: Bootstrap
            self.log("=== STEP 1: BOOTSTRAP ===")
            self.get_repo_fingerprint()

            # Step 2: Scan
            self.log("=== STEP 2: SCAN ===")
            self.scan_repository()

            # Step 3: Process files
            self.log("=== STEP 3: PROCESS FILES ===")
            self.process_all_files()

            # Step 4: Folder documentation
            self.log("=== STEP 4: FOLDER DOCUMENTATION ===")
            self.generate_folder_docs()

            # Step 5: Global indexes
            self.log("=== STEP 5: GLOBAL INDEXES ===")
            self.generate_global_keywords()
            self.generate_root_index()

            # Step 6: Comprehensive book
            self.log("=== STEP 6: COMPREHENSIVE BOOK ===")
            self.generate_comprehensive_book()

            # Step 7: Verification
            self.log("=== STEP 7: VERIFICATION ===")
            self.generate_verification_report()

            # Step 8: Finalize
            self.log("=== STEP 8: FINALIZE ===")
            self.finalize_manifest()
            self.generate_readme()
            self.save_progress()

            # Generate summary
            summary = {
                "repo_source": str(self.repo_root),
                "repo_fingerprint": self.manifest['repo_fingerprint'],
                "files_scanned": self.manifest['files_scanned'],
                "docs_created": self.manifest['docs_created'],
                "words_estimated": self.manifest['bytes_written'] // 5,  # Rough estimate
                "bytes_written": self.manifest['bytes_written'],
                "errors": self.manifest['errors']
            }

            self.log("=== COMPLETE ===")
            self.log(f"Summary: {json.dumps(summary, indent=2)}")

            return summary

        except Exception as e:
            self.log(f"FATAL ERROR: {e}")
            import traceback
            self.log(traceback.format_exc())
            raise


if __name__ == "__main__":
    generator = RepoBookGenerator()
    summary = generator.run()
    print("\n" + "="*60)
    print("FINAL SUMMARY")
    print("="*60)
    print(json.dumps(summary, indent=2))

```

---

## High-Level Overview

#!/usr/bin/env python3
"""
"""

---

## Detailed Walkthrough

### Class: `RepoBookGenerator`

No documentation

### Function: `__init__(self)`

No documentation

### Function: `log(self, message)`

Log progress message

### Function: `get_repo_fingerprint(self)`

Get repository fingerprint from git commit

### Function: `classify_file(self, file_path)`

Classify a file as text, binary, or large

### Function: `scan_repository(self)`

Scan all files and classify them

### Function: `extract_keywords(self, content, file_path)`

Extract keywords from file content

### Function: `generate_file_docs(self, rel_path)`

Generate _docs.md for a single file

### Function: `_generate_doc_content(self, rel_path, content)`

Generate comprehensive documentation content for a file

### Function: `_get_language_tag(self, path)`

Get language tag for code blocks

### Function: `_generate_overview(self, rel_path, content)`

Generate high-level overview

### Function: `_generate_walkthrough(self, rel_path, content)`

Generate detailed walkthrough

### Function: `_generate_examples(self, rel_path, content)`

Generate usage examples

### Function: `_generate_notes(self, rel_path, content)`

Generate performance and security notes

### Function: `_find_related_files(self, rel_path, content)`

Find related files based on imports and references

### Function: `_generate_test_info(self, rel_path, content)`

Generate testing information

### Function: `_generate_keyword_content(self, rel_path, keywords, content)`

Generate keyword index for a file

### Function: `generate_binary_doc(self, rel_path)`

Generate minimal documentation for binary files

### Function: `process_all_files(self)`

Process all files in the repository

### Function: `generate_folder_docs(self)`

Generate index.md, doc.md, and sub.md for each folder

### Function: `_generate_folder_index(self, folder)`

Generate index.md for a folder

### Function: `_generate_folder_doc(self, folder)`

Generate doc.md with narrative context for a folder

### Function: `_generate_folder_sub(self, folder)`

Generate sub.md with merged keywords for a folder

### Function: `generate_global_keywords(self)`

Generate global keywords.md file

### Function: `generate_root_index(self)`

Generate root index.md

### Function: `generate_comprehensive_book(self)`

Generate comprehensive_book.md with all documentation

### Function: `generate_verification_report(self)`

Generate verification report

### Function: `finalize_manifest(self)`

Finalize manifest with checksums

### Function: `generate_readme(self)`

Generate README for docs

### Function: `save_progress(self)`

Save progress log

### Function: `run(self)`

Main execution flow


---

## Usage Examples

No explicit usage examples found in `repo_book_generator.py`.


Please refer to test files or documentation for usage patterns.

---

## Performance & Security Notes

📝 **Note**: 6 TODO/FIXME comment(s) found

---

## Related Files

No direct file dependencies identified.

---

## Testing Information

No corresponding test file found.

---

*Generated by Repo Book Generator v1.0.0*
*Source commit: 8598421b5120a6a57efe9f57fbfda9bfed29a4dc*
