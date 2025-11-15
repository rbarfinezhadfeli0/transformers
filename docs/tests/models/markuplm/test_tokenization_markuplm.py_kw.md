# Keywords: test_tokenization_markuplm.py

**File**: `tests/models/markuplm/test_tokenization_markuplm.py`
**Keywords extracted**: 336

---

## Keyword Index

### `AddedToken`

Occurrences: 14

Context: ...ort parameterized  from transformers import (     AddedToken,     MarkupLMTokenizerFast,     SpecialTokensMixi...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `BatchEncoding`

Occurrences: 4

Context: ...      #     self.assertEqual(len(value) % 8, 0, f"BatchEncoding.{key} is not multiple of 8")                     ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `MODEL_MAPPING`

Occurrences: 2

Context: ...   import torch          from transformers import MODEL_MAPPING, TOKENIZER_MAPPING          MODEL_TOKENIZER_MAPPI...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `MarkupLMTokenizationTest`

Occurrences: 1

Context: ....get_logger(__name__)   @require_tokenizers class MarkupLMTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...ith_special_tokens.__qualname__.split(".")[0] != "PreTrainedTokenizer"                     and "token_type_ids" in toke...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `SMALL_TRAINING_CORPUS`

Occurrences: 4

Context: ...ch, slow  from ...test_tokenization_common import SMALL_TRAINING_CORPUS, TokenizerTesterMixin, merge_model_tokenizer_mapp...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `Sennrich`

Occurrences: 1

Context: ...     super().setUpClass()          # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `SpecialTokensMixin`

Occurrences: 2

Context: ... (     AddedToken,     MarkupLMTokenizerFast,     SpecialTokensMixin,     is_mlx_available,     is_torch_available,   ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...LMTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/markuplm-ba...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...tokenization_common import SMALL_TRAINING_CORPUS, TokenizerTesterMixin, merge_model_tokenizer_mappings   logger = loggin...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...mers.models.markuplm.tokenization_markuplm import VOCAB_FILES_NAMES, MarkupLMTokenizer from transformers.testing_util...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...       self.assertRaises(                         ValueError,                         tokenizer.__call__,     ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `add_prefix_space`

Occurrences: 4

Context: ...n_special_tokens_mask=True,                     # add_prefix_space=False,                 )                 encoded_...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `add_special_tokens`

Occurrences: 75

Context: ...dy/div/li[1]/div/span"                  tokenizer.add_special_tokens({"cls_token": special_token})                 enc...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ...         ]                 added_toks = tokenizer.add_tokens(new_toks)                 vocab_size_2 = tokenize...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `added_tokens`

Occurrences: 11

Context: ...al_tokens=True,                 )                 added_tokens = tokenizer_r.num_special_tokens_to_add(False)   ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `added_toks`

Occurrences: 2

Context: ..., lstrip=True),                 ]                 added_toks = tokenizer.add_tokens(new_toks)                 ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `additional_special_tokens`

Occurrences: 5

Context: ..._pretrained(                     pretrained_name, additional_special_tokens=added_tokens, **kwargs                 )         ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `after_tokenizer`

Occurrences: 3

Context: ...izer.save_pretrained(tmpdirname)                  after_tokenizer = tokenizer.__class__.from_pretrained(tmpdirname)...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `after_tokens`

Occurrences: 2

Context: ...ass__.from_pretrained(tmpdirname)                 after_tokens = after_tokenizer.encode(nodes, xpaths=xpaths, ad...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `after_vocab`

Occurrences: 2

Context: ...xpaths, add_special_tokens=False)                 after_vocab = after_tokenizer.get_vocab()                 sel...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `all_size`

Occurrences: 3

Context: ...vocab_size = tokenizer.vocab_size                 all_size = len(tokenizer)                  self.assertNotE...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `all_special_tokens_extended`

Occurrences: 11

Context: ...  self.assertSequenceEqual(             tokenizer.all_special_tokens_extended,             new_tokenizer.all_special_tokens_ext...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `assert_batch_padded_input_match`

Occurrences: 8

Context: ...x_length",                 )                 self.assert_batch_padded_input_match(input_r, input_p, max_length, pad_token_id)      ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `assert_padded_input_match`

Occurrences: 10

Context: ...ength, padding="max_length")                 self.assert_padded_input_match(input_r, input_p, max_length, pad_token_id)      ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `attached_sequences`

Occurrences: 6

Context: ...xpaths, add_special_tokens=False)                 attached_sequences = tokenizer.encode(nodes, xpaths=xpaths, add_spec...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `attention_mask`

Occurrences: 27

Context: ...= left_padded_token_type_ids                  if "attention_mask" in tokenizer.model_input_names:                 ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `backend_tokenizer`

Occurrences: 4

Context: ...      "thisisthe"         )          if tokenizer.backend_tokenizer.normalizer is not None:             expected_resu...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `batch_encode`

Occurrences: 1

