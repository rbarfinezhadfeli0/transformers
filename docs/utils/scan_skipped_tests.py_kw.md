# Keywords: scan_skipped_tests.py

**File**: `utils/scan_skipped_tests.py`
**Keywords extracted**: 56

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...sults   def main() -> None:     parser = argparse.ArgumentParser(         description="Scan model tests for overri...

[View in documentation](scan_skipped_tests.py_docs.md)

### `FileNotFoundError`

Occurrences: 1

Context: ...]]:     if not models_dir.is_dir():         raise FileNotFoundError(f"Models directory not found at {models_dir}")   ...

[View in documentation](scan_skipped_tests.py_docs.md)

### `GenerationMixin`

Occurrences: 1

Context: ...  (REPO_ROOT / "tests/generation/test_utils.py", "GenerationMixin"), ]  MODELS_DIR = REPO_ROOT / "tests/models"   d...

[View in documentation](scan_skipped_tests.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](scan_skipped_tests.py_docs.md)

### `Path`

Occurrences: 10

Context: ...rgparse import json import re from pathlib import Path   REPO_ROOT = Path().cwd()  COMMON_TEST_FILES: li...

[View in documentation](scan_skipped_tests.py_docs.md)

### `_extract_reason_from_decorators`

Occurrences: 2

Context: ..._files})     return model_names, test_files   def _extract_reason_from_decorators(decorators_block: str) -> str:     """Extracts th...

[View in documentation](scan_skipped_tests.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...pped common or generate tests.",     )     parser.add_argument(         "--output_dir",         default=".",    ...

[View in documentation](scan_skipped_tests.py_docs.md)

### `all_tests_scan_result`

Occurrences: 1

Context: ...odel_overrides)         json_path = output_dir / "all_tests_scan_result.json"     save_json(data, json_path)     print(f"...

[View in documentation](scan_skipped_tests.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ons and # limitations under the License.   import argparse import json import re from pathlib import Path   ...

[View in documentation](scan_skipped_tests.py_docs.md)

### `build_model_overrides`

Occurrences: 2

Context: ...[test_name] = ("RAN", "")     return result   def build_model_overrides(model_test_files: list[Path]) -> dict[str, dict[s...

[View in documentation](scan_skipped_tests.py_docs.md)

### `decorators_block`

Occurrences: 7

Context: ... test_files   def _extract_reason_from_decorators(decorators_block: str) -> str:     """Extracts the reason string f...

