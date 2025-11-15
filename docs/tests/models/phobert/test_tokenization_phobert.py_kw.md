# Keywords: test_tokenization_phobert.py

**File**: `tests/models/phobert/test_tokenization_phobert.py`
**Keywords extracted**: 32

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 Salesforce and HuggingFace Inc. team. # Licensed under the Apache License, V...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `PhobertTokenizationTest`

Occurrences: 1

Context: ...zation_common import TokenizerTesterMixin   class PhobertTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `PhobertTokenizer`

Occurrences: 4

Context: ...rt.tokenization_phobert import VOCAB_FILES_NAMES, PhobertTokenizer  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `Sennrich`

Occurrences: 1

Context: ...     super().setUpClass()          # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rtTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "vinai/phobert-base"  ...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...okenizer  from ...test_tokenization_common import TokenizerTesterMixin   class PhobertTokenizationTest(TokenizerTesterMi...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...ormers.models.phobert.tokenization_phobert import VOCAB_FILES_NAMES, PhobertTokenizer  from ...test_tokenization_comm...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...p)         text = "Tôi là VinAI Research"         bpe_tokens = "T@@ ô@@ i l@@ à V@@ i@@ n@@ A@@ I R@@ e@@ s@@ ...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ..., 3, 3, 3]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens) ...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...or cls.tmpdirname         return PhobertTokenizer.from_pretrained(pretrained_name, **kwargs)      def get_input_out...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "vinai/phobert-base"     tokenizer_class = Phob...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "Tôi là Vi...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...rite("\n".join(merges))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ..._tokens = tokens + [tokenizer.unk_token]          input_bpe_tokens = [4, 3, 5, 3, 3, 3, 3, 3, 3, 6, 7, 9, 3, 9, 3, 3...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "Tôi là VinAI Research"         output_text = "...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + [tokenizer.unk_token]          input_b...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...     input_text = "Tôi là VinAI Research"         output_text = "T<unk> i <unk> <unk> <unk> <unk> <unk> <unk> I...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...es))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()          # Ada...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `special_tokens_map`

Occurrences: 3

Context: ...merges = ["#version: 0.2", "l à</w>"]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file ...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = PhobertTokenizer(self....

[View in documentation](test_tokenization_phobert.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...-base"     tokenizer_class = PhobertTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...port VOCAB_FILES_NAMES, PhobertTokenizer  from ...test_tokenization_common import TokenizerTesterMixin   class PhobertTokeni...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `tokenization_phobert`

Occurrences: 1

Context: ...import unittest  from transformers.models.phobert.tokenization_phobert import VOCAB_FILES_NAMES, PhobertTokenizer  from ...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...    from_pretrained_id = "vinai/phobert-base"     tokenizer_class = PhobertTokenizer     test_rust_tokenizer = Fals...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `transformers.models.phobert.tokenization_phobert`

Occurrences: 1

Context: ...er the License.   import os import unittest  from transformers.models.phobert.tokenization_phobert import VOCAB_FILES_NAMES, PhobertTokenizer  from ...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...limitations under the License.   import os import unittest  from transformers.models.phobert.tokenization_ph...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ...2", "l à</w>"]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ..._tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_phobert.py_docs.md)

### `vocab_tokens`

Occurrences: 3

Context: ...ab = ["T@@", "i", "I", "R@@", "r", "e@@"]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_phobert.py_docs.md)

