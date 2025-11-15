# Keywords: test_tokenization_splinter.py

**File**: `tests/models/splinter/test_tokenization_splinter.py`
**Keywords extracted**: 77

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `SiglipTokenizationTest`

Occurrences: 7

Context: ...se"      # Copied from transformers.models.siglip.SiglipTokenizationTest.setUp     @classmethod     def setUpClass(cls):  ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `SplinterTokenizationTest`

Occurrences: 1

Context: ...CAB = get_tests_dir("fixtures/vocab.txt")   class SplinterTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     tok...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `SplinterTokenizer`

Occurrences: 5

Context: ...izerFast from transformers.models.splinter import SplinterTokenizer from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `SplinterTokenizerFast`

Occurrences: 3

Context: ...ort TokenizerTesterMixin from transformers import SplinterTokenizerFast from transformers.models.splinter import Splinter...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...erTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     tokenizer_class = SplinterTokenizer     rus...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ttest  from tests.test_tokenization_common import TokenizerTesterMixin from transformers import SplinterTokenizerFast fr...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `add_special_tokens`

Occurrences: 5

Context: ...or"         tokens = tokenizer.tokenize(sequence, add_special_tokens=False)         rust_tokens = rust_tokenizer.token...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ...cab["."] = len(tokenizer.vocab)         tokenizer.add_tokens("this is a test thou shall not determine rigor tr...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...x_length)         self.assertEqual(len(tokenized["attention_mask"][0]), max_length)         self.assertEqual(len(t...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `basic_tokenize`

Occurrences: 1

Context: ...oken_ids)          tokenizer = self.get_tokenizer(basic_tokenize=False)         expected_token_ids = [13, 14, 15, ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ...ssertEqual(tokenizer.question_token_id, tokenizer.convert_tokens_to_ids(tokenizer.question_token))      # Copied from tra...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...s(self):         tokenizers = self.get_tokenizers(do_lower_case=False)         for tokenizer in tokenizers:      ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...                encoded_sequence_dict = tokenizer.encode_plus(                     sequence_0,                 ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `encoded_sequence`

Occurrences: 2

Context: ...quence_1 = "This one too please."                 encoded_sequence = tokenizer.encode(sequence_0, add_special_tokens...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `encoded_sequence_dict`

Occurrences: 3

Context: ...ence_1, add_special_tokens=False)                 encoded_sequence_dict = tokenizer.encode_plus(                     sequ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `encoded_sequence_w_special`

Occurrences: 2

Context: ...kens_mask=True,                 )                 encoded_sequence_w_special = encoded_sequence_dict["input_ids"]             ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `expected_token_id_list`

Occurrences: 2

Context: ...ant colors.",         ]         # fmt:off         expected_token_id_list = [             [101, 1109, 5855, 2068, 1113, 110...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `expected_token_ids`

Occurrences: 6

Context: ...l(tokens, expected_tokens + [unk_token])          expected_token_ids = [13, 14, 15, 16, unk_token_id]         token_id...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `expected_tokens`

Occurrences: 4

Context: ...rt_token_to_id_with_added_voc(unk_token)          expected_tokens = test_str.lower().split()         tokenizer.add_...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...cls.tmpdirname         return cls.tokenizer_class.from_pretrained(pretrained_name, **kwargs)      @classmethod     ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...trained_name, **kwargs)      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs) -> SplinterT...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...rTokenizer from transformers.testing_utils import get_tests_dir, slow   SAMPLE_VOCAB = get_tests_dir("fixtures/vo...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `get_tokenizer`

Occurrences: 9

Context: ...trained(cls.tmpdirname)      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs) -> SplinterT...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `get_tokenizers`

Occurrences: 1

Context: ...mask_input_pairs(self):         tokenizers = self.get_tokenizers(do_lower_case=False)         for tokenizer in tok...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())         self.assertEqual(vocab_keys[0],...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...        )         self.assertEqual(len(tokenized["input_ids"]), len(texts))         self.assertEqual(len(toke...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `max_length`

Occurrences: 12

Context: ...max_length     def test_max_length(self):         max_length = 20         tokenizer = self.get_tokenizer()    ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `pre_trained_model_path`

Occurrences: 1

Context: ...se     test_sentencepiece_ignore_case = False     pre_trained_model_path = "tau/splinter-base"      # Copied from transfor...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `pretrained_name`

Occurrences: 8

Context: ...ame)      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs) -> SplinterTokenizer:         pre...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `question_suffix`

