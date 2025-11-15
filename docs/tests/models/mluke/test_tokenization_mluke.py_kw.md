# Keywords: test_tokenization_mluke.py

**File**: `tests/models/mluke/test_tokenization_mluke.py`
**Keywords extracted**: 107

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `MLukeTokenizer`

Occurrences: 8

Context: ...ansformers.models.mluke.tokenization_mluke import MLukeTokenizer from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `MLukeTokenizerIntegrationTests`

Occurrences: 1

Context: ...ity_spans=[0, 0, 0])   @slow @require_torch class MLukeTokenizerIntegrationTests(unittest.TestCase):     tokenizer_class = MLukeTo...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `MLukeTokenizerTest`

Occurrences: 1

Context: ...ts_dir("fixtures/test_entity_vocab.json")   class MLukeTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...MLukeTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "studio-ousia/mluke-ba...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ch, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...tity_spans=spans)          with self.assertRaises(TypeError):             tokenizer(sentence, entities=entiti...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ... spans = [(0, 9)]          with self.assertRaises(ValueError):             tokenizer(sentence, entities=tuple(...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `add_prefix_space`

Occurrences: 2

Context: ...    "sequence builders", add_special_tokens=True, add_prefix_space=False         )         encoded_pair_from_decode ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `add_special_tokens`

Occurrences: 9

Context: ....assertListEqual(tokenizer.encode("Hello world!", add_special_tokens=False), [35378, 8999, 38])         self.assertLis...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...m(tokens_p["token_type_ids"]))                  # attention_mask should put 1 everywhere, so sum over length shoul...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...e         )          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ..._tokenizer = False     from_pretrained_kwargs = {"cls_token": "<s>"}      @classmethod     def setUpClass(cls...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...    )                  tokens_p_str = tokenizer_p.convert_ids_to_tokens(tokens_p["input_ids"])                  # Rust co...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ... 40] + [3]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_spm_tokens)      def mluke_d...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `encode_plus`

Occurrences: 2

Context: ...sentence."                 tokens_r = tokenizer_r.encode_plus(sentence, add_special_tokens=True, return_token_t...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `encoded_pair_from_decode`

Occurrences: 2

Context: ...ns=True, add_prefix_space=False         )         encoded_pair_from_decode = tokenizer.encode(             "sequence builder...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...s=True, add_prefix_space=False         )          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `encoded_text_from_decode`

Occurrences: 2

Context: ...quence build", add_special_tokens=False)          encoded_text_from_decode = tokenizer.encode(             "sequence builder...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entities_pair`

Occurrences: 9

Context: ...an)."         entities = ["en:ISO 639-3"]         entities_pair = ["DUMMY_ENTITY", "ja:アフガニスタン", "en:Afghanistan"...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_attention_mask`

Occurrences: 11

Context: ...  ],         )         self.assertEqual(encoding["entity_attention_mask"], [1, 1, 1, 1])         self.assertEqual(encodin...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_classification`

Occurrences: 2

Context: ...lf):         tokenizer = self.get_tokenizer(task="entity_classification")          sentence = "Japanese is an East Asian ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_classification_tokenizer`

Occurrences: 3

Context: ...ke-base", return_token_type_ids=True)         cls.entity_classification_tokenizer = MLukeTokenizer.from_pretrained(             "st...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_end_positions`

Occurrences: 2

Context: ...], [1, 4, 18])         self.assertEqual(encoding["entity_end_positions"], [1, 6, 18])      def test_entity_span_classifi...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_ids`

Occurrences: 14

Context: ... padding=True)         self.assertEqual(encoding["entity_ids"], [[mask_id, pad_id], [mask_id, mask_id]])      ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_pair_classification`

Occurrences: 2

Context: ...lf):         tokenizer = self.get_tokenizer(task="entity_pair_classification")          sentence = "Japanese is an East Asian ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_pair_tokenizer`

Occurrences: 3

