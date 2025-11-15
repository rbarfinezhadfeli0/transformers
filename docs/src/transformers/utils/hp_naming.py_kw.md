# Keywords: hp_naming.py

**File**: `src/transformers/utils/hp_naming.py`
**Keywords extracted**: 20

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](hp_naming.py_docs.md)

### `TrialShortNamer`

Occurrences: 3

Context: ...under the License.  import copy import re   class TrialShortNamer:     PREFIX = "hp"     DEFAULTS = {}     NAMING_I...

[View in documentation](hp_naming.py_docs.md)

### `add_new_param_name`

Occurrences: 2

Context: ...     return param_name      @staticmethod     def add_new_param_name(info, param_name):         short_name = TrialShor...

[View in documentation](hp_naming.py_docs.md)

### `build_naming_info`

Occurrences: 3

Context: ...refix         cls.DEFAULTS = defaults         cls.build_naming_info()      @staticmethod     def shortname_for_word(i...

[View in documentation](hp_naming.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](hp_naming.py_docs.md)

### `field_keys`

Occurrences: 2

Context: ...    "reverse_short_param": {},         }          field_keys = list(cls.DEFAULTS.keys())          for k in fie...

[View in documentation](hp_naming.py_docs.md)

### `int_to_alphabetic`

Occurrences: 2

Context: ...:             # Paranoid fallback             def int_to_alphabetic(integer):                 s = ""                 ...

[View in documentation](hp_naming.py_docs.md)

### `param_name`

Occurrences: 9

Context: ...    @staticmethod     def shortname_for_key(info, param_name):         words = param_name.split("_")          ...

[View in documentation](hp_naming.py_docs.md)

### `parse_repr`

Occurrences: 1

Context: ...  return "_".join(name)      @classmethod     def parse_repr(cls, repr):         repr = repr[len(cls.PREFIX) +...

[View in documentation](hp_naming.py_docs.md)

### `prefix_len`

Occurrences: 2

Context: ...      return info["short_word"][word]         for prefix_len in range(1, len(word) + 1):             prefix = ...

[View in documentation](hp_naming.py_docs.md)

### `reverse_short_param`

Occurrences: 5

Context: ...name_parts)             if shortname not in info["reverse_short_param"]:                 info["short_param"][param_name...

[View in documentation](hp_naming.py_docs.md)

### `reverse_short_word`

Occurrences: 4

Context: ... word[:prefix_len]             if prefix in info["reverse_short_word"]:                 continue             else:    ...

[View in documentation](hp_naming.py_docs.md)

### `set_defaults`

Occurrences: 1

Context: ...     NAMING_INFO = None      @classmethod     def set_defaults(cls, prefix, defaults):         cls.PREFIX = pref...

[View in documentation](hp_naming.py_docs.md)

### `short_name`

Occurrences: 3

Context: ...def add_new_param_name(info, param_name):         short_name = TrialShortNamer.shortname_for_key(info, param_n...

[View in documentation](hp_naming.py_docs.md)

### `short_param`

Occurrences: 4

Context: ...nfo["reverse_short_param"]:                 info["short_param"][param_name] = shortname                 info["r...

[View in documentation](hp_naming.py_docs.md)

### `short_word`

Occurrences: 11

Context: ... if len(word) == 0:             return ""         short_word = None         if any(char.isdigit() for char in ...

[View in documentation](hp_naming.py_docs.md)

### `shortname`

Occurrences: 6

Context: ...         for separator in separators:             shortname = separator.join(shortname_parts)             if ...

[View in documentation](hp_naming.py_docs.md)

### `shortname_for_key`

Occurrences: 2

Context: ...     return short_word      @staticmethod     def shortname_for_key(info, param_name):         words = param_name.spl...

[View in documentation](hp_naming.py_docs.md)

### `shortname_for_word`

Occurrences: 2

Context: ...ls.build_naming_info()      @staticmethod     def shortname_for_word(info, word):         if len(word) == 0:          ...

[View in documentation](hp_naming.py_docs.md)

### `shortname_parts`

Occurrences: 2

Context: ...):         words = param_name.split("_")          shortname_parts = [TrialShortNamer.shortname_for_word(info, word)...

[View in documentation](hp_naming.py_docs.md)

