# Keywords: test_tokenization_blenderbot_small.py

**File**: `tests/models/blenderbot_small/test_tokenization_blenderbot_small.py`
**Keywords extracted**: 43

---

## Keyword Index

### `BlenderbotSmallTokenizer`

Occurrences: 6

Context: ...nderbot_small import (     VOCAB_FILES_NAMES,     BlenderbotSmallTokenizer, )  from ...test_tokenization_common import Token...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `BlenderbotSmallTokenizerTest`

Occurrences: 1

Context: ...zation_common import TokenizerTesterMixin   class BlenderbotSmallTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python3 # Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...SmallTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/blenderbot_s...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...nizer, )  from ...test_tokenization_common import TokenizerTesterMixin   class BlenderbotSmallTokenizerTest(TokenizerTes...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ncation=False)["input_ids"]         decoded = tok.batch_decode(encoded, skip_special_tokens=True, clean_up_token...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `blenderbot_small`

Occurrences: 2

Context: ...port os import unittest  from transformers.models.blenderbot_small.tokenization_blenderbot_small import (     VOCAB_...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...ls.special_tokens_map = {"unk_token": "__unk__", "bos_token": "__start__", "eos_token": "__end__"}          c...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...kens_map)         text = "adapt act apte"         bpe_tokens = ["adapt", "act", "ap@@", "te"]         tokens =...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...k.batch_decode(encoded, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         assert src_text != decoded  # I...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ..., 3, 4, 5]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      def test_sp...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `encoded_dot`

Occurrences: 2

Context: ...     encoded = tok(src_text)["input_ids"]         encoded_dot = tok(src_text_dot)["input_ids"]          assert ...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...unk_token": "__unk__", "bos_token": "__start__", "eos_token": "__end__"}          cls.vocab_file = os.path.jo...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...mpdirname         return BlenderbotSmallTokenizer.from_pretrained(pretrained_name, **kwargs)      def get_input_out...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/blenderbot_small-90M"     tokenizer_c...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "adapt act...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...rite("\n".join(merges))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ..._token] + tokens + [tokenizer.eos_token]          input_bpe_tokens = [0, 1, 2, 3, 4, 5]         self.assertListEqual...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...cebook/blenderbot-90M")         assert tok("sam").input_ids == [1384]         src_text = "I am a small frog."...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "adapt act apte"         output_text = "adapt a...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = [tokenizer.bos_token] + tokens + [tokenizer.eos...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `json`

Occurrences: 2

Context: ...ts for the Blenderbot small tokenizer."""  import json import os import unittest  from transformers.mode...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...r):         input_text = "adapt act apte"         output_text = "adapt act apte"         return input_text, out...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...es))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ids"]         decoded = tok.batch_decode(encoded, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `special_tokens_map`

Occurrences: 3

Context: ... "ad apt</w>", "a c", "ac t</w>", ""]         cls.special_tokens_map = {"unk_token": "__unk__", "bos_token": "__start_...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `src_text`

Occurrences: 5

Context: ...    assert tok("sam").input_ids == [1384]         src_text = "I am a small frog."         encoded = tok([src...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `src_text_dot`

Occurrences: 2

Context: ...         src_text = "I am a small frog ."         src_text_dot = "."         encoded = tok(src_text)["input_ids"...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `test_empty_word_small_tok`

Occurrences: 1

Context: ... assert decoded == "i am a small frog ."      def test_empty_word_small_tok(self):         tok = BlenderbotSmallTokenizer.fro...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `test_full_blenderbot_small_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_blenderbot_small_tokenizer(self):         tokenizer = BlenderbotSmallTokeniz...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...   tokenizer_class = BlenderbotSmallTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `test_special_tokens_small_tok`

Occurrences: 1

Context: ..._to_ids(input_tokens), input_bpe_tokens)      def test_special_tokens_small_tok(self):         tok = BlenderbotSmallTokenizer.fro...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...S_NAMES,     BlenderbotSmallTokenizer, )  from ...test_tokenization_common import TokenizerTesterMixin   class BlenderbotSma...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `tokenization_blenderbot_small`

Occurrences: 1

Context: ...ittest  from transformers.models.blenderbot_small.tokenization_blenderbot_small import (     VOCAB_FILES_NAMES,     BlenderbotSma...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...etrained_id = "facebook/blenderbot_small-90M"     tokenizer_class = BlenderbotSmallTokenizer     test_rust_tokenize...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `transformers.models.blenderbot_small.tokenization_blenderbot_small`

Occurrences: 1

Context: ...."""  import json import os import unittest  from transformers.models.blenderbot_small.tokenization_blenderbot_small import (     VOCAB_FILES_NAMES,     BlenderbotSma...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...small tokenizer."""  import json import os import unittest  from transformers.models.blenderbot_small.tokeni...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...ac t</w>", ""]         cls.special_tokens_map = {"unk_token": "__unk__", "bos_token": "__start__", "eos_token...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ..."__start__", "eos_token": "__end__"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...act", "ap@@", "te", "__end__", "__unk__"]         vocab_tokens = dict(zip(vocab, range(len(vocab))))          me...

[View in documentation](test_tokenization_blenderbot_small.py_docs.md)