Occurrences: 1

Context: ...             # splinter tokenizer always add cls, question_suffix, and 2 separators                 # while in spec...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `question_token`

Occurrences: 1

Context: ...ken_id, tokenizer.convert_tokens_to_ids(tokenizer.question_token))      # Copied from transformers.models.siglip.S...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `question_token_id`

Occurrences: 1

Context: ...et_tokenizer()         self.assertEqual(tokenizer.question_token_id, tokenizer.convert_tokens_to_ids(tokenizer.questi...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ...     add_special_tokens=True,                     return_special_tokens_mask=True,                 )                 encoded_s...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...length",             truncation=True,             return_tensors="pt",         )         self.assertEqual(len(toke...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `rust_ids`

Occurrences: 2

Context: ...         ids = tokenizer.encode(sequence)         rust_ids = rust_tokenizer.encode(sequence)         self.as...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `rust_tokenizer`

Occurrences: 3

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ...ase):     tokenizer_class = SplinterTokenizer     rust_tokenizer_class = SplinterTokenizerFast     space_between_special...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...enize(sequence, add_special_tokens=False)         rust_tokens = rust_tokenizer.tokenize(sequence, add_special_t...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...determine rigor truly".split())         tokenizer.save_pretrained(cls.tmpdirname)      @classmethod     def get_tok...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...ipTokenizationTest.setUp     @classmethod     def setUpClass(cls):         super().setUpClass()         tokeni...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `space_between_special_tokens`

Occurrences: 1

Context: ... rust_tokenizer_class = SplinterTokenizerFast     space_between_special_tokens = False     test_rust_tokenizer = False     test_...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `special_token_mask`

Occurrences: 1

Context: ...ffix, and 2 separators                 # while in special_token_mask it does not seems to do that                 self...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `special_tokens_mask`

Occurrences: 3

Context: ...ncoded_sequence_dict["input_ids"]                 special_tokens_mask = encoded_sequence_dict["special_tokens_mask"]   ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 2

Context: ...transformers.models.siglip.SiglipTokenizationTest.test_convert_token_and_id     def test_convert_token_and_id(self):         ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `test_full_tokenizer`

Occurrences: 2

Context: ...transformers.models.siglip.SiglipTokenizationTest.test_full_tokenizer     def test_full_tokenizer(self):         tokeni...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `test_get_vocab`

Occurrences: 2

Context: ...transformers.models.siglip.SiglipTokenizationTest.test_get_vocab     def test_get_vocab(self):         vocab_keys ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `test_max_length`

Occurrences: 2

Context: ...transformers.models.siglip.SiglipTokenizationTest.test_max_length     def test_max_length(self):         max_length...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `test_question_token_id`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_question_token_id(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 2

Context: ...transformers.models.siglip.SiglipTokenizationTest.test_rust_and_python_full_tokenizers     def test_rust_and_python_full_tokenizers(self...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...Fast     space_between_special_tokens = False     test_rust_tokenizer = False     test_sentencepiece_ignore_case = Fals...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `test_sentencepiece_ignore_case`

Occurrences: 1

Context: ...okens = False     test_rust_tokenizer = False     test_sentencepiece_ignore_case = False     pre_trained_model_path = "tau/splinte...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `test_special_tokens_mask_input_pairs`

Occurrences: 1

Context: ...ListEqual(input_ids, expected_token_ids)      def test_special_tokens_mask_input_pairs(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `test_str`

Occurrences: 4

Context: ...         tokenizer = self.get_tokenizer()         test_str = "This is a test"          unk_token = tokenizer...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ns under the License. import unittest  from tests.test_tokenization_common import TokenizerTesterMixin from transformers imp...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 2

Context: ...transformers.models.siglip.SiglipTokenizationTest.test_tokenizer_integration     # fmt:skip     @slow     def test_tokenizer_i...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...linter import SplinterTokenizer from transformers.testing_utils import get_tests_dir, slow   SAMPLE_VOCAB = get_t...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `tests.test_tokenization_common`

Occurrences: 1

Context: ...itations under the License. import unittest  from tests.test_tokenization_common import TokenizerTesterMixin from transformers imp...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...unch"]         tokenized = tokenizer(             text_target=texts,             max_length=max_length,        ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...ken_and_id(self):         token = "[PAD]"         token_id = 0          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `token_ids`

Occurrences: 4

Context: ...oken_ids = [13, 14, 15, 16, unk_token_id]         token_ids = tokenizer.convert_tokens_to_ids(tokens)        ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...x_length)         self.assertEqual(len(tokenized["token_type_ids"][0]), max_length)         self.assertEqual(len(t...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     tokenizer_class = SplinterTokenizer     rust_tokenizer_class = Sp...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...enization_common import TokenizerTesterMixin from transformers import SplinterTokenizerFast from transformers.mo...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `transformers.models.siglip.SiglipTokenizationTest.setUp`

Occurrences: 1

Context: ...del_path = "tau/splinter-base"      # Copied from transformers.models.siglip.SiglipTokenizationTest.setUp     @classmethod     def setUpClass(cls):        ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `transformers.models.siglip.SiglipTokenizationTest.test_convert_token_and_id`

Occurrences: 1

Context: ...Equal(vocab_keys[2], "[MASK]")      # Copied from transformers.models.siglip.SiglipTokenizationTest.test_convert_token_and_id     def test_convert_token_and_id(self):         ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `transformers.models.siglip.SiglipTokenizationTest.test_full_tokenizer`

Occurrences: 1

Context: ...ids(tokenizer.question_token))      # Copied from transformers.models.siglip.SiglipTokenizationTest.test_full_tokenizer     def test_full_tokenizer(self):         tokeni...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `transformers.models.siglip.SiglipTokenizationTest.test_get_vocab`

Occurrences: 1

Context: ...ned(pretrained_name, **kwargs)      # Copied from transformers.models.siglip.SiglipTokenizationTest.test_get_vocab     def test_get_vocab(self):         vocab_keys ...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `transformers.models.siglip.SiglipTokenizationTest.test_max_length`

Occurrences: 1

Context: ...assertListEqual(ids, rust_ids)      # Copied from transformers.models.siglip.SiglipTokenizationTest.test_max_length     def test_max_length(self):         max_length...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `transformers.models.siglip.SiglipTokenizationTest.test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...token_ids, expected_token_ids)      # Copied from transformers.models.siglip.SiglipTokenizationTest.test_rust_and_python_full_tokenizers     def test_rust_and_python_full_tokenizers(self...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `transformers.models.siglip.SiglipTokenizationTest.test_tokenizer_integration`

Occurrences: 1

Context: ...en_type_ids"][1]), max_length)      # Copied from transformers.models.siglip.SiglipTokenizationTest.test_tokenizer_integration     # fmt:skip     @slow     def test_tokenizer_i...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `transformers.models.splinter`

Occurrences: 1

Context: ...om transformers import SplinterTokenizerFast from transformers.models.splinter import SplinterTokenizer from transformers.testin...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ers.models.splinter import SplinterTokenizer from transformers.testing_utils import get_tests_dir, slow   SAMPLE_VOCAB = get_t...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...sions and # limitations under the License. import unittest  from tests.test_tokenization_common import Token...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...er()         test_str = "This is a test"          unk_token = tokenizer.unk_token         unk_token_id = toke...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `unk_token_id`

Occurrences: 3

Context: ...          unk_token = tokenizer.unk_token         unk_token_id = tokenizer._convert_token_to_id_with_added_voc(u...

[View in documentation](test_tokenization_splinter.py_docs.md)

### `vocab_keys`

Occurrences: 4

Context: ...t_get_vocab     def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_splinter.py_docs.md)

