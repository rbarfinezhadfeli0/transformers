# Keywords: test_tokenization_layoutlmv3.py

**File**: `tests/models/layoutlmv3/test_tokenization_layoutlmv3.py`
**Keywords extracted**: 352

---

## Keyword Index

### `AddedToken`

Occurrences: 12

Context: ...ort parameterized  from transformers import (     AddedToken,     LayoutLMv3TokenizerFast,     SpecialTokensMi...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `BatchEncoding`

Occurrences: 4

Context: ...      #     self.assertEqual(len(value) % 8, 0, f"BatchEncoding.{key} is not multiple of 8")                     ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `HuggingFace`

Occurrences: 3

Context: ...# Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `LayoutLMv3TokenizationTest`

Occurrences: 1

Context: ...me__)   @require_tokenizers @require_pandas class LayoutLMv3TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `MODEL_MAPPING`

Occurrences: 2

Context: ...   import torch          from transformers import MODEL_MAPPING, TOKENIZER_MAPPING          MODEL_TOKENIZER_MAPPI...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...ith_special_tokens.__qualname__.split(".")[0] != "PreTrainedTokenizer"                     and "token_type_ids" in toke...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `Sennrich`

Occurrences: 1

Context: ...     super().setUpClass()          # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `SpecialTokensMixin`

Occurrences: 2

Context: ...     AddedToken,     LayoutLMv3TokenizerFast,     SpecialTokensMixin,     is_mlx_available,     is_torch_available,   ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...v3TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/layoutlmv3-...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...on_common import (     SMALL_TRAINING_CORPUS,     TokenizerTesterMixin,     merge_model_tokenizer_mappings, )   logger =...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ....models.layoutlmv3.tokenization_layoutlmv3 import VOCAB_FILES_NAMES, LayoutLMv3Tokenizer from transformers.testing_ut...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...       self.assertRaises(                         ValueError,                         tokenizer.__call__,     ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `add_prefix_space`

Occurrences: 10

Context: ..."]         tokens = tokenizer.tokenize(text)  # , add_prefix_space=True)         self.assertListEqual(tokens, bpe_to...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `add_special_tokens`

Occurrences: 71

Context: ...r _ in range(len(question.split()))],             add_special_tokens=False,         )         text_2 = tokenizer.encod...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `add_tokens`

Occurrences: 4

Context: ...dddddddd"]                 added_toks = tokenizer.add_tokens(new_toks)                 vocab_size_2 = tokenize...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `add_visual_labels`

Occurrences: 4

Context: ...izer.from_pretrained("microsoft/layoutlmv3-base", add_visual_labels=False)         encoding = tokenizer_p(words, boxe...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `added_tokens`

Occurrences: 11

Context: ...al_tokens=True,                 )                 added_tokens = tokenizer_r.num_special_tokens_to_add(False)   ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `added_tokens_encoder`

Occurrences: 2

Context: ...n}" for token in tokens_to_add + list(tokenizer_s.added_tokens_encoder.keys())]         words_without_space = tokens_to_...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `added_toks`

Occurrences: 2

Context: ...", "bbbbbb", "cccccccccdddddddd"]                 added_toks = tokenizer.add_tokens(new_toks)                 ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ..._pretrained(                     pretrained_name, additional_special_tokens=added_tokens, **kwargs                 )         ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `after_tokenizer`

Occurrences: 3

Context: ...izer.save_pretrained(tmpdirname)                  after_tokenizer = tokenizer.__class__.from_pretrained(tmpdirname)...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `after_tokens`

Occurrences: 2

Context: ...ass__.from_pretrained(tmpdirname)                 after_tokens = after_tokenizer.encode(words, boxes=boxes, add_...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `after_vocab`

Occurrences: 2

Context: ...=boxes, add_special_tokens=False)                 after_vocab = after_tokenizer.get_vocab()                 sel...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `all_size`

Occurrences: 3

Context: ...vocab_size = tokenizer.vocab_size                 all_size = len(tokenizer)                  self.assertNotE...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `all_special_tokens_extended`

Occurrences: 11

Context: ...  self.assertSequenceEqual(             tokenizer.all_special_tokens_extended,             new_tokenizer.all_special_tokens_ext...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `assert_batch_padded_input_match`

Occurrences: 8

Context: ...x_length",                 )                 self.assert_batch_padded_input_match(input_r, input_p, max_length, pad_token_id)      ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `assert_padded_input_match`

Occurrences: 10

Context: ...ength, padding="max_length")                 self.assert_padded_input_match(input_r, input_p, max_length, pad_token_id)      ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `attached_sequences`

Occurrences: 6

