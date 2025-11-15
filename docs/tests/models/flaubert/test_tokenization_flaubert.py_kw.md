# Keywords: test_tokenization_flaubert.py

**File**: `tests/models/flaubert/test_tokenization_flaubert.py`
**Keywords extracted**: 41

---

## Keyword Index

### `FlaubertTokenizationTest`

Occurrences: 1

Context: ...zation_common import TokenizerTesterMixin   class FlaubertTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `FlaubertTokenizer`

Occurrences: 3

Context: ...port os import unittest  from transformers import FlaubertTokenizer from transformers.models.flaubert.tokenization_fl...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `Sennrich`

Occurrences: 1

Context: ...     super().setUpClass()          # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rtTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "flaubert/flaubert_bas...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ort slow  from ...test_tokenization_common import TokenizerTesterMixin   class FlaubertTokenizationTest(TokenizerTesterM...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...mers.models.flaubert.tokenization_flaubert import VOCAB_FILES_NAMES from transformers.testing_utils import slow  from...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...     text = tokenizer.encode("sequence builders", add_special_tokens=False)         text_2 = tokenizer.encode("multi-s...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ..._tokenizer()         text = "lower newer"         bpe_tokens = ["l", "o", "w", "er</w>", "new", "er</w>"]     ...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...kens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...7, 18, 24]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      @slow     #...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `encoded_sentence`

Occurrences: 4

Context: ...quence build", add_special_tokens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `flaubert_base_cased`

Occurrences: 2

Context: ...est.TestCase):     from_pretrained_id = "flaubert/flaubert_base_cased"     tokenizer_class = FlaubertTokenizer     test...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ders(self):         tokenizer = FlaubertTokenizer.from_pretrained("flaubert/flaubert_base_cased")          text = t...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "flaubert/flaubert_base_cased"     tokenizer_cl...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...st_full_tokenizer(self):         tokenizer = self.get_tokenizer()         text = "lower newer"         bpe_tokens...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ...t_tokens = tokens + [tokenizer.unk_token]         input_bpe_tokens = [0, 1, 2, 18, 17, 18, 24]         self.assertLi...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + [tokenizer.unk_token]         input_bp...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `json`

Occurrences: 2

Context: ...ting suite for the FlauBERT tokenizer."""  import json import os import unittest  from transformers impo...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `merges_file`

Occurrences: 3

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()          # Ada...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `slow`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import slow  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `test_full_tokenizer`

Occurrences: 2

Context: ...els.xlm.test_tokenization_xlm.XLMTokenizationTest.test_full_tokenizer     def test_full_tokenizer(self):         tokeni...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...ased"     tokenizer_class = FlaubertTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `test_sequence_builders`

Occurrences: 2

Context: ...els.xlm.test_tokenization_xlm.XLMTokenizationTest.test_sequence_builders     def test_sequence_builders(self):         tok...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...m transformers.testing_utils import slow  from ...test_tokenization_common import TokenizerTesterMixin   class FlaubertToken...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `test_tokenization_xlm`

Occurrences: 2

Context: ...      # Copied from transformers.tests.models.xlm.test_tokenization_xlm.XLMTokenizationTest.test_full_tokenizer     def t...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...aubert import VOCAB_FILES_NAMES from transformers.testing_utils import slow  from ...test_tokenization_common imp...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `tokenization_flaubert`

Occurrences: 1

Context: ...aubertTokenizer from transformers.models.flaubert.tokenization_flaubert import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...retrained_id = "flaubert/flaubert_base_cased"     tokenizer_class = FlaubertTokenizer     test_rust_tokenizer = Fal...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...."""  import json import os import unittest  from transformers import FlaubertTokenizer from transformers.models...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `transformers.models.flaubert.tokenization_flaubert`

Occurrences: 1

Context: ...  from transformers import FlaubertTokenizer from transformers.models.flaubert.tokenization_flaubert import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...kenization_flaubert import VOCAB_FILES_NAMES from transformers.testing_utils import slow  from ...test_tokenization_common imp...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `transformers.tests.models.xlm.test_tokenization_xlm.XLMTokenizationTest.test_full_tokenizer`

Occurrences: 1

Context: ...   fp.write("\n".join(merges))      # Copied from transformers.tests.models.xlm.test_tokenization_xlm.XLMTokenizationTest.test_full_tokenizer     def test_full_tokenizer(self):         tokeni...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `transformers.tests.models.xlm.test_tokenization_xlm.XLMTokenizationTest.test_sequence_builders`

Occurrences: 1

Context: ...), input_bpe_tokens)      @slow     # Copied from transformers.tests.models.xlm.test_tokenization_xlm.XLMTokenizationTest.test_sequence_builders     def test_sequence_builders(self):         tok...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...uBERT tokenizer."""  import json import os import unittest  from transformers import FlaubertTokenizer from ...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...kens)          input_tokens = tokens + [tokenizer.unk_token]         input_bpe_tokens = [0, 1, 2, 18, 17, 18,...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...300", "ne w 301", "e r</w> 302", ""]          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_flaubert.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: .../w>", "wider</w>", "<unk>"]  # fmt: skip          vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_flaubert.py_docs.md)