[View in documentation](scan_skipped_tests.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ... None:     output_path.parent.mkdir(parents=True, exist_ok=True)     output_path.write_text(json.dumps(obj, ...

[View in documentation](scan_skipped_tests.py_docs.md)

### `extract_test_info`

Occurrences: 2

Context: ...ators_block.strip().split("\n")[-1].strip()   def extract_test_info(file_content: str) -> dict[str, tuple[str, str]]:...

[View in documentation](scan_skipped_tests.py_docs.md)

### `file_content`

Occurrences: 4

Context: ...).split("\n")[-1].strip()   def extract_test_info(file_content: str) -> dict[str, tuple[str, str]]:     """     ...

[View in documentation](scan_skipped_tests.py_docs.md)

### `file_path`

Occurrences: 8

Context: ...   tests_with_origin: dict[str, str] = {}     for file_path, origin_tag in file_paths_with_origin:         if...

[View in documentation](scan_skipped_tests.py_docs.md)

### `file_paths_with_origin`

Occurrences: 2

Context: ...REPO_ROOT / "tests/models"   def get_common_tests(file_paths_with_origin: list[tuple[Path, str]]) -> dict[str, str]:     "...

[View in documentation](scan_skipped_tests.py_docs.md)

### `get_common_tests`

Occurrences: 2

Context: ... ]  MODELS_DIR = REPO_ROOT / "tests/models"   def get_common_tests(file_paths_with_origin: list[tuple[Path, str]]) -...

[View in documentation](scan_skipped_tests.py_docs.md)

### `get_models_and_test_files`

Occurrences: 2

Context: ...] = origin_tag     return tests_with_origin   def get_models_and_test_files(models_dir: Path) -> tuple[list[str], list[Path]]...

[View in documentation](scan_skipped_tests.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...ple[list[str], list[Path]]:     if not models_dir.is_dir():         raise FileNotFoundError(f"Models direc...

[View in documentation](scan_skipped_tests.py_docs.md)

### `is_file`

Occurrences: 1

Context: ... file_paths_with_origin:         if not file_path.is_file():             continue         content = file_pa...

[View in documentation](scan_skipped_tests.py_docs.md)

### `json`

Occurrences: 4

Context: ...tions under the License.   import argparse import json import re from pathlib import Path   REPO_ROOT = ...

[View in documentation](scan_skipped_tests.py_docs.md)

### `json_path`

Occurrences: 4

Context: ...ethod_name, model_names, model_overrides)         json_path = output_dir / f"scan_{test_method_name}.json"   ...

[View in documentation](scan_skipped_tests.py_docs.md)

### `model_name`

Occurrences: 13

Context: ...[str, dict[str, tuple[str, str]]]:     """Return *model_name → {test_name → (status, reason)}* mapping."""    ...

[View in documentation](scan_skipped_tests.py_docs.md)

### `model_names`

Occurrences: 11

Context: ...orted(models_dir.rglob("test_modeling_*.py"))     model_names: list[str] = sorted({file_path.parent.name for fi...

[View in documentation](scan_skipped_tests.py_docs.md)

### `model_overrides`

Occurrences: 10

Context: ...→ {test_name → (status, reason)}* mapping."""     model_overrides: dict[str, dict[str, tuple[str, str]]] = {}     f...

[View in documentation](scan_skipped_tests.py_docs.md)

### `model_test_files`

Occurrences: 5

Context: ..."")     return result   def build_model_overrides(model_test_files: list[Path]) -> dict[str, dict[str, tuple[str, st...

[View in documentation](scan_skipped_tests.py_docs.md)

### `models_dir`

Occurrences: 4

Context: ...tests_with_origin   def get_models_and_test_files(models_dir: Path) -> tuple[list[str], list[Path]]:     if no...

[View in documentation](scan_skipped_tests.py_docs.md)

### `models_ran`

Occurrences: 9

Context: ...y for *test_name* and return the raw data."""     models_ran, models_skipped, reasons_for_skipping = [], [], [...

[View in documentation](scan_skipped_tests.py_docs.md)

### `models_skipped`

Occurrences: 11

Context: ...name* and return the raw data."""     models_ran, models_skipped, reasons_for_skipping = [], [], []     for model_...

[View in documentation](scan_skipped_tests.py_docs.md)

### `origin_tag`

Occurrences: 2

Context: ...th_origin: dict[str, str] = {}     for file_path, origin_tag in file_paths_with_origin:         if not file_pa...

[View in documentation](scan_skipped_tests.py_docs.md)

### `output_dir`

Occurrences: 5

Context: ...ests.",     )     parser.add_argument(         "--output_dir",         default=".",         help="Directory fo...

[View in documentation](scan_skipped_tests.py_docs.md)

### `output_path`

Occurrences: 3

Context: ...return model_overrides   def save_json(obj: dict, output_path: Path) -> None:     output_path.parent.mkdir(pare...

[View in documentation](scan_skipped_tests.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...thod (single‑test mode)",     )     args = parser.parse_args()      output_dir = Path(args.output_dir).expandu...

[View in documentation](scan_skipped_tests.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...nse.   import argparse import json import re from pathlib import Path   REPO_ROOT = Path().cwd()  COMMON_TE...

[View in documentation](scan_skipped_tests.py_docs.md)

### `read_text`

Occurrences: 2

Context: ...             continue         content = file_path.read_text(encoding="utf-8")         for test_name in re.fin...

[View in documentation](scan_skipped_tests.py_docs.md)

### `reason_entry`

Occurrences: 2

Context: ...)}/{total_models} ({skipped_ratio:.1%})")     for reason_entry in reasons_for_skipping[:10]:         print(f" - ...

[View in documentation](scan_skipped_tests.py_docs.md)

### `reason_match`

Occurrences: 6

Context: ...son string from a decorator block, if any."""     reason_match = re.search(r'reason\s*=\s*["\'](.*?)["\']', deco...

[View in documentation](scan_skipped_tests.py_docs.md)

### `reasons_for_skipping`

Occurrences: 8

Context: ... the raw data."""     models_ran, models_skipped, reasons_for_skipping = [], [], []     for model_name in model_names:  ...

[View in documentation](scan_skipped_tests.py_docs.md)

### `reasons_skipped`

Occurrences: 2

Context: ...ed_proportion": round(skipped_ratio, 4),         "reasons_skipped": sorted(reasons_for_skipping),     }   def summa...

[View in documentation](scan_skipped_tests.py_docs.md)

### `save_json`

Occurrences: 2

Context: ...o(file_content))     return model_overrides   def save_json(obj: dict, output_path: Path) -> None:     output...

[View in documentation](scan_skipped_tests.py_docs.md)

### `skipped_proportion`

Occurrences: 2

Context: ...models_skipped": sorted(models_skipped),         "skipped_proportion": round(skipped_ratio, 4),         "reasons_skipp...

[View in documentation](scan_skipped_tests.py_docs.md)

### `skipped_ratio`

Occurrences: 5

Context: ...el_name)      total_models = len(model_names)     skipped_ratio = len(models_skipped) / total_models if total_mod...

[View in documentation](scan_skipped_tests.py_docs.md)

### `summarize_all_tests`

Occurrences: 2

Context: ...ipped": sorted(reasons_for_skipping),     }   def summarize_all_tests(     tests_with_origin: dict[str, str],     model...

[View in documentation](scan_skipped_tests.py_docs.md)

### `summarize_single_test`

Occurrences: 2

Context: ...son.dumps(obj, indent=2), encoding="utf-8")   def summarize_single_test(     test_name: str,     model_names: list[str], ...

[View in documentation](scan_skipped_tests.py_docs.md)

### `test_files`

Occurrences: 3

Context: ..."Models directory not found at {models_dir}")     test_files: list[Path] = sorted(models_dir.rglob("test_model...

[View in documentation](scan_skipped_tests.py_docs.md)

### `test_fn`

Occurrences: 5

Context: ...ating {len(test_names)} tests...")     for index, test_fn in enumerate(test_names, 1):         print(f"  ({...

[View in documentation](scan_skipped_tests.py_docs.md)

### `test_forward`

Occurrences: 2

Context: ..."""Extract all common test function names (e.g., 'test_forward')."""     tests_with_origin: dict[str, str] = {} ...

[View in documentation](scan_skipped_tests.py_docs.md)

### `test_method_name`

Occurrences: 9

Context: ...lt)s)",     )     parser.add_argument(         "--test_method_name",         help="Scan only this test method (singl...

[View in documentation](scan_skipped_tests.py_docs.md)

### `test_modeling_`

Occurrences: 1

Context: ...test_files: list[Path] = sorted(models_dir.rglob("test_modeling_*.py"))     model_names: list[str] = sorted({file_...

[View in documentation](scan_skipped_tests.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...ist[tuple[Path, str]] = [     (REPO_ROOT / "tests/test_modeling_common.py", "common"),     (REPO_ROOT / "tests/generatio...

[View in documentation](scan_skipped_tests.py_docs.md)

### `test_name`

Occurrences: 10

Context: ...file_path.read_text(encoding="utf-8")         for test_name in re.findall(r"^\s*def\s+(test_[A-Za-z0-9_]+)", ...

[View in documentation](scan_skipped_tests.py_docs.md)

### `test_names`

Occurrences: 4

Context: ...ect] = {}     total_models = len(model_names)     test_names = list(tests_with_origin)      print(f"[INFO] Agg...

[View in documentation](scan_skipped_tests.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...y", "common"),     (REPO_ROOT / "tests/generation/test_utils.py", "GenerationMixin"), ]  MODELS_DIR = REPO_ROO...

[View in documentation](scan_skipped_tests.py_docs.md)

### `tests_with_origin`

Occurrences: 10

Context: ...est function names (e.g., 'test_forward')."""     tests_with_origin: dict[str, str] = {}     for file_path, origin_ta...

[View in documentation](scan_skipped_tests.py_docs.md)

### `total_models`

Occurrences: 8

Context: ...e:             models_ran.append(model_name)      total_models = len(model_names)     skipped_ratio = len(models...

[View in documentation](scan_skipped_tests.py_docs.md)

### `write_text`

Occurrences: 1

Context: ...kdir(parents=True, exist_ok=True)     output_path.write_text(json.dumps(obj, indent=2), encoding="utf-8")   de...

[View in documentation](scan_skipped_tests.py_docs.md)

