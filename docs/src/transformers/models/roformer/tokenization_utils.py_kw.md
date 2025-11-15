# Keywords: tokenization_utils.py

**File**: `src/transformers/models/roformer/tokenization_utils.py`
**Keywords extracted**: 20

---

## Keyword Index

### `BertNormalizer`

Occurrences: 1

Context: ...ab = vocab         self.normalizers = normalizers.BertNormalizer(             clean_text=False,             handle...

[View in documentation](tokenization_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](tokenization_utils.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...    try:             import rjieba         except ImportError:             raise ImportError(                 "...

[View in documentation](tokenization_utils.py_docs.md)

### `JiebaPreTokenizer`

Occurrences: 1

Context: ...edString, PreTokenizedString, normalizers   class JiebaPreTokenizer:     def __init__(self, vocab) -> None:         s...

[View in documentation](tokenization_utils.py_docs.md)

### `NormalizedString`

Occurrences: 5

Context: ...on utils for RoFormer."""  from tokenizers import NormalizedString, PreTokenizedString, normalizers   class JiebaPre...

[View in documentation](tokenization_utils.py_docs.md)

### `PreTokenizedString`

Occurrences: 2

Context: ...mer."""  from tokenizers import NormalizedString, PreTokenizedString, normalizers   class JiebaPreTokenizer:     def _...

[View in documentation](tokenization_utils.py_docs.md)

### `RoFormer`

Occurrences: 1

Context: ...ions under the License. """Tokenization utils for RoFormer."""  from tokenizers import NormalizedString, Pre...

[View in documentation](tokenization_utils.py_docs.md)

### `RoFormerTokenizer`

Occurrences: 1

Context: ...               "You need to install rjieba to use RoFormerTokenizer. "                 "See https://pypi.org/project/...

[View in documentation](tokenization_utils.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...g, normalizers   class JiebaPreTokenizer:     def __init__(self, vocab) -> None:         self.vocab = vocab ...

[View in documentation](tokenization_utils.py_docs.md)

### `clean_text`

Occurrences: 1

Context: ...alizers = normalizers.BertNormalizer(             clean_text=False,             handle_chinese_chars=True,    ...

[View in documentation](tokenization_utils.py_docs.md)

### `handle_chinese_chars`

Occurrences: 1

Context: ...alizer(             clean_text=False,             handle_chinese_chars=True,             strip_accents=False,           ...

[View in documentation](tokenization_utils.py_docs.md)

### `jieba_split`

Occurrences: 2

Context: ...           )         self.jieba = rjieba      def jieba_split(self, i: int, normalized_string: NormalizedString...

[View in documentation](tokenization_utils.py_docs.md)

### `normalize_str`

Occurrences: 2

Context: ...se:                 token_list = self.normalizers.normalize_str(token).split()                 for token in token...

[View in documentation](tokenization_utils.py_docs.md)

### `normalized_string`

Occurrences: 6

Context: ...jieba = rjieba      def jieba_split(self, i: int, normalized_string: NormalizedString) -> list[NormalizedString]:    ...

[View in documentation](tokenization_utils.py_docs.md)

### `pre_tokenize`

Occurrences: 1

Context: ...zedString(token))          return splits      def pre_tokenize(self, pretok: PreTokenizedString):         pretok...

[View in documentation](tokenization_utils.py_docs.md)

### `rjieba`

Occurrences: 4

Context: ...=False,         )         try:             import rjieba         except ImportError:             raise Imp...

[View in documentation](tokenization_utils.py_docs.md)

### `strip_accents`

Occurrences: 1

Context: ...           handle_chinese_chars=True,             strip_accents=False,             lowercase=False,         )    ...

[View in documentation](tokenization_utils.py_docs.md)

### `test_alignment_methods`

Occurrences: 2

Context: ...code slice normalized_string is too slow (6s) but test_alignment_methods can pass         for token, start, end in self.ji...

[View in documentation](tokenization_utils.py_docs.md)

### `token_list`

Occurrences: 4

Context: ...ing[start:end])             else:                 token_list = self.normalizers.normalize_str(token).split()  ...

[View in documentation](tokenization_utils.py_docs.md)

### `tokenizers`

Occurrences: 1

Context: ...nse. """Tokenization utils for RoFormer."""  from tokenizers import NormalizedString, PreTokenizedString, norm...

[View in documentation](tokenization_utils.py_docs.md)

