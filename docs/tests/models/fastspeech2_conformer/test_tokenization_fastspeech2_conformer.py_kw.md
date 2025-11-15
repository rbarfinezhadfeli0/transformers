# Keywords: test_tokenization_fastspeech2_conformer.py

**File**: `tests/models/fastspeech2_conformer/test_tokenization_fastspeech2_conformer.py`
**Keywords extracted**: 63

---

## Keyword Index

### `DistilBert`

Occurrences: 1

Context: ...l-purpose architectures (BERT, GPT, RoBERTa, XLM, DistilBert, XLNet...) for Natural "             "Language Un...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerTokenizer`

Occurrences: 5

Context: ... transformers.models.fastspeech2_conformer import FastSpeech2ConformerTokenizer from transformers.testing_utils import require_g2...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerTokenizerTest`

Occurrences: 1

Context: ...port TokenizerTesterMixin   @require_g2p_en class FastSpeech2ConformerTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... languages and deep interoperability between Jax, PyTorch and TensorFlow.",             "BERT is designed t...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...nd deep interoperability between Jax, PyTorch and TensorFlow.",             "BERT is designed to pre-train dee...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ormerTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "espnet/fastspeech2_co...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...en, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_g2p_en class FastSpeech2ConformerToken...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `actual_encoding`

Occurrences: 3

Context: ...bbc69b277d87d2202ad1e35b05e113"         )         actual_encoding = tokenizer(sequences)          # fmt: off       ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `actual_tokens`

Occurrences: 2

Context: ...           ]         }         # fmt: on          actual_tokens = [tokenizer.decode(input_ids) for input_ids in e...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...izer)         ids = tokenizer.encode(output_text, add_special_tokens=False)         return output_text, ids      def t...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...9, 5, 30, 37, 33, 77]             ],             'attention_mask': [                 [1, 1, 1, 1, 1, 1, 1, 1, 1, 1...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...ens), ids)         self.assertListEqual(tokenizer.convert_ids_to_tokens(ids), tokens)      @slow     def test_tokenizer_i...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...os/eos>"])         self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), ids)         self.assertListEqual(tokeni...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...(         "FastSpeech2Conformer tokenizer appends eos_token to each string it's passed, including `is_split_i...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `expected_encoding`

Occurrences: 5

Context: ... tokenizer(sequences)          # fmt: off         expected_encoding = {             'input_ids': [                 [4...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `expected_tokens`

Occurrences: 2

Context: ...ut_ids in expected_encoding["input_ids"]]         expected_tokens = [             [tokenizer.convert_ids_to_tokens(...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...        tokenizer = FastSpeech2ConformerTokenizer.from_pretrained("espnet/fastspeech2_conformer")         tokenizer...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "espnet/fastspeech2_conformer"     tokenizer_cl...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `get_clean_sequence`

Occurrences: 2

Context: ...    return input_text, output_text      # Custom `get_clean_sequence` since FastSpeech2ConformerTokenizer can't decode...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `get_input_output_texts`

Occurrences: 2

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def get_input_output_texts(self, tokenizer):         input_text = "this is a...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...      token_id = 1          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...t: off         expected_encoding = {             'input_ids': [                 [4, 7, 60, 3, 6, 22, 30, 7, 1...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `input_text`

Occurrences: 3

Context: ... get_input_output_texts(self, tokenizer):         input_text = "this is a test"         output_text = "this is...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ... eos_token to each string it's passed, including `is_split_into_words=True`."     )     def test_pretokenized_inputs(se...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...tokenizer, with_prefix_space=False, **kwargs):  # max_length=20, min_length=5         input_text, output_text ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `min_length`

Occurrences: 1

Context: ..._prefix_space=False, **kwargs):  # max_length=20, min_length=5         input_text, output_text = self.get_inpu...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `output_text`

Occurrences: 5

Context: ...r):         input_text = "this is a test"         output_text = "this is a test"         return input_text, out...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `require_g2p_en`

Occurrences: 2

