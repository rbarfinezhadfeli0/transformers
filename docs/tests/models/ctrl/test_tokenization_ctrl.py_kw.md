# Keywords: test_tokenization_ctrl.py

**File**: `tests/models/ctrl/test_tokenization_ctrl.py`
**Keywords extracted**: 32

---

## Keyword Index

### `CTRLTokenizationTest`

Occurrences: 1

Context: ...zation_common import TokenizerTesterMixin   class CTRLTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 Salesforce and HuggingFace Inc. team. # Licensed under the Apache License, V...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `Sennrich`

Occurrences: 1

Context: ...     super().setUpClass()          # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...RLTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "Salesforce/ctrl"     ...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...okenizer  from ...test_tokenization_common import TokenizerTesterMixin   class CTRLTokenizationTest(TokenizerTesterMixin...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...transformers.models.ctrl.tokenization_ctrl import VOCAB_FILES_NAMES, CTRLTokenizer  from ...test_tokenization_common ...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...         text = "adapt react readapt apt"         bpe_tokens = "adapt re@@ a@@ c@@ t re@@ adapt apt".split()  ...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ..., 0, 3, 6]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens) ...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...me or cls.tmpdirname         return CTRLTokenizer.from_pretrained(pretrained_name, **kwargs)      def get_input_out...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "Salesforce/ctrl"     tokenizer_class = CTRLTok...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "adapt rea...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...rite("\n".join(merges))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ..._tokens = tokens + [tokenizer.unk_token]          input_bpe_tokens = [0, 1, 2, 4, 5, 1, 0, 3, 6]         self.assert...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "adapt react readapt apt"         output_text =...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + [tokenizer.unk_token]          input_b...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `json`

Occurrences: 2

Context: ...ons and # limitations under the License.   import json import os import unittest  from transformers.mode...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...   input_text = "adapt react readapt apt"         output_text = "adapt react readapt apt"         return input_...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...es))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...   test_seq2seq = False      @classmethod     def setUpClass(cls):         super().setUpClass()          # Ada...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `special_tokens_map`

Occurrences: 3

Context: .../w>", "r e", "a d", "ad apt</w>", ""]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file ...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = CTRLTokenizer(self.voc...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...rce/ctrl"     tokenizer_class = CTRLTokenizer     test_rust_tokenizer = False     test_seq2seq = False      @classmetho...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ... import VOCAB_FILES_NAMES, CTRLTokenizer  from ...test_tokenization_common import TokenizerTesterMixin   class CTRLTokenizat...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `tokenization_ctrl`

Occurrences: 1

Context: ...os import unittest  from transformers.models.ctrl.tokenization_ctrl import VOCAB_FILES_NAMES, CTRLTokenizer  from ......

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...):     from_pretrained_id = "Salesforce/ctrl"     tokenizer_class = CTRLTokenizer     test_rust_tokenizer = False  ...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `transformers.models.ctrl.tokenization_ctrl`

Occurrences: 1

Context: ...se.   import json import os import unittest  from transformers.models.ctrl.tokenization_ctrl import VOCAB_FILES_NAMES, CTRLTokenizer  from ......

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...under the License.   import json import os import unittest  from transformers.models.ctrl.tokenization_ctrl ...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ... apt</w>", ""]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ..._tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_ctrl.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...re@@", "a@@", "apt", "c@@", "t", "<unk>"]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_ctrl.py_docs.md)