Context: ...erflowing(self):         """         When calling batch_encode with multiple sequences, it can return different ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `batch_encode_plus`

Occurrences: 33

Context: ...hs_batch()                  input_r = tokenizer_r.batch_encode_plus(                     nodes,                     x...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `batch_encoded_sequence`

Occurrences: 2

Context: ...aths=xpaths, return_tensors="pt")                 batch_encoded_sequence = tokenizer.batch_encode_plus(                   ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `batch_text_or_text_pairs`

Occurrences: 1

Context: ... tokenizer.batch_encode_plus(                     batch_text_or_text_pairs=[nodes, nodes], xpaths=[xpaths, xpaths], return_t...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `before_tokens`

Occurrences: 2

Context: ... tmpdirname = tempfile.mkdtemp()                  before_tokens = tokenizer.encode(nodes, xpaths=xpaths, add_spec...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `before_vocab`

Occurrences: 2

Context: ...xpaths, add_special_tokens=False)                 before_vocab = tokenizer.get_vocab()                 tokenizer...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 5

Context: ...               if (                     tokenizer.build_inputs_with_special_tokens.__qualname__.split(".")[0] != "PreTrainedTokenize...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `class_signature`

Occurrences: 2

Context: ...         # Test with a special tokens map         class_signature = inspect.signature(tokenizer.__class__)         ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 5

Context: ...gth=5):         toks = [(i, tokenizer.decode([i], clean_up_tokenization_spaces=False)) for i in range(len(tokenizer))]         t...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `cls_id`

Occurrences: 2

Context: ...zer.cls_token: "<cls>"}             )             cls_id = new_tokenizer.get_vocab()["<cls>"]             ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...t_tokenizer = True     from_pretrained_kwargs = {"cls_token": "<s>"}     test_seq2seq = False      @classmeth...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...cls>")             self.assertEqual(new_tokenizer.cls_token_id, cls_id)          # Create a new mapping from the...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...in the MODEL_TOKENIZER_MAPPING")                  config_class, model_class = MODEL_TOKENIZER_MAPPING[tokenizer....

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `convert_batch_encode_plus_format_to_encode_plus`

Occurrences: 4

Context: ...qual(                     encoded_sequences, self.convert_batch_encode_plus_format_to_encode_plus(encoded_sequences_batch)                 )       ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 3

Context: ...ids, ids_2)                  tokens_2 = tokenizer.convert_ids_to_tokens(ids)                 self.assertNotEqual(len(toke...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...r.tokenize(word))                 ids = tokenizer.convert_tokens_to_ids(tokens)                 ids_2 = tokenizer.encode(...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `cr_output`

Occurrences: 3

Context: ....encode(nodes, xpaths=xpaths)                     cr_output = tokenizer_cr.encode(nodes, xpaths=xpaths)      ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `decoded_input`

Occurrences: 4

Context: ....assertEqual(len(inputs["input_ids"]), 2)         decoded_input = new_tokenizer.decode(inputs["input_ids"][0], sk...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `deprecation_warnings`

Occurrences: 4

Context: ... Reset warnings                         tokenizer.deprecation_warnings = {}                         with self.assertLogs...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `do_lower_case`

Occurrences: 17

Context: ...rs: list[MarkupLMTokenizer] = self.get_tokenizers(do_lower_case=False)         for tokenizer in tokenizers:      ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `dropped_encoded_inputs`

Occurrences: 2

Context: ...de(nodes, xpaths=xpaths, truncation=True)         dropped_encoded_inputs = tokenizer.encode(nodes, xpaths=xpaths, truncati...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `empty_tokens`

Occurrences: 2

Context: ...elf.get_nodes_and_xpaths()                      # empty_tokens = tokenizer([""], [[]], padding=True, pad_to_mult...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `encode_plus`

Occurrences: 46

Context: ..._id                  encoded_sequence = tokenizer.encode_plus(nodes, xpaths=xpaths, return_special_tokens_mask=...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `encoded_sequence`

Occurrences: 25

Context: ...ing_idx = tokenizer.pad_token_id                  encoded_sequence = tokenizer.encode_plus(nodes, xpaths=xpaths, ret...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `encoded_sequence_dict`

Occurrences: 6

Context: ...xpaths, add_special_tokens=False)                 encoded_sequence_dict = tokenizer.encode_plus(                     node...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `encoded_sequence_w_special`

Occurrences: 6

Context: ...ix_space=False,                 )                 encoded_sequence_w_special = encoded_sequence_dict["input_ids"]             ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `encoded_sequences`

Occurrences: 7

Context: ...elf.get_nodes_and_xpaths_batch()                  encoded_sequences = [                     tokenizer.encode_plus(nod...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `encoded_sequences_batch`

Occurrences: 6

Context: ...(nodes, xpaths)                 ]                 encoded_sequences_batch = tokenizer.batch_encode_plus(                   ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `encoded_sequences_batch_padded`

Occurrences: 2

Context: ...nodes, xpaths)                 ]                  encoded_sequences_batch_padded = tokenizer.batch_encode_plus(                   ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `encoded_sequences_padded`

Occurrences: 2

Context: ..._token_padding(tokenizer, nodes)                  encoded_sequences_padded = [                     tokenizer.encode_plus(   ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `encoded_special_token`

Occurrences: 5

Context: ...ens({"cls_token": special_token})                 encoded_special_token = tokenizer.encode(                     [special_...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `encoded_split_special_token`

Occurrences: 2

Context: ...sertEqual(len(encoded_special_token), 1)          encoded_split_special_token = tokenizer.tokenize(             special_token, ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `encoding_fast`

Occurrences: 2

Context: ...pad_token_padding(tokenizer_fast, nodes)          encoding_fast = tokenizer_fast(nodes, xpaths=xpaths)          w...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `encoding_p`

Occurrences: 12

Context: ...0, 0, 0, 0, 0, 0, 0, 0, 0]}  # fmt: skip          encoding_p = tokenizer_p(nodes, xpaths=xpaths, padding="max_...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `encoding_r`

Occurrences: 12

Context: ...ths, padding="max_length", max_length=20)         encoding_r = tokenizer_r(nodes, xpaths=xpaths, padding="max_...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `encoding_slow`

Occurrences: 2

Context: ...pad_token_padding(tokenizer_slow, nodes)          encoding_slow = tokenizer_slow(nodes, xpaths=xpaths)          w...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...r.vocab_size - 1)                  new_toks_2 = {"eos_token": ">>>>|||<||<<|<<", "pad_token": "<<<<<|||>|>>>>...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...            self.assertEqual(tokens[0], tokenizer.eos_token_id)                 self.assertEqual(tokens[-2], tok...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `expected_result`

Occurrences: 8

Context: ...input_ids"][0], skip_special_tokens=True)         expected_result = (  # original expected result "this is the" see...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `expected_results`

Occurrences: 18

Context: ...es, xpaths = self.get_nodes_and_xpaths()          expected_results = {'input_ids': [0, 42891, 8331, 2, 1, 1, 1, 1, 1...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `filtered_sequence`

Occurrences: 6

Context: ...len(encoded_sequence_w_special))                  filtered_sequence = [                     (x if not special_tokens_...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `from_pretrained`

Occurrences: 16

Context: ...            after_tokenizer = tokenizer.__class__.from_pretrained(tmpdirname)                 after_tokens = after_...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/markuplm-base"     tokenizer_class =...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...MTokenizerFast     test_rust_tokenizer = True     from_pretrained_kwargs = {"cls_token": "<s>"}     test_seq2seq = False  ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_clean_sequence`

Occurrences: 3

Context: ...st_alignment_methods(self):         pass      def get_clean_sequence(self, tokenizer, with_prefix_space=False, max_len...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_empty_nodes_and_xpaths`

Occurrences: 2

Context: ...         return questions, nodes, xpaths      def get_empty_nodes_and_xpaths(self):         nodes = ["test", "empty", ""]     ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_empty_nodes_and_xpaths_batch`

Occurrences: 2

Context: ...div/span"]          return nodes, xpaths      def get_empty_nodes_and_xpaths_batch(self):         nodes = [["test", "empty", ""], ["...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_empty_question_nodes_and_xpaths`

Occurrences: 2

Context: ...         ]          return nodes, xpaths      def get_empty_question_nodes_and_xpaths(self):         question = ""         nodes = ["te...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_empty_question_nodes_and_xpaths_batch`

Occurrences: 2

Context: ...          return question, nodes, xpaths      def get_empty_question_nodes_and_xpaths_batch(self):         questions = ["what's his name?", "...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...       is_using_common_embeddings = hasattr(model.get_input_embeddings(), "weight")                 assert (            ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...hat_template_batched(self):         pass      def get_input_output_texts(self, tokenizer):         input_text = "UNwant\u0...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...merge_model_tokenizer_mappings   logger = logging.get_logger(__name__)   @require_tokenizers class MarkupLMTok...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_nodes_and_xpaths`

Occurrences: 28

Context: ...son.dumps({"tags_dict": cls.tags_dict}))      def get_nodes_and_xpaths(self):         nodes = ["hello", "world"]        ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_nodes_and_xpaths_batch`

Occurrences: 13

Context: ...div/span"]          return nodes, xpaths      def get_nodes_and_xpaths_batch(self):         nodes = [["hello world", "running"...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_question_nodes_and_xpaths`

Occurrences: 7

Context: ...         ]          return nodes, xpaths      def get_question_nodes_and_xpaths(self):         question = "what's his name?"     ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_question_nodes_and_xpaths_batch`

Occurrences: 3

Context: ...          return question, nodes, xpaths      def get_question_nodes_and_xpaths_batch(self):         questions = ["what's his name?", "...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 7

Context: ...ined_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwargs)                 tokeni...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_tokenizer`

Occurrences: 9

Context: ...ame, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)                  self....

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_tokenizers`

Occurrences: 24

Context: ...       tokenizers: list[MarkupLMTokenizer] = self.get_tokenizers(do_lower_case=False)         for tokenizer in tok...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...s=False)                 before_vocab = tokenizer.get_vocab()                 tokenizer.save_pretrained(tmpdi...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `i_no`

Occurrences: 2

Context: ...key in no_special_tokens:                     for i_no, i_with in zip(no_special_tokens[key], with_speci...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `i_with`

Occurrences: 2

Context: ... no_special_tokens:                     for i_no, i_with in zip(no_special_tokens[key], with_special_token...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `information_first_truncated`

Occurrences: 10

Context: ...         )                     )                  information_first_truncated = tokenizer(                     question_0,     ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `information_second_truncated`

Occurrences: 10

Context: ...th_tags_seq_first_sequence_slow)                  information_second_truncated = tokenizer(                     question_0,     ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...          self.assertIn(parameter_name, tokenizer.init_kwargs)      def test_build_inputs_with_special_tokens(s...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...xpaths, add_special_tokens=True)                  input_dict = tokenizer.encode_plus(nodes, xpaths=xpaths, add...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `input_ids`

Occurrences: 132

Context: ... return_special_tokens_mask=True)                 input_ids = encoded_sequence["input_ids"]                 s...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `input_p`

Occurrences: 64

Context: ...max_length, padding="max_length")                 input_p = tokenizer_p.encode(nodes, xpaths=xpaths, max_le...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `input_pair`

Occurrences: 3

Context: ...xpaths, add_special_tokens=False)                 input_pair = tokenizer_p.encode(nodes, xpaths=xpaths, add_sp...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `input_pairs_p`

Occurrences: 2

Context: ...qual(input_p[key], input_r[key])                  input_pairs_p = tokenizer_p.encode_plus(nodes, xpaths=xpaths)  ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `input_pairs_r`

Occurrences: 2

Context: ...encode_plus(nodes, xpaths=xpaths)                 input_pairs_r = tokenizer_r.encode_plus(nodes, xpaths=xpaths)  ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `input_r`

Occurrences: 68

Context: ...ths = self.get_nodes_and_xpaths()                 input_r = tokenizer_r.encode(nodes, xpaths=xpaths, max_le...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `input_simple`

Occurrences: 5

Context: ...ths = self.get_nodes_and_xpaths()                 input_simple = tokenizer_p.encode(nodes, xpaths=xpaths, add_sp...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "UNwant\u00e9d,running"         output_text = "...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `inspect`

Occurrences: 4

Context: ...ions and # limitations under the License.  import inspect import json import os import re import shutil imp...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...onfig = config_class()                  if config.is_encoder_decoder or config.pad_token_id is None:                  ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `is_fast`

Occurrences: 1

Context: ...nizer in tokenizers:             if not tokenizer.is_fast:                 continue             with self.s...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `is_mlx_available`

Occurrences: 2

Context: ...arkupLMTokenizerFast,     SpecialTokensMixin,     is_mlx_available,     is_torch_available,     logging, ) from tran...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `is_pair`

Occurrences: 13

Context: ... list(zip(questions, nodes)),                     is_pair=True,                     xpaths=xpaths,         ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...    SpecialTokensMixin,     is_mlx_available,     is_torch_available,     logging, ) from transformers.models.markuplm...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `is_using_common_embeddings`

Occurrences: 2

Context: ...lary size in its embedding matrix                 is_using_common_embeddings = hasattr(model.get_input_embeddings(), "weight")...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `json`

Occurrences: 4

Context: ...tations under the License.  import inspect import json import os import re import shutil import tempfile...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `left_padded_attention_mask`

Occurrences: 2

Context: ...ed_sequence["attention_mask"]                     left_padded_attention_mask = left_padded_sequence["attention_mask"]         ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `left_padded_input_ids`

Occurrences: 3

Context: ...=xpaths, **tokenizer_kwargs_left)                 left_padded_input_ids = left_padded_sequence["input_ids"]              ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `left_padded_sequence`

Occurrences: 5

Context: ...gs_left["padding_side"] = "left"                  left_padded_sequence = tokenizer.encode_plus(nodes, xpaths=xpaths, **t...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `left_padded_sequence_length`

Occurrences: 2

Context: ...d_sequence["special_tokens_mask"]                 left_padded_sequence_length = len(left_padded_input_ids)                  sel...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `left_padded_special_tokens_mask`

Occurrences: 2

Context: ...left_padded_sequence["input_ids"]                 left_padded_special_tokens_mask = left_padded_sequence["special_tokens_mask"]    ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `left_padded_token_type_ids`

Occurrences: 2

Context: ...ed_sequence["token_type_ids"]                     left_padded_token_type_ids = left_padded_sequence["token_type_ids"]         ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `longest_first`

Occurrences: 8

Context: ...                  for truncation_state in [True, "longest_first", "only_first"]:                             with...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `max_len`

Occurrences: 1

Context: ...d_load_tokenizer(self):         # safety check on max_len default value so we are sure the test works      ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `max_len_sentences_pair`

Occurrences: 2

Context: ...ngle_sentence)         self.assertEqual(tokenizer.max_len_sentences_pair, new_tokenizer.max_len_sentences_pair)          #...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `max_len_single_sentence`

Occurrences: 2

Context: ...n-pair inputs.         self.assertEqual(tokenizer.max_len_single_sentence, new_tokenizer.max_len_single_sentence)         s...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `max_length`

Occurrences: 136

Context: ...  tokenizer_kwargs_right = {                     "max_length": sequence_length + padding_size,                ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `maximum_length`

Occurrences: 4

Context: ...quences_batch)                 )                  maximum_length = len(                     max([encoded_sequence[...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `merge_model_tokenizer_mappings`

Occurrences: 2

Context: ...port SMALL_TRAINING_CORPUS, TokenizerTesterMixin, merge_model_tokenizer_mappings   logger = logging.get_logger(__name__)   @requir...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `merges_file`

Occurrences: 3

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `min_length`

Occurrences: 4

Context: ...okenizer, with_prefix_space=False, max_length=20, min_length=5):         toks = [(i, tokenizer.decode([i], cle...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `mlx.core`

Occurrences: 1

Context: ...        if is_mlx_available():             import mlx.core as mx              tokenizer_return_type.append("...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...OKENIZER_MAPPING")                  config_class, model_class = MODEL_TOKENIZER_MAPPING[tokenizer.__class__]   ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `model_input_names`

Occurrences: 11

Context: ...                 if "token_type_ids" in tokenizer.model_input_names:                     token_type_ids = encoded_seq...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `model_main_input_name`

Occurrences: 1

Context: ...      input_r, input_p, max_length, pad_token_id, model_main_input_name="inputs"                 )      def test_batch_en...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `model_max_length`

Occurrences: 49

Context: ..."):                 self.assertNotEqual(tokenizer.model_max_length, 42)          # Now let's start the test         ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `new_encoded_inputs`

Occurrences: 5

Context: ...12)          for i in range(12, 512):             new_encoded_inputs = tokenizer.encode(nodes, xpaths=xpaths, max_leng...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `new_id`

Occurrences: 2

Context: ...ecial_token], new_special_token)                  new_id = new_tokenizer.get_vocab()[new_special_token]   ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `new_special_token`

Occurrences: 3

Context: ...cial_token in special_tokens_map:                 new_special_token = getattr(new_tokenizer, token)                 s...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `new_special_token_str`

Occurrences: 3

Context: ...token_str = special_token.content                 new_special_token_str = special_tokens_map[special_token_str]          ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `new_tokenizer`

Occurrences: 26

Context: ...    tokenizer = self.get_rust_tokenizer()         new_tokenizer = tokenizer.train_new_from_iterator(SMALL_TRAININ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `new_toks`

Occurrences: 6

Context: ...ssertEqual(vocab_size, all_size)                  new_toks = [                     AddedToken("aaaaa", rstri...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... This should not fail                  with torch.no_grad():  # saves some time                     model(*...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `no_padding`

Occurrences: 3

Context: ...input_ids)                  # Test 'longest' and 'no_padding' don't do anything                 tokenizer.padd...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `no_special_tokens`

Occurrences: 10

Context: ...hs()                 # tokenize()                 no_special_tokens = tokenizer_r.tokenize(" ".join(nodes), add_speci...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `node_labels`

Occurrences: 19

Context: ...[1]/div/span" for _ in range(len(nodes))]         node_labels = [0, 1]          # test slow tokenizer         t...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `nodes_example`

Occurrences: 8

Context: ...ces = [                     tokenizer.encode_plus(nodes_example, xpaths=xpaths_example)                     for n...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `normal_tokens`

Occurrences: 6

Context: ...g=True, pad_to_multiple_of=8)                     normal_tokens = tokenizer(nodes, xpaths=xpaths, padding=True, p...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `normalize_str`

Occurrences: 2

Context: ...d_result = tokenizer.backend_tokenizer.normalizer.normalize_str(expected_result)         self.assertEqual(expecte...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `not_padded_input_ids`

Occurrences: 6

Context: ...kens_mask=True,                 )                 not_padded_input_ids = not_padded_sequence["input_ids"]               ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `not_padded_sequence`

Occurrences: 6

Context: ...tokenizer.padding_side = "right"                  not_padded_sequence = tokenizer.encode_plus(                     node...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `not_padded_sequence_length`

Occurrences: 4

Context: ...d_sequence["special_tokens_mask"]                 not_padded_sequence_length = len(not_padded_input_ids)                  self...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `not_padded_special_tokens_mask`

Occurrences: 4

Context: ...not_padded_sequence["input_ids"]                  not_padded_special_tokens_mask = not_padded_sequence["special_tokens_mask"]     ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 10

Context: ...lf.assertEqual(                         tokenizer.num_special_tokens_to_add(pair=False), len(attached_sequences) - len(sequen...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...      if is_torch_available():             import numpy as np             import torch              token...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `offset_mapping`

Occurrences: 2

Context: ...e)                 offsets = tokens_with_offsets["offset_mapping"]                  # Assert there is the same num...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `only_first`

Occurrences: 6

Context: ...    padding=True,                     truncation="only_first",                     return_tensors=returned_ten...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `only_label_first_subword`

Occurrences: 2

Context: ...enizer.from_pretrained("microsoft/markuplm-base", only_label_first_subword=False)         encoding = tokenizer_p(nodes, xpat...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `only_second`

Occurrences: 5

Context: ...aths=xpaths_2, padding=padding_state, truncation="only_second"                         )                       ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ... ["html/body" for i in range(len(nodes))]         output_ids = tokenizer.encode(nodes, xpaths=xpaths, add_spec...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `output_p`

Occurrences: 4

Context: ...with_special_tokens(input_simple)                 output_p = tokenizer_p.build_inputs_with_special_tokens(in...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `output_r`

Occurrences: 4

Context: ...                # Generate output                 output_r = tokenizer_r.build_inputs_with_special_tokens(in...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `output_tensor_type`

Occurrences: 8

Context: ...self):         tokenizer_return_type = []         output_tensor_type = []          if is_torch_available():           ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...     input_text = "UNwant\u00e9d,running"         output_text = "unwanted, running"         return input_text, ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `output_txt`

Occurrences: 6

Context: ... t in toks]          # Ensure consistency         output_txt = tokenizer.decode(toks_ids, clean_up_tokenizatio...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `overflow_first_sequence`

Occurrences: 3

Context: ...econd_sequence                 )                  overflow_first_sequence = (                     tokenizer(seq_0, xpaths=x...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `overflow_longest_sequence`

Occurrences: 3

Context: ...(2 + stride) :]                 )                 overflow_longest_sequence = (                     overflow_first_sequence i...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `overflow_second_sequence`

Occurrences: 3

Context: ...e)["input_ids"]                 )                 overflow_second_sequence = (                     tokenizer(seq_0, xpaths=x...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 2

Context: ...  )                  for key in filter(lambda x: "overflow_to_sample_mapping" not in x, tokens.keys()):                     if...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `overflowing_token_xpath_tags_seq_first_sequence_fast`

Occurrences: 3

Context: ..._slow = [[5] * 50] * (2 + stride)                 overflowing_token_xpath_tags_seq_first_sequence_fast = [[5] * 50] * (2 + stride) + tokenizer(         ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `overflowing_token_xpath_tags_seq_first_sequence_slow`

Occurrences: 2

Context: ...path_tags_seq"]                 )                 overflowing_token_xpath_tags_seq_first_sequence_slow = [[5] * 50] * (2 + stride)                 overf...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `overflowing_token_xpath_tags_seq_longest_sequence_fast`

Occurrences: 3

Context: ...second_sequence                 )                 overflowing_token_xpath_tags_seq_longest_sequence_fast = (                     overflowing_token_xpath_t...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `overflowing_token_xpath_tags_seq_second_sequence_fast`

Occurrences: 3

Context: ...xpath_tags_seq"][-(2 + stride) :]                 overflowing_token_xpath_tags_seq_second_sequence_fast = [[5] * 50] * len(                     tokenizer...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `overflowing_token_xpath_tags_seq_second_sequence_slow`

Occurrences: 2

Context: ...tags_seq"][:-2]                 )                 overflowing_token_xpath_tags_seq_second_sequence_slow = tokenizer(                     seq_1, xpaths=xp...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `overflowing_tokens`

Occurrences: 27

Context: ...= information["input_ids"][0]                     overflowing_tokens = information["input_ids"][1]                    ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `overflowing_xpath_tags_seq`

Occurrences: 20

Context: ...ormation["xpath_tags_seq"][0]                     overflowing_xpath_tags_seq = information["xpath_tags_seq"][1]               ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `p_output`

Occurrences: 3

Context: ... for _ in range(len(nodes))]                      p_output = tokenizer_p.encode(nodes, xpaths=xpaths)       ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 6

Context: ...mpty_tokens = tokenizer([""], [[]], padding=True, pad_to_multiple_of=8)                     normal_tokens = tokenizer(...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...   new_toks_2 = {"eos_token": ">>>>|||<||<<|<<", "pad_token": "<<<<<|||>|>>>>|>"}                 added_toks_...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `pad_token_id`

Occurrences: 39

Context: ...           self.assertEqual(tokens[-2], tokenizer.pad_token_id)      @require_tokenizers     def test_encode_dec...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `padded_sequence`

Occurrences: 6

Context: ...ce_length = len(encoded_sequence)                 padded_sequence = tokenizer.encode(                     nodes, xp...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `padded_sequence_left`

Occurrences: 6

Context: ...  tokenizer.padding_side = "left"                 padded_sequence_left = tokenizer.encode(nodes, xpaths=xpaths, padding=...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `padded_sequence_left_length`

Occurrences: 4

Context: ...xpaths=xpaths, padding="longest")                 padded_sequence_left_length = len(padded_sequence_left)                 asser...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `padded_sequence_length`

Occurrences: 4

Context: ...ng="max_length"                 )                 padded_sequence_length = len(padded_sequence)                 assert seq...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `padded_sequence_right`

Occurrences: 6

Context: ... tokenizer.padding_side = "right"                 padded_sequence_right = tokenizer.encode(nodes, xpaths=xpaths, padding=...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `padded_sequence_right_length`

Occurrences: 4

Context: ...des, xpaths=xpaths, padding=True)                 padded_sequence_right_length = len(padded_sequence_right)                 asse...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `padding_idx`

Occurrences: 6

Context: ...                padding_size = 10                 padding_idx = tokenizer.pad_token_id                  encoded...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `padding_side`

Occurrences: 12

Context: ...ding' don't do anything                 tokenizer.padding_side = "right"                  not_padded_sequence = ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `padding_size`

Occurrences: 20

Context: ..._token_padding(tokenizer, nodes)                  padding_size = 10                 padding_idx = tokenizer.pad_...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `padding_state`

Occurrences: 14

Context: ...lse [False]                 )                 for padding_state in padding_strategies:                     with s...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `padding_strategies`

Occurrences: 4

Context: ...      )                  # Simple                 padding_strategies = (                     [False, True, "longest"] ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `parameter_name`

Occurrences: 2

Context: ...    tokenizer = self.get_tokenizer()          for parameter_name, parameter in signature.parameters.items():      ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...port shutil import tempfile import unittest  from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `prepare_for_model`

Occurrences: 3

Context: ... tokenizer in tokenizers:             # only test prepare_for_model for the slow tokenizer             if tokenizer._...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `prepared_input_dict`

Occurrences: 2

Context: ...ths = self.get_nodes_and_xpaths()                 prepared_input_dict = tokenizer.prepare_for_model(nodes, xpaths=xpath...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `pretrained_name`

Occurrences: 34

Context: ...ding(self, max_length=50):         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `r_output`

Occurrences: 4

Context: ...body" for _ in range(len(nodes))]                 r_output = tokenizer_r.encode(nodes, xpaths=xpaths)       ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...MTokenizer from transformers.testing_utils import require_tokenizers, require_torch, slow  from ...test_tokenization_c...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...sformers.testing_utils import require_tokenizers, require_torch, slow  from ...test_tokenization_common import SM...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `return_offsets_mapping`

Occurrences: 2

Context: ...urn_special_tokens_mask=True,                     return_offsets_mapping=True,                     add_special_tokens=True...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 11

Context: ...paths, max_length=512, truncation=True, stride=3, return_overflowing_tokens=True                 )                 input_r = ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 9

Context: ...nce = tokenizer.encode_plus(nodes, xpaths=xpaths, return_special_tokens_mask=True)                 input_ids = encoded_sequenc...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...nce = tokenizer.encode_plus(nodes, xpaths=xpaths, return_tensors="pt")                 batch_encoded_sequence = to...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ...         output = tokenizer(nodes, xpaths=xpaths, return_token_type_ids=True)                  # Assert that the token ty...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `return_type`

Occurrences: 8

Context: ....get_empty_nodes_and_xpaths()                 for return_type, target_type in zip(tokenizer_return_type, output...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `returned_tensor`

Occurrences: 3

Context: ...tokenizer.__class__.__name__})"):                 returned_tensor = "pt"                  # Single example         ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `right_padded_attention_mask`

Occurrences: 2

Context: ...ed_sequence["attention_mask"]                     right_padded_attention_mask = right_padded_sequence["attention_mask"]        ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `right_padded_input_ids`

Occurrences: 3

Context: ...xpaths, **tokenizer_kwargs_right)                 right_padded_input_ids = right_padded_sequence["input_ids"]             ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `right_padded_sequence`

Occurrences: 5

Context: ..._right["padding_side"] = "right"                  right_padded_sequence = tokenizer.encode_plus(nodes, xpaths=xpaths, **t...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `right_padded_sequence_length`

Occurrences: 2

Context: ...d_sequence["special_tokens_mask"]                 right_padded_sequence_length = len(right_padded_input_ids)                  se...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `right_padded_special_tokens_mask`

Occurrences: 2

Context: ...ght_padded_sequence["input_ids"]                  right_padded_special_tokens_mask = right_padded_sequence["special_tokens_mask"]   ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `right_padded_token_type_ids`

Occurrences: 2

Context: ...ed_sequence["token_type_ids"]                     right_padded_token_type_ids = right_padded_sequence["token_type_ids"]        ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ... xpaths=xpaths, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(nodes, xpaths=xpaths, add...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `rust_tokenizer`

Occurrences: 3

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          nodes, xpath...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 8

Context: ...base"     tokenizer_class = MarkupLMTokenizer     rust_tokenizer_class = MarkupLMTokenizerFast     test_rust_tokenizer =...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...= tokenizer.get_vocab()                 tokenizer.save_pretrained(tmpdirname)                  after_tokenizer = to...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `sequence_ids`

Occurrences: 4

Context: ...s=xpaths)                 self.assertIn(0, output.sequence_ids())                  output = tokenizer(seq_0, seq...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `sequence_length`

Occurrences: 18

Context: ...d_sequence["special_tokens_mask"]                 sequence_length = len(input_ids)                  # Test 'longest...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...   test_seq2seq = False      @classmethod     def setUpClass(cls):         super().setUpClass()          # Ada...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...rt inspect import json import os import re import shutil import tempfile import unittest  from parameteriz...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `simple_num_special_tokens_to_add`

Occurrences: 5

Context: ...ained(pretrained_name, **kwargs)                  simple_num_special_tokens_to_add = tokenizer_r.num_special_tokens_to_add(pair=Fals...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `single_word`

Occurrences: 2

Context: ....normalized                         and candidate.single_word == special_token.single_word                     ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...decoded = tokenizer.decode(encoded_special_token, skip_special_tokens=True)                 self.assertTrue(special_tok...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `space_between_special_tokens`

Occurrences: 2

Context: ... = "[ABC][DEF][ABC][DEF]"                 if self.space_between_special_tokens:                     output = "[ABC] [DEF] [ABC] ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 1

Context: ...              decoded = tokenizer.decode(encoded, spaces_between_special_tokens=self.space_between_special_tokens)               ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `special_token`

Occurrences: 30

Context: ...{tokenizer.__class__.__name__}"):                 special_token = "[SPECIAL_TOKEN]"                 special_token...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `special_token_id`

Occurrences: 4

Context: ...r_r.encode(nodes, xpaths=xpaths)                  special_token_id = tokenizer_r.encode(["<special>"], xpaths=["html...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `special_token_str`

Occurrences: 2

Context: ...the user has requested to change.                 special_token_str = special_token.content                 new_speci...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `special_token_xpath`

Occurrences: 2

Context: ...special_token = "[SPECIAL_TOKEN]"                 special_token_xpath = "/html/body/div/li[1]/div/span"                ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `special_tokens`

Occurrences: 2

Context: ...            # Assert there is online added_tokens special_tokens                 self.assertEqual(sum(tokens_with_...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `special_tokens_list`

Occurrences: 4

Context: ... tokens defined in the original tokenizer         special_tokens_list = SpecialTokensMixin.SPECIAL_TOKENS_ATTRIBUTES.co...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `special_tokens_map`

Occurrences: 14

Context: ...abbr": 1, "acronym": 2, "address": 3}         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `special_tokens_mask`

Occurrences: 20

Context: ...s = encoded_sequence["input_ids"]                 special_tokens_mask = encoded_sequence["special_tokens_mask"]        ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `split_special_tokens`

Occurrences: 1

Context: ...         special_token, add_special_tokens=False, split_special_tokens=True         )         self.assertTrue(len(encode...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tags_dict`

Occurrences: 3

Context: ..."\u0120l o", "\u0120lo w", "e r", ""]         cls.tags_dict = {"a": 0, "abbr": 1, "acronym": 2, "address": 3}...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `target_type`

Occurrences: 8

Context: ...des_and_xpaths()                 for return_type, target_type in zip(tokenizer_return_type, output_tensor_type)...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ort json import os import re import shutil import tempfile import unittest  from parameterized import parame...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_add_special_tokens`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_add_special_tokens(self):         tokenizers: list[MarkupLMTokenizer...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_add_tokens_tokenizer`

Occurrences: 1

Context: ...assertTrue(special_token not in decoded)      def test_add_tokens_tokenizer(self):         tokenizers: list[MarkupLMTokenizer...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_added_tokens_serialization`

Occurrences: 1

Context: ...== Hub -> Slow`, nothing much we can do")     def test_added_tokens_serialization(self):         pass      @unittest.skip("Chat is ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_alignment_methods`

Occurrences: 1

Context: ...DO: overwrite this very extensive test.")     def test_alignment_methods(self):         pass      def get_clean_sequence(s...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_batch_encode_dynamic_overflowing`

Occurrences: 1

Context: ...in_input_name="inputs"                 )      def test_batch_encode_dynamic_overflowing(self):         """         When calling batch_enc...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_batch_encode_plus_batch_sequence_length`

Occurrences: 1

Context: ...ncoded_sequences_1, encoded_sequences_2)      def test_batch_encode_plus_batch_sequence_length(self):         # Tests that all encoded values ha...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_batch_encode_plus_overflowing_tokens`