Context: ...ask="entity_classification"         )         cls.entity_pair_tokenizer = MLukeTokenizer.from_pretrained(             "st...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_position_ids`

Occurrences: 12

Context: ...f         self.assertEqual(             encoding["entity_position_ids"],             [                 [1, 2, 3, 4, -1,...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_span_classification`

Occurrences: 2

Context: ...lf):         tokenizer = self.get_tokenizer(task="entity_span_classification")          sentence = "Japanese is an East Asian ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_span_tokenizer`

Occurrences: 3

Context: ...ntity_pair_classification"         )          cls.entity_span_tokenizer = MLukeTokenizer.from_pretrained(             "st...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_spans`

Occurrences: 26

Context: ...       encoding = tokenizer([sentence, sentence], entity_spans=[[span], [span, span]], padding=True)         sel...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_spans_pair`

Occurrences: 3

Context: ...pair,             entity_spans=spans,             entity_spans_pair=spans_pair,             return_token_type_ids=Tru...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_start_positions`

Occurrences: 2

Context: ...     # fmt: on         self.assertEqual(encoding["entity_start_positions"], [1, 4, 18])         self.assertEqual(encoding[...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_token_type_ids`

Occurrences: 11

Context: ... [1, 1, 1, 1])         self.assertEqual(encoding["entity_token_type_ids"], [0, 0, 0, 0])         # fmt: off         self....

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_vocab`

Occurrences: 22

Context: ...       span = (15, 34)         pad_id = tokenizer.entity_vocab["[PAD]"]         mask_id = tokenizer.entity_vocab...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `entity_vocab_file`

Occurrences: 1

Context: ...kenizer = MLukeTokenizer(vocab_file=SAMPLE_VOCAB, entity_vocab_file=SAMPLE_ENTITY_VOCAB, **kwargs)         return tok...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...s(self):         tokenizer = self.tokenizer_class.from_pretrained("hf-internal-testing/tiny-random-mluke")         ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "studio-ousia/mluke-base"     tokenizer_class =...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 2

Context: ...LukeTokenizer     test_rust_tokenizer = False     from_pretrained_kwargs = {"cls_token": "<s>"}      @classmethod     def ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `get_clean_sequence`

Occurrences: 1

Context: ...(encoded_pair, encoded_pair_from_decode)      def get_clean_sequence(self, tokenizer, max_length=20) -> tuple[str, lis...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...OCAB, **kwargs)         return tokenizer      def get_input_output_texts(self, tokenizer):         input_text = "lower new...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 1

Context: ...ined_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwargs)                 tokeni...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `get_tests_dir`

Occurrences: 3

Context: ...eTokenizer from transformers.testing_utils import get_tests_dir, require_torch, slow  from ...test_tokenization_c...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `get_tokenizer`

Occurrences: 9

Context: ...ity_token_2": "<ent2>"}      @classmethod     def get_tokenizer(cls, task=None, **kwargs):         kwargs.update(...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `input_ids`

Occurrences: 34

Context: ...str = tokenizer_p.convert_ids_to_tokens(tokens_p["input_ids"])                  # Rust correctly handles the ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `input_spm_tokens`

Occurrences: 2

Context: ...t_tokens = tokens + [tokenizer.unk_token]         input_spm_tokens = [149, 116, 40, 410, 40] + [3]         self.asse...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "lower newer"         output_text = "lower newe...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, spm_tokens)          input_tokens = tokens + [tokenizer.unk_token]         input_sp...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `mask_id`

Occurrences: 14

Context: ... pad_id = tokenizer.entity_vocab["[PAD]"]         mask_id = tokenizer.entity_vocab["[MASK]"]          encod...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `max_entity_length`

Occurrences: 5

Context: ...x_length",             max_length=30,             max_entity_length=16,             return_tensors="pt",         )   ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `max_length`

Occurrences: 10

Context: ...ode)      def get_clean_sequence(self, tokenizer, max_length=20) -> tuple[str, list]:         txt = "Beyonce l...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `max_mention_length`

Occurrences: 5

Context: ...g["entity_position_ids"].shape, (1, 16, tokenizer.max_mention_length))      def test_text_pair_no_padding_or_truncatio...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `mluke_dict_integration_testing`

Occurrences: 1

Context: ..._to_ids(input_tokens), input_spm_tokens)      def mluke_dict_integration_testing(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...izer):         input_text = "lower newer"         output_text = "lower newer"         return input_text, output...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `pad_id`

Occurrences: 4

Context: ...marily in Japan."         span = (15, 34)         pad_id = tokenizer.entity_vocab["[PAD]"]         mask_id...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...dded_special_tokens(self):         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_torch, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...30,             max_entity_length=16,             return_tensors="pt",         )          # test words         sel...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `return_token_type_ids`

Occurrences: 18

Context: ..._r.encode_plus(sentence, add_special_tokens=True, return_token_type_ids=True)                 tokens_p = tokenizer_p.enco...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `sentence_pair`

Occurrences: 6

Context: ... sentence = "ISO 639-3 uses the code fas"         sentence_pair = "for the dialects spoken across Iran and アフガニスタ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `setUpClass`

Occurrences: 3

Context: ... = {"cls_token": "<s>"}      @classmethod     def setUpClass(cls):         super().setUpClass()          cls.s...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 26

Context: ...          tokenizer.decode(encoding["input_ids"], spaces_between_special_tokens=False),             "<s> ISO 639-3 uses the code ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `spans_pair`

Occurrences: 6

Context: ...en:Afghanistan"]         spans = [(0, 9)]         spans_pair = [(31, 35), (40, 47), (49, 60)]          encodin...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `special_tokens_map`

Occurrences: 2

Context: ...s(cls):         super().setUpClass()          cls.special_tokens_map = {"entity_token_1": "<ent>", "entity_token_2": "...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `spm_tokens`

Occurrences: 2

Context: ..._tokenizer()         text = "lower newer"         spm_tokens = ["▁l", "ow", "er", "▁new", "er"]         tokens...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_embedded_special_tokens`

Occurrences: 1

Context: ..._pretokenized_inputs(self):         pass      def test_embedded_special_tokens(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_entity_classification_no_padding_or_truncation`

Occurrences: 1

Context: ..., (1, 16, tokenizer.max_mention_length))      def test_entity_classification_no_padding_or_truncation(self):         tokenizer = self.entity_classifica...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_entity_classification_padding_pytorch_tensors`

Occurrences: 1

Context: ...-1, -1, -1]]         )         # fmt: on      def test_entity_classification_padding_pytorch_tensors(self):         tokenizer = self.entity_classifica...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_entity_pair_classification_no_padding_or_truncation`

Occurrences: 1

Context: ... tokenizer.max_mention_length)         )      def test_entity_pair_classification_no_padding_or_truncation(self):         tokenizer = self.entity_pair_token...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_entity_pair_classification_padding_pytorch_tensors`

Occurrences: 1

Context: ...           ]         )         # fmt: on      def test_entity_pair_classification_padding_pytorch_tensors(self):         tokenizer = self.entity_pair_token...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_entity_span_classification_no_padding_or_truncation`

