# Keywords: number_normalizer.py

**File**: `src/transformers/models/speecht5/number_normalizer.py`
**Keywords extracted**: 18

---

## Keyword Index

### `EnglishNumberNormalizer`

Occurrences: 1

Context: ...malizer class for SpeechT5."""  import re   class EnglishNumberNormalizer:     def __init__(self):         self.ones = ["",...

[View in documentation](number_normalizer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... The Fairseq Authors, Microsoft Research, and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](number_normalizer.py_docs.md)

### `__call__`

Occurrences: 1

Context: ..._decimal}{percent_suffix}"             )      def __call__(self, text):         """         Convert numbers ...

[View in documentation](number_normalizer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...mport re   class EnglishNumberNormalizer:     def __init__(self):         self.ones = ["", "one", "two", "th...

[View in documentation](number_normalizer.py_docs.md)

### `convert`

Occurrences: 2

Context: ...        return " ".join(reversed(parts))      def convert(self, number):         """         Converts an in...

[View in documentation](number_normalizer.py_docs.md)

### `converted_text`

Occurrences: 4

Context: ...x to find and replace numbers in the text         converted_text = re.sub(pattern, lambda match: self.convert(matc...

[View in documentation](number_normalizer.py_docs.md)

### `currency_symbol`

Occurrences: 7

Context: ...     # Extract currency symbol if present         currency_symbol = ""         for symbol, name in self.currency_sy...

[View in documentation](number_normalizer.py_docs.md)

### `currency_symbols`

Occurrences: 2

Context: ...wiki/Template:Most_traded_currencies         self.currency_symbols = {             "$": " dollars",             "€":...

[View in documentation](number_normalizer.py_docs.md)

### `decimal_part`

Occurrences: 7

Context: ...      if "." in number:             integer_part, decimal_part = number.split(".")         else:             int...

[View in documentation](number_normalizer.py_docs.md)

### `integer_part`

Occurrences: 24

Context: ...        """         if "." in number:             integer_part, decimal_part = number.split(".")         else:  ...

[View in documentation](number_normalizer.py_docs.md)

### `minus_prefix`

Occurrences: 8

Context: ...tract 'minus' prefix for negative numbers         minus_prefix = ""         if integer_part.startswith("-"):    ...

[View in documentation](number_normalizer.py_docs.md)

### `ones_digit`

Occurrences: 3

Context: ...= self.tens[tens_units // 10]                     ones_digit = self.ones[tens_units % 10]                     ...

[View in documentation](number_normalizer.py_docs.md)

### `percent_suffix`

Occurrences: 6

Context: ...eger_part = integer_part[len("minus") :]          percent_suffix = ""         if "%" in integer_part or "%" in dec...

[View in documentation](number_normalizer.py_docs.md)

### `spell_number`

Occurrences: 3

Context: ...      "₫": " vietnamese Đồng",         }      def spell_number(self, num):         if num == 0:             retu...

[View in documentation](number_normalizer.py_docs.md)

### `spelled_decimal`

Occurrences: 3

Context: ..._suffix}"             )         else:             spelled_decimal = " ".join([self.spell_number(int(digit)) for dig...

[View in documentation](number_normalizer.py_docs.md)

### `spelled_integer`

Occurrences: 5

Context: ... unit                 parts.append(part)          spelled_integer = " ".join(parts)          # Format the spelt-out...

[View in documentation](number_normalizer.py_docs.md)

### `tens_digit`

Occurrences: 4

Context: ...s - 10]                 else:                     tens_digit = self.tens[tens_units // 10]                    ...

[View in documentation](number_normalizer.py_docs.md)

### `tens_units`

Occurrences: 7

Context: ...     hundreds = num % 1000 // 100                 tens_units = num % 100                  if hundreds > 0:    ...

[View in documentation](number_normalizer.py_docs.md)