Occurrences: 1

Context: ...lus does not handle overflowing tokens.")     def test_batch_encode_plus_overflowing_tokens(self):         pass      def test_batch_encode_pl...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_batch_encode_plus_padding`

Occurrences: 1

Context: ...s_overflowing_tokens(self):         pass      def test_batch_encode_plus_padding(self):         # Test that padded sequences are e...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_build_inputs_with_special_tokens`

Occurrences: 1

Context: ...n(parameter_name, tokenizer.init_kwargs)      def test_build_inputs_with_special_tokens(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...ut_r, input_p, max_length, pad_token_id)      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_chat_template`

Occurrences: 1

Context: ...test.skip(reason="Chat is not supported")     def test_chat_template(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_chat_template_batched`

Occurrences: 1

Context: ...n't play well with table/layout models.")     def test_chat_template_batched(self):         pass      def get_input_output_tex...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_chat_template_return_assistant_tokens_mask`

Occurrences: 1

Context: ...  @unittest.skip("Chat is not supported")     def test_chat_template_return_assistant_tokens_mask(self):         pass      @unittest.skip("Chat is ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_chat_template_return_assistant_tokens_mask_truncated`

Occurrences: 1

Context: ...  @unittest.skip("Chat is not supported")     def test_chat_template_return_assistant_tokens_mask_truncated(self):         pass      def test_empty_input_str...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_compare_add_special_tokens`

Occurrences: 1

Context: ....assertSequenceEqual(tokens_r, tokens_p)      def test_compare_add_special_tokens(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_compare_prepare_for_model`

Occurrences: 1

Context: ...izer does not support prepare_for_model")     def test_compare_prepare_for_model(self):         pass      @slow     def test_only_...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_compare_pretokenized_inputs`

Occurrences: 1

Context: ...zer always expects pretokenized inputs.")     def test_compare_pretokenized_inputs(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_embedded_special_tokens`

Occurrences: 1

Context: ...enceEqual(input_p[key], input_r[key][0])      def test_embedded_special_tokens(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_empty_input_string`

Occurrences: 1

Context: ...okens_mask_truncated(self):         pass      def test_empty_input_string(self):         tokenizer_return_type = []        ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_encode_decode_with_spaces`

Occurrences: 1

Context: ...er.pad_token_id)      @require_tokenizers     def test_encode_decode_with_spaces(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_encode_plus_with_padding`

Occurrences: 1

Context: ...parameterized.expand([(True,), (False,)])     def test_encode_plus_with_padding(self, use_padding_as_call_kwarg: bool):         t...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_internal_consistency`

Occurrences: 1

Context: ...tion_mask == left_padded_attention_mask)      def test_internal_consistency(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_markuplm_integration_test`

Occurrences: 1

Context: ...(encoding.labels, [-100, 0, 1, 1, -100])      def test_markuplm_integration_test(self):         tokenizer_p = MarkupLMTokenizer.fr...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_markuplm_truncation_integration_test`

Occurrences: 1

Context: ...ple_num_special_tokens_to_add)      @slow     def test_markuplm_truncation_integration_test(self):         nodes, xpaths = self.get_nodes_and...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_mask_output`

Occurrences: 1

Context: ...      self.assertIsInstance(text_2, str)      def test_mask_output(self):         tokenizers = self.get_tokenizers(f...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_maximum_encoding_length_pair_input`

Occurrences: 1

Context: ...        return nodes, xpaths, output_ids      def test_maximum_encoding_length_pair_input(self):         # slow part fixed, fast part not  ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_maximum_encoding_length_single_input`

Occurrences: 1

Context: ...ken_xpath_tags_seq_second_sequence_slow)      def test_maximum_encoding_length_single_input(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_np_encode_plus_sent_to_model`

Occurrences: 1

Context: ..."Doesn't support returning Numpy arrays")     def test_np_encode_plus_sent_to_model(self):         pass      def test_padding_warning...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_number_of_added_tokens`

Occurrences: 1

Context: ...f.assertEqual(len(sequences), len(mask))      def test_number_of_added_tokens(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_offsets_mapping`

Occurrences: 1

Context: ...lf.assertIn(0, output["token_type_ids"])      def test_offsets_mapping(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_only_label_first_subword`

Occurrences: 1

Context: ..._for_model(self):         pass      @slow     def test_only_label_first_subword(self):         nodes = ["hello", "niels"]        ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_padding`

Occurrences: 1

Context: ...) - len(sequences)                     )      def test_padding(self, max_length=50):         for tokenizer, pret...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_padding_different_model_input_name`

Occurrences: 1

Context: ...rtEqual(input_dict, prepared_input_dict)      def test_padding_different_model_input_name(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_padding_to_multiple_of`

Occurrences: 1

Context: ...coded_sequences_batch)                 )      def test_padding_to_multiple_of(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_padding_warning_message_fast_tokenizer`

Occurrences: 1

Context: ...e_plus_sent_to_model(self):         pass      def test_padding_warning_message_fast_tokenizer(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_prepare_for_model`

Occurrences: 1

Context: ...ertEqual(expected_result, decoded_input)      def test_prepare_for_model(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...izer requires xpaths besides sequences.")     def test_pretokenized_inputs(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_right_and_left_padding`

Occurrences: 1

Context: ...               shutil.rmtree(tmpdirname)      def test_right_and_left_padding(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_right_and_left_truncation`

Occurrences: 1

Context: ... @unittest.skip(reason="Not implemented")     def test_right_and_left_truncation(self):         pass      @parameterized.expand([(...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...         model(**batch_encoded_sequence)      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 9

Context: ... rust_tokenizer_class = MarkupLMTokenizerFast     test_rust_tokenizer = True     from_pretrained_kwargs = {"cls_token":...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_save_and_load_tokenizer`

Occurrences: 1

Context: ...ual(encoded_sequence, filtered_sequence)      def test_save_and_load_tokenizer(self):         # safety check on max_len default ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_sequence_ids`

Occurrences: 1

Context: ...rtLessEqual(len(new_encoded_inputs), 20)      def test_sequence_ids(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 13

Context: ...ts_with_special_tokens(self):         if not self.test_slow_tokenizer:             # as we don't have a slow version, w...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_special_tokens_initialization`

Occurrences: 1

Context: ...lf.assertIn(None, output.sequence_ids())      def test_special_tokens_initialization(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_special_tokens_mask`

Occurrences: 1

Context: ...ual(encoded_sequence, filtered_sequence)      def test_special_tokens_mask(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_special_tokens_mask_input_pairs`

Occurrences: 1

Context: ...    self.assertEqual(output_p, output_r)      def test_special_tokens_mask_input_pairs(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_split_special_tokens`

Occurrences: 1

Context: ...ssertTrue(special_token_id in cr_output)      def test_split_special_tokens(self):         # TODO this is only possible for s...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_token_type_ids`

Occurrences: 1

Context: ...encoded_sequence == padded_sequence_left      def test_token_type_ids(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ... require_tokenizers, require_torch, slow  from ...test_tokenization_common import SMALL_TRAINING_CORPUS, TokenizerTesterMixi...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_tokenization_python_rust_equals`

Occurrences: 1

Context: ...     self.assertListEqual(ids, rust_ids)      def test_tokenization_python_rust_equals(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_tokenizer_slow_store_full_signature`

Occurrences: 1

Context: ..._to_multiple_of=8,                     )      def test_tokenizer_slow_store_full_signature(self):         signature = inspect.signature(self...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_torch_encode_plus_sent_to_model`

Occurrences: 1

Context: ...ded_tokens)      @require_torch     @slow     def test_torch_encode_plus_sent_to_model(self):         import torch          from transfo...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_training_new_tokenizer`

Occurrences: 1

Context: ...ue(len(encoded_split_special_token) > 1)      def test_training_new_tokenizer(self):         # This feature only exists for fas...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `test_training_new_tokenizer_with_special_tokens_change`

Occurrences: 1

Context: ...s_map, new_tokenizer.special_tokens_map)      def test_training_new_tokenizer_with_special_tokens_change(self):         # This feature only exists for fas...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._FILES_NAMES, MarkupLMTokenizer from transformers.testing_utils import require_tokenizers, require_torch, slow  f...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `token_ids`

Occurrences: 1

Context: ...agged                 # respectively with 0 and 1 token_ids                 # (regardless of whether the mode...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `token_type_ids`

Occurrences: 29

Context: ..._padded_special_tokens_mask)                  if "token_type_ids" in tokenizer.model_input_names:                 ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokenization_markuplm`

Occurrences: 1

Context: ...     logging, ) from transformers.models.markuplm.tokenization_markuplm import VOCAB_FILES_NAMES, MarkupLMTokenizer from ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...rom_pretrained_id = "microsoft/markuplm-base"     tokenizer_class = MarkupLMTokenizer     rust_tokenizer_class = Ma...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ...nizer_config_file = os.path.join(cls.tmpdirname, "tokenizer_config.json")          with open(cls.vocab_file, "w", en...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokenizer_config_file`

Occurrences: 2

Context: ...me, VOCAB_FILES_NAMES["merges_file"])         cls.tokenizer_config_file = os.path.join(cls.tmpdirname, "tokenizer_config....

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokenizer_cr`

Occurrences: 2

Context: ... if self.test_slow_tokenizer:                     tokenizer_cr = self.rust_tokenizer_class.from_pretrained(     ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokenizer_fast`

Occurrences: 4

Context: ...es, xpaths = self.get_nodes_and_xpaths()          tokenizer_fast = self.get_rust_tokenizer()         # check corre...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokenizer_kwargs_left`

Occurrences: 3

Context: ...              # Test left padding                 tokenizer_kwargs_left = {                     "max_length": sequence_le...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokenizer_kwargs_right`

Occurrences: 3

Context: ...             # Test right padding                 tokenizer_kwargs_right = {                     "max_length": sequence_le...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokenizer_p`

Occurrences: 49

Context: ...enizer(pretrained_name, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)  ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokenizer_r`

Occurrences: 81

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokenizer_return_type`

Occurrences: 9

Context: ...s      def test_empty_input_string(self):         tokenizer_return_type = []         output_tensor_type = []          if ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokenizer_slow`

Occurrences: 4

Context: ...n="test_slow_tokenizer is set to False")          tokenizer_slow = self.get_tokenizer()         # check correct be...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokenizers_list`

Occurrences: 9

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokens_p`

Occurrences: 7

Context: ...=xpaths, add_special_tokens=True)                 tokens_p = tokenizer_p.encode_plus(nodes, xpaths=xpaths, a...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokens_r`

Occurrences: 7

Context: ...ths = self.get_nodes_and_xpaths()                 tokens_r = tokenizer_r.encode_plus(nodes, xpaths=xpaths, a...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `tokens_with_offsets`

Occurrences: 8

Context: ...ext))]                  # No pair                 tokens_with_offsets = tokenizer_r.encode_plus(                     te...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `toks_ids`

Occurrences: 5

Context: ...        # toks_str = [t[1] for t in toks]         toks_ids = [t[0] for t in toks]          # Ensure consiste...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `toks_str`

Occurrences: 1

Context: ...gth:                 toks = toks + toks         # toks_str = [t[1] for t in toks]         toks_ids = [t[0] f...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `torch`

Occurrences: 4

Context: ...h_encode_plus_sent_to_model(self):         import torch          from transformers import MODEL_MAPPING, ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `total_length`

Occurrences: 5

Context: ...aths_0, add_special_tokens=False)                 total_length = len(sequence["input_ids"])                  sel...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `train_new_from_iterator`

Occurrences: 3

Context: ...ust_tokenizer()         new_tokenizer = tokenizer.train_new_from_iterator(SMALL_TRAINING_CORPUS, 100)          # Test we ca...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...st  from parameterized import parameterized  from transformers import (     AddedToken,     MarkupLMTokenizerFas...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `transformers.models.markuplm.tokenization_markuplm`

Occurrences: 1

Context: ...able,     is_torch_available,     logging, ) from transformers.models.markuplm.tokenization_markuplm import VOCAB_FILES_NAMES, MarkupLMTokenizer from ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... import VOCAB_FILES_NAMES, MarkupLMTokenizer from transformers.testing_utils import require_tokenizers, require_torch, slow  f...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `truncated_first_sequence`

Occurrences: 4

Context: ...tags_seq sequence with truncation                 truncated_first_sequence = (                     tokenizer(seq_0, xpaths=x...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `truncated_longest_sequence`

Occurrences: 3

Context: ...nput_ids"][:-2]                 )                 truncated_longest_sequence = (                     truncated_first_sequence ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `truncated_second_sequence`

Occurrences: 4

Context: ...e)["input_ids"]                 )                 truncated_second_sequence = (                     tokenizer(seq_0, xpaths=x...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `truncated_sequence`

Occurrences: 24

Context: ...=False,                     )                     truncated_sequence = information["input_ids"][0]                    ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `truncation_state`

Occurrences: 8

Context: ...g: {padding_state}"):                         for truncation_state in [True, "longest_first", "only_first"]:        ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `unittest`

Occurrences: 14

Context: ...os import re import shutil import tempfile import unittest  from parameterized import parameterized  from tr...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ... "address": 3}         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `use_padding_as_call_kwarg`

Occurrences: 3

Context: ...e,)])     def test_encode_plus_with_padding(self, use_padding_as_call_kwarg: bool):         tokenizers = self.get_tokenizers(...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ..._tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...{tokenizer.__class__.__name__}"):                 vocab_size = tokenizer.vocab_size                 all_size =...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...o", "\u0120world", "<unk>",]  # fmt: skip         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `with_prefix_space`

