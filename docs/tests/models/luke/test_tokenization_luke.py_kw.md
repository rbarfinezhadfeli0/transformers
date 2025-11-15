# Keywords: test_tokenization_luke.py

**File**: `tests/models/luke/test_tokenization_luke.py`
**Keywords extracted**: 113

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...cense.  import unittest  from transformers import AddedToken, LukeTokenizer from transformers.testing_utils im...

[View in documentation](test_tokenization_luke.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_luke.py_docs.md)

### `LukeTokenizer`

Occurrences: 16

Context: ...rt unittest  from transformers import AddedToken, LukeTokenizer from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_luke.py_docs.md)

### `LukeTokenizerIntegrationTests`

Occurrences: 1

Context: ...ity_spans=[0, 0, 0])   @slow @require_torch class LukeTokenizerIntegrationTests(unittest.TestCase):     tokenizer_class = LukeTok...

[View in documentation](test_tokenization_luke.py_docs.md)

### `LukeTokenizerTest`

Occurrences: 1

Context: ...ts_dir("fixtures/test_entity_vocab.json")   class LukeTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_luke.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... LukeTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "studio-ousia/luke-bas...

[View in documentation](test_tokenization_luke.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ch, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/vocab.js...

[View in documentation](test_tokenization_luke.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...tity_spans=spans)          with self.assertRaises(TypeError):             tokenizer(sentence, entities=entiti...

[View in documentation](test_tokenization_luke.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ... Asian language"]          with self.assertRaises(ValueError):             tokenizer(sentence, entities=tuple(...

[View in documentation](test_tokenization_luke.py_docs.md)

### `add_prefix_space`

Occurrences: 5

Context: ..."]         tokens = tokenizer.tokenize(text)  # , add_prefix_space=True)         self.assertListEqual(tokens, bpe_to...

[View in documentation](test_tokenization_luke.py_docs.md)

### `add_special_tokens`

Occurrences: 12

Context: ...     text = tokenizer.encode("sequence builders", add_special_tokens=False)         text_2 = tokenizer.encode("multi-s...

[View in documentation](test_tokenization_luke.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...m(tokens_p["token_type_ids"]))                  # attention_mask should put 1 everywhere, so sum over length shoul...

[View in documentation](test_tokenization_luke.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...encoding)          tokenizer.add_special_tokens({"bos_token": "<s>"})         encoded = tokenizer.encode(sequ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ..._tokenizer()         text = "lower newer"         bpe_tokens = ["l", "o", "w", "er", "Ġ", "n", "e", "w", "er"]...

[View in documentation](test_tokenization_luke.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...e         )          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_luke.py_docs.md)

### `byte_encoder`

Occurrences: 1

Context: ...his sequence."         space_encoding = tokenizer.byte_encoder[b" "[0]]          # Testing encoder arguments    ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ..._tokenizer = False     from_pretrained_kwargs = {"cls_token": "<s>"}      @classmethod     def setUpClass(cls...

[View in documentation](test_tokenization_luke.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 6

Context: ...refix_space=False)         first_char = tokenizer.convert_ids_to_tokens(encoded[0])[0]         self.assertNotEqual(first_...

[View in documentation](test_tokenization_luke.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...2, 15, 19]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      @slow     d...

[View in documentation](test_tokenization_luke.py_docs.md)

### `encode_plus`

Occurrences: 2

Context: ...sentence."                 tokens_r = tokenizer_r.encode_plus(sentence, add_special_tokens=True, return_token_t...

[View in documentation](test_tokenization_luke.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_luke.py_docs.md)

### `encoded_pair_from_decode`

Occurrences: 2

Context: ...ns=True, add_prefix_space=False         )         encoded_pair_from_decode = tokenizer.encode(             "sequence builder...

[View in documentation](test_tokenization_luke.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...s=True, add_prefix_space=False         )          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_luke.py_docs.md)

### `encoded_text_from_decode`

Occurrences: 2

Context: ...quence build", add_special_tokens=False)          encoded_text_from_decode = tokenizer.encode(             "sequence builder...

[View in documentation](test_tokenization_luke.py_docs.md)

### `entities_pair`

Occurrences: 6

Context: ...  entities = ["Ana Ivanovic", "Thursday"]         entities_pair = ["Dummy Entity"]         spans = [(9, 21), (30,...

[View in documentation](test_tokenization_luke.py_docs.md)

### `entity_attention_mask`

Occurrences: 12

Context: ...  ],         )         self.assertEqual(encoding["entity_attention_mask"], [1, 1, 1])         self.assertEqual(encoding["...

[View in documentation](test_tokenization_luke.py_docs.md)

### `entity_classification`

Occurrences: 3

Context: ...lf):         tokenizer = self.get_tokenizer(task="entity_classification")          sentence = "Japanese is an East Asian ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `entity_end_positions`

Occurrences: 2

Context: ..."], [1, 3, 9])         self.assertEqual(encoding["entity_end_positions"], [2, 5, 9])      def test_entity_span_classific...

[View in documentation](test_tokenization_luke.py_docs.md)

### `entity_ids`

Occurrences: 14

Context: ... padding=True)         self.assertEqual(encoding["entity_ids"], [[mask_id, pad_id], [mask_id, mask_id]])      ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `entity_pair_classification`

Occurrences: 3

Context: ...lf):         tokenizer = self.get_tokenizer(task="entity_pair_classification")          sentence = "Japanese is an East Asian ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `entity_position_ids`

Occurrences: 12

Context: ...f         self.assertEqual(             encoding["entity_position_ids"],             [                 [3, 4, 5, -1, -1...

[View in documentation](test_tokenization_luke.py_docs.md)

### `entity_span_classification`

Occurrences: 3

Context: ...lf):         tokenizer = self.get_tokenizer(task="entity_span_classification")          sentence = "Japanese is an East Asian ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `entity_spans`

Occurrences: 26

Context: ...       encoding = tokenizer([sentence, sentence], entity_spans=[[span], [span, span]], padding=True)         sel...

[View in documentation](test_tokenization_luke.py_docs.md)

### `entity_spans_pair`

Occurrences: 3

Context: ...pair,             entity_spans=spans,             entity_spans_pair=spans_pair,             return_token_type_ids=Tru...

[View in documentation](test_tokenization_luke.py_docs.md)

### `entity_start_positions`

Occurrences: 2

Context: ...     # fmt: on         self.assertEqual(encoding["entity_start_positions"], [1, 3, 9])         self.assertEqual(encoding["...

[View in documentation](test_tokenization_luke.py_docs.md)

### `entity_token_type_ids`

Occurrences: 12

Context: ..."], [1, 1, 1])         self.assertEqual(encoding["entity_token_type_ids"], [0, 0, 0])         # fmt: off         self.ass...

[View in documentation](test_tokenization_luke.py_docs.md)

### `entity_vocab`

Occurrences: 10

Context: ...       span = (15, 34)         pad_id = tokenizer.entity_vocab["[PAD]"]         mask_id = tokenizer.entity_vocab...

[View in documentation](test_tokenization_luke.py_docs.md)

### `entity_vocab_file`

Occurrences: 1

Context: ...       merges_file=SAMPLE_MERGE_FILE,             entity_vocab_file=SAMPLE_ENTITY_VOCAB,             task=task,      ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `first_char`

Occurrences: 10

Context: ...ial_tokens=False, add_prefix_space=False)         first_char = tokenizer.convert_ids_to_tokens(encoded[0])[0] ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `from_pretrained`

Occurrences: 13

Context: ...s(self):         tokenizer = self.tokenizer_class.from_pretrained("studio-ousia/luke-large")          text = tokeni...

[View in documentation](test_tokenization_luke.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "studio-ousia/luke-base"     tokenizer_class = ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 2

Context: ...LukeTokenizer     test_rust_tokenizer = False     from_pretrained_kwargs = {"cls_token": "<s>"}      @classmethod     def ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `get_clean_sequence`

Occurrences: 1

Context: ...(encoded_pair, encoded_pair_from_decode)      def get_clean_sequence(self, tokenizer, max_length=20) -> tuple[str, lis...

[View in documentation](test_tokenization_luke.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...args,         )         return tokenizer      def get_input_output_texts(self, tokenizer):         input_text = "lower new...

[View in documentation](test_tokenization_luke.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 1

Context: ...ined_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwargs)                 tokeni...

[View in documentation](test_tokenization_luke.py_docs.md)

### `get_tests_dir`

Occurrences: 4

Context: ...eTokenizer from transformers.testing_utils import get_tests_dir, require_torch, slow  from ...test_tokenization_c...

[View in documentation](test_tokenization_luke.py_docs.md)

### `get_tokenizer`

Occurrences: 9

Context: ...ity_token_2": "<ent2>"}      @classmethod     def get_tokenizer(cls, task=None, **kwargs):         kwargs.update(...

[View in documentation](test_tokenization_luke.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ...t_tokens = tokens + [tokenizer.unk_token]         input_bpe_tokens = [0, 1, 2, 15, 10, 9, 3, 2, 15, 19]         self...

[View in documentation](test_tokenization_luke.py_docs.md)

### `input_ids`

Occurrences: 30

Context: ...str = tokenizer_p.convert_ids_to_tokens(tokens_p["input_ids"])                  # Rust correctly handles the ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "lower newer"         output_text = "lower newe...

[View in documentation](test_tokenization_luke.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + [tokenizer.unk_token]         input_bp...

[View in documentation](test_tokenization_luke.py_docs.md)

### `mask_id`

Occurrences: 14

Context: ... pad_id = tokenizer.entity_vocab["[PAD]"]         mask_id = tokenizer.entity_vocab["[MASK]"]          encod...

[View in documentation](test_tokenization_luke.py_docs.md)

### `mask_ind`

Occurrences: 3

Context: ...         )  # mask token has a left space         mask_ind = tokenizer.convert_tokens_to_ids(mask)          ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `mask_loc`

Occurrences: 4

Context: ...     encoded = tokenizer.encode(sequence)         mask_loc = encoded.index(mask_ind)         first_char = to...

[View in documentation](test_tokenization_luke.py_docs.md)

### `mask_token`

Occurrences: 1

Context: ...      tokenizer.add_special_tokens(             {"mask_token": AddedToken(mask, lstrip=True, rstrip=False)}   ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `max_entity_length`

Occurrences: 5

Context: ...x_length",             max_length=30,             max_entity_length=16,             return_tensors="pt",         )   ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `max_length`

Occurrences: 10

Context: ...ode)      def get_clean_sequence(self, tokenizer, max_length=20) -> tuple[str, list]:         txt = "Beyonce l...

[View in documentation](test_tokenization_luke.py_docs.md)

### `max_mention_length`

Occurrences: 5

Context: ...g["entity_position_ids"].shape, (1, 16, tokenizer.max_mention_length))      def test_text_pair_no_padding_or_truncatio...

[View in documentation](test_tokenization_luke.py_docs.md)

### `merges_file`

Occurrences: 1

Context: ...             vocab_file=SAMPLE_VOCAB,             merges_file=SAMPLE_MERGE_FILE,             entity_vocab_file=...

[View in documentation](test_tokenization_luke.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...izer):         input_text = "lower newer"         output_text = "lower newer"         return input_text, output...

[View in documentation](test_tokenization_luke.py_docs.md)

### `pad_id`

Occurrences: 4

Context: ...marily in Japan."         span = (15, 34)         pad_id = tokenizer.entity_vocab["[PAD]"]         mask_id...

[View in documentation](test_tokenization_luke.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...dded_special_tokens(self):         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_luke.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_torch, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_luke.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...30,             max_entity_length=16,             return_tensors="pt",         )          # test words         sel...

[View in documentation](test_tokenization_luke.py_docs.md)

### `return_token_type_ids`

Occurrences: 25

Context: ..._r.encode_plus(sentence, add_special_tokens=True, return_token_type_ids=True)                 tokens_p = tokenizer_p.enco...

[View in documentation](test_tokenization_luke.py_docs.md)

### `sentence_pair`

Occurrences: 6

Context: ... "Top seed Ana Ivanovic said on Thursday"         sentence_pair = "She could hardly believe her luck."         en...

[View in documentation](test_tokenization_luke.py_docs.md)

### `sequence_nospace`

Occurrences: 2

Context: ...      sequence = "Encode <mask> sequence"         sequence_nospace = "Encode <mask>sequence"          encoded = toke...

[View in documentation](test_tokenization_luke.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...pretrained_kwargs = {"cls_token": "<s>"}      def setUp(self):         super().setUp()      def test_sing...

[View in documentation](test_tokenization_luke.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ... = {"cls_token": "<s>"}      @classmethod     def setUpClass(cls):         super().setUpClass()          cls.s...

[View in documentation](test_tokenization_luke.py_docs.md)

### `space_encoding`

Occurrences: 6

Context: ...       sequence = "Encode this sequence."         space_encoding = tokenizer.byte_encoder[b" "[0]]          # Test...

[View in documentation](test_tokenization_luke.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 22

Context: ...          tokenizer.decode(encoding["input_ids"], spaces_between_special_tokens=False),             "<s>Top seed Ana Ivanovic sai...

[View in documentation](test_tokenization_luke.py_docs.md)

### `spans_pair`

Occurrences: 6

Context: ...ity"]         spans = [(9, 21), (30, 38)]         spans_pair = [(0, 3)]          encoding = tokenizer(        ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `special_tokens_map`

Occurrences: 2

Context: ...s(cls):         super().setUpClass()          cls.special_tokens_map = {"entity_token_1": "<ent>", "entity_token_2": "...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_embedded_special_tokens`

Occurrences: 1

Context: ..._pretokenized_inputs(self):         pass      def test_embedded_special_tokens(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_entity_classification_no_padding_or_truncation`

Occurrences: 1

Context: ..., (1, 16, tokenizer.max_mention_length))      def test_entity_classification_no_padding_or_truncation(self):         tokenizer = LukeTokenizer.from_pre...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_entity_classification_padding_pytorch_tensors`

Occurrences: 1

Context: ...           ]         )         # fmt: on      def test_entity_classification_padding_pytorch_tensors(self):         tokenizer = LukeTokenizer.from_pre...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_entity_pair_classification_no_padding_or_truncation`

Occurrences: 1

Context: ... tokenizer.max_mention_length)         )      def test_entity_pair_classification_no_padding_or_truncation(self):         tokenizer = LukeTokenizer.from_pre...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_entity_pair_classification_padding_pytorch_tensors`

Occurrences: 1

Context: ...           ]         )         # fmt: on      def test_entity_pair_classification_padding_pytorch_tensors(self):         tokenizer = LukeTokenizer.from_pre...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_entity_span_classification_no_padding_or_truncation`

Occurrences: 1

Context: ... tokenizer.max_mention_length)         )      def test_entity_span_classification_no_padding_or_truncation(self):         tokenizer = LukeTokenizer.from_pre...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_entity_span_classification_padding_pytorch_tensors`

Occurrences: 1

Context: ...ding["entity_end_positions"], [2, 5, 9])      def test_entity_span_classification_padding_pytorch_tensors(self):         tokenizer = LukeTokenizer.from_pre...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_entity_vocab`

Occurrences: 1

Context: ...t") SAMPLE_ENTITY_VOCAB = get_tests_dir("fixtures/test_entity_vocab.json")   class LukeTokenizerTest(TokenizerTesterM...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_if_tokenize_entity_classification_raise_error_with_invalid_inputs`

Occurrences: 1

Context: ...entities, entity_spans=spans + [(0, 9)])      def test_if_tokenize_entity_classification_raise_error_with_invalid_inputs(self):         tokenizer = self.get_tokenizer(tas...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_if_tokenize_entity_pair_classification_raise_error_with_invalid_inputs`

Occurrences: 1

Context: ...   tokenizer(sentence, entity_spans=[0])      def test_if_tokenize_entity_pair_classification_raise_error_with_invalid_inputs(self):         tokenizer = self.get_tokenizer(tas...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_if_tokenize_entity_span_classification_raise_error_with_invalid_inputs`

Occurrences: 1

Context: ...tokenizer(sentence, entity_spans=[0, 0])      def test_if_tokenize_entity_span_classification_raise_error_with_invalid_inputs(self):         tokenizer = self.get_tokenizer(tas...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_if_tokenize_single_text_raise_error_with_invalid_inputs`

Occurrences: 1

Context: ... [[pad_id, pad_id], [mask_id, mask_id]])      def test_if_tokenize_single_text_raise_error_with_invalid_inputs(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_padding_entity_inputs`

Occurrences: 1

Context: ...entence", ".", "</s>"]                 )      def test_padding_entity_inputs(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...char, space_encoding)      @unittest.skip     def test_pretokenized_inputs(self):         pass      def test_embedded_specia...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...uke-base"     tokenizer_class = LukeTokenizer     test_rust_tokenizer = False     from_pretrained_kwargs = {"cls_token"...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...put_tokens), input_bpe_tokens)      @slow     def test_sequence_builders(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_single_text_no_padding_or_truncation`

Occurrences: 1

Context: ...def setUp(self):         super().setUp()      def test_single_text_no_padding_or_truncation(self):         tokenizer = LukeTokenizer.from_pre...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_single_text_only_entity_spans_no_padding_or_truncation`

Occurrences: 1

Context: ...           ]         )         # fmt: on      def test_single_text_only_entity_spans_no_padding_or_truncation(self):         tokenizer = LukeTokenizer.from_pre...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_single_text_padding_pytorch_tensors`

Occurrences: 1

Context: ...           ]         )         # fmt: on      def test_single_text_padding_pytorch_tensors(self):         tokenizer = LukeTokenizer.from_pre...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_space_encoding`

Occurrences: 1

Context: ...al_tokens=False)         return txt, ids      def test_space_encoding(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_text_pair_no_padding_or_truncation`

Occurrences: 1

Context: ..., (1, 16, tokenizer.max_mention_length))      def test_text_pair_no_padding_or_truncation(self):         tokenizer = LukeTokenizer.from_pre...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_text_pair_only_entity_spans_no_padding_or_truncation`

Occurrences: 1

Context: ...           ]         )         # fmt: on      def test_text_pair_only_entity_spans_no_padding_or_truncation(self):         tokenizer = LukeTokenizer.from_pre...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_text_pair_padding_pytorch_tensors`

