# Keywords: loading_report.py

**File**: `src/transformers/utils/loading_report.py`
**Keywords extracted**: 43

---

## Keyword Index

### `ANSI`

Occurrences: 5

Context: ...urn out   # We have a class to simplify disabling ANSI colors class ANSI:     palette = {         "reset...

[View in documentation](loading_report.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](loading_report.py_docs.md)

### `Iterable`

Occurrences: 2

Context: ...eredDict, defaultdict from collections.abc import Iterable from typing import Any, Optional   _DIGIT_RX = re...

[View in documentation](loading_report.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ... import shutil import sys from collections import OrderedDict, defaultdict from collections.abc import Iterable...

[View in documentation](loading_report.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: .....)` if appropriate."             )         raise RuntimeError(f"Error(s) in loading state_dict for {model.__cla...

[View in documentation](loading_report.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...f, enable):         self.enable = enable      def __getitem__(self, key):         return self.palette[key] if s...

[View in documentation](loading_report.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...c": "[3m",         "dim": "[2m",     }      def __init__(self, enable):         self.enable = enable      ...

[View in documentation](loading_report.py_docs.md)

### `_color`

Occurrences: 9

Context: ...n "\n".join([header_line, sep_line] + body)   def _color(s, color, ansi):     return f"{ansi[color]}{s}{an...

[View in documentation](loading_report.py_docs.md)

### `_fmt_indices`

Occurrences: 2

Context: ...ture."""     return _DIGIT_RX.sub("*", key)   def _fmt_indices(values: list[int], cutoff=10) -> str:     """Form...

[View in documentation](loading_report.py_docs.md)

### `_get_terminal_width`

Occurrences: 2

Context: ...  return f"{ansi[color]}{s}{ansi['reset']}"   def _get_terminal_width(default=80):     try:         return shutil.get_t...

[View in documentation](loading_report.py_docs.md)

### `_make_table`

Occurrences: 2

Context: ...n(_strip_ansi(t)))     return t + " " * pad   def _make_table(rows, headers):     # compute display widths whil...

[View in documentation](loading_report.py_docs.md)

### `_pad`

Occurrences: 3

Context: ...-> str:     return _ansi_re.sub("", str(s))   def _pad(text, width):     t = str(text)     pad = max(0, ...

[View in documentation](loading_report.py_docs.md)

### `_pattern_of`

Occurrences: 2

Context: ...|$)")  # numbers between dots or at the end   def _pattern_of(key: str) -> str:     """Replace every dot-delimi...

[View in documentation](loading_report.py_docs.md)

### `_strip_ansi`

Occurrences: 3

Context: ...   _ansi_re = re.compile(r"\x1b\[[0-9;]*m")   def _strip_ansi(s: str) -> str:     return _ansi_re.sub("", str(s...

[View in documentation](loading_report.py_docs.md)

### `collections`

Occurrences: 2

Context: ...t logging import re import shutil import sys from collections import OrderedDict, defaultdict from collections....

[View in documentation](loading_report.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... collections import OrderedDict, defaultdict from collections.abc import Iterable from typing import Any, Optional ...

[View in documentation](loading_report.py_docs.md)

### `color_enabled`

Occurrences: 2

Context: ...llers to pass `color=False` to force no color     color_enabled = bool(color and sys.stdout.isatty())     ansi = ...

[View in documentation](loading_report.py_docs.md)

### `different`

Occurrences: 1

Context: ...nsi['italic']}\t:can be ignored when loading from different task/architecture; not ok if you expect identical...

[View in documentation](loading_report.py_docs.md)

### `error_msg`

Occurrences: 4

Context: ...= ANSI(color_enabled)      if error_msgs:         error_msg = "\n\t".join(error_msgs)         if "size mismat...

[View in documentation](loading_report.py_docs.md)

### `error_msgs`

Occurrences: 5

Context: ...     logger: Optional[logging.Logger] = None,     error_msgs: Optional[Iterable[str]] = None,     unexpected_k...

[View in documentation](loading_report.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...onsider adding `ignore_mismatched_sizes=True` to `from_pretrained(...)` if appropriate."             )         rais...

[View in documentation](loading_report.py_docs.md)

### `get_terminal_size`

Occurrences: 1

Context: ...width(default=80):     try:         return shutil.get_terminal_size().columns     except Exception:         return de...

[View in documentation](loading_report.py_docs.md)

### `header_line`

Occurrences: 2

Context: ...strip_ansi(x)) for x in col) for col in cols]     header_line = " | ".join(_pad(h, w) for h, w in zip(headers, ...

[View in documentation](loading_report.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 4

Context: ...atched_keys=None,     mismatched_shapes=None,     ignore_mismatched_sizes=True,     misc=None,     color=True,  # allow dis...

[View in documentation](loading_report.py_docs.md)

### `log_state_dict_report`

Occurrences: 1

Context: ...   except Exception:         return default   def log_state_dict_report(     *,     model,     pretrained_model_name_or_p...

[View in documentation](loading_report.py_docs.md)

### `logging`

Occurrences: 3

Context: ...sions and # limitations under the License. import logging import re import shutil import sys from collectio...

[View in documentation](loading_report.py_docs.md)

### `merged_key`

Occurrences: 1

Context: ...ave the exact same value.     Returns a new dict {merged_key: value}.     """     # (pattern, value) -> list[s...

[View in documentation](loading_report.py_docs.md)

### `min_width_full_table`

Occurrences: 1

Context: ...color=True,  # allow disabling for plain logs     min_width_full_table=60,  # terminal min width to attempt full table )...

[View in documentation](loading_report.py_docs.md)

### `mismatched_keys`

Occurrences: 6

Context: ... unexpected_keys=None,     missing_keys=None,     mismatched_keys=None,     mismatched_shapes=None,     ignore_mism...

[View in documentation](loading_report.py_docs.md)

### `mismatched_shapes`

Occurrences: 4

Context: ... missing_keys=None,     mismatched_keys=None,     mismatched_shapes=None,     ignore_mismatched_sizes=True,     misc=...

[View in documentation](loading_report.py_docs.md)

### `missing_keys`

Occurrences: 6

Context: ...rable[str]] = None,     unexpected_keys=None,     missing_keys=None,     mismatched_keys=None,     mismatched_sh...

[View in documentation](loading_report.py_docs.md)

### `not_mapping`

Occurrences: 3

Context: ...ue) -> list[set[int]] (per-star index values)     not_mapping = False     if not isinstance(mapping, dict):    ...

[View in documentation](loading_report.py_docs.md)

### `out_items`

Occurrences: 3

Context: ...add(int(d))         bucket[patt].append(val)      out_items = {}     for patt, values in bucket.items():     ...

[View in documentation](loading_report.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 2

Context: ... def log_state_dict_report(     *,     model,     pretrained_model_name_or_path,     logger: Optional[logging.Logger] = None,    ...

[View in documentation](loading_report.py_docs.md)

### `sep_line`

Occurrences: 2

Context: ...(_pad(h, w) for h, w in zip(headers, widths))     sep_line = "-+-".join("-" * w for w in widths)     body = ...

[View in documentation](loading_report.py_docs.md)

### `shape_ckpt`

Occurrences: 2

Context: ...r a, b, c in mismatched_shapes}         for key, (shape_ckpt, shape_model) in update_key_name(iterator).items(...

[View in documentation](loading_report.py_docs.md)

### `shape_model`

Occurrences: 2

Context: ... mismatched_shapes}         for key, (shape_ckpt, shape_model) in update_key_name(iterator).items():           ...

[View in documentation](loading_report.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...nder the License. import logging import re import shutil import sys from collections import OrderedDict, d...

[View in documentation](loading_report.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ... full table ):     """Log a readable report about state_dict loading issues.      This version is terminal-siz...

[View in documentation](loading_report.py_docs.md)

### `term_w`

Occurrences: 3

Context: ...{model.__class__.__name__}:\n\t{error_msg}")      term_w = _get_terminal_width()     rows = []     if unex...

[View in documentation](loading_report.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ultdict from collections.abc import Iterable from typing import Any, Optional   _DIGIT_RX = re.compile(r"(...

[View in documentation](loading_report.py_docs.md)

### `unexpected_keys`

Occurrences: 6

Context: ...  error_msgs: Optional[Iterable[str]] = None,     unexpected_keys=None,     missing_keys=None,     mismatched_keys=...

[View in documentation](loading_report.py_docs.md)

### `update_key_name`

Occurrences: 5

Context: ...1]}"     return ", ".join(map(str, values))   def update_key_name(mapping: dict[str, Any]) -> dict[str, Any]:     "...

[View in documentation](loading_report.py_docs.md)