Context: ...rTokenizer from transformers.testing_utils import require_g2p_en, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ..."espnet/fastspeech2_conformer")         tokenizer.save_pretrained(cls.tmpdirname)      def get_input_output_texts(s...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()         tokeni...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_add_special_tokens`

Occurrences: 1

Context: ...n't be added to the g2p_en backend"     )     def test_add_special_tokens(self):         pass      @unittest.skip(         ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_add_tokens_tokenizer`

Occurrences: 1

Context: ...n't be added to the g2p_en backend"     )     def test_add_tokens_tokenizer(self):         pass      @unittest.skip(         ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_added_token_are_matched_longest_first`

Occurrences: 1

Context: ...n't be added to the g2p_en backend"     )     def test_added_token_are_matched_longest_first(self):         pass      @unittest.skip(         ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_added_token_serializable`

Occurrences: 1

Context: ...n't be added to the g2p_en backend"     )     def test_added_token_serializable(self):         pass      @unittest.skip(         ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_added_tokens_do_lower_case`

Occurrences: 1

Context: ...n't be added to the g2p_en backend"     )     def test_added_tokens_do_lower_case(self):         pass      @unittest.skip(         ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...s=False)         return output_text, ids      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_convert_tokens_to_string_format`

Occurrences: 1

Context: ...erted to string due to one-many mapping")     def test_convert_tokens_to_string_format(self):         pass      @unittest.skip(reason="F...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_encode_decode_with_spaces`

Occurrences: 1

Context: ...erted to string due to one-many mapping")     def test_encode_decode_with_spaces(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...enize_special_tokens(self):         pass      def test_full_tokenizer(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_internal_consistency`

Occurrences: 1

Context: ...erted to string due to one-many mapping")     def test_internal_consistency(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_maximum_encoding_length_pair_input`

Occurrences: 1

Context: ...ormer tokenizer does not support pairs.")     def test_maximum_encoding_length_pair_input(self):         pass      @unittest.skip(         ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_maximum_encoding_length_single_input`

Occurrences: 1

Context: ...a concern for FastSpeech2Conformer"     )     def test_maximum_encoding_length_single_input(self):         pass ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...luding `is_split_into_words=True`."     )     def test_pretokenized_inputs(self):         pass      @unittest.skip(         ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...kenizer_class = FastSpeech2ConformerTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_save_and_load_tokenizer`

Occurrences: 1

Context: ...n't be added to the g2p_en backend"     )     def test_save_and_load_tokenizer(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...esting_utils import require_g2p_en, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_g2p_en cla...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_tokenize_special_tokens`

Occurrences: 1

Context: ...n't be added to the g2p_en backend"     )     def test_tokenize_special_tokens(self):         pass      def test_full_tokenizer(...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...rt_ids_to_tokens(ids), tokens)      @slow     def test_tokenizer_integration(self):         # Custom test since:         # 1) ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...   self.assertEqual(len(vocab_keys), 78)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t FastSpeech2ConformerTokenizer from transformers.testing_utils import require_g2p_en, slow  from ...test_tokeniz...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...id_to_token``."""         token = "<unk>"         token_id = 1          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...retrained_id = "espnet/fastspeech2_conformer"     tokenizer_class = FastSpeech2ConformerTokenizer     test_rust_tok...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `transformers.models.fastspeech2_conformer`

Occurrences: 1

Context: ...ch2Conformer tokenizer."""  import unittest  from transformers.models.fastspeech2_conformer import FastSpeech2ConformerTokenizer from transfo...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nformer import FastSpeech2ConformerTokenizer from transformers.testing_utils import require_g2p_en, slow  from ...test_tokeniz...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `unittest`

Occurrences: 15

Context: ...or the FastSpeech2Conformer tokenizer."""  import unittest  from transformers.models.fastspeech2_conformer i...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `unlabeled`

Occurrences: 1

Context: ...pre-train deep bidirectional representations from unlabeled text by jointly "             "conditioning on bo...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `vocab_keys`

Occurrences: 7

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 78)      @unittest.skip(         "FastSpeech2Con...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

### `with_prefix_space`

Occurrences: 1

Context: ...tring     def get_clean_sequence(self, tokenizer, with_prefix_space=False, **kwargs):  # max_length=20, min_length=5 ...

[View in documentation](test_tokenization_fastspeech2_conformer.py_docs.md)

