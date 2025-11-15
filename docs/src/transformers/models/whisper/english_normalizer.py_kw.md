# Keywords: english_normalizer.py

**File**: `src/transformers/models/whisper/english_normalizer.py`
**Keywords extracted**: 49

---

## Keyword Index

### `BasicTextNormalizer`

Occurrences: 1

Context: ...or c in unicodedata.normalize("NFKC", s))   class BasicTextNormalizer:     def __init__(self, remove_diacritics: bool =...

[View in documentation](english_normalizer.py_docs.md)

### `EnglishNumberNormalizer`

Occurrences: 2

Context: ...characters with a space          return s   class EnglishNumberNormalizer:     """     Convert any spelled-out numbers into...

[View in documentation](english_normalizer.py_docs.md)

### `EnglishSpellingNormalizer`

Occurrences: 2

Context: ...s = self.postprocess(s)          return s   class EnglishSpellingNormalizer:     """     Applies British-American spelling ma...

[View in documentation](english_normalizer.py_docs.md)

### `EnglishTextNormalizer`

Occurrences: 1

Context: ...ng.get(word, word) for word in s.split())   class EnglishTextNormalizer:     def __init__(self, english_spelling_mapping)...

[View in documentation](english_normalizer.py_docs.md)

### `Fraction`

Occurrences: 2

Context: ...ections.abc import Iterator from fractions import Fraction from re import Match from typing import Optional,...