Occurrences: 1

Context: ... tokenizer.max_mention_length)         )      def test_entity_span_classification_no_padding_or_truncation(self):         tokenizer = self.entity_span_token...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_entity_span_classification_padding_pytorch_tensors`

Occurrences: 1

Context: ...ing["entity_end_positions"], [1, 6, 18])      def test_entity_span_classification_padding_pytorch_tensors(self):         tokenizer = self.entity_span_token...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_entity_vocab`

Occurrences: 1

Context: ...l") SAMPLE_ENTITY_VOCAB = get_tests_dir("fixtures/test_entity_vocab.json")   class MLukeTokenizerTest(TokenizerTester...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_if_tokenize_entity_classification_raise_error_with_invalid_inputs`

Occurrences: 1

Context: ...entities, entity_spans=spans + [(0, 9)])      def test_if_tokenize_entity_classification_raise_error_with_invalid_inputs(self):         tokenizer = self.get_tokenizer(tas...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_if_tokenize_entity_pair_classification_raise_error_with_invalid_inputs`

Occurrences: 1

Context: ...   tokenizer(sentence, entity_spans=[0])      def test_if_tokenize_entity_pair_classification_raise_error_with_invalid_inputs(self):         tokenizer = self.get_tokenizer(tas...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_if_tokenize_entity_span_classification_raise_error_with_invalid_inputs`

Occurrences: 1

Context: ...tokenizer(sentence, entity_spans=[0, 0])      def test_if_tokenize_entity_span_classification_raise_error_with_invalid_inputs(self):         tokenizer = self.get_tokenizer(tas...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_if_tokenize_single_text_raise_error_with_invalid_inputs`

Occurrences: 1

Context: ... [[pad_id, pad_id], [mask_id, mask_id]])      def test_if_tokenize_single_text_raise_error_with_invalid_inputs(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_padding_entity_inputs`

Occurrences: 1

Context: ...entence", ".", "</s>"]                 )      def test_padding_entity_inputs(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...      return txt, ids      @unittest.skip     def test_pretokenized_inputs(self):         pass      def test_embedded_specia...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...ke-base"     tokenizer_class = MLukeTokenizer     test_rust_tokenizer = False     from_pretrained_kwargs = {"cls_token"...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model") SAMPLE_ENTITY_VOCAB = get_tests_dir("fixt...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ..., 604, 365, 21392, 201, 1819],         )      def test_sequence_builders(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_single_text_no_padding_or_truncation`

Occurrences: 1

Context: ...k="entity_span_classification"         )      def test_single_text_no_padding_or_truncation(self):         tokenizer = self.tokenizer        ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_single_text_only_entity_spans_no_padding_or_truncation`

Occurrences: 1

Context: ...           ]         )         # fmt: on      def test_single_text_only_entity_spans_no_padding_or_truncation(self):         tokenizer = self.tokenizer        ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_single_text_padding_pytorch_tensors`