Occurrences: 2

Context: ...pass      def get_clean_sequence(self, tokenizer, with_prefix_space=False, max_length=20, min_length=5):         toks...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `with_special_tokens`

Occurrences: 8

Context: ...nodes), add_special_tokens=False)                 with_special_tokens = tokenizer_r.tokenize(" ".join(nodes), add_speci...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `xpath_subs_seq`

Occurrences: 21

Context: ...n_type_ids", "attention_mask", "xpath_tags_seq", "xpath_subs_seq"],                     input_p.keys(),           ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `xpath_tags_seq`

Occurrences: 60

Context: ..."input_ids", "token_type_ids", "attention_mask", "xpath_tags_seq", "xpath_subs_seq"],                     input_p....

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `xpath_tags_seq_first`

Occurrences: 2

Context: ...econd_sequence                 )                  xpath_tags_seq_first = [[5] * 50] * (                     len(tokenize...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `xpath_tags_seq_first_sequence`

Occurrences: 4

Context: ...nput_ids"]) - 2                 )                 xpath_tags_seq_first_sequence = (                     xpath_tags_seq_first     ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `xpath_tags_seq_longest_sequence`

Occurrences: 3

Context: ...path_tags_seq"][-(2 + stride) :]                  xpath_tags_seq_longest_sequence = (                     xpath_tags_seq_first_sequ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `xpath_tags_seq_second`

Occurrences: 2

Context: ...             )["xpath_tags_seq"]                  xpath_tags_seq_second = [[5] * 50] * len(                     tokenizer...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `xpath_tags_seq_second_sequence`

Occurrences: 4

Context: ...e)["input_ids"]                 )                 xpath_tags_seq_second_sequence = (                     xpath_tags_seq_second    ...

[View in documentation](test_tokenization_markuplm.py_docs.md)

### `xpaths_example`

Occurrences: 8

Context: ...      tokenizer.encode_plus(nodes_example, xpaths=xpaths_example)                     for nodes_example, xpaths_ex...

[View in documentation](test_tokenization_markuplm.py_docs.md)

