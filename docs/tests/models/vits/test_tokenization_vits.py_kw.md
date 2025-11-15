# Keywords: test_tokenization_vits.py

**File**: `tests/models/vits/test_tokenization_vits.py`
**Keywords extracted**: 72

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_vits.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ... VitsTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/mms-tts-eng"...

[View in documentation](test_tokenization_vits.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ort slow  from ...test_tokenization_common import TokenizerTesterMixin   class VitsTokenizerTest(TokenizerTesterMixin, u...

[View in documentation](test_tokenization_vits.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...transformers.models.vits.tokenization_vits import VOCAB_FILES_NAMES from transformers.testing_utils import slow  from...

[View in documentation](test_tokenization_vits.py_docs.md)

### `VitsTokenizer`

Occurrences: 3

Context: ...empfile import unittest  from transformers import VitsTokenizer from transformers.models.vits.tokenization_vits i...

[View in documentation](test_tokenization_vits.py_docs.md)

### `VitsTokenizerTest`

Occurrences: 1

Context: ...zation_common import TokenizerTesterMixin   class VitsTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_vits.py_docs.md)

### `add_special_tokens`

Occurrences: 3

Context: ... los angeles"         ids = tokenizer.encode(txt, add_special_tokens=False)         return txt, ids      @unittest.ski...

[View in documentation](test_tokenization_vits.py_docs.md)

### `after_tokenizer`

Occurrences: 3

Context: ...izer.save_pretrained(tmpdirname)                  after_tokenizer = tokenizer.__class__.from_pretrained(tmpdirname)...

[View in documentation](test_tokenization_vits.py_docs.md)

### `after_tokens`

Occurrences: 2

Context: ...ass__.from_pretrained(tmpdirname)                 after_tokens = after_tokenizer.encode(sample_text, add_special...

[View in documentation](test_tokenization_vits.py_docs.md)

### `after_vocab`

Occurrences: 2

Context: ...e_text, add_special_tokens=False)                 after_vocab = after_tokenizer.get_vocab()                 sel...

[View in documentation](test_tokenization_vits.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ... 39, 39, 39, 39, 39],             ],             'attention_mask': [                 [1, 1, 1, 1, 1, 1, 1, 1, 1, 1...

[View in documentation](test_tokenization_vits.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...input_ids"]         decoded_sequences = tokenizer.batch_decode(encoded_ids)         self.assertEqual(normalized_...

[View in documentation](test_tokenization_vits.py_docs.md)

### `before_tokens`

Occurrences: 2

Context: ...ery happy, UNwant\u00e9d,running"                 before_tokens = tokenizer.encode(sample_text, add_special_token...

[View in documentation](test_tokenization_vits.py_docs.md)

### `before_vocab`

Occurrences: 2

Context: ...e_text, add_special_tokens=False)                 before_vocab = tokenizer.get_vocab()                 tokenizer...

[View in documentation](test_tokenization_vits.py_docs.md)

### `decoded_normalized_sequences`

Occurrences: 2

Context: ... = tokenizer(sequences, normalize=False)          decoded_normalized_sequences = [             tokenizer.decode(seq, skip_specia...

[View in documentation](test_tokenization_vits.py_docs.md)

### `decoded_sequences`

Occurrences: 4

Context: ...r(sequences, normalize=True)["input_ids"]         decoded_sequences = tokenizer.batch_decode(encoded_ids)         sel...

[View in documentation](test_tokenization_vits.py_docs.md)

### `decoded_unnormalized_sequences`

Occurrences: 2

Context: ...ded_normalized_ids["input_ids"]         ]         decoded_unnormalized_sequences = [             tokenizer.decode(seq, skip_specia...

[View in documentation](test_tokenization_vits.py_docs.md)

### `encoded_ids`

Occurrences: 2

Context: ...         normalized_sequences = ["viţs"]          encoded_ids = tokenizer(sequences, normalize=True)["input_ids...

[View in documentation](test_tokenization_vits.py_docs.md)

### `encoded_normalized_ids`

Occurrences: 2

Context: ...andle upper-case or certain punctuations          encoded_normalized_ids = tokenizer(sequences, normalize=True)         en...

[View in documentation](test_tokenization_vits.py_docs.md)

### `encoded_unnormalized_ids`

Occurrences: 2

Context: ...ds = tokenizer(sequences, normalize=True)         encoded_unnormalized_ids = tokenizer(sequences, normalize=False)          ...

[View in documentation](test_tokenization_vits.py_docs.md)

### `encoding_data`

Occurrences: 2

Context: ...e) for seq in encoding["input_ids"]]              encoding_data = encoding.data             self.assertDictEqual(...

[View in documentation](test_tokenization_vits.py_docs.md)

### `expected_encoding`

Occurrences: 2

Context: ...ing token",         ]          # fmt: off         expected_encoding = {             'input_ids': [                 [0...

[View in documentation](test_tokenization_vits.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...me or cls.tmpdirname         return VitsTokenizer.from_pretrained(pretrained_name, **kwargs)      def get_clean_seq...

[View in documentation](test_tokenization_vits.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/mms-tts-eng"     tokenizer_class = Vi...

[View in documentation](test_tokenization_vits.py_docs.md)

### `get_clean_sequence`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_clean_sequence(self, tokenizer, with_prefix_space=False, max_len...

[View in documentation](test_tokenization_vits.py_docs.md)

### `get_tokenizer`

Occurrences: 3

Context: ...s(vocab_tokens) + "\n")      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_vits.py_docs.md)

### `get_tokenizers`

Occurrences: 2

Context: ...are sure the test works         tokenizers = self.get_tokenizers()         for tokenizer in tokenizers:           ...

[View in documentation](test_tokenization_vits.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...s=False)                 before_vocab = tokenizer.get_vocab()                 tokenizer.save_pretrained(tmpdi...

[View in documentation](test_tokenization_vits.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...coded_ids = tokenizer(sequences, normalize=True)["input_ids"]         decoded_sequences = tokenizer.batch_dec...

[View in documentation](test_tokenization_vits.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...skip(reason="The VITS tokenizer does not support `is_split_into_words`")     def test_pretokenized_inputs(self):       ...

[View in documentation](test_tokenization_vits.py_docs.md)

### `json`

Occurrences: 2

Context: ...ense. """Tests for the VITS tokenizer."""  import json import os import shutil import tempfile import un...

[View in documentation](test_tokenization_vits.py_docs.md)

### `max_len`

Occurrences: 1

Context: ...d_load_tokenizer(self):         # safety check on max_len default value so we are sure the test works      ...

[View in documentation](test_tokenization_vits.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...equence(self, tokenizer, with_prefix_space=False, max_length=20, min_length=5):         txt = "beyonce lives i...

[View in documentation](test_tokenization_vits.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...okenizer, with_prefix_space=False, max_length=20, min_length=5):         txt = "beyonce lives in los angeles" ...

[View in documentation](test_tokenization_vits.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ..."):                 self.assertNotEqual(tokenizer.model_max_length, 42)          # Now let's start the test         ...

[View in documentation](test_tokenization_vits.py_docs.md)

### `normalized_sequences`

Occurrences: 6

Context: ...age = "ron"          sequences = ["vițs"]         normalized_sequences = ["viţs"]          encoded_ids = tokenizer(seque...

[View in documentation](test_tokenization_vits.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...b_tokens["X"]          cls.special_tokens_map = {"pad_token": "<pad>", "unk_token": "<unk>"}          cls.tmp...

[View in documentation](test_tokenization_vits.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...\n")      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_vits.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...enizer:             tokenizer_classes.append(self.rust_tokenizer_class)         for tokenizer_class in tokenizer_classes...

[View in documentation](test_tokenization_vits.py_docs.md)

### `sample_text`

Occurrences: 3

Context: ... tmpdirname = tempfile.mkdtemp()                  sample_text = " He is very happy, UNwant\u00e9d,running"     ...

[View in documentation](test_tokenization_vits.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...= tokenizer.get_vocab()                 tokenizer.save_pretrained(tmpdirname)                  after_tokenizer = to...

[View in documentation](test_tokenization_vits.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_vits.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... VITS tokenizer."""  import json import os import shutil import tempfile import unittest  from transformer...

[View in documentation](test_tokenization_vits.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...d_sequences = [             tokenizer.decode(seq, skip_special_tokens=False) for seq in encoded_normalized_ids["input_i...

[View in documentation](test_tokenization_vits.py_docs.md)

### `slow`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import slow  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_vits.py_docs.md)

### `special_tokens_map`

Occurrences: 2

Context: ...s["X"]         del vocab_tokens["X"]          cls.special_tokens_map = {"pad_token": "<pad>", "unk_token": "<unk>"}   ...

[View in documentation](test_tokenization_vits.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...r."""  import json import os import shutil import tempfile import unittest  from transformers import VitsTok...

[View in documentation](test_tokenization_vits.py_docs.md)

### `test_add_tokens_tokenizer`

Occurrences: 1

Context: ...s does not work with the VITS tokenizer")     def test_add_tokens_tokenizer(self):         pass      @unittest.skip(reason="A...

[View in documentation](test_tokenization_vits.py_docs.md)

### `test_encode_decode_with_spaces`

Occurrences: 1

Context: ...s does not work with the VITS tokenizer")     def test_encode_decode_with_spaces(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_tokenization_vits.py_docs.md)

### `test_normalization`

Occurrences: 1

Context: ...normalized_sequences, decoded_sequences)      def test_normalization(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_vits.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ... does not support `is_split_into_words`")     def test_pretokenized_inputs(self):         pass      def test_save_and_load_t...

[View in documentation](test_tokenization_vits.py_docs.md)

### `test_ron_normalization`

Occurrences: 1

Context: ...ional_special_tokens(self):         pass      def test_ron_normalization(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_vits.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 2

Context: ...-tts-eng"     tokenizer_class = VitsTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_vits.py_docs.md)

### `test_save_and_load_tokenizer`

Occurrences: 1

Context: ..._pretokenized_inputs(self):         pass      def test_save_and_load_tokenizer(self):         # safety check on max_len default ...

[View in documentation](test_tokenization_vits.py_docs.md)

### `test_special_tokens_initialization_with_non_empty_additional_special_tokens`

Occurrences: 1

Context: ...tokens does not work the VITS tokenizer")     def test_special_tokens_initialization_with_non_empty_additional_special_tokens(self):         pass      def test_ron_normalizati...

[View in documentation](test_tokenization_vits.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...m transformers.testing_utils import slow  from ...test_tokenization_common import TokenizerTesterMixin   class VitsTokenizer...

[View in documentation](test_tokenization_vits.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...ences, unnormalized_sequences)      @slow     def test_tokenizer_integration(self):         sequences = [             "BERT is...

[View in documentation](test_tokenization_vits.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_vits import VOCAB_FILES_NAMES from transformers.testing_utils import slow  from ...test_tokenization_common imp...

[View in documentation](test_tokenization_vits.py_docs.md)

### `tokenization_vits`

Occurrences: 1

Context: ...mport VitsTokenizer from transformers.models.vits.tokenization_vits import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_vits.py_docs.md)

### `tokenizer_class`

Occurrences: 4

Context: ...  from_pretrained_id = "facebook/mms-tts-eng"     tokenizer_class = VitsTokenizer     test_rust_tokenizer = False  ...

[View in documentation](test_tokenization_vits.py_docs.md)

### `tokenizer_classes`

Occurrences: 3

Context: ...            ]         }         # fmt: on         tokenizer_classes = [self.tokenizer_class]         if self.test_rus...

[View in documentation](test_tokenization_vits.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...port shutil import tempfile import unittest  from transformers import VitsTokenizer from transformers.models.vit...

[View in documentation](test_tokenization_vits.py_docs.md)

### `transformers.models.vits.tokenization_vits`

Occurrences: 1

Context: ...test  from transformers import VitsTokenizer from transformers.models.vits.tokenization_vits import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_vits.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...s.tokenization_vits import VOCAB_FILES_NAMES from transformers.testing_utils import slow  from ...test_tokenization_common imp...

[View in documentation](test_tokenization_vits.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...on import os import shutil import tempfile import unittest  from transformers import VitsTokenizer from tran...

[View in documentation](test_tokenization_vits.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ... cls.special_tokens_map = {"pad_token": "<pad>", "unk_token": "<unk>"}          cls.tmpdirname = tempfile.mkd...

[View in documentation](test_tokenization_vits.py_docs.md)

### `unlabeled`

Occurrences: 2

Context: ...pre-train deep bidirectional representations from unlabeled text by jointly "             "conditioning on bo...

[View in documentation](test_tokenization_vits.py_docs.md)

### `unnormalized_sequences`

Occurrences: 2

Context: ...sequences = ["vits is a model for t-t-s"]         unnormalized_sequences = [             "<unk><unk><unk><unk><unk> is a m...

[View in documentation](test_tokenization_vits.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...  cls.tmpdirname = tempfile.mkdtemp()         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_vits.py_docs.md)

### `vocab_tokens`

Occurrences: 5

Context: ...              " "             )         )         vocab_tokens = dict(zip(vocab, range(len(vocab))))         voc...

[View in documentation](test_tokenization_vits.py_docs.md)

### `with_prefix_space`

Occurrences: 1

Context: ...rgs)      def get_clean_sequence(self, tokenizer, with_prefix_space=False, max_length=20, min_length=5):         txt ...

[View in documentation](test_tokenization_vits.py_docs.md)