Occurrences: 1

Context: ...           ]         )         # fmt: on      def test_text_pair_padding_pytorch_tensors(self):         tokenizer = LukeTokenizer.from_pre...

[View in documentation](test_tokenization_luke.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...mport get_tests_dir, require_torch, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_luke.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...mport AddedToken, LukeTokenizer from transformers.testing_utils import get_tests_dir, require_torch, slow  from ....

[View in documentation](test_tokenization_luke.py_docs.md)

### `token_type_ids`

Occurrences: 9

Context: ...e, return_token_type_ids=True)                  # token_type_ids should put 0 everywhere                 self.asse...

[View in documentation](test_tokenization_luke.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...from_pretrained_id = "studio-ousia/luke-base"     tokenizer_class = LukeTokenizer     test_rust_tokenizer = False  ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `tokenizer_p`

Occurrences: 3

Context: ...enizer(pretrained_name, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)  ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `tokenizer_r`

Occurrences: 2

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_luke.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_luke.py_docs.md)

### `tokens_p`

Occurrences: 6

Context: ...True, return_token_type_ids=True)                 tokens_p = tokenizer_p.encode_plus(sentence, add_special_t...

[View in documentation](test_tokenization_luke.py_docs.md)

### `tokens_p_str`

Occurrences: 2

Context: ...ntion_mask"]),                 )                  tokens_p_str = tokenizer_p.convert_ids_to_tokens(tokens_p["inp...

[View in documentation](test_tokenization_luke.py_docs.md)

### `tokens_r`

Occurrences: 4

Context: ... = "A, <mask> AllenNLP sentence."                 tokens_r = tokenizer_r.encode_plus(sentence, add_special_t...

[View in documentation](test_tokenization_luke.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...tations under the License.  import unittest  from transformers import AddedToken, LukeTokenizer from transformer...

[View in documentation](test_tokenization_luke.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ransformers import AddedToken, LukeTokenizer from transformers.testing_utils import get_tests_dir, require_torch, slow  from ....

[View in documentation](test_tokenization_luke.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ions and # limitations under the License.  import unittest  from transformers import AddedToken, LukeTokeniz...

[View in documentation](test_tokenization_luke.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...kens)          input_tokens = tokens + [tokenizer.unk_token]         input_bpe_tokens = [0, 1, 2, 15, 10, 9, ...

[View in documentation](test_tokenization_luke.py_docs.md)

### `vocab_file`

Occurrences: 1

Context: ...p)         tokenizer = LukeTokenizer(             vocab_file=SAMPLE_VOCAB,             merges_file=SAMPLE_MERG...

[View in documentation](test_tokenization_luke.py_docs.md)