Occurrences: 1

Context: ...           ]         )         # fmt: on      def test_single_text_padding_pytorch_tensors(self):         tokenizer = self.tokenizer        ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_text_pair_no_padding_or_truncation`

Occurrences: 1

Context: ..., (1, 16, tokenizer.max_mention_length))      def test_text_pair_no_padding_or_truncation(self):         tokenizer = self.tokenizer        ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_text_pair_only_entity_spans_no_padding_or_truncation`

Occurrences: 1

Context: ...           ]         )         # fmt: on      def test_text_pair_only_entity_spans_no_padding_or_truncation(self):         tokenizer = self.tokenizer        ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_text_pair_padding_pytorch_tensors`

Occurrences: 1

Context: ...           ]         )         # fmt: on      def test_text_pair_padding_pytorch_tensors(self):         tokenizer = self.tokenizer        ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...mport get_tests_dir, require_torch, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ion_mluke import MLukeTokenizer from transformers.testing_utils import get_tests_dir, require_torch, slow  from ....

[View in documentation](test_tokenization_mluke.py_docs.md)

### `token_type_ids`

Occurrences: 9

Context: ...e, return_token_type_ids=True)                  # token_type_ids should put 0 everywhere                 self.asse...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `tokenization_mluke`

Occurrences: 1

Context: ...  import unittest  from transformers.models.mluke.tokenization_mluke import MLukeTokenizer from transformers.testing_u...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...rom_pretrained_id = "studio-ousia/mluke-base"     tokenizer_class = MLukeTokenizer     test_rust_tokenizer = False ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `tokenizer_p`

Occurrences: 3

Context: ...enizer(pretrained_name, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)  ...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `tokenizer_r`

Occurrences: 2

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `tokens_p`

Occurrences: 6

Context: ...True, return_token_type_ids=True)                 tokens_p = tokenizer_p.encode_plus(sentence, add_special_t...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `tokens_p_str`

Occurrences: 2

Context: ...ntion_mask"]),                 )                  tokens_p_str = tokenizer_p.convert_ids_to_tokens(tokens_p["inp...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `tokens_r`

Occurrences: 4

Context: ... = "A, <mask> AllenNLP sentence."                 tokens_r = tokenizer_r.encode_plus(sentence, add_special_t...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `transformers.models.mluke.tokenization_mluke`

Occurrences: 1

Context: ...ations under the License.   import unittest  from transformers.models.mluke.tokenization_mluke import MLukeTokenizer from transformers.testing_u...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...uke.tokenization_mluke import MLukeTokenizer from transformers.testing_utils import get_tests_dir, require_torch, slow  from ....

[View in documentation](test_tokenization_mluke.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ons and # limitations under the License.   import unittest  from transformers.models.mluke.tokenization_mluk...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...kens)          input_tokens = tokens + [tokenizer.unk_token]         input_spm_tokens = [149, 116, 40, 410, 4...

[View in documentation](test_tokenization_mluke.py_docs.md)

### `vocab_file`

Occurrences: 1

Context: ..."task": task})         tokenizer = MLukeTokenizer(vocab_file=SAMPLE_VOCAB, entity_vocab_file=SAMPLE_ENTITY_VOC...

[View in documentation](test_tokenization_mluke.py_docs.md)