Context: ...=boxes, add_special_tokens=False)                 attached_sequences = tokenizer.encode(words, boxes=boxes, add_specia...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `attention_mask`

Occurrences: 27

Context: ...= left_padded_token_type_ids                  if "attention_mask" in tokenizer.model_input_names:                 ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `backend_tokenizer`

Occurrences: 4

Context: ...ted_result = " this is the"          if tokenizer.backend_tokenizer.normalizer is not None:             expected_resu...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `batch_encode`

Occurrences: 1

Context: ...erflowing(self):         """         When calling batch_encode with multiple sequences, it can return different ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `batch_encode_plus`

Occurrences: 33

Context: ...es_batch()                  input_r = tokenizer_r.batch_encode_plus(                     words,                     b...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `batch_encoded_sequence`

Occurrences: 3

Context: ...boxes=boxes, return_tensors="pt")                 batch_encoded_sequence = tokenizer.batch_encode_plus(                   ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `bbox_first`

Occurrences: 2

Context: ...econd_sequence                 )                  bbox_first = [[0, 0, 0, 0]] * (len(seq0_input_ids) - 2)     ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `bbox_first_sequence`

Occurrences: 4

Context: ..., 0]] * (len(seq0_input_ids) - 2)                 bbox_first_sequence = bbox_first + tokenizer(seq_1, boxes=boxes_1, ad...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `bbox_longest_sequence`

Occurrences: 3

Context: ...      )["bbox"][-(2 + stride) :]                  bbox_longest_sequence = (                     bbox_first_sequence if le...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `bbox_second`

Occurrences: 2

Context: ...=False                 )["bbox"]                  bbox_second = [[0, 0, 0, 0]] * len(seq0_input_ids)           ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `bbox_second_sequence`

Occurrences: 4

Context: ..., 0, 0, 0]] * len(seq0_input_ids)                 bbox_second_sequence = (                     bbox_second + tokenizer(s...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `before_tokens`

Occurrences: 2

Context: ... tmpdirname = tempfile.mkdtemp()                  before_tokens = tokenizer.encode(words, boxes=boxes, add_specia...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `before_vocab`

Occurrences: 2

Context: ...=boxes, add_special_tokens=False)                 before_vocab = tokenizer.get_vocab()                 tokenizer...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `boxes_batched`

Occurrences: 2

Context: ...iny", "input"],                 ]                 boxes_batched = [[[i, i, i, i] for i in range(len(words_item))]...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `boxes_example`

Occurrences: 8

Context: ...       tokenizer.encode_plus(words_example, boxes=boxes_example)                     for words_example, boxes_exa...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ..._tokens_map)         text = "lower newer"         bpe_tokens = ["Ġlow", "er", "Ġ", "n", "e", "w", "er"]       ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 6

Context: ...l_tokens=False)          encoded_pair = tokenizer.build_inputs_with_special_tokens(text, text_2)          assert encoded_pair == [0]...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `class_signature`

Occurrences: 2

Context: ...         # Test with a special tokens map         class_signature = inspect.signature(tokenizer.__class__)         ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 5

Context: ...gth=5):         toks = [(i, tokenizer.decode([i], clean_up_tokenization_spaces=False)) for i in range(len(tokenizer))]         t...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `cls_id`

Occurrences: 2

Context: ...zer.cls_token: "<cls>"}             )             cls_id = new_tokenizer.get_vocab()["<cls>"]             ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...st_seq2seq = False     from_pretrained_kwargs = {"cls_token": "<s>"}      def get_words_and_boxes(self):     ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...cls>")             self.assertEqual(new_tokenizer.cls_token_id, cls_id)          # Create a new mapping from the...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...in the MODEL_TOKENIZER_MAPPING")                  config_class, model_class = MODEL_TOKENIZER_MAPPING[tokenizer....

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `convert_batch_encode_plus_format_to_encode_plus`

Occurrences: 4

Context: ...qual(                     encoded_sequences, self.convert_batch_encode_plus_format_to_encode_plus(encoded_sequences_batch)                 )       ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 7

Context: ...ids, ids_2)                  tokens_2 = tokenizer.convert_ids_to_tokens(ids)                 self.assertNotEqual(len(toke...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...2, 15, 19]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      @slow     d...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `cr_output`

Occurrences: 3

Context: ..._p.encode(words, boxes=boxes)                     cr_output = tokenizer_cr.encode(words, boxes=boxes)        ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `decoded_input`

Occurrences: 4

Context: ....assertEqual(len(inputs["input_ids"]), 2)         decoded_input = new_tokenizer.decode(inputs["input_ids"][0], sk...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `deprecation_warnings`

Occurrences: 4

Context: ... Reset warnings                         tokenizer.deprecation_warnings = {}                         with self.assertLogs...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `do_lower_case`

Occurrences: 17

Context: ...: list[LayoutLMv3Tokenizer] = self.get_tokenizers(do_lower_case=False)         for tokenizer in tokenizers:      ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `dropped_encoded_inputs`

Occurrences: 2

Context: ...code(words, boxes=boxes, truncation=True)         dropped_encoded_inputs = tokenizer.encode(words, boxes=boxes, truncation...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `empty_tokens`

Occurrences: 2

Context: ...self.get_words_and_boxes()                      # empty_tokens = tokenizer([""], [[]], padding=True, pad_to_mult...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `encode_plus`

Occurrences: 46

Context: ..._id                  encoded_sequence = tokenizer.encode_plus(words, boxes=boxes, return_special_tokens_mask=Tr...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ..., boxes=boxes, add_special_tokens=False)          encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `encoded_sequence`

Occurrences: 26

Context: ...ing_idx = tokenizer.pad_token_id                  encoded_sequence = tokenizer.encode_plus(words, boxes=boxes, retur...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `encoded_sequence_dict`

Occurrences: 6

Context: ...=boxes, add_special_tokens=False)                 encoded_sequence_dict = tokenizer.encode_plus(                     word...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `encoded_sequence_w_special`

Occurrences: 6

Context: ...ix_space=False,                 )                 encoded_sequence_w_special = encoded_sequence_dict["input_ids"]             ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `encoded_sequences`

Occurrences: 7

Context: ...self.get_words_and_boxes_batch()                  encoded_sequences = [                     tokenizer.encode_plus(wor...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `encoded_sequences_batch`

Occurrences: 6

Context: ...p(words, boxes)                 ]                 encoded_sequences_batch = tokenizer.batch_encode_plus(words, is_pair=Fals...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `encoded_sequences_batch_padded`

Occurrences: 2

Context: ...(words, boxes)                 ]                  encoded_sequences_batch_padded = tokenizer.batch_encode_plus(                   ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `encoded_sequences_padded`

Occurrences: 2

Context: ..._token_padding(tokenizer, words)                  encoded_sequences_padded = [                     tokenizer.encode_plus(   ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `encoded_special_token`

Occurrences: 3

Context: ...ens({"cls_token": special_token})                 encoded_special_token = tokenizer.encode(                     [special_...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `encoding_fast`

Occurrences: 2

Context: ...kenizer_fast = self.get_rust_tokenizer()          encoding_fast = tokenizer_fast(             words,             ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `encoding_p`

Occurrences: 12

Context: ...0, 0, 0, 0, 0, 0, 0, 0, 0]}  # fmt: skip          encoding_p = tokenizer_p(words, boxes=boxes, padding="max_le...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `encoding_r`

Occurrences: 12

Context: ...xes, padding="max_length", max_length=20)         encoding_r = tokenizer_r(words, boxes=boxes, padding="max_le...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `encoding_slow`

Occurrences: 2

Context: ...   tokenizer_slow = self.get_tokenizer()          encoding_slow = tokenizer_slow(             words,             ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...r.vocab_size - 1)                  new_toks_2 = {"eos_token": ">>>>|||<||<<|<<", "pad_token": "<<<<<|||>|>>>>...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...            self.assertEqual(tokens[0], tokenizer.eos_token_id)                 self.assertEqual(tokens[-2], tok...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `expected_result`

Occurrences: 8

Context: ...input_ids"][0], skip_special_tokens=True)         expected_result = " this is the"          if tokenizer.backend_to...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `expected_results`

Occurrences: 18

Context: ...ords, boxes = self.get_words_and_boxes()          expected_results = {'input_ids': [0, 795, 13964, 2, 1, 1, 1, 1, 1,...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `filtered_sequence`

Occurrences: 6

Context: ...len(encoded_sequence_w_special))                  filtered_sequence = [                     (x if not special_tokens_...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `from_pretrained`

Occurrences: 21

Context: ...cls.tmpdirname         return cls.tokenizer_class.from_pretrained(pretrained_name, **kwargs)      @classmethod     ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/layoutlmv3-base"     tokenizer_class...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...ecial_tokens = False     test_seq2seq = False     from_pretrained_kwargs = {"cls_token": "<s>"}      def get_words_and_box...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...additional_special_tokens=added_tokens, **kwargs, from_slow=True                     )                     to...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_clean_sequence`

Occurrences: 3

Context: ...st_alignment_methods(self):         pass      def get_clean_sequence(self, tokenizer, with_prefix_space=False, max_len...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_empty_question_words_and_boxes`

Occurrences: 2

Context: ...,         ]          return words, boxes      def get_empty_question_words_and_boxes(self):         question = ""         words = ["te...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_empty_question_words_and_boxes_batch`

Occurrences: 2

Context: ...]          return question, words, boxes      def get_empty_question_words_and_boxes_batch(self):         questions = ["what's his name?", "...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_empty_words_and_boxes`

Occurrences: 2

Context: ...          return questions, words, boxes      def get_empty_words_and_boxes(self):         words = ["test", "empty", ""]     ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_empty_words_and_boxes_batch`

Occurrences: 2

Context: ... 437, 129]]          return words, boxes      def get_empty_words_and_boxes_batch(self):         words = [["test", "empty", ""], ["...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...       is_using_common_embeddings = hasattr(model.get_input_embeddings(), "weight")                 assert (            ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "lower new...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ge_model_tokenizer_mappings, )   logger = logging.get_logger(__name__)   @require_tokenizers @require_pandas c...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_question_words_and_boxes`

Occurrences: 8

Context: ...,         ]          return words, boxes      def get_question_words_and_boxes(self):         question = "what's his name?"     ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_question_words_and_boxes_batch`

Occurrences: 3

Context: ...]          return question, words, boxes      def get_question_words_and_boxes_batch(self):         questions = ["what's his name?", "...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 7

Context: ...trained_name, **kwargs)      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_tokenizer`

Occurrences: 10

Context: ...rite("\n".join(merges))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_tokenizers`

Occurrences: 24

Context: ...     tokenizers: list[LayoutLMv3Tokenizer] = self.get_tokenizers(do_lower_case=False)         for tokenizer in tok...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...s=False)                 before_vocab = tokenizer.get_vocab()                 tokenizer.save_pretrained(tmpdi...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_words_and_boxes`

Occurrences: 26

Context: ...pretrained_kwargs = {"cls_token": "<s>"}      def get_words_and_boxes(self):         words = ["lower", "newer"]        ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `get_words_and_boxes_batch`

Occurrences: 13

Context: ... 441, 287]]          return words, boxes      def get_words_and_boxes_batch(self):         words = [["lower", "newer"], ["new...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `i_no`

Occurrences: 2

Context: ...key in no_special_tokens:                     for i_no, i_with in zip(no_special_tokens[key], with_speci...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `i_with`

Occurrences: 2

Context: ... no_special_tokens:                     for i_no, i_with in zip(no_special_tokens[key], with_special_token...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `ids_f`

Occurrences: 4

Context: ...(words_with_space, boxes=boxes).input_ids         ids_f = tokenizer_f(words_with_space, boxes=boxes).inpu...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `ids_s`

Occurrences: 4

Context: ...er_f.add_tokens(tokens_to_add_formatted)          ids_s = tokenizer_s(words_with_space, boxes=boxes).inpu...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `information_first_truncated`

Occurrences: 10

Context: ...         )                     )                  information_first_truncated = tokenizer(                     question_0,     ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `information_second_truncated`

Occurrences: 10

Context: ..._token_bbox_first_sequence_slow)                  information_second_truncated = tokenizer(                     question_0,     ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...          self.assertIn(parameter_name, tokenizer.init_kwargs)      def test_build_inputs_with_special_tokens(s...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ...t_tokens = tokens + [tokenizer.unk_token]         input_bpe_tokens = [14, 15, 10, 9, 3, 2, 15, 19]         self.asse...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...=boxes, add_special_tokens=True)                  input_dict = tokenizer.encode_plus(words, boxes=boxes, add_s...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `input_ids`

Occurrences: 124

Context: ... return_special_tokens_mask=True)                 input_ids = encoded_sequence["input_ids"]                 s...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `input_p`

Occurrences: 64

Context: ...max_length, padding="max_length")                 input_p = tokenizer_p.encode(words, boxes=boxes, max_leng...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `input_pair`

Occurrences: 3

Context: ...=boxes, add_special_tokens=False)                 input_pair = tokenizer_p.encode(words, boxes=boxes, add_spec...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `input_pairs_p`

Occurrences: 2

Context: ...qual(input_p[key], input_r[key])                  input_pairs_p = tokenizer_p.encode_plus(words, boxes=boxes)    ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `input_pairs_r`

Occurrences: 2

Context: ...p.encode_plus(words, boxes=boxes)                 input_pairs_r = tokenizer_r.encode_plus(words, boxes=boxes)    ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `input_r`

Occurrences: 68

Context: ...oxes = self.get_words_and_boxes()                 input_r = tokenizer_r.encode(words, boxes=boxes, max_leng...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `input_simple`

Occurrences: 5

Context: ...oxes = self.get_words_and_boxes()                 input_simple = tokenizer_p.encode(words, boxes=boxes, add_spec...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "lower newer"         output_text = "lower newe...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + [tokenizer.unk_token]         input_bp...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `inspect`

Occurrences: 4

Context: ...ions and # limitations under the License.  import inspect import json import os import re import shutil imp...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...onfig = config_class()                  if config.is_encoder_decoder or config.pad_token_id is None:                  ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `is_fast`

Occurrences: 1

Context: ...nizer in tokenizers:             if not tokenizer.is_fast:                 continue             with self.s...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `is_mlx_available`

Occurrences: 2

Context: ...outLMv3TokenizerFast,     SpecialTokensMixin,     is_mlx_available,     is_torch_available,     logging, ) from tran...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `is_pair`

Occurrences: 13

Context: ... list(zip(questions, words)),                     is_pair=True,                     boxes=boxes,           ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...    SpecialTokensMixin,     is_mlx_available,     is_torch_available,     logging, ) from transformers.models.layoutlm...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `is_using_common_embeddings`

Occurrences: 2

Context: ...lary size in its embedding matrix                 is_using_common_embeddings = hasattr(model.get_input_embeddings(), "weight")...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `json`

Occurrences: 2

Context: ...tations under the License.  import inspect import json import os import re import shutil import tempfile...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `left_padded_attention_mask`

Occurrences: 2

Context: ...ed_sequence["attention_mask"]                     left_padded_attention_mask = left_padded_sequence["attention_mask"]         ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `left_padded_input_ids`

Occurrences: 3

Context: ...s=boxes, **tokenizer_kwargs_left)                 left_padded_input_ids = left_padded_sequence["input_ids"]              ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `left_padded_sequence`

Occurrences: 5

Context: ...gs_left["padding_side"] = "left"                  left_padded_sequence = tokenizer.encode_plus(words, boxes=boxes, **tok...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `left_padded_sequence_length`

Occurrences: 2

Context: ...d_sequence["special_tokens_mask"]                 left_padded_sequence_length = len(left_padded_input_ids)                  sel...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `left_padded_special_tokens_mask`

Occurrences: 2

Context: ...left_padded_sequence["input_ids"]                 left_padded_special_tokens_mask = left_padded_sequence["special_tokens_mask"]    ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `left_padded_token_type_ids`

Occurrences: 2

Context: ...ed_sequence["token_type_ids"]                     left_padded_token_type_ids = left_padded_sequence["token_type_ids"]         ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `longest_first`

Occurrences: 8

Context: ...                  for truncation_state in [True, "longest_first", "only_first"]:                             with...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `max_len`

Occurrences: 1

Context: ...d_load_tokenizer(self):         # safety check on max_len default value so we are sure the test works      ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `max_len_sentences_pair`

Occurrences: 2

Context: ...ngle_sentence)         self.assertEqual(tokenizer.max_len_sentences_pair, new_tokenizer.max_len_sentences_pair)          #...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `max_len_single_sentence`

Occurrences: 2

Context: ...n-pair inputs.         self.assertEqual(tokenizer.max_len_single_sentence, new_tokenizer.max_len_single_sentence)         s...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `max_length`

Occurrences: 136

Context: ...  tokenizer_kwargs_right = {                     "max_length": sequence_length + padding_size,                ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `maximum_length`

Occurrences: 4

Context: ...quences_batch)                 )                  maximum_length = len(                     max([encoded_sequence[...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `merge_model_tokenizer_mappings`

Occurrences: 2

Context: ...LL_TRAINING_CORPUS,     TokenizerTesterMixin,     merge_model_tokenizer_mappings, )   logger = logging.get_logger(__name__)   @req...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `min_length`

Occurrences: 4

Context: ...okenizer, with_prefix_space=False, max_length=20, min_length=5):         toks = [(i, tokenizer.decode([i], cle...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `mlx.core`

Occurrences: 1

Context: ...        if is_mlx_available():             import mlx.core as mx              tokenizer_return_type.append("...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...OKENIZER_MAPPING")                  config_class, model_class = MODEL_TOKENIZER_MAPPING[tokenizer.__class__]   ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `model_input_names`

Occurrences: 11

Context: ...                 if "token_type_ids" in tokenizer.model_input_names:                     token_type_ids = encoded_seq...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `model_main_input_name`

Occurrences: 1

Context: ...      input_r, input_p, max_length, pad_token_id, model_main_input_name="inputs"                 )      def test_batch_en...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `model_max_length`

Occurrences: 39

Context: ..."):                 self.assertNotEqual(tokenizer.model_max_length, 42)          # Now let's start the test         ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `new_encoded_inputs`

Occurrences: 5

Context: ...12)          for i in range(12, 512):             new_encoded_inputs = tokenizer.encode(words, boxes=boxes, max_length...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `new_id`

Occurrences: 2

Context: ...ecial_token], new_special_token)                  new_id = new_tokenizer.get_vocab()[new_special_token]   ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `new_special_token`

Occurrences: 3

Context: ...cial_token in special_tokens_map:                 new_special_token = getattr(new_tokenizer, token)                 s...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `new_special_token_str`

Occurrences: 3

Context: ...token_str = special_token.content                 new_special_token_str = special_tokens_map[special_token_str]          ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `new_tokenizer`

Occurrences: 26

Context: ...    tokenizer = self.get_rust_tokenizer()         new_tokenizer = tokenizer.train_new_from_iterator(SMALL_TRAININ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `new_toks`

Occurrences: 6

Context: ...ssertEqual(vocab_size, all_size)                  new_toks = ["aaaaa", "bbbbbb", "cccccccccdddddddd"]       ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...# This should not fail                 with torch.no_grad():  # saves some time                     model(*...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `no_padding`

Occurrences: 3

Context: ...input_ids)                  # Test 'longest' and 'no_padding' don't do anything                 tokenizer.padd...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `no_special_tokens`

Occurrences: 10

Context: ...es()                 # tokenize()                 no_special_tokens = tokenizer_r.tokenize(" ".join(words), add_speci...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `normal_tokens`

Occurrences: 6

Context: ...g=True, pad_to_multiple_of=8)                     normal_tokens = tokenizer(words, boxes=boxes, padding=True, pad...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `normalize_str`

Occurrences: 2

Context: ...d_result = tokenizer.backend_tokenizer.normalizer.normalize_str(expected_result)         self.assertEqual(expecte...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `not_padded_input_ids`

Occurrences: 6

Context: ...kens_mask=True,                 )                 not_padded_input_ids = not_padded_sequence["input_ids"]               ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `not_padded_sequence`

Occurrences: 6

Context: ...tokenizer.padding_side = "right"                  not_padded_sequence = tokenizer.encode_plus(                     word...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `not_padded_sequence_length`

Occurrences: 4

Context: ...d_sequence["special_tokens_mask"]                 not_padded_sequence_length = len(not_padded_input_ids)                  self...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `not_padded_special_tokens_mask`

Occurrences: 4

Context: ...not_padded_sequence["input_ids"]                  not_padded_special_tokens_mask = not_padded_sequence["special_tokens_mask"]     ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 10

Context: ...lf.assertEqual(                         tokenizer.num_special_tokens_to_add(pair=False), len(attached_sequences) - len(sequen...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...      if is_torch_available():             import numpy as np             import torch              token...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `offset_mapping`

Occurrences: 2

Context: ...e)                 offsets = tokens_with_offsets["offset_mapping"]                  # Assert there is the same num...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `only_first`

Occurrences: 6

Context: ...    padding=True,                     truncation="only_first",                     return_tensors=returned_ten...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `only_label_first_subword`

Occurrences: 2

Context: ...         "microsoft/layoutlmv3-base",             only_label_first_subword=False,             add_visual_labels=False,      ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `only_second`

Occurrences: 5

Context: ...boxes=boxes_2, padding=padding_state, truncation="only_second"                         )                       ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ...[[i, i, i, i] for i in range(len(words))]         output_ids = tokenizer.encode(words, boxes=boxes, add_specia...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `output_p`

Occurrences: 4

Context: ...with_special_tokens(input_simple)                 output_p = tokenizer_p.build_inputs_with_special_tokens(in...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `output_r`

Occurrences: 4

Context: ...                # Generate output                 output_r = tokenizer_r.build_inputs_with_special_tokens(in...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `output_tensor_type`

Occurrences: 8

Context: ...self):         tokenizer_return_type = []         output_tensor_type = []          if is_torch_available():           ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `output_text`

Occurrences: 4

Context: ...izer):         input_text = "lower newer"         output_text = "lower newer"         return input_text, output...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `output_txt`

Occurrences: 6

Context: ... t in toks]          # Ensure consistency         output_txt = tokenizer.decode(toks_ids, clean_up_tokenizatio...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `overflow_first_sequence`

Occurrences: 3

Context: ...econd_sequence                 )                  overflow_first_sequence = (                     tokenizer(seq_0, boxes=bo...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `overflow_longest_sequence`

Occurrences: 3

Context: ...(2 + stride) :]                 )                 overflow_longest_sequence = (                     overflow_first_sequence i...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `overflow_second_sequence`

Occurrences: 3

Context: ...e)["input_ids"]                 )                 overflow_second_sequence = (                     tokenizer(seq_0, boxes=bo...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 2

Context: ...  )                  for key in filter(lambda x: "overflow_to_sample_mapping" not in x, tokens.keys()):                     if...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `overflowing_bbox`

Occurrences: 17

Context: ...bbox = information["bbox"][0]                     overflowing_bbox = information["bbox"][1]                     self...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `overflowing_token_bbox_first_sequence_fast`

Occurrences: 3

Context: ...w = [[0, 0, 0, 0]] * (2 + stride)                 overflowing_token_bbox_first_sequence_fast = [[0, 0, 0, 0]] * (2 + stride) + tokenizer(     ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `overflowing_token_bbox_first_sequence_slow`

Occurrences: 2

Context: ...add_special_tokens=False)["bbox"]                 overflowing_token_bbox_first_sequence_slow = [[0, 0, 0, 0]] * (2 + stride)                 o...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `overflowing_token_bbox_longest_sequence_fast`

Occurrences: 3

Context: ...second_sequence                 )                 overflowing_token_bbox_longest_sequence_fast = (                     overflowing_token_bbox_fi...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `overflowing_token_bbox_second_sequence_fast`

Occurrences: 3

Context: ...       )["bbox"][-(2 + stride) :]                 overflowing_token_bbox_second_sequence_fast = [[0, 0, 0, 0]] * len(seq0_input_ids) + tokenize...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `overflowing_token_bbox_second_sequence_slow`

Occurrences: 2

Context: ...e)["bbox"][:-2]                 )                 overflowing_token_bbox_second_sequence_slow = tokenizer(                     seq_1, boxes=box...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `overflowing_token_boxes`

Occurrences: 3

Context: ...  overflowing_bbox = information_first_truncated["overflowing_token_boxes"]                     bbox = information_first_tr...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `overflowing_tokens`

Occurrences: 27

Context: ...= information["input_ids"][0]                     overflowing_tokens = information["input_ids"][1]                    ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `p_output`

Occurrences: 3

Context: ... for _ in range(len(words))]                      p_output = tokenizer_p.encode(words, boxes=boxes)         ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 6

Context: ...mpty_tokens = tokenizer([""], [[]], padding=True, pad_to_multiple_of=8)                     normal_tokens = tokenizer(...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...   new_toks_2 = {"eos_token": ">>>>|||<||<<|<<", "pad_token": "<<<<<|||>|>>>>|>"}                 added_toks_...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `pad_token_box`

Occurrences: 1

Context: ...   question.split(),             boxes=[tokenizer.pad_token_box for _ in range(len(question.split()))],          ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `pad_token_id`

Occurrences: 37

Context: ...           self.assertEqual(tokens[-2], tokenizer.pad_token_id)      @require_tokenizers     def test_encode_dec...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `padded_sequence`

Occurrences: 6

Context: ...ce_length = len(encoded_sequence)                 padded_sequence = tokenizer.encode(                     words, bo...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `padded_sequence_left`

Occurrences: 6

Context: ...  tokenizer.padding_side = "left"                 padded_sequence_left = tokenizer.encode(words, boxes=boxes, padding="l...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `padded_sequence_left_length`

Occurrences: 4

Context: ..., boxes=boxes, padding="longest")                 padded_sequence_left_length = len(padded_sequence_left)                 asser...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `padded_sequence_length`

Occurrences: 4

Context: ...ng="max_length"                 )                 padded_sequence_length = len(padded_sequence)                 assert seq...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `padded_sequence_right`

Occurrences: 6

Context: ... tokenizer.padding_side = "right"                 padded_sequence_right = tokenizer.encode(words, boxes=boxes, padding=Tr...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `padded_sequence_right_length`

Occurrences: 4

Context: ...words, boxes=boxes, padding=True)                 padded_sequence_right_length = len(padded_sequence_right)                 asse...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `padding_idx`

Occurrences: 6

Context: ...                padding_size = 10                 padding_idx = tokenizer.pad_token_id                  encoded...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `padding_side`

Occurrences: 12

Context: ...ding' don't do anything                 tokenizer.padding_side = "right"                  not_padded_sequence = ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `padding_size`

Occurrences: 20

Context: ..._token_padding(tokenizer, words)                  padding_size = 10                 padding_idx = tokenizer.pad_...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `padding_state`

Occurrences: 14

Context: ...lse [False]                 )                 for padding_state in padding_strategies:                     with s...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `padding_strategies`

Occurrences: 4

Context: ...      )                  # Simple                 padding_strategies = (                     [False, True, "longest"] ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `parameter_name`

Occurrences: 2

Context: ...    tokenizer = self.get_tokenizer()          for parameter_name, parameter in signature.parameters.items():      ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...port shutil import tempfile import unittest  from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...                )                  # We add dummy pixel_values keys (as LayoutLMv3 actually also requires a feat...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `prepare_for_model`

Occurrences: 3

Context: ... tokenizer in tokenizers:             # only test prepare_for_model for the slow tokenizer             if tokenizer._...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `prepared_input_dict`

Occurrences: 2

Context: ...oxes = self.get_words_and_boxes()                 prepared_input_dict = tokenizer.prepare_for_model(words, boxes=boxes,...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `pretrained_name`

Occurrences: 42

Context: ...es))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `r_output`

Occurrences: 4

Context: ...1000] for _ in range(len(words))]                 r_output = tokenizer_r.encode(words, boxes=boxes)         ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `require_pandas`

Occurrences: 2

Context: ...izer from transformers.testing_utils import (     require_pandas,     require_tokenizers,     require_torch,     s...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...rs.testing_utils import (     require_pandas,     require_tokenizers,     require_torch,     slow, )  from ...test_tok...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...(     require_pandas,     require_tokenizers,     require_torch,     slow, )  from ...test_tokenization_common im...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `return_offsets_mapping`

Occurrences: 2

Context: ...urn_special_tokens_mask=True,                     return_offsets_mapping=True,                     add_special_tokens=True...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 11

Context: ...boxes, max_length=512, truncation=True, stride=3, return_overflowing_tokens=True                 )                 input_r = ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 9

Context: ...uence = tokenizer.encode_plus(words, boxes=boxes, return_special_tokens_mask=True)                 input_ids = encoded_sequenc...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...uence = tokenizer.encode_plus(words, boxes=boxes, return_tensors="pt")                 batch_encoded_sequence = to...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ...           output = tokenizer(words, boxes=boxes, return_token_type_ids=True)                  # Assert that the token ty...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `return_type`

Occurrences: 8

Context: ...f.get_empty_words_and_boxes()                 for return_type, target_type in zip(tokenizer_return_type, output...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `returned_tensor`

Occurrences: 3

Context: ...tokenizer.__class__.__name__})"):                 returned_tensor = "pt"                  # Single example         ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `right_padded_attention_mask`

Occurrences: 2

Context: ...ed_sequence["attention_mask"]                     right_padded_attention_mask = right_padded_sequence["attention_mask"]        ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `right_padded_input_ids`

Occurrences: 3

Context: ...=boxes, **tokenizer_kwargs_right)                 right_padded_input_ids = right_padded_sequence["input_ids"]             ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `right_padded_sequence`

Occurrences: 5

Context: ..._right["padding_side"] = "right"                  right_padded_sequence = tokenizer.encode_plus(words, boxes=boxes, **tok...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `right_padded_sequence_length`

Occurrences: 2

Context: ...d_sequence["special_tokens_mask"]                 right_padded_sequence_length = len(right_padded_input_ids)                  se...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `right_padded_special_tokens_mask`

Occurrences: 2

Context: ...ght_padded_sequence["input_ids"]                  right_padded_special_tokens_mask = right_padded_sequence["special_tokens_mask"]   ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `right_padded_token_type_ids`

Occurrences: 2

Context: ...ed_sequence["token_type_ids"]                     right_padded_token_type_ids = right_padded_sequence["token_type_ids"]        ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...s, boxes=boxes, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(words, boxes=boxes, add_s...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `rust_tokenizer`

Occurrences: 3

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          words, boxes...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 10

Context: ...se"     tokenizer_class = LayoutLMv3Tokenizer     rust_tokenizer_class = LayoutLMv3TokenizerFast     test_rust_tokenizer...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...= tokenizer.get_vocab()                 tokenizer.save_pretrained(tmpdirname)                  after_tokenizer = to...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `sequence_ids`

Occurrences: 4

Context: ...es=boxes)                 self.assertIn(0, output.sequence_ids())                  output = tokenizer(seq_0, seq...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `sequence_length`

Occurrences: 18

Context: ...d_sequence["special_tokens_mask"]                 sequence_length = len(input_ids)                  # Test 'longest...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...questions, words, boxes      @classmethod     def setUpClass(cls):         super().setUpClass()          # Ada...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...rt inspect import json import os import re import shutil import tempfile import unittest  from parameteriz...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `simple_num_special_tokens_to_add`

Occurrences: 5

Context: ...ained(pretrained_name, **kwargs)                  simple_num_special_tokens_to_add = tokenizer_r.num_special_tokens_to_add(pair=Fals...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `single_word`

Occurrences: 3

Context: ....normalized                         and candidate.single_word == special_token.single_word                     ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...decoded = tokenizer.decode(encoded_special_token, skip_special_tokens=True)                 self.assertTrue(special_tok...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `space_between_special_tokens`

Occurrences: 3

Context: ...d the way it's decoded by the fast tokenizers     space_between_special_tokens = False     test_seq2seq = False     from_pretrai...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 1

Context: ...              decoded = tokenizer.decode(encoded, spaces_between_special_tokens=self.space_between_special_tokens)               ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `special_token`

Occurrences: 26

Context: ...{tokenizer.__class__.__name__}"):                 special_token = "[SPECIAL_TOKEN]"                 special_token...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `special_token_box`

Occurrences: 2

Context: ...special_token = "[SPECIAL_TOKEN]"                 special_token_box = [1000, 1000, 1000, 1000]                  token...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `special_token_id`

Occurrences: 4

Context: ...zer_r.encode(words, boxes=boxes)                  special_token_id = tokenizer_r.encode(                     ["<spec...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `special_token_str`

Occurrences: 2

Context: ...the user has requested to change.                 special_token_str = special_token.content                 new_speci...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `special_tokens`

Occurrences: 2

Context: ...            # Assert there is online added_tokens special_tokens                 self.assertEqual(sum(tokens_with_...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `special_tokens_list`

Occurrences: 4

Context: ... tokens defined in the original tokenizer         special_tokens_list = SpecialTokensMixin.SPECIAL_TOKENS_ATTRIBUTES.co...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `special_tokens_map`

Occurrences: 17

Context: ..."\u0120l o", "\u0120lo w", "e r", ""]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `special_tokens_mask`

Occurrences: 20

Context: ...s = encoded_sequence["input_ids"]                 special_tokens_mask = encoded_sequence["special_tokens_mask"]        ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `target_type`

Occurrences: 8

Context: ...ords_and_boxes()                 for return_type, target_type in zip(tokenizer_return_type, output_tensor_type)...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ort json import os import re import shutil import tempfile import unittest  from parameterized import parame...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_add_special_tokens`

Occurrences: 1

Context: ...== [0] + text + [2] + [2] + text_2 + [2]      def test_add_special_tokens(self):         tokenizers: list[LayoutLMv3Tokeniz...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_add_tokens_tokenizer`

Occurrences: 1

Context: ...assertTrue(special_token not in decoded)      def test_add_tokens_tokenizer(self):         tokenizers: list[LayoutLMv3Tokeniz...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_added_token_with_space_before`

Occurrences: 1

Context: ...         return words, boxes, output_ids      def test_added_token_with_space_before(self):         tokenizer_s = self.get_tokenizer()...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_alignment_methods`

Occurrences: 1

Context: ...DO: overwrite this very extensive test.")     def test_alignment_methods(self):         pass      def get_clean_sequence(s...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_batch_encode_dynamic_overflowing`

Occurrences: 1

Context: ...in_input_name="inputs"                 )      def test_batch_encode_dynamic_overflowing(self):         """         When calling batch_enc...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_batch_encode_plus_batch_sequence_length`

Occurrences: 1

Context: ...ncoded_sequences_1, encoded_sequences_2)      def test_batch_encode_plus_batch_sequence_length(self):         # Tests that all encoded values ha...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_batch_encode_plus_overflowing_tokens`

Occurrences: 1

Context: ...lus does not handle overflowing tokens.")     def test_batch_encode_plus_overflowing_tokens(self):         pass      def test_batch_encode_pl...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_batch_encode_plus_padding`

Occurrences: 1

Context: ...s_overflowing_tokens(self):         pass      def test_batch_encode_plus_padding(self):         # Test that padded sequences are e...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_build_inputs_with_special_tokens`

Occurrences: 1

Context: ...n(parameter_name, tokenizer.init_kwargs)      def test_build_inputs_with_special_tokens(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...        cm.records[0].message,         )      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_chat_template`

Occurrences: 1

Context: ...test.skip(reason="Chat is not supported")     def test_chat_template(self):         pass      @unittest.skip("Chat is ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_chat_template_batched`

Occurrences: 1

Context: ...n't play well with table/layout models.")     def test_chat_template_batched(self):         pass      def test_full_tokenizer(...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_chat_template_return_assistant_tokens_mask`

Occurrences: 1

Context: ...  @unittest.skip("Chat is not supported")     def test_chat_template_return_assistant_tokens_mask(self):         pass      @unittest.skip("Chat is ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_chat_template_return_assistant_tokens_mask_truncated`

Occurrences: 1

Context: ...  @unittest.skip("Chat is not supported")     def test_chat_template_return_assistant_tokens_mask_truncated(self):         pass      def test_empty_input_str...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_compare_add_special_tokens`

Occurrences: 1

Context: ....assertSequenceEqual(tokens_r, tokens_p)      def test_compare_add_special_tokens(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_compare_prepare_for_model`

Occurrences: 1

Context: ...izer does not support prepare_for_model")     def test_compare_prepare_for_model(self):         pass      @slow     def test_only_...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_compare_pretokenized_inputs`

Occurrences: 1

Context: ...zer always expects pretokenized inputs.")     def test_compare_pretokenized_inputs(self):         pass      @unittest.skip(reason="L...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_embedded_special_tokens`

Occurrences: 1

Context: ...enceEqual(input_p[key], input_r[key][0])      def test_embedded_special_tokens(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_empty_input_string`

Occurrences: 1

Context: ...okens_mask_truncated(self):         pass      def test_empty_input_string(self):         tokenizer_return_type = []        ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_encode_decode_with_spaces`

Occurrences: 1

Context: ...er.pad_token_id)      @require_tokenizers     def test_encode_decode_with_spaces(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_encode_plus_with_padding`

Occurrences: 1

Context: ...parameterized.expand([(True,), (False,)])     def test_encode_plus_with_padding(self, use_padding_as_call_kwarg: bool):         t...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...hat_template_batched(self):         pass      def test_full_tokenizer(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_internal_consistency`

Occurrences: 1

Context: ...tion_mask == left_padded_attention_mask)      def test_internal_consistency(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_layoutlmv3_integration_test`

Occurrences: 1

Context: ..., [-100, 0, 1, 1, 2, 2, -100])      @slow     def test_layoutlmv3_integration_test(self):         tokenizer_p = LayoutLMv3Tokenizer....

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_layoutlmv3_truncation_integration_test`

Occurrences: 1

Context: ...ple_num_special_tokens_to_add)      @slow     def test_layoutlmv3_truncation_integration_test(self):         words, boxes = self.get_words_and_...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_mask_output`

Occurrences: 1

Context: ...   self.assertEqual(text_2, output_text)      def test_mask_output(self):         tokenizers = self.get_tokenizers(f...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_maximum_encoding_length_pair_input`

Occurrences: 1

Context: ...    self.assertEqual(tokens_s, tokens_f)      def test_maximum_encoding_length_pair_input(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_maximum_encoding_length_single_input`

Occurrences: 1

Context: ...flowing_token_bbox_second_sequence_slow)      def test_maximum_encoding_length_single_input(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_np_encode_plus_sent_to_model`

Occurrences: 1

Context: ..."Doesn't support returning Numpy arrays")     def test_np_encode_plus_sent_to_model(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_number_of_added_tokens`

Occurrences: 1

Context: ...f.assertEqual(len(sequences), len(mask))      def test_number_of_added_tokens(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_offsets_mapping`

Occurrences: 1

Context: ...lf.assertIn(0, output["token_type_ids"])      def test_offsets_mapping(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_only_label_first_subword`

Occurrences: 1

Context: ..._for_model(self):         pass      @slow     def test_only_label_first_subword(self):         words = ["hello", "niels", "000000...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_padding`

Occurrences: 1

Context: ...) - len(sequences)                     )      def test_padding(self, max_length=50):         for tokenizer, pret...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_padding_different_model_input_name`

Occurrences: 1

Context: ...rtEqual(input_dict, prepared_input_dict)      def test_padding_different_model_input_name(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_padding_to_multiple_of`

Occurrences: 1

Context: ...coded_sequences_batch)                 )      def test_padding_to_multiple_of(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_padding_warning_message_fast_tokenizer`

Occurrences: 1

Context: ...ut_r, input_p, max_length, pad_token_id)      def test_padding_warning_message_fast_tokenizer(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_prepare_for_model`

Occurrences: 1

Context: ...ertEqual(expected_result, decoded_input)      def test_prepare_for_model(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...nizer requires boxes besides sequences.")     def test_pretokenized_inputs(self):         pass      @unittest.skip(reason="L...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_right_and_left_padding`

Occurrences: 1

Context: ...               shutil.rmtree(tmpdirname)      def test_right_and_left_padding(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_right_and_left_truncation`

Occurrences: 1

Context: ... @unittest.skip(reason="Not implemented")     def test_right_and_left_truncation(self):         pass      @unittest.skip(reason="N...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...         model(**batch_encoded_sequence)      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 11

Context: ...ust_tokenizer_class = LayoutLMv3TokenizerFast     test_rust_tokenizer = True     # determined by the tokenization algor...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_save_and_load_tokenizer`

Occurrences: 1

Context: ...ual(encoded_sequence, filtered_sequence)      def test_save_and_load_tokenizer(self):         # safety check on max_len default ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...put_tokens), input_bpe_tokens)      @slow     def test_sequence_builders(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_sequence_ids`

Occurrences: 1

Context: ...rtLessEqual(len(new_encoded_inputs), 20)      def test_sequence_ids(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 11

Context: ...ecords[0].message,         )          if not self.test_slow_tokenizer:             self.skipTest(reason="test_rust_toke...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_special_tokens_initialization`

Occurrences: 1

Context: ...lf.assertIn(None, output.sequence_ids())      def test_special_tokens_initialization(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_special_tokens_mask`

Occurrences: 1

Context: ...ual(encoded_sequence, filtered_sequence)      def test_special_tokens_mask(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_special_tokens_mask_input_pairs`

Occurrences: 1

Context: ...    self.assertEqual(output_p, output_r)      def test_special_tokens_mask_input_pairs(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_split_special_tokens`

Occurrences: 1

Context: ... @unittest.skip(reason="Not implemented")     def test_split_special_tokens(self):         pass      @parameterized.expand([(...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_token_type_ids`

Occurrences: 1

Context: ...encoded_sequence == padded_sequence_left      def test_token_type_ids(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...kenizers,     require_torch,     slow, )  from ...test_tokenization_common import (     SMALL_TRAINING_CORPUS,     Tokenizer...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_tokenization_python_rust_equals`

Occurrences: 1

Context: ...     self.assertListEqual(ids, rust_ids)      def test_tokenization_python_rust_equals(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_tokenizer_slow_store_full_signature`

Occurrences: 1

Context: ..._to_multiple_of=8,                     )      def test_tokenizer_slow_store_full_signature(self):         signature = inspect.signature(self...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_torch_encode_plus_sent_to_model`

Occurrences: 1

Context: ...ded_tokens)      @require_torch     @slow     def test_torch_encode_plus_sent_to_model(self):         import torch          from transfo...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_training_new_tokenizer`

Occurrences: 1

Context: ...ssertTrue(special_token_id in cr_output)      def test_training_new_tokenizer(self):         # This feature only exists for fas...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `test_training_new_tokenizer_with_special_tokens_change`

Occurrences: 1

Context: ...s_map, new_tokenizer.special_tokens_map)      def test_training_new_tokenizer_with_special_tokens_change(self):         # This feature only exists for fas...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ILES_NAMES, LayoutLMv3Tokenizer from transformers.testing_utils import (     require_pandas,     require_tokenize...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `token_ids`

Occurrences: 1

Context: ...agged                 # respectively with 0 and 1 token_ids                 # (regardless of whether the mode...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `token_type_ids`

Occurrences: 23

Context: ..._padded_special_tokens_mask)                  if "token_type_ids" in tokenizer.model_input_names:                 ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokenizer_class`

Occurrences: 6

Context: ...m_pretrained_id = "microsoft/layoutlmv3-base"     tokenizer_class = LayoutLMv3Tokenizer     rust_tokenizer_class = ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokenizer_cr`

Occurrences: 2

Context: ... if self.test_slow_tokenizer:                     tokenizer_cr = self.rust_tokenizer_class.from_pretrained(     ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokenizer_f`

Occurrences: 6

Context: ...       tokenizer_s = self.get_tokenizer()         tokenizer_f = self.get_rust_tokenizer()          tokens_to_ad...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokenizer_fast`

Occurrences: 3

Context: ...boxes = self.get_words_and_boxes_batch()          tokenizer_fast = self.get_rust_tokenizer()          encoding_fas...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokenizer_kwargs_left`

Occurrences: 3

Context: ...              # Test left padding                 tokenizer_kwargs_left = {                     "max_length": sequence_le...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokenizer_kwargs_right`

Occurrences: 3

Context: ...             # Test right padding                 tokenizer_kwargs_right = {                     "max_length": sequence_le...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokenizer_p`

Occurrences: 49

Context: ...enizer(pretrained_name, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)  ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokenizer_r`

Occurrences: 81

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokenizer_return_type`

Occurrences: 9

Context: ...s      def test_empty_input_string(self):         tokenizer_return_type = []         output_tensor_type = []          if ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokenizer_s`

Occurrences: 8

Context: ...test_added_token_with_space_before(self):         tokenizer_s = self.get_tokenizer()         tokenizer_f = self...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokenizer_slow`

Occurrences: 3

Context: ...n="test_rust_tokenizer is set to False")          tokenizer_slow = self.get_tokenizer()          encoding_slow = t...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokenizers_list`

Occurrences: 9

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokens_f`

Occurrences: 3

Context: ... tokenizer_s.convert_ids_to_tokens(ids_s)         tokens_f = tokenizer_f.convert_ids_to_tokens(ids_f)       ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokens_p`

Occurrences: 7

Context: ...al_tokens=True,                 )                 tokens_p = tokenizer_p.encode_plus(                     wo...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokens_r`

Occurrences: 7

Context: ...oxes = self.get_words_and_boxes()                 tokens_r = tokenizer_r.encode_plus(                     wo...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokens_s`

Occurrences: 3

Context: ...words_with_space, boxes=boxes).input_ids          tokens_s = tokenizer_s.convert_ids_to_tokens(ids_s)       ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokens_to_add`

Occurrences: 4

Context: ... tokenizer_f = self.get_rust_tokenizer()          tokens_to_add = ["AAA", "bbb"]          words_with_space = [f" ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokens_to_add_formatted`

Occurrences: 3

Context: ...] for i in range(len(words_with_space))]          tokens_to_add_formatted = [             AddedToken(token, rstrip=True, ls...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `tokens_with_offsets`

Occurrences: 8

Context: ...ext))]                  # No pair                 tokens_with_offsets = tokenizer_r.encode_plus(                     te...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `toks_ids`

Occurrences: 5

Context: ...        # toks_str = [t[1] for t in toks]         toks_ids = [t[0] for t in toks]          # Ensure consiste...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `toks_str`

Occurrences: 1

Context: ...gth:                 toks = toks + toks         # toks_str = [t[1] for t in toks]         toks_ids = [t[0] f...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `torch`

Occurrences: 6

Context: ...h_encode_plus_sent_to_model(self):         import torch          from transformers import MODEL_MAPPING, ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `total_length`

Occurrences: 5

Context: ...oxes_0, add_special_tokens=False)                 total_length = len(sequence["input_ids"])                  sel...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `train_new_from_iterator`

Occurrences: 3

Context: ...ust_tokenizer()         new_tokenizer = tokenizer.train_new_from_iterator(SMALL_TRAINING_CORPUS, 100)          # Test we ca...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...st  from parameterized import parameterized  from transformers import (     AddedToken,     LayoutLMv3TokenizerF...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `transformers.models.layoutlmv3.tokenization_layoutlmv3`

Occurrences: 1

Context: ...able,     is_torch_available,     logging, ) from transformers.models.layoutlmv3.tokenization_layoutlmv3 import VOCAB_FILES_NAMES, LayoutLMv3Tokenizer fro...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mport VOCAB_FILES_NAMES, LayoutLMv3Tokenizer from transformers.testing_utils import (     require_pandas,     require_tokenize...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `truncated_first_sequence`

Occurrences: 4

Context: ...and bbox sequence with truncation                 truncated_first_sequence = (                     tokenizer(seq_0, boxes=bo...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `truncated_longest_sequence`

Occurrences: 3

Context: ...nput_ids"][:-2]                 )                 truncated_longest_sequence = (                     truncated_first_sequence ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `truncated_second_sequence`

Occurrences: 4

Context: ...e)["input_ids"]                 )                 truncated_second_sequence = (                     tokenizer(seq_0, boxes=bo...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `truncated_sequence`

Occurrences: 24

Context: ...=False,                     )                     truncated_sequence = information["input_ids"][0]                    ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `truncation_state`

Occurrences: 8

Context: ...g: {padding_state}"):                         for truncation_state in [True, "longest_first", "only_first"]:        ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `unittest`

Occurrences: 14

Context: ...os import re import shutil import tempfile import unittest  from parameterized import parameterized  from tr...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ...w", "e r", ""]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `use_padding_as_call_kwarg`

Occurrences: 3

Context: ...e,)])     def test_encode_plus_with_padding(self, use_padding_as_call_kwarg: bool):         tokenizers = self.get_tokenizers(...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ..._tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...{tokenizer.__class__.__name__}"):                 vocab_size = tokenizer.vocab_size                 all_size =...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...120wider",             "<unk>",         ]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `with_prefix_space`

Occurrences: 2

Context: ...pass      def get_clean_sequence(self, tokenizer, with_prefix_space=False, max_length=20, min_length=5):         toks...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `with_special_tokens`

Occurrences: 8

Context: ...words), add_special_tokens=False)                 with_special_tokens = tokenizer_r.tokenize(" ".join(words), add_speci...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `word_labels`

Occurrences: 19

Context: ..., 1000, 1000] for _ in range(len(words))]         word_labels = [0, 1, 2]          # test slow tokenizer       ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `words_batched`

Occurrences: 3

Context: ...training examples will be created                 words_batched = [                     ["HuggingFace", "is", "so...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `words_example`

Occurrences: 8

Context: ...ces = [                     tokenizer.encode_plus(words_example, boxes=boxes_example)                     for wor...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `words_item`

Occurrences: 2

Context: ...boxes_batched = [[[i, i, i, i] for i in range(len(words_item))] for words_item in words_batched]              ...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `words_with_space`

Occurrences: 4

Context: ...          tokens_to_add = ["AAA", "bbb"]          words_with_space = [f" {token}" for token in tokens_to_add + list(...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

### `words_without_space`

Occurrences: 3

Context: ...tokenizer_s.added_tokens_encoder.keys())]         words_without_space = tokens_to_add + list(tokenizer_s.added_tokens_e...

[View in documentation](test_tokenization_layoutlmv3.py_docs.md)

