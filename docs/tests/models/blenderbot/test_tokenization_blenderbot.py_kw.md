# Keywords: test_tokenization_blenderbot.py

**File**: `tests/models/blenderbot/test_tokenization_blenderbot.py`
**Keywords extracted**: 23

---

## Keyword Index

### `Blenderbot3BTokenizerTests`

Occurrences: 1

Context: ...nderbotTokenizer, BlenderbotTokenizerFast   class Blenderbot3BTokenizerTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `BlenderbotSmallTokenizer`

Occurrences: 1

Context: ...Blenderbot Tokenizers, including common tests for BlenderbotSmallTokenizer."""  import unittest from functools import cached...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `BlenderbotTokenizer`

Occurrences: 2

Context: ... import cached_property  from transformers import BlenderbotTokenizer, BlenderbotTokenizerFast   class Blenderbot3BToke...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `BlenderbotTokenizerFast`

Occurrences: 2

Context: ...ty  from transformers import BlenderbotTokenizer, BlenderbotTokenizerFast   class Blenderbot3BTokenizerTests(unittest.TestC...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python3 # Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rFast   class Blenderbot3BTokenizerTests(unittest.TestCase):     @cached_property     def tokenizer_3b(self)...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `add_prefix_space`

Occurrences: 2

Context: ...as_parlai(self):         assert self.tokenizer_3b.add_prefix_space         assert self.tokenizer_3b([" Sam", "Sam"])...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...ncation=False)["input_ids"]         decoded = tok.batch_decode(encoded, skip_special_tokens=True, clean_up_token...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...enizer."""  import unittest from functools import cached_property  from transformers import BlenderbotTokenizer, Bl...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 2

Context: ...k.batch_decode(encoded, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         assert src_text == decoded     ...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...izer_3b(self):         return BlenderbotTokenizer.from_pretrained("facebook/blenderbot-3B")      @cached_property  ...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `functools`

Occurrences: 1

Context: ...lenderbotSmallTokenizer."""  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...tok([src_text], padding=False, truncation=False)["input_ids"]         decoded = tok.batch_decode(encoded, ski...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `rust_tokenizer_3b`

Occurrences: 4

Context: ...ook/blenderbot-3B")      @cached_property     def rust_tokenizer_3b(self):         return BlenderbotTokenizerFast.fro...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...ids"]         decoded = tok.batch_decode(encoded, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `src_text`

Occurrences: 6

Context: ...le(self):         tok = self.tokenizer_3b         src_text = " I am a small frog."         encoded = tok([sr...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `test_3B_tokenization_same_as_parlai`

Occurrences: 1

Context: ...e)[0]         assert src_text == decoded      def test_3B_tokenization_same_as_parlai(self):         assert self.tokenizer_3b.add_prefi...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `test_3B_tokenization_same_as_parlai_rust_tokenizer`

Occurrences: 1

Context: ...m"]).input_ids == [[5502, 2], [5502, 2]]      def test_3B_tokenization_same_as_parlai_rust_tokenizer(self):         assert self.rust_tokenizer_3b.add_...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `test_encode_decode_cycle`

Occurrences: 1

Context: ...rom_pretrained("facebook/blenderbot-3B")      def test_encode_decode_cycle(self):         tok = self.tokenizer_3b         sr...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `test_encode_decode_cycle_rust_tokenizer`

Occurrences: 1

Context: ...e)[0]         assert src_text == decoded      def test_encode_decode_cycle_rust_tokenizer(self):         tok = self.rust_tokenizer_3b      ...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `tokenizer_3b`

Occurrences: 4

Context: ...(unittest.TestCase):     @cached_property     def tokenizer_3b(self):         return BlenderbotTokenizer.from_pr...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ttest from functools import cached_property  from transformers import BlenderbotTokenizer, BlenderbotTokenizerFa...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...on tests for BlenderbotSmallTokenizer."""  import unittest from functools import cached_property  from trans...

[View in documentation](test_tokenization_blenderbot.py_docs.md)

