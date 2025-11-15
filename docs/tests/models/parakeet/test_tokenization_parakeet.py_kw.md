# Keywords: test_tokenization_parakeet.py

**File**: `tests/models/parakeet/test_tokenization_parakeet.py`
**Keywords extracted**: 25

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `ParakeetTokenizationTest`

Occurrences: 1

Context: ...zation_common import TokenizerTesterMixin   class ParakeetTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     slo...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `ParakeetTokenizerFast`

Occurrences: 7

Context: ...nittest  from transformers.models.parakeet import ParakeetTokenizerFast  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...etTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     slow_tokenizer_class = None     rust_tokeni...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...izerFast  from ...test_tokenization_common import TokenizerTesterMixin   class ParakeetTokenizationTest(TokenizerTesterM...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...asing. Yet, ParakeetTokenizerFast does not have a do_lower_case attribute.         This result in the test failin...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...Class()         tokenizer = ParakeetTokenizerFast.from_pretrained("nvidia/parakeet-ctc-1.1b")         tokenizer.sav...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...enizer = False     test_rust_tokenizer = True     from_pretrained_id = "nvidia/parakeet-ctc-1.1b"      @classmethod   ...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `nmt_nfkc_cf`

Occurrences: 1

Context: ... Precompiled normalization from sentencepiece is `nmt_nfkc_cf` that includes lowercasing. Yet, ParakeetTokenize...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...st.TestCase):     slow_tokenizer_class = None     rust_tokenizer_class = ParakeetTokenizerFast     tokenizer_class = Par...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ned("nvidia/parakeet-ctc-1.1b")         tokenizer.save_pretrained(cls.tmpdirname)      @unittest.skip(         reas...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `sentencepiece`

Occurrences: 1

Context: ...       """         Precompiled normalization from sentencepiece is `nmt_nfkc_cf` that includes lowercasing. Yet, ...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...idia/parakeet-ctc-1.1b"      @classmethod     def setUpClass(cls):         super().setUpClass()         tokeni...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     slow_tokenizer_class = None     rust_tokenizer_class = ParakeetTokeniz...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `test_added_tokens_do_lower_case`

Occurrences: 1

Context: ...ails in the test docstring itself."     )     def test_added_tokens_do_lower_case(self):         """         Precompiled normalizat...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `test_encode_decode_with_spaces`

Occurrences: 1

Context: ... tokenizer. Parakeet does not have one!")     def test_encode_decode_with_spaces(self):         return      @unittest.skip(reason=...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...TokenizerFast     test_slow_tokenizer = False     test_rust_tokenizer = True     from_pretrained_id = "nvidia/parakeet-...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `test_rust_tokenizer_signature`

Occurrences: 1

Context: ...t have tokenizer_file in its signature.")     def test_rust_tokenizer_signature(self):         pass ...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...t     tokenizer_class = ParakeetTokenizerFast     test_slow_tokenizer = False     test_rust_tokenizer = True     from_p...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ls.parakeet import ParakeetTokenizerFast  from ...test_tokenization_common import TokenizerTesterMixin   class ParakeetToken...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ... rust_tokenizer_class = ParakeetTokenizerFast     tokenizer_class = ParakeetTokenizerFast     test_slow_tokenizer =...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `tokenizer_file`

Occurrences: 1

Context: ...t.skip(reason="ParakeetTokenizerFast doesn't have tokenizer_file in its signature.")     def test_rust_tokenizer_s...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `transformers.models.parakeet`

Occurrences: 1

Context: ... ParakeetCTC tokenizer."""  import unittest  from transformers.models.parakeet import ParakeetTokenizerFast  from ...test_tokeni...

[View in documentation](test_tokenization_parakeet.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...g suite for the ParakeetCTC tokenizer."""  import unittest  from transformers.models.parakeet import Parakee...

[View in documentation](test_tokenization_parakeet.py_docs.md)

