# Keywords: test_tokenization_bertweet.py

**File**: `tests/models/bertweet/test_tokenization_bertweet.py`
**Keywords extracted**: 32

---

## Keyword Index

### `BertweetTokenizationTest`

Occurrences: 1

Context: ...zation_common import TokenizerTesterMixin   class BertweetTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `BertweetTokenizer`

Occurrences: 4

Context: ...t.tokenization_bertweet import VOCAB_FILES_NAMES, BertweetTokenizer  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 Salesforce and HuggingFace Inc. team. # Licensed under the Apache License, V...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `Sennrich`

Occurrences: 1

Context: ...     super().setUpClass()          # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...etTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "vinai/bertweet-base" ...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...okenizer  from ...test_tokenization_common import TokenizerTesterMixin   class BertweetTokenizationTest(TokenizerTesterM...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...mers.models.bertweet.tokenization_bertweet import VOCAB_FILES_NAMES, BertweetTokenizer  from ...test_tokenization_com...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...map)         text = "I am VinAI Research"         bpe_tokens = "I a@@ m V@@ i@@ n@@ A@@ I R@@ e@@ s@@ e@@ a@@ ...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ..., 3, 3, 3]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens) ...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...r cls.tmpdirname         return BertweetTokenizer.from_pretrained(pretrained_name, **kwargs)      def get_input_out...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "vinai/bertweet-base"     tokenizer_class = Ber...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "I am VinA...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...rite("\n".join(merges))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ..._tokens = tokens + [tokenizer.unk_token]          input_bpe_tokens = [4, 3, 5, 6, 3, 3, 3, 4, 7, 9, 3, 9, 3, 3, 3, 3...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "I am VinAI Research"         output_text = "I ...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + [tokenizer.unk_token]          input_b...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...       input_text = "I am VinAI Research"         output_text = "I <unk> m V<unk> <unk> <unk> I Re<unk> e<unk> ...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...es))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()          # Ada...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `special_tokens_map`

Occurrences: 3

Context: ...merges = ["#version: 0.2", "a m</w>"]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file ...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = BertweetTokenizer(self...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...base"     tokenizer_class = BertweetTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ort VOCAB_FILES_NAMES, BertweetTokenizer  from ...test_tokenization_common import TokenizerTesterMixin   class BertweetToken...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `tokenization_bertweet`

Occurrences: 1

Context: ...mport unittest  from transformers.models.bertweet.tokenization_bertweet import VOCAB_FILES_NAMES, BertweetTokenizer  from...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...   from_pretrained_id = "vinai/bertweet-base"     tokenizer_class = BertweetTokenizer     test_rust_tokenizer = Fal...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `transformers.models.bertweet.tokenization_bertweet`

Occurrences: 1

Context: ...er the License.   import os import unittest  from transformers.models.bertweet.tokenization_bertweet import VOCAB_FILES_NAMES, BertweetTokenizer  from...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...limitations under the License.   import os import unittest  from transformers.models.bertweet.tokenization_b...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ...2", "a m</w>"]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ..._tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_bertweet.py_docs.md)

### `vocab_tokens`

Occurrences: 3

Context: ...ab = ["I", "m", "V@@", "R@@", "r", "e@@"]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_bertweet.py_docs.md)

