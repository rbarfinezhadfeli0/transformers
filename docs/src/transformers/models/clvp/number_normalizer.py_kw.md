# Keywords: number_normalizer.py

**File**: `src/transformers/models/clvp/number_normalizer.py`
**Keywords extracted**: 20

---

## Keyword Index

### `EnglishNormalizer`

Occurrences: 1

Context: ...   import re else:     import regex as re   class EnglishNormalizer:     def __init__(self):         # List of (regul...

[View in documentation](number_normalizer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](number_normalizer.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...rn re.sub(re.compile(r"\s+"), " ", text)      def __call__(self, text):         """         Converts text to...

[View in documentation](number_normalizer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...rt regex as re   class EnglishNormalizer:     def __init__(self):         # List of (regular expression, rep...

[View in documentation](number_normalizer.py_docs.md)

### `_expand_decimal_point`

Occurrences: 2

Context: ...      return m.group(1).replace(",", "")      def _expand_decimal_point(self, m: str) -> str:         """         This me...

[View in documentation](number_normalizer.py_docs.md)

### `_expand_dollars`

Occurrences: 2

Context: ...ncode("ascii", "ignore").decode("utf-8")      def _expand_dollars(self, m: str) -> str:         """         This me...

[View in documentation](number_normalizer.py_docs.md)

### `_expand_number`

Occurrences: 2

Context: ...eturn self.number_to_words(num) + suffix      def _expand_number(self, m: str) -> str:         """         This me...

[View in documentation](number_normalizer.py_docs.md)

### `_expand_ordinal`

Occurrences: 2

Context: ...eturn m.group(1).replace(".", " point ")      def _expand_ordinal(self, num: str) -> str:         """         This ...

[View in documentation](number_normalizer.py_docs.md)

### `_remove_commas`

Occurrences: 2

Context: ... else:             return "zero dollars"      def _remove_commas(self, m: str) -> str:         """         This me...

[View in documentation](number_normalizer.py_docs.md)

### `cent_unit`

Occurrences: 4

Context: ...ollar" if dollars == 1 else "dollars"             cent_unit = "cent" if cents == 1 else "cents"             r...

[View in documentation](number_normalizer.py_docs.md)

### `collapse_whitespace`

Occurrences: 2

Context: ..., replacement, text)         return text      def collapse_whitespace(self, text: str) -> str:         """         Remo...

[View in documentation](number_normalizer.py_docs.md)

### `convert_to_ascii`

Occurrences: 2

Context: ...            return "number out of range"      def convert_to_ascii(self, text: str) -> str:         """         Conv...

[View in documentation](number_normalizer.py_docs.md)

### `dollar_unit`

Occurrences: 4

Context: ... else 0         if dollars and cents:             dollar_unit = "dollar" if dollars == 1 else "dollars"        ...

[View in documentation](number_normalizer.py_docs.md)

### `expand_abbreviations`

Occurrences: 2

Context: ...expand_number, text)         return text      def expand_abbreviations(self, text: str) -> str:         """         Expa...

[View in documentation](number_normalizer.py_docs.md)

### `normalize_numbers`

Occurrences: 2

Context: ...        return self.number_to_words(num)      def normalize_numbers(self, text: str) -> str:         """         This...

[View in documentation](number_normalizer.py_docs.md)

### `number_to_words`

Occurrences: 20

Context: ... "sixty", "seventy", "eighty", "ninety"]      def number_to_words(self, num: int) -> str:         """         Conve...

[View in documentation](number_normalizer.py_docs.md)

### `ordinal_suffixes`

Occurrences: 2

Context: ...st', '2nd' into spoken words.         """         ordinal_suffixes = {1: "st", 2: "nd", 3: "rd"}          num = int(...

[View in documentation](number_normalizer.py_docs.md)

### `regex`

Occurrences: 3

Context: ... RE in Python 3.11     import re else:     import regex as re   class EnglishNormalizer:     def __init__...

[View in documentation](number_normalizer.py_docs.md)

### `version_info`

Occurrences: 1

Context: ...ormalizer class for CLVP."""  import sys   if sys.version_info >= (3, 11):     # Atomic grouping support was onl...

[View in documentation](number_normalizer.py_docs.md)