[View in documentation](english_normalizer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The OpenAI team and The HuggingFace Team. All rights reserved. # Most of the code is ...

[View in documentation](english_normalizer.py_docs.md)

### `Iterator`

Occurrences: 2

Context: ...re import unicodedata from collections.abc import Iterator from fractions import Fraction from re import Mat...

[View in documentation](english_normalizer.py_docs.md)

### `Match`

Occurrences: 3

Context: ...tor from fractions import Fraction from re import Match from typing import Optional, Union  import regex ...

[View in documentation](english_normalizer.py_docs.md)

### `Optional`

Occurrences: 3

Context: ... Fraction from re import Match from typing import Optional, Union  import regex   # non-ASCII letters that a...

[View in documentation](english_normalizer.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...            return Fraction(s)             except ValueError:                 return None          def output(...

[View in documentation](english_normalizer.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...      self.split_letters = split_letters      def __call__(self, s: str):         s = s.lower()         s = ...

[View in documentation](english_normalizer.py_docs.md)

### `__init__`

Occurrences: 5

Context: ...("NFKC", s))   class BasicTextNormalizer:     def __init__(self, remove_diacritics: bool = False, split_lett...

[View in documentation](english_normalizer.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...r the License.  import re import unicodedata from collections.abc import Iterator from fractions import Fraction fr...

[View in documentation](english_normalizer.py_docs.md)

### `combine_cents`

Occurrences: 2

Context: ...s      def postprocess(self, s: str):         def combine_cents(m: Match):             try:                 curre...

[View in documentation](english_normalizer.py_docs.md)

### `current_without_prefix`

Occurrences: 4

Context: ..._prefix = current[0] in self.prefixes             current_without_prefix = current[1:] if has_prefix else current         ...

[View in documentation](english_normalizer.py_docs.md)

### `english_spelling_mapping`

Occurrences: 4

Context: ...pelling-list.html     """      def __init__(self, english_spelling_mapping):         self.mapping = english_spelling_mapping...

[View in documentation](english_normalizer.py_docs.md)

### `extract_cents`

Occurrences: 2

Context: ...ror:                 return m.string          def extract_cents(m: Match):             try:                 retur...

[View in documentation](english_normalizer.py_docs.md)

### `following_prefixers`

Occurrences: 5

Context: ...          "positive": "+",         }         self.following_prefixers = {             "pound": "£",             "pounds...

[View in documentation](english_normalizer.py_docs.md)

### `fractions`

Occurrences: 2

Context: ...odedata from collections.abc import Iterator from fractions import Fraction from re import Match from typing ...

[View in documentation](english_normalizer.py_docs.md)

### `has_prefix`

Occurrences: 3

Context: ... and re.match(r"^\d+(\.\d+)?$", next)             has_prefix = current[0] in self.prefixes             current...

[View in documentation](english_normalizer.py_docs.md)

### `ignore_patterns`

Occurrences: 2

Context: ...t__(self, english_spelling_mapping):         self.ignore_patterns = r"\b(hmm|mm|mhm|mmm|uh|um)\b"         self.repl...

[View in documentation](english_normalizer.py_docs.md)

### `last_word`

Occurrences: 3

Context: ...          results.append(segment)                 last_word = segment.rsplit(maxsplit=2)[-1]                 ...

[View in documentation](english_normalizer.py_docs.md)

### `literal_words`

Occurrences: 1

Context: ...        for key in mapping         }         self.literal_words = {"one", "ones"}      def process_words(self, wo...

[View in documentation](english_normalizer.py_docs.md)

### `multipliers_ordinal`

Occurrences: 2

Context: ..., value in self.multipliers.items()}         self.multipliers_ordinal = {name + "th": (value, "th") for name, value in ...

[View in documentation](english_normalizer.py_docs.md)

### `multipliers_plural`

Occurrences: 2

Context: ...0_000_000_000_000_000_000,         }         self.multipliers_plural = {name + "s": (value, "s") for name, value in se...

[View in documentation](english_normalizer.py_docs.md)

### `multipliers_suffixed`

Occurrences: 4

Context: ..., value in self.multipliers.items()}         self.multipliers_suffixed = {**self.multipliers_plural, **self.multipliers_...

[View in documentation](english_normalizer.py_docs.md)

### `next_is_numeric`

Occurrences: 4

Context: ...kip = False                 continue              next_is_numeric = next is not None and re.match(r"^\d+(\.\d+)?$",...

[View in documentation](english_normalizer.py_docs.md)

### `ones_ordinal`

Occurrences: 2

Context: ...value in self.ones.items()         }         self.ones_ordinal = {             "zeroth": (0, "th"),             ...

[View in documentation](english_normalizer.py_docs.md)

### `ones_plural`

Occurrences: 2

Context: ...       )         }         # fmt: on         self.ones_plural = {             "sixes" if name == "six" else nam...

[View in documentation](english_normalizer.py_docs.md)

### `ones_suffixed`

Occurrences: 4

Context: ...value != 12             },         }         self.ones_suffixed = {**self.ones_plural, **self.ones_ordinal}      ...

[View in documentation](english_normalizer.py_docs.md)

### `output`

Occurrences: 37

Context: ...ueError:                 return None          def output(result: Union[str, int]):             nonlocal pr...

[View in documentation](english_normalizer.py_docs.md)

### `postprocess`

Occurrences: 2

Context: ...|th|s)\b", r"\1\2", s)          return s      def postprocess(self, s: str):         def combine_cents(m: Match...

[View in documentation](english_normalizer.py_docs.md)

### `preceding_prefixers`

Occurrences: 5

Context: ...self.ones, *self.tens, *self.zeros}          self.preceding_prefixers = {             "minus": "-",             "negati...

[View in documentation](english_normalizer.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...ot None:             yield output(value)      def preprocess(self, s: str):         # replace "<number> and a ...

[View in documentation](english_normalizer.py_docs.md)

### `process_words`

Occurrences: 2

Context: ...    self.literal_words = {"one", "ones"}      def process_words(self, words: list[str]) -> Iterator[str]:        ...

[View in documentation](english_normalizer.py_docs.md)

### `regex`

Occurrences: 3

Context: ... Match from typing import Optional, Union  import regex   # non-ASCII letters that are not separated by "...

[View in documentation](english_normalizer.py_docs.md)

### `remove_diacritics`

Occurrences: 2

Context: ...class BasicTextNormalizer:     def __init__(self, remove_diacritics: bool = False, split_letters: bool = False):     ...

[View in documentation](english_normalizer.py_docs.md)

### `remove_symbols`

Occurrences: 2

Context: ... for c in unicodedata.normalize("NFKD", s))   def remove_symbols(s: str):     """     Replace any other markers, s...

[View in documentation](english_normalizer.py_docs.md)

### `remove_symbols_and_diacritics`

Occurrences: 3

Context: ...   "Þ": "th",     "ł": "l",     "Ł": "L", }   def remove_symbols_and_diacritics(s: str, keep=""):     """     Replace any other m...

[View in documentation](english_normalizer.py_docs.md)

### `replace_character`

Occurrences: 2

Context: ...n' and some     manual mappings)     """      def replace_character(char):         if char in keep:             retur...

[View in documentation](english_normalizer.py_docs.md)

### `split_letters`

Occurrences: 4

Context: ...f __init__(self, remove_diacritics: bool = False, split_letters: bool = False):         self.clean = remove_symbo...

[View in documentation](english_normalizer.py_docs.md)

### `standardize_numbers`

Occurrences: 2

Context: ...           r"'m\b": " am",         }         self.standardize_numbers = EnglishNumberNormalizer()         self.standard...

[View in documentation](english_normalizer.py_docs.md)

### `standardize_spellings`

Occurrences: 2

Context: ..._numbers = EnglishNumberNormalizer()         self.standardize_spellings = EnglishSpellingNormalizer(english_spelling_mapp...

[View in documentation](english_normalizer.py_docs.md)

### `tens_ordinal`

Occurrences: 2

Context: ...or name, value in self.tens.items()}         self.tens_ordinal = {name.replace("y", "ieth"): (value, "th") for n...

[View in documentation](english_normalizer.py_docs.md)

### `tens_plural`

Occurrences: 2

Context: ...             "ninety": 90,         }         self.tens_plural = {name.replace("y", "ies"): (value, "s") for nam...

[View in documentation](english_normalizer.py_docs.md)

### `tens_suffixed`

Occurrences: 4

Context: ...or name, value in self.tens.items()}         self.tens_suffixed = {**self.tens_plural, **self.tens_ordinal}      ...

[View in documentation](english_normalizer.py_docs.md)

### `to_fraction`

Occurrences: 4

Context: ...r, int]] = None         skip = False          def to_fraction(s: str):             try:                 return ...

[View in documentation](english_normalizer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...actions import Fraction from re import Match from typing import Optional, Union  import regex   # non-ASCI...

[View in documentation](english_normalizer.py_docs.md)

### `unicodedata`

Occurrences: 6

Context: ... limitations under the License.  import re import unicodedata from collections.abc import Iterator from fractio...

[View in documentation](english_normalizer.py_docs.md)

