# Keywords: test_tokenization_common.py

**File**: `tests/test_tokenization_common.py`
**Keywords extracted**: 628

---

## Keyword Index

### `AddedToken`

Occurrences: 30

Context: ...ow, ) from transformers.tokenization_utils import AddedToken   if is_torch_available():     import torch     i...

[View in documentation](test_tokenization_common.py_docs.md)

### `AlbertTokenizer`

Occurrences: 2

Context: ...ort parameterized  from transformers import (     AlbertTokenizer,     AlbertTokenizerFast,     BertTokenizer,     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `AlbertTokenizerFast`

Occurrences: 2

Context: ...om transformers import (     AlbertTokenizer,     AlbertTokenizerFast,     BertTokenizer,     BertTokenizerFast,     Pr...

[View in documentation](test_tokenization_common.py_docs.md)

### `ArthurZucker`

Occurrences: 1

Context: ...seq1_tokens[-(2 + stride) :])      # TODO: FIXME @ArthurZucker     @unittest.skip(         reason="start to fail...

[View in documentation](test_tokenization_common.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ...           self.assertRaises(                     AssertionError, tokenizer_r.add_special_tokens, {"additional_spe...

[View in documentation](test_tokenization_common.py_docs.md)

### `AttributeError`

Occurrences: 4

Context: ...e = str(e)                     except (TypeError, AttributeError):                         # Some tokenizers canno...

[View in documentation](test_tokenization_common.py_docs.md)

### `BatchEncoding`

Occurrences: 5

Context: ...            self.assertEqual(len(value) % 8, 0, f"BatchEncoding.{key} is not multiple of 8")                     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `BertTokenizer`

Occurrences: 3

Context: ...    AlbertTokenizer,     AlbertTokenizerFast,     BertTokenizer,     BertTokenizerFast,     PreTrainedTokenizer, ...

[View in documentation](test_tokenization_common.py_docs.md)

### `BertTokenizerFast`

Occurrences: 3

Context: ...,     AlbertTokenizerFast,     BertTokenizer,     BertTokenizerFast,     PreTrainedTokenizer,     PreTrainedTokenizer...

[View in documentation](test_tokenization_common.py_docs.md)

### `ByteLevel`

Occurrences: 1

Context: ...x_space, add_prefix_space)             # Only the ByteLevel pre-tokenizer has the `add_prefix_space` attribut...

[View in documentation](test_tokenization_common.py_docs.md)

### `DistilBert`

Occurrences: 1

Context: ...purpose architectures (BERT, GPT-2, RoBERTa, XLM, DistilBert, XLNet...) for Natural "                 "Languag...

[View in documentation](test_tokenization_common.py_docs.md)

### `HuggingFace`

Occurrences: 4

Context: ...# Copyright 2019 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_tokenization_common.py_docs.md)

### `MODEL_MAPPING`

Occurrences: 4

Context: ...   import torch          from transformers import MODEL_MAPPING, TOKENIZER_MAPPING          MODEL_TOKENIZER_MAPPI...

[View in documentation](test_tokenization_common.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...rror                     )                 except NotImplementedError:                     self.skipTest(reason="Encoun...

[View in documentation](test_tokenization_common.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...traceback import unittest from collections import OrderedDict from itertools import takewhile from pathlib impo...

[View in documentation](test_tokenization_common.py_docs.md)

### `Path`

Occurrences: 19

Context: ...om itertools import takewhile from pathlib import Path from typing import TYPE_CHECKING, Any, Union  fro...

[View in documentation](test_tokenization_common.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...   if TYPE_CHECKING:     from transformers import PreTrainedConfig, PreTrainedModel   def use_cache_if_possible(func...

[View in documentation](test_tokenization_common.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...G:     from transformers import PreTrainedConfig, PreTrainedModel   def use_cache_if_possible(func):     @functools...

[View in documentation](test_tokenization_common.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 6

Context: ...st,     BertTokenizer,     BertTokenizerFast,     PreTrainedTokenizer,     PreTrainedTokenizerBase,     PreTrainedToken...

[View in documentation](test_tokenization_common.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...  BertTokenizerFast,     PreTrainedTokenizer,     PreTrainedTokenizerBase,     PreTrainedTokenizerFast,     SpecialTokensMi...

[View in documentation](test_tokenization_common.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 10

Context: ...rainedTokenizer,     PreTrainedTokenizerBase,     PreTrainedTokenizerFast,     SpecialTokensMixin,     Trainer,     Trainin...

[View in documentation](test_tokenization_common.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... languages and deep interoperability between Jax, PyTorch and TensorFlow.",                 "BERT is design...

[View in documentation](test_tokenization_common.py_docs.md)

### `SpecialTokensMixin`

Occurrences: 2

Context: ...edTokenizerBase,     PreTrainedTokenizerFast,     SpecialTokensMixin,     Trainer,     TrainingArguments,     is_mlx_a...

[View in documentation](test_tokenization_common.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...while from pathlib import Path from typing import TYPE_CHECKING, Any, Union  from parameterized import parameteri...

[View in documentation](test_tokenization_common.py_docs.md)

### `TemporaryDirectory`

Occurrences: 16

Context: ...return_dict=False)                  with tempfile.TemporaryDirectory() as tmp_dir_name:                     save_files...

[View in documentation](test_tokenization_common.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...nd deep interoperability between Jax, PyTorch and TensorFlow.",                 "BERT is designed to pre-train...

[View in documentation](test_tokenization_common.py_docs.md)

### `TestCase`

Occurrences: 7

Context: ...est_sentencepiece_ignore_case"]          unittest.TestCase().assertTrue(hasattr(tokenizer, "sp_model_kwargs"...

[View in documentation](test_tokenization_common.py_docs.md)

### `TokenizerFast`

Occurrences: 1

Context: ...ame__.startswith(tokenizer_fast.__name__.replace("TokenizerFast", "")):                     model_tokenizer_mappi...

[View in documentation](test_tokenization_common.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...cks.         test_sentencepiece_ignore_case: See `TokenizerTesterMixin.test_sentencepiece_ignore_case`.     """     text...

[View in documentation](test_tokenization_common.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...zerFast,     SpecialTokensMixin,     Trainer,     TrainingArguments,     is_mlx_available,     is_torch_available,   ...

[View in documentation](test_tokenization_common.py_docs.md)

### `TypeError`

Occurrences: 6

Context: ... raise an error                 self.assertRaises(TypeError, tokenizer_r.tokenize, None)                 self...

[View in documentation](test_tokenization_common.py_docs.md)

### `ValueError`

Occurrences: 13

Context: ...enizer(**kwargs)]         else:             raise ValueError("This tokenizer class has no tokenizer to be test...

[View in documentation](test_tokenization_common.py_docs.md)

### `_check_no_pad_token_padding`

Occurrences: 9

Context: ...t_tokenizer(pretrained_name)                 self._check_no_pad_token_padding(tokenizer_r, conversations)                  toke...

[View in documentation](test_tokenization_common.py_docs.md)

### `_test_added_vocab_and_eos`

Occurrences: 7

Context: ...    # Utility to test the added vocab         def _test_added_vocab_and_eos(expected, tokenizer_class, expected_eos, temp_dir...

[View in documentation](test_tokenization_common.py_docs.md)

### `_test_subword_regularization_tokenizer`

Occurrences: 2

Context: ...odel)})      return model_tokenizer_mapping   def _test_subword_regularization_tokenizer(in_queue, out_queue, timeout):     error = None  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `a_new_additional_special_token`

Occurrences: 4

Context: ...d                 new_added_tokens = [AddedToken("a_new_additional_special_token", lstrip=True)]                 tokenizer = token...

[View in documentation](test_tokenization_common.py_docs.md)

### `accepted_model_main_input_names`

Occurrences: 2

Context: ...f test_model_input_names_signature(self):         accepted_model_main_input_names = [             "input_ids",  # nlp models       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `add_prefix_space`

Occurrences: 25

Context: ...rn_overflowing_tokens=True,                     # add_prefix_space=False,                 )                  # Overf...

[View in documentation](test_tokenization_common.py_docs.md)

### `add_special_tokens`

Occurrences: 145

Context: ...filter(lambda t: [t[0]] == tokenizer.encode(t[1], add_special_tokens=False), toks))         if max_length is not None ...

[View in documentation](test_tokenization_common.py_docs.md)

### `add_tokens`

Occurrences: 19

Context: ... `added_tokens_decoder`                 tokenizer.add_tokens([SPECIAL_TOKEN_1], special_tokens=True)          ...

[View in documentation](test_tokenization_common.py_docs.md)

### `added_tokens`

Occurrences: 12

Context: ...               # Check we have the same number of added_tokens for both pair and non-pair inputs.               ...

[View in documentation](test_tokenization_common.py_docs.md)

### `added_tokens_decoder`

Occurrences: 10

Context: ...dd the token to `_additional_special_tokens` and `added_tokens_decoder`                 tokenizer.add_tokens([SPECIAL_TO...

[View in documentation](test_tokenization_common.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...    attributes_list += [                         "added_tokens_encoder",                         "added_tokens_decoder",...

[View in documentation](test_tokenization_common.py_docs.md)

### `added_toks`

Occurrences: 2

Context: ..., lstrip=True),                 ]                 added_toks = tokenizer.add_tokens(new_toks)                 ...

[View in documentation](test_tokenization_common.py_docs.md)

### `additional_chat_templates`

Occurrences: 4

Context: ...               self.assertFalse(Path(tmpdirname, "additional_chat_templates").is_dir())                 reloaded_tokenizer = ...

[View in documentation](test_tokenization_common.py_docs.md)

### `additional_special_tokens`

Occurrences: 47

Context: ...kenizer.add_special_tokens(                     {"additional_special_tokens": [SPECIAL_TOKEN_2]}, replace_additional_special_...

[View in documentation](test_tokenization_common.py_docs.md)

### `additional_special_tokens_ids`

Occurrences: 5

Context: ...              self.assertTrue(hasattr(tokenizer, "additional_special_tokens_ids"))                  attributes_list = [          ...

[View in documentation](test_tokenization_common.py_docs.md)

### `after_tokenizer`

Occurrences: 13

Context: ...izer.save_pretrained(tmpdirname)                  after_tokenizer = tokenizer.__class__.from_pretrained(tmpdirname)...

[View in documentation](test_tokenization_common.py_docs.md)

### `after_tokens`

Occurrences: 6

Context: ...ass__.from_pretrained(tmpdirname)                 after_tokens = after_tokenizer.encode(sample_text, add_special...

[View in documentation](test_tokenization_common.py_docs.md)

### `after_vocab`

Occurrences: 10

Context: ...e_text, add_special_tokens=False)                 after_vocab = after_tokenizer.get_vocab()                 sel...

[View in documentation](test_tokenization_common.py_docs.md)

### `all_size`

Occurrences: 3

Context: ...vocab_size = tokenizer.vocab_size                 all_size = len(tokenizer)                  self.assertNotE...

[View in documentation](test_tokenization_common.py_docs.md)

### `all_special_tokens`

Occurrences: 5

Context: ...e_text, text)          special_tokens = tokenizer.all_special_tokens         special_tokens_string = tokenizer.convert...

[View in documentation](test_tokenization_common.py_docs.md)

### `all_special_tokens_extended`

Occurrences: 11

Context: ...  self.assertSequenceEqual(             tokenizer.all_special_tokens_extended,             new_tokenizer.all_special_tokens_ext...

[View in documentation](test_tokenization_common.py_docs.md)

### `all_tokens`

Occurrences: 3

Context: ...in the middle of the vocabulary     #             all_tokens = sorted(tokenizer.get_vocab().keys())     #     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `an_additional_special_token`

Occurrences: 5

Context: ...tokenizer_config["additional_special_tokens"] = ["an_additional_special_token"]                  with open(os.path.join(tmp_dir...

[View in documentation](test_tokenization_common.py_docs.md)

### `apply_chat_template`

Occurrences: 35

Context: ..._.__name__}"):                 output = tokenizer.apply_chat_template(                     dummy_conversation, chat_tem...

[View in documentation](test_tokenization_common.py_docs.md)

### `assert_batch_padded_input_match`

Occurrences: 10

Context: ...eEqual(padded_tokens_r, padded_tokens_p)      def assert_batch_padded_input_match(         self,         input_r: dict,         inp...

[View in documentation](test_tokenization_common.py_docs.md)

### `assert_padded_input_match`

Occurrences: 12

Context: ...     self.assertEqual(expected, decoded)      def assert_padded_input_match(self, input_r: list, input_p: list, max_length: i...

[View in documentation](test_tokenization_common.py_docs.md)

### `assistant_end`

Occurrences: 14

Context: ...tant_prefix_suffix[i][0][0]))                     assistant_end = output.char_to_token(                         i...

[View in documentation](test_tokenization_common.py_docs.md)

### `assistant_masks`

Occurrences: 24

Context: ...                 self.assertEqual(type(output_pt["assistant_masks"]), torch.Tensor)                 self.assertEqua...

[View in documentation](test_tokenization_common.py_docs.md)

### `assistant_prefix_suffix`

Occurrences: 13

Context: ...esponding tokens in the tokenized output.         assistant_prefix_suffix = [             [("start turn 1", "end turn 1<|im...

[View in documentation](test_tokenization_common.py_docs.md)

### `assistant_start`

Occurrences: 22

Context: ...chat_template=dummy_template)                     assistant_start = output.char_to_token(i, chat_string.index(assis...

[View in documentation](test_tokenization_common.py_docs.md)

### `attached_sequences`

Occurrences: 3

Context: ... seq_1, add_special_tokens=False)                 attached_sequences = tokenizer.encode(seq_0, seq_1, add_special_toke...

[View in documentation](test_tokenization_common.py_docs.md)

### `attention_mask`

Occurrences: 27

Context: ...d_token_id)          for i_r, i_p in zip(input_r["attention_mask"], input_p["attention_mask"]):             self.a...

[View in documentation](test_tokenization_common.py_docs.md)

### `attributes_list`

Occurrences: 9

Context: ...{tokenizer.__class__.__name__}"):                 attributes_list = [                     "bos_token",             ...

[View in documentation](test_tokenization_common.py_docs.md)

### `backend_tokenizer`

Occurrences: 7

Context: ...This is the first sentence"          if tokenizer.backend_tokenizer.normalizer is not None:             expected_resu...

[View in documentation](test_tokenization_common.py_docs.md)

### `batch_encode`

Occurrences: 1

Context: ...erflowing(self):         """         When calling batch_encode with multiple sequence it can returns different n...

[View in documentation](test_tokenization_common.py_docs.md)

### `batch_encode_plus`

Occurrences: 62

Context: ...tch_encode_plus_sequences):         # Switch from batch_encode_plus format:   {'input_ids': [[...], [...]], ...}     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `batch_encode_plus_sequences`

Occurrences: 4

Context: ...f convert_batch_encode_plus_format_to_encode_plus(batch_encode_plus_sequences):         # Switch from batch_encode_plus format:...

[View in documentation](test_tokenization_common.py_docs.md)

### `batch_encoded_sequence`

Occurrences: 4

Context: ...ncoded_sequence.to(model.device)                  batch_encoded_sequence = tokenizer.batch_encode_plus([sequence, sequence...

[View in documentation](test_tokenization_common.py_docs.md)

### `batch_encoded_sequence_fast`

Occurrences: 4

Context: ...plus(sequence, return_tensors="pt")         #     batch_encoded_sequence_fast = fast_tokenizer.batch_encode_plus([sequence, seq...

[View in documentation](test_tokenization_common.py_docs.md)

### `batch_encoder_only`

Occurrences: 4

Context: ...tEqual(batch.labels.shape[1], 3)                  batch_encoder_only = tokenizer.prepare_seq2seq_batch(               ...

[View in documentation](test_tokenization_common.py_docs.md)

### `batch_encoding`

Occurrences: 25

Context: ...(text, add_special_tokens=False)                  batch_encoding = tokenizer_r.batch_encode_plus([text] * batch_si...

[View in documentation](test_tokenization_common.py_docs.md)

### `batch_kwargs`

Occurrences: 5

Context: ...tokens": False,                 }                 batch_kwargs = {                     "is_split_into_words": Tr...

[View in documentation](test_tokenization_common.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...           text = " ".join(words)                 batch_size = 3                  encoding = tokenizer_r.encod...

[View in documentation](test_tokenization_common.py_docs.md)

### `before_tokens`

Occurrences: 6

Context: ...ery happy, UNwant\u00e9d,running"                 before_tokens = tokenizer.encode(sample_text, add_special_token...

[View in documentation](test_tokenization_common.py_docs.md)

### `before_vocab`

Occurrences: 6

Context: ...e_text, add_special_tokens=False)                 before_vocab = tokenizer.get_vocab()                 tokenizer...

[View in documentation](test_tokenization_common.py_docs.md)

### `bos_token`

Occurrences: 4

Context: ...         attributes_list = [                     "bos_token",                     "eos_token",               ...

[View in documentation](test_tokenization_common.py_docs.md)

### `break_output`

Occurrences: 2

Context: ...{tokenizer.__class__.__name__}"):                 break_output = tokenizer.apply_chat_template(                 ...

[View in documentation](test_tokenization_common.py_docs.md)

### `break_template`

Occurrences: 2

Context: ...ja     def test_jinja_loopcontrols(self):         break_template = """         {%- for message in messages %}     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 9

Context: ...               if (                     tokenizer.build_inputs_with_special_tokens.__qualname__.split(".")[0] != "PreTrainedTokenize...

[View in documentation](test_tokenization_common.py_docs.md)

### `char_to_token`

Occurrences: 28

Context: ...ate)                     assistant_start = output.char_to_token(i, chat_string.index(assistant_prefix_suffix[i][0...

[View in documentation](test_tokenization_common.py_docs.md)

### `char_to_word`

Occurrences: 17

Context: ...dex), last_token_index)                  # Assert char_to_word                 self.assertEqual(encoding.char_to...

[View in documentation](test_tokenization_common.py_docs.md)

### `chat_string`

Occurrences: 16

Context: ... in enumerate(conversations):                     chat_string = tokenizer_r.apply_chat_template(conv, tokenize=...

[View in documentation](test_tokenization_common.py_docs.md)

### `chat_template`

Occurrences: 76

Context: ...template(                     dummy_conversation, chat_template=dummy_template, tokenize=False, return_dict=False...

[View in documentation](test_tokenization_common.py_docs.md)

### `chat_template_file`

Occurrences: 3

Context: ...ja") for file in save_files))                     chat_template_file = Path(tmp_dir_name) / "chat_template.jinja"     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 2

Context: ...g, ) from transformers.testing_utils import (     check_json_file_has_correct_format,     get_tests_dir,     require_jinja,     requir...

[View in documentation](test_tokenization_common.py_docs.md)

### `check_subword_sampling`

Occurrences: 2

Context: ...kenizer.sp_model_kwargs, sp_model_kwargs)         check_subword_sampling(tokenizer, test_sentencepiece_ignore_case=test_se...

[View in documentation](test_tokenization_common.py_docs.md)

### `class_signature`

Occurrences: 2

Context: ...         # Test with a special tokens map         class_signature = inspect.signature(tokenizer.__class__)         ...

[View in documentation](test_tokenization_common.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 8

Context: ...   toks = [             (i, tokenizer.decode([i], clean_up_tokenization_spaces=False)) for i in set(tokenizer.get_vocab().values...

[View in documentation](test_tokenization_common.py_docs.md)

### `cls_id`

Occurrences: 2

Context: ...zer.cls_token: "<cls>"}             )             cls_id = new_tokenizer.get_vocab()["<cls>"]             ...

[View in documentation](test_tokenization_common.py_docs.md)

### `cls_token`

Occurrences: 7

Context: ...                "pad_token",                     "cls_token",                     "mask_token",              ...

[View in documentation](test_tokenization_common.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...cls>")             self.assertEqual(new_tokenizer.cls_token_id, cls_id)          # Create a new mapping from the...

[View in documentation](test_tokenization_common.py_docs.md)

### `collections`

Occurrences: 1

Context: ...rt tempfile import traceback import unittest from collections import OrderedDict from itertools import takewhil...

[View in documentation](test_tokenization_common.py_docs.md)

### `config_class`

Occurrences: 4

Context: ... is not in the MODEL_TOKENIZER")                  config_class, model_class = MODEL_TOKENIZER_MAPPING[tokenizer....

[View in documentation](test_tokenization_common.py_docs.md)

### `config_dict`

Occurrences: 4

Context: ....read_text(), dummy_template)                     config_dict = json.loads((Path(tmp_dir_name) / "tokenizer_con...

[View in documentation](test_tokenization_common.py_docs.md)

### `continue_final_message`

Occurrences: 5

Context: ...on, chat_template=dummy_template, tokenize=False, continue_final_message=False                 )                 self.asse...

[View in documentation](test_tokenization_common.py_docs.md)

### `control_symbols`

Occurrences: 1

Context: ... Fast tokenizer may have user_defined_symbols and control_symbols added, unlike slow                             se...

[View in documentation](test_tokenization_common.py_docs.md)

### `convert_batch_encode_plus_format_to_encode_plus`

Occurrences: 5

Context: ...equenceEqual(i_r, i_p)      @staticmethod     def convert_batch_encode_plus_format_to_encode_plus(batch_encode_plus_sequences):         # Switch fr...

[View in documentation](test_tokenization_common.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 11

Context: ...                token_to_test_setters = tokenizer.convert_ids_to_tokens(                     token_id_to_test_setters, sk...

[View in documentation](test_tokenization_common.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 7

Context: ...enize(input_text)                 ids = tokenizer.convert_tokens_to_ids(tokens)                 ids_2 = tokenizer.encode(...

[View in documentation](test_tokenization_common.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 8

Context: ...  unittest.TestCase().assertEqual(text, tokenizer.convert_tokens_to_string(tokens).lower())         else:             unitte...

[View in documentation](test_tokenization_common.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_tokenization_common.py_docs.md)

### `cr_output`

Occurrences: 3

Context: ... this is a <special> token")                      cr_output = tokenizer_cr.encode("Hey this is a <special> to...

[View in documentation](test_tokenization_common.py_docs.md)

### `create_token_type_ids_from_sequences`

Occurrences: 4

Context: ...ate output                 output_r = tokenizer_r.create_token_type_ids_from_sequences(input_simple)                 output_p = tokenize...

[View in documentation](test_tokenization_common.py_docs.md)

### `decode_kwargs`

Occurrences: 6

Context: ...      sequences: list[str] | None = None,         decode_kwargs: dict[str, Any] | None = None,         padding: b...

[View in documentation](test_tokenization_common.py_docs.md)

### `decoded_input`

Occurrences: 4

Context: ....assertEqual(len(inputs["input_ids"]), 2)         decoded_input = new_tokenizer.decode(inputs["input_ids"][0], sk...

[View in documentation](test_tokenization_common.py_docs.md)

### `decoded_sequences`

Occurrences: 2

Context: ...tokenizer(sequences, padding=padding)             decoded_sequences = [                 tokenizer.decode(seq, skip_sp...

[View in documentation](test_tokenization_common.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...sk.shape[1], 3)                 self.assertNotIn("decoder_input_ids", batch_encoder_only)      def test_is_fast(self)...

[View in documentation](test_tokenization_common.py_docs.md)

### `deprecation_warnings`

Occurrences: 4

Context: ... Reset warnings                         tokenizer.deprecation_warnings = {}                         with self.assertLogs...

[View in documentation](test_tokenization_common.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ...turn_dict=False                 )                 dict_output = tokenizer.apply_chat_template(                 ...

[View in documentation](test_tokenization_common.py_docs.md)

### `do_lower_case`

Occurrences: 33

Context: ...      tokenizers = self.get_tokenizers(fast=True, do_lower_case=True)         for tokenizer in tokenizers:       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...     # TODO  @ArthurZ Refactor testing as now the do_normalize works for special and non special                ...

[View in documentation](test_tokenization_common.py_docs.md)

### `do_train`

Occurrences: 1

Context: ...ning_args = TrainingArguments(output_dir=tmp_dir, do_train=True, use_cpu=True)                     trainer =...

[View in documentation](test_tokenization_common.py_docs.md)

### `dummy_conversation`

Occurrences: 27

Context: ...ole'] + message['content']}}{% endfor %}"         dummy_conversation = [             {"role": "system", "content": "sy...

[View in documentation](test_tokenization_common.py_docs.md)

### `dummy_conversations`

Occurrences: 4

Context: ...ole'] + message['content']}}{% endfor %}"         dummy_conversations = [             [                 {"role": "syste...

[View in documentation](test_tokenization_common.py_docs.md)

### `dummy_template`

Occurrences: 35

Context: ...e_jinja     def test_chat_template(self):         dummy_template = "{% for message in messages %}{{message['role']...

[View in documentation](test_tokenization_common.py_docs.md)

### `empty_input_string`

Occurrences: 2

Context: ...)      def test_empty_input_string(self):         empty_input_string = ""         tokenizer_return_type = []         o...

[View in documentation](test_tokenization_common.py_docs.md)

### `empty_tokens`

Occurrences: 2

Context: ...oken.")                 else:                     empty_tokens = tokenizer("", padding=True, pad_to_multiple_of=...

[View in documentation](test_tokenization_common.py_docs.md)

### `enable_sampling`

Occurrences: 1

Context: ...r the slow tokenizer.         sp_model_kwargs = {"enable_sampling": True, "alpha": 0.1, "nbest_size": -1}         t...

[View in documentation](test_tokenization_common.py_docs.md)

### `encode_plus`

Occurrences: 73

Context: ..., [...]], ...}         # to the list of examples/ encode_plus format: [{'input_ids': [...], ...}, {'input_ids':...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoded_masked`

Occurrences: 10

Context: ...ce_0, add_special_tokens=False)     #             encoded_masked = tokenizer.encode(sequence_masked_0, add_special...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoded_sequence`

Occurrences: 39

Context: ...          # Testing single inputs                 encoded_sequence = tokenizer.encode(sequence_0, add_special_tokens...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoded_sequence_dict`

Occurrences: 6

Context: ...ence_0, add_special_tokens=False)                 encoded_sequence_dict = tokenizer.encode_plus(                     sequ...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoded_sequence_fast`

Occurrences: 4

Context: ...kenizer = self.get_rust_tokenizer()         #     encoded_sequence_fast = fast_tokenizer.encode_plus(sequence, return_ten...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoded_sequence_w_special`

Occurrences: 6

Context: ...fix_space=False                 )                 encoded_sequence_w_special = encoded_sequence_dict["input_ids"]             ...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoded_sequences`

Occurrences: 7

Context: ...rrectly pads",                 ]                  encoded_sequences = [tokenizer.encode_plus(sequence) for sequence i...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoded_sequences_batch`

Occurrences: 6

Context: ...uence) for sequence in sequences]                 encoded_sequences_batch = tokenizer.batch_encode_plus(sequences, padding=...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoded_sequences_batch_padded`

Occurrences: 2

Context: ...e in sequences                 ]                  encoded_sequences_batch_padded = tokenizer.batch_encode_plus(sequences, padding=...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoded_sequences_padded`

Occurrences: 2

Context: ...en_padding(tokenizer, sequences)                  encoded_sequences_padded = [                     tokenizer.encode_plus(seq...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoded_special_token`

Occurrences: 3

Context: ...pecial_token = str(special_token)                 encoded_special_token = tokenizer.encode(special_token, add_special_tok...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoded_special_token_split`

Occurrences: 2

Context: ...n encoded_special_token_unsplit)                  encoded_special_token_split = tokenizer_py.encode(special_token, add_special_...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoded_special_token_unsplit`

Occurrences: 2

Context: ...vert_tokens_to_ids(special_token)                 encoded_special_token_unsplit = tokenizer_py.encode(                     specia...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoding_data`

Occurrences: 2

Context: ... encoding["input_ids"]             ]              encoding_data = encoding.data             self.assertDictEqual(...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoding_fast`

Occurrences: 2

Context: ..._token_padding(tokenizer_fast, sequence)          encoding_fast = tokenizer_fast(sequence)          with self.ass...

[View in documentation](test_tokenization_common.py_docs.md)

### `encoding_slow`

Occurrences: 2

Context: ..._token_padding(tokenizer_slow, sequence)          encoding_slow = tokenizer_slow(sequence)          with self.ass...

[View in documentation](test_tokenization_common.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ...                "bos_token",                     "eos_token",                     "unk_token",               ...

[View in documentation](test_tokenization_common.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...            self.assertEqual(tokens[0], tokenizer.eos_token_id)                 self.assertEqual(tokens[-2], tok...

[View in documentation](test_tokenization_common.py_docs.md)

### `error_message`

Occurrences: 3

Context: ...ers", level="WARNING") as cm:                     error_message = ""                     try:                    ...

[View in documentation](test_tokenization_common.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...izer_integration_test_util(         self,         expected_encoding: dict,         model_name: str,         revision:...

[View in documentation](test_tokenization_common.py_docs.md)

### `expected_eos`

Occurrences: 2

Context: ...st_added_vocab_and_eos(expected, tokenizer_class, expected_eos, temp_dir):             tokenizer = tokenizer_cla...

[View in documentation](test_tokenization_common.py_docs.md)

### `expected_output`

Occurrences: 5

Context: ...content": "assistant message"},         ]         expected_output = "systemsystem messageuseruser messageassistanta...

[View in documentation](test_tokenization_common.py_docs.md)

### `expected_result`

Occurrences: 8

Context: ...input_ids"][0], skip_special_tokens=True)         expected_result = "This is the first sentence"          if tokeni...

[View in documentation](test_tokenization_common.py_docs.md)

### `f_data`

Occurrences: 2

Context: ...}/fixtures/sample_text.txt", encoding="utf-8") as f_data:             cls._data = f_data.read().replace("\...

[View in documentation](test_tokenization_common.py_docs.md)

### `fast_decoded`

Occurrences: 2

Context: ..._decoded = tokenizer.decode(slow_ids)             fast_decoded = rust_tokenizer.decode(slow_ids)             sel...

[View in documentation](test_tokenization_common.py_docs.md)

### `fast_encode`

Occurrences: 2

Context: ...r.encode(string_to_check)                         fast_encode = rust_tokenizer.encode(string_to_check)         ...

[View in documentation](test_tokenization_common.py_docs.md)

### `fast_from_saved`

Occurrences: 3

Context: ...r_py.save_pretrained(tmp_dir)                     fast_from_saved = self.tokenizer_class.from_pretrained(tmp_dir)  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `fast_ids`

Occurrences: 2

Context: ... slow_ids = tokenizer(text).input_ids             fast_ids = rust_tokenizer(text).input_ids             self...

[View in documentation](test_tokenization_common.py_docs.md)

### `fast_tokenizer`

Occurrences: 10

Context: ...     # if self.test_rust_tokenizer:         #     fast_tokenizer = self.get_rust_tokenizer()         #     encoded...

[View in documentation](test_tokenization_common.py_docs.md)

### `file_path`

Occurrences: 4

Context: ...e saved in the correct format                 for file_path in tokenizer_r_files + tokenizer_p_files:        ...

[View in documentation](test_tokenization_common.py_docs.md)

### `filter_non_english`

Occurrences: 1

Context: ...and numbers 12 3.", "But not this one."], ]   def filter_non_english(_, pretrained_name: str):     """Filter all the m...

[View in documentation](test_tokenization_common.py_docs.md)

### `filter_roberta_detectors`

Occurrences: 1

Context: ...etrained_name for lang in NON_ENGLISH_TAGS)   def filter_roberta_detectors(_, pretrained_name: str):     return "detector" n...

[View in documentation](test_tokenization_common.py_docs.md)

### `filtered_sequence`

Occurrences: 6

Context: ...len(encoded_sequence_w_special))                  filtered_sequence = [x for i, x in enumerate(encoded_sequence_w_spe...

[View in documentation](test_tokenization_common.py_docs.md)

### `first_ten_tokens`

Occurrences: 4

Context: ...                 # Build sequence                 first_ten_tokens = list(tokenizer.get_vocab().keys())[:10]        ...

[View in documentation](test_tokenization_common.py_docs.md)

### `format_exc`

Occurrences: 1

Context: ...   except Exception:         error = f"{traceback.format_exc()}"      results = {"error": error}     out_queue...

[View in documentation](test_tokenization_common.py_docs.md)

### `formatted_input`

Occurrences: 3

Context: ...r.convert_tokens_to_ids(tokens)     #             formatted_input = tokenizer.encode(sequence, add_special_tokens=T...

[View in documentation](test_tokenization_common.py_docs.md)

### `from_pretrained`

Occurrences: 43

Context: ...cls.tmpdirname         return cls.tokenizer_class.from_pretrained(pretrained_name, **kwargs)      @classmethod     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `from_pretrained_filter`

Occurrences: 1

Context: ...ens = False     from_pretrained_kwargs = None     from_pretrained_filter = None     from_pretrained_id = None     from_pre...

[View in documentation](test_tokenization_common.py_docs.md)

### `from_pretrained_id`

Occurrences: 7

Context: ...args = None     from_pretrained_filter = None     from_pretrained_id = None     from_pretrained_vocab_key = "vocab_fil...

[View in documentation](test_tokenization_common.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 3

Context: ...True     space_between_special_tokens = False     from_pretrained_kwargs = None     from_pretrained_filter = None     from...

[View in documentation](test_tokenization_common.py_docs.md)

### `from_pretrained_vocab_key`

Occurrences: 1

Context: ...d_filter = None     from_pretrained_id = None     from_pretrained_vocab_key = "vocab_file"     test_seq2seq = True      # set...

[View in documentation](test_tokenization_common.py_docs.md)

### `from_slow`

Occurrences: 2

Context: ...enizer = self.get_rust_tokenizer(pretrained_name, from_slow=True, legacy=False)                 input_full_vo...

[View in documentation](test_tokenization_common.py_docs.md)

### `full_encoding`

Occurrences: 2

Context: ... middle of the assistant content.                 full_encoding = tokenizer_r.apply_chat_template(               ...

[View in documentation](test_tokenization_common.py_docs.md)

### `functools`

Occurrences: 3

Context: ...imitations under the License.  import copy import functools import inspect import itertools import json impor...

[View in documentation](test_tokenization_common.py_docs.md)

### `get_clean_sequence`

Occurrences: 6

Context: ..._texts(self, tokenizer):         input_txt = self.get_clean_sequence(tokenizer)[0]         return input_txt, input_txt...

[View in documentation](test_tokenization_common.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...       is_using_common_embeddings = hasattr(model.get_input_embeddings(), "weight")                 if is_using_common_e...

[View in documentation](test_tokenization_common.py_docs.md)

### `get_input_output_texts`

Occurrences: 3

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def get_input_output_texts(self, tokenizer):         input_txt = self.get_cl...

[View in documentation](test_tokenization_common.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...urn copied      return wrapper   logger = logging.get_logger(__name__)  NON_ENGLISH_TAGS = ["chinese", "dutch"...

[View in documentation](test_tokenization_common.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 46

Context: ...       return [self.get_tokenizer(**kwargs), self.get_rust_tokenizer(**kwargs)]         elif fast and self.test_rust_t...

[View in documentation](test_tokenization_common.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...ort (     check_json_file_has_correct_format,     get_tests_dir,     require_jinja,     require_read_token,     r...

[View in documentation](test_tokenization_common.py_docs.md)

### `get_tokenizer`

Occurrences: 33

Context: ...elf.test_slow_tokenizer:             return [self.get_tokenizer(**kwargs), self.get_rust_tokenizer(**kwargs)]    ...

[View in documentation](test_tokenization_common.py_docs.md)

### `get_tokenizer_func`

Occurrences: 3

Context: ...nitialization_with_conflicting_key(self):         get_tokenizer_func = self.get_rust_tokenizer if self.test_rust_token...

[View in documentation](test_tokenization_common.py_docs.md)

### `get_tokenizers`

Occurrences: 60

Context: ...e)         return output_txt, output_ids      def get_tokenizers(self, fast=True, **kwargs) -> list[PreTrainedToke...

[View in documentation](test_tokenization_common.py_docs.md)

### `get_vocab`

Occurrences: 17

Context: ...okenization_spaces=False)) for i in set(tokenizer.get_vocab().values())         ]         toks = list(filter(...

[View in documentation](test_tokenization_common.py_docs.md)

### `i_no`

Occurrences: 2

Context: ...in no_special_tokens:                         for i_no, i_with in zip(no_special_tokens[key], with_speci...

[View in documentation](test_tokenization_common.py_docs.md)

### `i_with`

Occurrences: 2

Context: ...special_tokens:                         for i_no, i_with in zip(no_special_tokens[key], with_special_token...

[View in documentation](test_tokenization_common.py_docs.md)

### `ids_to_decode`

Occurrences: 4

Context: ..._full_vocab_ids) - 100, 100):                     ids_to_decode = input_full_vocab_ids[chunk : chunk + 100]      ...

[View in documentation](test_tokenization_common.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def get_input_output_texts(self, token...

[View in documentation](test_tokenization_common.py_docs.md)

### `im_end`

Occurrences: 24

Context: ... message['role'] + '\n' + message['content'] + '<|im_end|>' + '\n'}}"             "{% elif (message['role'...

[View in documentation](test_tokenization_common.py_docs.md)

### `im_start`

Occurrences: 23

Context: ...age['role'] != 'assistant') %}"             "{{'<|im_start|>' + message['role'] + '\n' + message['content'] ...

[View in documentation](test_tokenization_common.py_docs.md)

### `in_queue`

Occurrences: 2

Context: ...ping   def _test_subword_regularization_tokenizer(in_queue, out_queue, timeout):     error = None      try: ...

[View in documentation](test_tokenization_common.py_docs.md)

### `index_char_in_first_seq`

Occurrences: 9

Context: ...= pair_words.index("inspiration")                 index_char_in_first_seq = text.find("inspiration")                 index_...

[View in documentation](test_tokenization_common.py_docs.md)

### `index_char_in_pair_seq`

Occurrences: 9

Context: ...st_seq = text.find("inspiration")                 index_char_in_pair_seq = pair_text.find("inspiration")                  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `index_word_in_first_seq`

Occurrences: 9

Context: ...s)                 batch_size = 3                 index_word_in_first_seq = words.index("inspiration")                 inde...

[View in documentation](test_tokenization_common.py_docs.md)

### `index_word_in_pair_seq`

Occurrences: 9

Context: ..._seq = words.index("inspiration")                 index_word_in_pair_seq = pair_words.index("inspiration")                ...

[View in documentation](test_tokenization_common.py_docs.md)

### `information_first_truncated`

Occurrences: 6

Context: ...         )                     )                  information_first_truncated = tokenizer(                     seq_0,          ...

[View in documentation](test_tokenization_common.py_docs.md)

### `information_second_truncated`

Occurrences: 6

Context: ...s, seq0_tokens[-(2 + stride) :])                  information_second_truncated = tokenizer(                     seq_0,          ...

[View in documentation](test_tokenization_common.py_docs.md)

### `init_inputs`

Occurrences: 1

Context: ...         "model_max_length",                     "init_inputs",                     "init_kwargs",             ...

[View in documentation](test_tokenization_common.py_docs.md)

### `init_kwargs`

Occurrences: 6

Context: ...          self.assertIn(parameter_name, tokenizer.init_kwargs)      def test_tokenizer_fast_store_full_signatur...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_batch`

Occurrences: 3

Context: ...code_plus for pretokenized inputs                 input_batch = ([pretokenized_input_simple] * 2) + [pretokeniz...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_batch_pair`

Occurrences: 3

Context: ...code_plus for pretokenized inputs                 input_batch_pair = ([pretokenized_input_simple, pretokenized_input...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...el(ids, add_special_tokens=True)                  input_dict = tokenizer.encode_plus(string_sequence, add_spec...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_encoded`

Occurrences: 2

Context: ...(text, add_special_tokens=False)                  input_encoded = tokenizer.encode(input_text, add_special_tokens...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_full_vocab_ids`

Occurrences: 5

Context: ...me, from_slow=True, legacy=False)                 input_full_vocab_ids = list(                     range(len(slow_tokeni...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_full_vocab_string`

Occurrences: 6

Context: ...his way we cover more cmbinations                 input_full_vocab_string = rust_tokenizer.convert_tokens_to_string(       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_ids`

Occurrences: 113

Context: ...okens=True, **decode_kwargs) for seq in encoding["input_ids"]             ]              encoding_data = enco...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_p`

Occurrences: 72

Context: ...ef assert_padded_input_match(self, input_r: list, input_p: list, max_length: int, pad_token_id: int):      ...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_pair`

Occurrences: 9

Context: ...         input_simple = [1, 2, 3]                 input_pair = [1, 2, 3]                  # Generate output   ...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_pairs`

Occurrences: 2

Context: ....assertEqual(output_p, output_r)                  input_pairs = [                     ("", ""),                ...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_pairs_p`

Occurrences: 2

Context: ...qual(input_p[key], input_r[key])                  input_pairs_p = tokenizer_p.encode_plus(self._data, self._data)...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_pairs_r`

Occurrences: 2

Context: ...code_plus(self._data, self._data)                 input_pairs_r = tokenizer_r.encode_plus(self._data, self._data)...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_r`

Occurrences: 77

Context: ...decoded)      def assert_padded_input_match(self, input_r: list, input_p: list, max_length: int, pad_token_...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_simple`

Occurrences: 15

Context: ...enizer(pretrained_name, **kwargs)                 input_simple = [1, 2, 3]                 input_pair = [1, 2, 3...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_text`

Occurrences: 5

Context: ...{tokenizer.__class__.__name__}"):                 input_text, ids = self.get_clean_sequence(tokenizer)        ...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_txt`

Occurrences: 3

Context: ... get_input_output_texts(self, tokenizer):         input_txt = self.get_clean_sequence(tokenizer)[0]         r...

[View in documentation](test_tokenization_common.py_docs.md)

### `input_values`

Occurrences: 1

Context: ...          "input_ids",  # nlp models             "input_values",  # speech models         ]          tokenizers ...

[View in documentation](test_tokenization_common.py_docs.md)

### `inspect`

Occurrences: 8

Context: ...the License.  import copy import functools import inspect import itertools import json import os import re ...

[View in documentation](test_tokenization_common.py_docs.md)

### `is_dir`

Occurrences: 2

Context: ...lse(Path(tmpdirname, "additional_chat_templates").is_dir())                 reloaded_tokenizer = self.toke...

[View in documentation](test_tokenization_common.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...onfig = config_class()                  if config.is_encoder_decoder or config.pad_token_id is None:                  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `is_fast`

Occurrences: 5

Context: ...nizer in tokenizers:             if not tokenizer.is_fast:                 continue             with self.s...

[View in documentation](test_tokenization_common.py_docs.md)

### `is_file`

Occurrences: 5

Context: ...               self.assertTrue(chat_template_file.is_file())                     self.assertEqual(chat_temp...

[View in documentation](test_tokenization_common.py_docs.md)

### `is_mlx_available`

Occurrences: 2

Context: ...ensMixin,     Trainer,     TrainingArguments,     is_mlx_available,     is_torch_available,     logging, ) from tran...

[View in documentation](test_tokenization_common.py_docs.md)

### `is_split_into_words`

Occurrences: 19

Context: ...l(     #                 tokenizer.encode(tokens, is_split_into_words=True, add_special_tokens=True), formatted_input  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...     TrainingArguments,     is_mlx_available,     is_torch_available,     logging, ) from transformers.testing_utils i...

[View in documentation](test_tokenization_common.py_docs.md)

### `is_using_common_embeddings`

Occurrences: 2

Context: ...lary size in its embedding matrix                 is_using_common_embeddings = hasattr(model.get_input_embeddings(), "weight")...

[View in documentation](test_tokenization_common.py_docs.md)

### `itertools`

Occurrences: 3

Context: ...mport copy import functools import inspect import itertools import json import os import re import shutil imp...

[View in documentation](test_tokenization_common.py_docs.md)

### `json`

Occurrences: 34

Context: ... functools import inspect import itertools import json import os import re import shutil import tempfile...

[View in documentation](test_tokenization_common.py_docs.md)

### `json_file`

Occurrences: 2

Context: ...in(tmp_dir, tokenizer_path), encoding="utf-8") as json_file:                     tokenizer_config = json.load...

[View in documentation](test_tokenization_common.py_docs.md)

### `last_batch_index`

Occurrences: 12

Context: ...last_token_index = num_tokens - 1                 last_batch_index = batch_size - 1                 last_char_index ...

[View in documentation](test_tokenization_common.py_docs.md)

### `last_char_index`

Occurrences: 18

Context: ...last_batch_index = batch_size - 1                 last_char_index = len(text) - 1                  # words, tokens ...

[View in documentation](test_tokenization_common.py_docs.md)

### `last_token_index`

Occurrences: 18

Context: ... last_word_index = len(words) - 1                 last_token_index = num_tokens - 1                 last_batch_index...

[View in documentation](test_tokenization_common.py_docs.md)

### `last_word_index`

Occurrences: 20

Context: ...ens = len(encoding["input_ids"])                  last_word_index = len(words) - 1                 last_token_index...

[View in documentation](test_tokenization_common.py_docs.md)

### `left_padded_attention_mask`

Occurrences: 2

Context: ...ed_sequence["attention_mask"]                     left_padded_attention_mask = left_padded_sequence["attention_mask"]         ...

[View in documentation](test_tokenization_common.py_docs.md)

### `left_padded_input_ids`

Occurrences: 3

Context: ...equence, **tokenizer_kwargs_left)                 left_padded_input_ids = left_padded_sequence["input_ids"]              ...

[View in documentation](test_tokenization_common.py_docs.md)

### `left_padded_sequence`

Occurrences: 5

Context: ...gs_left["padding_side"] = "left"                  left_padded_sequence = tokenizer.encode_plus(sequence, **tokenizer_kwa...

[View in documentation](test_tokenization_common.py_docs.md)

### `left_padded_sequence_length`

Occurrences: 2

Context: ...d_sequence["special_tokens_mask"]                 left_padded_sequence_length = len(left_padded_input_ids)                  sel...

[View in documentation](test_tokenization_common.py_docs.md)

### `left_padded_special_tokens_mask`

Occurrences: 2

Context: ...left_padded_sequence["input_ids"]                 left_padded_special_tokens_mask = left_padded_sequence["special_tokens_mask"]    ...

[View in documentation](test_tokenization_common.py_docs.md)

### `left_padded_token_type_ids`

Occurrences: 2

Context: ...ed_sequence["token_type_ids"]                     left_padded_token_type_ids = left_padded_sequence["token_type_ids"]         ...

[View in documentation](test_tokenization_common.py_docs.md)

### `legacy_format`

Occurrences: 6

Context: ...dirname2)                  # Save tokenizer rust, legacy_format=True                 tmpdirname2 = tempfile.mkdte...

[View in documentation](test_tokenization_common.py_docs.md)

### `logged_msg_target`

Occurrences: 2

Context: ...                 finally:                         logged_msg_target = (                             "The tokenizer cl...

[View in documentation](test_tokenization_common.py_docs.md)

### `longest_first`

Occurrences: 10

Context: ...                  for truncation_state in [True, "longest_first", "only_first"]:                             with...

[View in documentation](test_tokenization_common.py_docs.md)

### `mask_ind`

Occurrences: 3

Context: ...ce on Byte-level BPE tokenizers     #             mask_ind = tokenizer.convert_tokens_to_ids(mask)      #   ...

[View in documentation](test_tokenization_common.py_docs.md)

### `mask_loc`

Occurrences: 6

Context: ...ncoded_masked), len(encoded_0))     #             mask_loc = encoded_masked.index(mask_ind)     #           ...

[View in documentation](test_tokenization_common.py_docs.md)

### `mask_token`

Occurrences: 4

Context: ...                "cls_token",                     "mask_token",                 ]                 for attr in a...

[View in documentation](test_tokenization_common.py_docs.md)

### `max_len`

Occurrences: 1

Context: ...d_load_tokenizer(self):         # safety check on max_len default value so we are sure the test works      ...

[View in documentation](test_tokenization_common.py_docs.md)

### `max_len_sentences_pair`

Occurrences: 4

Context: ...nce)                 self.assertEqual(tokenizer_r.max_len_sentences_pair, tokenizer_p.max_len_sentences_pair)      def tes...

[View in documentation](test_tokenization_common.py_docs.md)

### `max_len_single_sentence`

Occurrences: 4

Context: ...uts.                 self.assertEqual(tokenizer_r.max_len_single_sentence, tokenizer_p.max_len_single_sentence)            ...

[View in documentation](test_tokenization_common.py_docs.md)

### `max_length`

Occurrences: 140

Context: ...equence(self, tokenizer, with_prefix_space=False, max_length=20, min_length=5) -> tuple[str, list]:         # ...

[View in documentation](test_tokenization_common.py_docs.md)

### `max_target_length`

Occurrences: 3

Context: ...            max_length=3,                         max_target_length=10,                         return_tensors="pt", ...

[View in documentation](test_tokenization_common.py_docs.md)

### `maximum_length`

Occurrences: 4

Context: ...quences_batch)                 )                  maximum_length = len(                     max([encoded_sequence[...

[View in documentation](test_tokenization_common.py_docs.md)

### `merge_model_tokenizer_mappings`

Occurrences: 3

Context: ...   return "detector" not in pretrained_name   def merge_model_tokenizer_mappings(     model_mapping: dict["PreTrainedConfig", "Pre...

[View in documentation](test_tokenization_common.py_docs.md)

### `merges_file`

Occurrences: 1

Context: ... [                 "vocab_file",                 "merges_file",                 "tokenizer_file",             ]...

[View in documentation](test_tokenization_common.py_docs.md)

### `min_length`

Occurrences: 4

Context: ...okenizer, with_prefix_space=False, max_length=20, min_length=5) -> tuple[str, list]:         # the length of t...

[View in documentation](test_tokenization_common.py_docs.md)

### `mlx.core`

Occurrences: 1

Context: ...        if is_mlx_available():             import mlx.core as mx              tokenizer_return_type.append("...

[View in documentation](test_tokenization_common.py_docs.md)

### `model_class`

Occurrences: 3

Context: ... MODEL_TOKENIZER")                  config_class, model_class = MODEL_TOKENIZER_MAPPING[tokenizer.__class__]   ...

[View in documentation](test_tokenization_common.py_docs.md)

### `model_input_names`

Occurrences: 14

Context: ...enizer in tokenizers:             # first name of model_input_names has to correspond to main model input name       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `model_main_input_name`

Occurrences: 4

Context: ...x_length: int,         pad_token_id: int,         model_main_input_name: str = "input_ids",     ):         for i_r in inp...

[View in documentation](test_tokenization_common.py_docs.md)

### `model_mapping`

Occurrences: 4

Context: ...ed_name   def merge_model_tokenizer_mappings(     model_mapping: dict["PreTrainedConfig", "PreTrainedModel"],    ...

[View in documentation](test_tokenization_common.py_docs.md)

### `model_max_length`

Occurrences: 34

Context: ...         attributes_list = [                     "model_max_length",                     "init_inputs",             ...

[View in documentation](test_tokenization_common.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...   self,         expected_encoding: dict,         model_name: str,         revision: str | None = None,       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `model_tokenizer_mapping`

Occurrences: 4

Context: ...  configurations = list(model_mapping.keys())     model_tokenizer_mapping = OrderedDict([])      for configuration in confi...

[View in documentation](test_tokenization_common.py_docs.md)

### `my_new_token`

Occurrences: 1

Context: ...lf.tokenizers_list:             special_token = "<my_new_token>"             special_sentence = f"Hey this is a ...

[View in documentation](test_tokenization_common.py_docs.md)

### `nbest_size`

Occurrences: 1

Context: ...kwargs = {"enable_sampling": True, "alpha": 0.1, "nbest_size": -1}         tokenizer = self.get_tokenizer(sp_m...

[View in documentation](test_tokenization_common.py_docs.md)

### `new_added_tokens`

Occurrences: 2

Context: ...ial_tokens in the from_pretrained                 new_added_tokens = [AddedToken("a_new_additional_special_token", l...

[View in documentation](test_tokenization_common.py_docs.md)

### `new_additional_special_token`

Occurrences: 4

Context: ...                additional_special_tokens.append("new_additional_special_token")                 tokenizer.add_special_tokens(  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `new_eos`

Occurrences: 15

Context: ...itional_special_tokens)             self.assertIn(new_eos, tokenizer.added_tokens_decoder.values())        ...

[View in documentation](test_tokenization_common.py_docs.md)

### `new_id`

Occurrences: 2

Context: ...ecial_token], new_special_token)                  new_id = new_tokenizer.get_vocab()[new_special_token]   ...

[View in documentation](test_tokenization_common.py_docs.md)

### `new_special_token`

Occurrences: 3

Context: ...cial_token in special_tokens_map:                 new_special_token = getattr(new_tokenizer, token)                 s...

[View in documentation](test_tokenization_common.py_docs.md)

### `new_special_token_str`

Occurrences: 4

Context: ...token_str = special_token.content                 new_special_token_str = special_tokens_map[special_token_str]          ...

[View in documentation](test_tokenization_common.py_docs.md)

### `new_token`

Occurrences: 3

Context: ...{tokenizer.__class__.__name__}"):                 new_token = AddedToken("new_token", lstrip=True)           ...

[View in documentation](test_tokenization_common.py_docs.md)

### `new_tokenizer`

Occurrences: 40

Context: ...name, "chat_template.jinja"))                     new_tokenizer = tokenizer.from_pretrained(tmp_dir_name)        ...

[View in documentation](test_tokenization_common.py_docs.md)

### `new_tokenizers`

Occurrences: 2

Context: ...self.get_tokenizers(random_argument=True)         new_tokenizers = self.get_tokenizers(random_argument=False)     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `new_toks`

Occurrences: 14

Context: ... = tokenizer.tokenize(text)  # toks before adding new_toks                  new_toks = ["aaaaa bbbbbb", "ccc...

[View in documentation](test_tokenization_common.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... This should not fail                  with torch.no_grad():  # saves some time                     model(*...

[View in documentation](test_tokenization_common.py_docs.md)

### `no_padding`

Occurrences: 3

Context: ...G - Check that nothing is done for 'longest' and 'no_padding'                 encoded_sequence = tokenizer.enc...

[View in documentation](test_tokenization_common.py_docs.md)

### `no_special_tokens`

Occurrences: 10

Context: ...                 # tokenize()                     no_special_tokens = tokenizer_r.tokenize(text, add_special_tokens=F...

[View in documentation](test_tokenization_common.py_docs.md)

### `no_truncation`

Occurrences: 1

Context: ...G - Check that nothing is done for 'longest' and 'no_truncation'                 sequence_length = len(encoded_se...

[View in documentation](test_tokenization_common.py_docs.md)

### `normal_tokens`

Occurrences: 6

Context: ...g=True, pad_to_multiple_of=8)                     normal_tokens = tokenizer("This is a sample input", padding=Tru...

[View in documentation](test_tokenization_common.py_docs.md)

### `normalize_str`

Occurrences: 2

Context: ...d_result = tokenizer.backend_tokenizer.normalizer.normalize_str(expected_result)         self.assertEqual(expecte...

[View in documentation](test_tokenization_common.py_docs.md)

### `not_padded_input_ids`

Occurrences: 6

Context: ...kens_mask=True,                 )                 not_padded_input_ids = not_padded_sequence["input_ids"]               ...

[View in documentation](test_tokenization_common.py_docs.md)

### `not_padded_sequence`

Occurrences: 6

Context: ...nd 'no_padding' don't do anything                 not_padded_sequence = tokenizer.encode_plus(                     sequ...

[View in documentation](test_tokenization_common.py_docs.md)

### `not_padded_sequence_length`

Occurrences: 4

Context: ...d_sequence["special_tokens_mask"]                 not_padded_sequence_length = len(not_padded_input_ids)                  self...

[View in documentation](test_tokenization_common.py_docs.md)

### `not_padded_special_tokens_mask`

Occurrences: 4

Context: ...not_padded_sequence["input_ids"]                  not_padded_special_tokens_mask = not_padded_sequence["special_tokens_mask"]     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 16

Context: ...put.sequence_ids())                  if tokenizer.num_special_tokens_to_add(pair=True):                     self.assertIn(Non...

[View in documentation](test_tokenization_common.py_docs.md)

### `num_tokens`

Occurrences: 12

Context: ...h_size, add_special_tokens=False)                 num_tokens = len(encoding["input_ids"])                  las...

[View in documentation](test_tokenization_common.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...         raise ValueError("Cannot convert list to numpy tensor on  encode_plus()")                  if ba...

[View in documentation](test_tokenization_common.py_docs.md)

### `offset_mapping`

Occurrences: 2

Context: ...e)                 offsets = tokens_with_offsets["offset_mapping"]                  # Assert there is the same num...

[View in documentation](test_tokenization_common.py_docs.md)

### `one_element_output`

Occurrences: 2

Context: ...             ],                 )                 one_element_output = tokenizer.apply_chat_template(                 ...

[View in documentation](test_tokenization_common.py_docs.md)

### `only_first`

Occurrences: 7

Context: ... for truncation_state in [True, "longest_first", "only_first"]:                             with self.subTest(...

[View in documentation](test_tokenization_common.py_docs.md)

### `only_second`

Occurrences: 5

Context: ...(seq_1, seq_2, padding=padding_state, truncation="only_second")                         self.assertEqual(len(ou...

[View in documentation](test_tokenization_common.py_docs.md)

### `out_queue`

Occurrences: 3

Context: ... _test_subword_regularization_tokenizer(in_queue, out_queue, timeout):     error = None      try:         inp...

[View in documentation](test_tokenization_common.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ...                training_args = TrainingArguments(output_dir=tmp_dir, do_train=True, use_cpu=True)            ...

[View in documentation](test_tokenization_common.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ...            output_txt = " " + output_txt         output_ids = tokenizer.encode(output_txt, add_special_tokens...

[View in documentation](test_tokenization_common.py_docs.md)

### `output_p`

Occurrences: 28

Context: ...al_tokens=False                 )                 output_p = tokenizer_p.encode(                     pretoke...

[View in documentation](test_tokenization_common.py_docs.md)

### `output_pt`

Occurrences: 16

Context: ...urn_dict=True,                 )                  output_pt = tokenizer_r.apply_chat_template(               ...

[View in documentation](test_tokenization_common.py_docs.md)

### `output_r`

Occurrences: 24

Context: ...st encode for pretokenized inputs                 output_r = tokenizer_r.encode(                     pretoke...

[View in documentation](test_tokenization_common.py_docs.md)

### `output_sequence`

Occurrences: 24

Context: ...s=True, add_special_tokens=False)                 output_sequence = tokenizer.encode(sequence, add_special_tokens=F...

[View in documentation](test_tokenization_common.py_docs.md)

### `output_tensor_type`

Occurrences: 5

Context: ...g = ""         tokenizer_return_type = []         output_tensor_type = []          if is_torch_available():           ...

[View in documentation](test_tokenization_common.py_docs.md)

### `output_text`

Occurrences: 2

Context: ..._class__.__name__}"):                 input_text, output_text = self.get_input_output_texts(tokenizer)         ...

[View in documentation](test_tokenization_common.py_docs.md)

### `output_tokens_reloaded_split`

Occurrences: 2

Context: ...          shutil.rmtree(tmp_dir)                  output_tokens_reloaded_split = fast_from_saved.tokenize(special_sentence)     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `output_tokens_reloaded_unsplit`

Occurrences: 2

Context: ...in output_tokens_reloaded_split)                  output_tokens_reloaded_unsplit = fast_from_saved.tokenize(special_sentence, spli...

[View in documentation](test_tokenization_common.py_docs.md)

### `output_txt`

Occurrences: 7

Context: ... t in toks]          # Ensure consistency         output_txt = tokenizer.decode(toks_ids, clean_up_tokenizatio...

[View in documentation](test_tokenization_common.py_docs.md)

### `overflow_first_sequence`

Occurrences: 3

Context: ...econd_sequence                 )                  overflow_first_sequence = tokenizer.encode(seq_0, add_special_tokens=Fals...

[View in documentation](test_tokenization_common.py_docs.md)

### `overflow_longest_sequence`

Occurrences: 3

Context: ...(2 + stride) :]                 )                 overflow_longest_sequence = (                     overflow_first_sequence i...

[View in documentation](test_tokenization_common.py_docs.md)

### `overflow_second_sequence`

Occurrences: 3

Context: ...(seq_1, add_special_tokens=False)                 overflow_second_sequence = (                     tokenizer.encode(seq_0, a...

[View in documentation](test_tokenization_common.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 3

Context: ...  )                  for key in filter(lambda x: "overflow_to_sample_mapping" not in x, tokens.keys()):                     se...

[View in documentation](test_tokenization_common.py_docs.md)

### `overflowing_tokens`

Occurrences: 27

Context: ...= information["input_ids"][0]                     overflowing_tokens = information["input_ids"][1]                    ...

[View in documentation](test_tokenization_common.py_docs.md)

### `p_output`

Occurrences: 3

Context: ...kens=added_tokens, **kwargs)                      p_output = tokenizer_p.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_common.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 6

Context: ...       empty_tokens = tokenizer("", padding=True, pad_to_multiple_of=8)                     normal_tokens = tokenizer(...

[View in documentation](test_tokenization_common.py_docs.md)

### `pad_token`

Occurrences: 12

Context: ...                "sep_token",                     "pad_token",                     "cls_token",               ...

[View in documentation](test_tokenization_common.py_docs.md)

### `pad_token_id`

Occurrences: 51

Context: ...f, input_r: list, input_p: list, max_length: int, pad_token_id: int):         # Ensure we match max_length      ...

[View in documentation](test_tokenization_common.py_docs.md)

### `pad_token_type_id`

Occurrences: 1

Context: ...               token_type_padding_idx = tokenizer.pad_token_type_id                  encoded_sequence = tokenizer.enc...

[View in documentation](test_tokenization_common.py_docs.md)

### `padded_features`

Occurrences: 3

Context: ...k": [1, 1, 0]},                 ]                 padded_features = tokenizer.pad(features)                 if toke...

[View in documentation](test_tokenization_common.py_docs.md)

### `padded_sequence`

Occurrences: 6

Context: ...ce_length = len(encoded_sequence)                 padded_sequence = tokenizer.encode(                     sequence,...

[View in documentation](test_tokenization_common.py_docs.md)

### `padded_sequence_left`

Occurrences: 6

Context: ...  tokenizer.padding_side = "left"                 padded_sequence_left = tokenizer.encode(sequence, padding="longest")  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `padded_sequence_left_length`

Occurrences: 4

Context: ...code(sequence, padding="longest")                 padded_sequence_left_length = len(padded_sequence_left)                 self....

[View in documentation](test_tokenization_common.py_docs.md)

### `padded_sequence_length`

Occurrences: 4

Context: ...ng="max_length"                 )                 padded_sequence_length = len(padded_sequence)                 self.asser...

[View in documentation](test_tokenization_common.py_docs.md)

### `padded_sequence_right`

Occurrences: 6

Context: ... tokenizer.padding_side = "right"                 padded_sequence_right = tokenizer.encode(sequence, padding=True)       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `padded_sequence_right_length`

Occurrences: 4

Context: ...er.encode(sequence, padding=True)                 padded_sequence_right_length = len(padded_sequence_right)                 self...

[View in documentation](test_tokenization_common.py_docs.md)

### `padded_tokens_p`

Occurrences: 2

Context: ...i: i == pad_token_id, reversed(input_r)))         padded_tokens_p = list(takewhile(lambda i: i == pad_token_id, rev...

[View in documentation](test_tokenization_common.py_docs.md)

### `padded_tokens_r`

Occurrences: 2

Context: ...e the number of padded tokens is the same         padded_tokens_r = list(takewhile(lambda i: i == pad_token_id, rev...

[View in documentation](test_tokenization_common.py_docs.md)

### `padding_idx`

Occurrences: 6

Context: ...ken_padding(tokenizer, sequence)                  padding_idx = tokenizer.pad_token_id                  # RIGHT...

[View in documentation](test_tokenization_common.py_docs.md)

### `padding_side`

Occurrences: 26

Context: ...er_r, conversations)                  tokenizer_r.padding_side = "right"                  # check batched       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `padding_size`

Occurrences: 20

Context: ...            sequence = "Sequence"                 padding_size = 10                  # check correct behaviour i...

[View in documentation](test_tokenization_common.py_docs.md)

### `padding_state`

Occurrences: 14

Context: ...lse [False]                 )                 for padding_state in padding_strategies:                     with s...

[View in documentation](test_tokenization_common.py_docs.md)

### `padding_strategies`

Occurrences: 4

Context: ...      )                  # Simple                 padding_strategies = (                     [False, True, "longest"] ...

[View in documentation](test_tokenization_common.py_docs.md)

### `pair_batch_encoding`

Occurrences: 24

Context: ..._text, add_special_tokens=False)                  pair_batch_encoding = tokenizer_r.batch_encode_plus(                 ...

[View in documentation](test_tokenization_common.py_docs.md)

### `pair_batch_sequence_ids`

Occurrences: 4

Context: ...ial_tokens=True                 )                 pair_batch_sequence_ids = [                     pair_batch_encoding.token...

[View in documentation](test_tokenization_common.py_docs.md)

### `pair_encoding`

Occurrences: 24

Context: ... = pair_text.find("inspiration")                  pair_encoding = tokenizer_r.encode_plus(text, pair_text, add_sp...

[View in documentation](test_tokenization_common.py_docs.md)

### `pair_num_special_tokens_to_add`

Occurrences: 1

Context: ...ecial_tokens_to_add(pair=False)                 # pair_num_special_tokens_to_add = tokenizer_r.num_special_tokens_to_add(pair=True...

[View in documentation](test_tokenization_common.py_docs.md)

### `pair_sequence_ids`

Occurrences: 4

Context: ...r_text, add_special_tokens=True)                  pair_sequence_ids = [                     pair_encoding.token_to_se...

[View in documentation](test_tokenization_common.py_docs.md)

### `pair_text`

Occurrences: 8

Context: ...le", "full", "of", "inspiration"]                 pair_text = " ".join(pair_words)                 batch_size...

[View in documentation](test_tokenization_common.py_docs.md)

### `pair_words`

Occurrences: 5

Context: ...           text = " ".join(words)                 pair_words = ["Amazing", "example", "full", "of", "inspirati...

[View in documentation](test_tokenization_common.py_docs.md)

### `parameter_name`

Occurrences: 5

Context: ...    tokenizer = self.get_tokenizer()          for parameter_name, parameter in signature.parameters.items():      ...

[View in documentation](test_tokenization_common.py_docs.md)

### `parameterized`

Occurrences: 5

Context: ...rom typing import TYPE_CHECKING, Any, Union  from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_tokenization_common.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... OrderedDict from itertools import takewhile from pathlib import Path from typing import TYPE_CHECKING, Any...

[View in documentation](test_tokenization_common.py_docs.md)

### `pre_tokenizer`

Occurrences: 2

Context: ...      if hasattr(fast_tokenizer.backend_tokenizer.pre_tokenizer, "add_prefix_space"):                 self.assert...

[View in documentation](test_tokenization_common.py_docs.md)

### `prefill_output`

Occurrences: 6

Context: ...e<|im_end|>\n",                 )                 prefill_output = tokenizer.apply_chat_template(                 ...

[View in documentation](test_tokenization_common.py_docs.md)

### `prepare_for_model`

Occurrences: 5

Context: ...):                 string_sequence = "Testing the prepare_for_model method."                 ids = tokenizer.encode(s...

[View in documentation](test_tokenization_common.py_docs.md)

### `prepared_input_dict`

Occurrences: 2

Context: ...quence, add_special_tokens=False)                 prepared_input_dict = tokenizer.prepare_for_model(ids, add_special_to...

[View in documentation](test_tokenization_common.py_docs.md)

### `pretokenized_input_pair`

Occurrences: 9

Context: ... "This is a sample input".split()                 pretokenized_input_pair = "This is a sample pair".split()                ...

[View in documentation](test_tokenization_common.py_docs.md)

### `pretokenized_input_simple`

Occurrences: 13

Context: ...w                  # Input string                 pretokenized_input_simple = "This is a sample input".split()               ...

[View in documentation](test_tokenization_common.py_docs.md)

### `pretrained_id`

Occurrences: 2

Context: ...    cls.rust_tokenizer_class,                     pretrained_id,                     cls.from_pretrained_kwargs i...

[View in documentation](test_tokenization_common.py_docs.md)

### `pretrained_name`

Occurrences: 140

Context: ...ut not this one."], ]   def filter_non_english(_, pretrained_name: str):     """Filter all the model for non-englis...

[View in documentation](test_tokenization_common.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...rainer = Trainer(model=model, args=training_args, processing_class=tokenizer)                      # Should not rais...

[View in documentation](test_tokenization_common.py_docs.md)

### `py_tokens_output`

Occurrences: 4

Context: ... in encoded_special_token_split)                  py_tokens_output = tokenizer_py.tokenize(special_sentence)        ...

[View in documentation](test_tokenization_common.py_docs.md)

### `py_tokens_output_unsplit`

Occurrences: 2

Context: ...token not in rust_tokens_output)                  py_tokens_output_unsplit = tokenizer_py.tokenize(special_sentence, split_s...

[View in documentation](test_tokenization_common.py_docs.md)

### `python_output`

Occurrences: 3

Context: ...g that both tokenizers are equal"                 python_output = tokenizer_p.prepare_for_model(                 ...

[View in documentation](test_tokenization_common.py_docs.md)

### `r_output`

Occurrences: 4

Context: ...okens, **kwargs                 )                 r_output = tokenizer_r.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_common.py_docs.md)

### `raised_error_msg_target`

Occurrences: 2

Context: ...                        )                         raised_error_msg_target = "Can't load tokenizer for"                     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `random_argument`

Occurrences: 5

Context: ... today.          tokenizers = self.get_tokenizers(random_argument=True)         new_tokenizers = self.get_tokenizer...

[View in documentation](test_tokenization_common.py_docs.md)

### `read_text`

Occurrences: 2

Context: ...              self.assertEqual(chat_template_file.read_text(), dummy_template)                     config_dic...

[View in documentation](test_tokenization_common.py_docs.md)

### `reloaded_tokenizer`

Occurrences: 12

Context: ...tional_chat_templates").is_dir())                 reloaded_tokenizer = self.tokenizer_class.from_pretrained(tmpdirname...

[View in documentation](test_tokenization_common.py_docs.md)

### `replace_additional_special_tokens`

Occurrences: 4

Context: ...{"additional_special_tokens": [SPECIAL_TOKEN_2]}, replace_additional_special_tokens=False                 )                  token_1 ...

[View in documentation](test_tokenization_common.py_docs.md)

### `require_jinja`

Occurrences: 14

Context: ...n_file_has_correct_format,     get_tests_dir,     require_jinja,     require_read_token,     require_tokenizers, ...

[View in documentation](test_tokenization_common.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...format,     get_tests_dir,     require_jinja,     require_read_token,     require_tokenizers,     require_torch,     r...

[View in documentation](test_tokenization_common.py_docs.md)

### `require_tokenizers`

Occurrences: 4

Context: ...r,     require_jinja,     require_read_token,     require_tokenizers,     require_torch,     run_test_in_subprocess,  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...  require_read_token,     require_tokenizers,     require_torch,     run_test_in_subprocess,     slow, ) from tra...

[View in documentation](test_tokenization_common.py_docs.md)

### `return_assistant_tokens_mask`

Occurrences: 6

Context: ...               tokenize=True,                     return_assistant_tokens_mask=True,                     return_dict=True,      ...

[View in documentation](test_tokenization_common.py_docs.md)

### `return_attention_mask`

Occurrences: 2

Context: ...faults for each tokenizers                     # "return_attention_mask": True,  # Use the defaults for each tokenizers  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `return_dict`

Occurrences: 17

Context: ...on, chat_template=dummy_template, tokenize=False, return_dict=False                 )                 self.asse...

[View in documentation](test_tokenization_common.py_docs.md)

### `return_offsets_mapping`

Occurrences: 4

Context: ...           text, return_special_tokens_mask=True, return_offsets_mapping=True, add_special_tokens=True                 )  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 15

Context: ...  truncation="longest_first",                     return_overflowing_tokens=True,                     # add_prefix_space=Fals...

[View in documentation](test_tokenization_common.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 11

Context: ...     add_special_tokens=True,                     return_special_tokens_mask=True,  # , add_prefix_space=False                ...

[View in documentation](test_tokenization_common.py_docs.md)

### `return_tensors`

Occurrences: 17

Context: ...            return_dict=True,                     return_tensors="pt",                 )                  self.ass...

[View in documentation](test_tokenization_common.py_docs.md)

### `return_token_type_ids`

Occurrences: 3

Context: ...r place                 output = tokenizer(seq_0, return_token_type_ids=True)                 self.assertIn(0, output["to...

[View in documentation](test_tokenization_common.py_docs.md)

### `return_type`

Occurrences: 2

Context: ...enizer.__class__.__name__}"):                 for return_type, target_type in zip(tokenizer_return_type, output...

[View in documentation](test_tokenization_common.py_docs.md)

### `returned_tensor`

Occurrences: 4

Context: ...     if is_torch_available():                     returned_tensor = "pt"                 else:                     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `reverse_text`

Occurrences: 4

Context: ...if converting back to original text works         reverse_text = tokenizer.convert_tokens_to_string(tokens)     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `right_padded_attention_mask`

Occurrences: 2

Context: ...ed_sequence["attention_mask"]                     right_padded_attention_mask = right_padded_sequence["attention_mask"]        ...

[View in documentation](test_tokenization_common.py_docs.md)

### `right_padded_input_ids`

Occurrences: 3

Context: ...quence, **tokenizer_kwargs_right)                 right_padded_input_ids = right_padded_sequence["input_ids"]             ...

[View in documentation](test_tokenization_common.py_docs.md)

### `right_padded_sequence`

Occurrences: 5

Context: ..._right["padding_side"] = "right"                  right_padded_sequence = tokenizer.encode_plus(sequence, **tokenizer_kwa...

[View in documentation](test_tokenization_common.py_docs.md)

### `right_padded_sequence_length`

Occurrences: 2

Context: ...d_sequence["special_tokens_mask"]                 right_padded_sequence_length = len(right_padded_input_ids)                  se...

[View in documentation](test_tokenization_common.py_docs.md)

### `right_padded_special_tokens_mask`

Occurrences: 2

Context: ...ght_padded_sequence["input_ids"]                  right_padded_special_tokens_mask = right_padded_sequence["special_tokens_mask"]   ...

[View in documentation](test_tokenization_common.py_docs.md)

### `right_padded_token_type_ids`

Occurrences: 2

Context: ...ed_sequence["token_type_ids"]                     right_padded_token_type_ids = right_padded_sequence["token_type_ids"]        ...

[View in documentation](test_tokenization_common.py_docs.md)

### `run_test_in_subprocess`

Occurrences: 2

Context: ...n,     require_tokenizers,     require_torch,     run_test_in_subprocess,     slow, ) from transformers.tokenization_utils...

[View in documentation](test_tokenization_common.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_common.py_docs.md)

### `rust_output`

Occurrences: 2

Context: ...l_tokens=False)                 )                 rust_output = tokenizer_r.prepare_for_model(                 ...

[View in documentation](test_tokenization_common.py_docs.md)

### `rust_tokenizer`

Occurrences: 16

Context: ...         if self.test_rust_tokenizer:             rust_tokenizer = self.get_rust_tokenizer()             special_t...

[View in documentation](test_tokenization_common.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 18

Context: ...enizerTesterMixin:     tokenizer_class = None     rust_tokenizer_class = None     test_slow_tokenizer = True     test_ru...

[View in documentation](test_tokenization_common.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...# tokens = tokenizer.tokenize(sequence)         # rust_tokens = rust_tokenizer.tokenize(sequence)         # sel...

[View in documentation](test_tokenization_common.py_docs.md)

### `rust_tokens_output`

Occurrences: 4

Context: ...zer_py.tokenize(special_sentence)                 rust_tokens_output = tokenizer_rust.tokenize(special_sentence)      ...

[View in documentation](test_tokenization_common.py_docs.md)

### `rust_tokens_output_unsplit`

Occurrences: 2

Context: ...ence, split_special_tokens=False)                 rust_tokens_output_unsplit = tokenizer_rust.tokenize(special_sentence, split...

[View in documentation](test_tokenization_common.py_docs.md)

### `sample_input`

Occurrences: 2

Context: ...le pair"),                 ]                  for sample_input, sample_pair in input_pairs:                     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `sample_pair`

Occurrences: 2

Context: ...             ]                  for sample_input, sample_pair in input_pairs:                     # Input token...

[View in documentation](test_tokenization_common.py_docs.md)

### `sample_text`

Occurrences: 10

Context: ...[]         with open(f"{get_tests_dir()}/fixtures/sample_text.txt", encoding="utf-8") as f_data:             cl...

[View in documentation](test_tokenization_common.py_docs.md)

### `save_files`

Occurrences: 3

Context: ...yDirectory() as tmp_dir_name:                     save_files = tokenizer.save_pretrained(tmp_dir_name)        ...

[View in documentation](test_tokenization_common.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...ld not raise an error                     trainer.save_model(os.path.join(tmp_dir, "checkpoint"))             ...

[View in documentation](test_tokenization_common.py_docs.md)

### `save_pretrained`

Occurrences: 28

Context: ..._2 = tempfile.mkdtemp()          tokenizer_slow_1.save_pretrained(tmpdirname_1)         tokenizer_slow_2 = self.tok...

[View in documentation](test_tokenization_common.py_docs.md)

### `sep_token`

Occurrences: 3

Context: ...                "unk_token",                     "sep_token",                     "pad_token",               ...

[View in documentation](test_tokenization_common.py_docs.md)

### `sequence_batch`

Occurrences: 2

Context: ...code_plus for pretokenized inputs                 sequence_batch = [sequence.strip()] * 2 + [sequence.strip() + " ...

[View in documentation](test_tokenization_common.py_docs.md)

### `sequence_batch_cleaned_up_spaces`

Occurrences: 3

Context: ....split() for s in sequence_batch]                 sequence_batch_cleaned_up_spaces = [" " + " ".join(s) for s in token_sequence_batc...

[View in documentation](test_tokenization_common.py_docs.md)

### `sequence_ids`

Occurrences: 4

Context: ...er(seq_0)                 self.assertIn(0, output.sequence_ids())                  output = tokenizer(seq_0, seq...

[View in documentation](test_tokenization_common.py_docs.md)

### `sequence_index`

Occurrences: 32

Context: ..._encoding.word_to_tokens(index_word_in_first_seq, sequence_index=0).start,                     pair_encoding.word_...

[View in documentation](test_tokenization_common.py_docs.md)

### `sequence_length`

Occurrences: 29

Context: ...ence = tokenizer.encode(sequence)                 sequence_length = len(encoded_sequence)                 padded_se...

[View in documentation](test_tokenization_common.py_docs.md)

### `sequence_no_prefix_space`

Occurrences: 1

Context: ...ken_sequence = sequence.split()                 # sequence_no_prefix_space = sequence.strip()                  # Test encode...

[View in documentation](test_tokenization_common.py_docs.md)

### `sequence_pair_batch`

Occurrences: 2

Context: ...lus for pretokenized inputs pairs                 sequence_pair_batch = [(sequence.strip(), sequence.strip())] * 2 + [ ...

[View in documentation](test_tokenization_common.py_docs.md)

### `sequence_pair_batch_cleaned_up_spaces`

Occurrences: 3

Context: ... for pair in sequence_pair_batch]                 sequence_pair_batch_cleaned_up_spaces = [                     tuple(" " + " ".join(s) f...

[View in documentation](test_tokenization_common.py_docs.md)

### `sequence_with_special_tokens`

Occurrences: 2

Context: ...the special tokens are lowercased                 sequence_with_special_tokens = "A " + " yEs ".join(tokenizer.all_special_token...

[View in documentation](test_tokenization_common.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ece_ignore_case = False      @classmethod     def setUpClass(cls) -> None:         # Tokenizer.filter makes it...

[View in documentation](test_tokenization_common.py_docs.md)

### `shutil`

Occurrences: 11

Context: ... itertools import json import os import re import shutil import tempfile import traceback import unittest ...

[View in documentation](test_tokenization_common.py_docs.md)

### `simple_num_special_tokens_to_add`

Occurrences: 5

Context: ...nizer(pretrained_name, **kwargs)                  simple_num_special_tokens_to_add = tokenizer_r.num_special_tokens_to_add(pair=Fals...

[View in documentation](test_tokenization_common.py_docs.md)

### `single_word`

Occurrences: 2

Context: ....normalized                         and candidate.single_word == special_token.single_word                     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `skip_special_tokens`

Occurrences: 7

Context: ...quences = [                 tokenizer.decode(seq, skip_special_tokens=True, **decode_kwargs) for seq in encoding["input...

[View in documentation](test_tokenization_common.py_docs.md)

### `slow_decoded`

Occurrences: 2

Context: ...self.assertEqual(slow_ids, fast_ids)              slow_decoded = tokenizer.decode(slow_ids)             fast_dec...

[View in documentation](test_tokenization_common.py_docs.md)

### `slow_encode`

Occurrences: 2

Context: ...vocab_string)) * 100}%"):                         slow_encode = slow_tokenizer.encode(string_to_check)         ...

[View in documentation](test_tokenization_common.py_docs.md)

### `slow_ids`

Occurrences: 4

Context: ...okenizer = self.get_rust_tokenizer()              slow_ids = tokenizer(text).input_ids             fast_ids ...

[View in documentation](test_tokenization_common.py_docs.md)

### `slow_tokenizer`

Occurrences: 7

Context: ...ained_name = self.from_pretrained_id              slow_tokenizer = self.get_tokenizer(pretrained_name, legacy=Fals...

[View in documentation](test_tokenization_common.py_docs.md)

### `sp_model`

Occurrences: 3

Context: ... = cached._tokenizer          if hasattr(copied, "sp_model"):             copied.sp_model = cached.sp_model ...

[View in documentation](test_tokenization_common.py_docs.md)

### `sp_model_kwargs`

Occurrences: 12

Context: ...)         tokenizer = inputs["tokenizer"]         sp_model_kwargs = inputs["sp_model_kwargs"]         test_sentence...

[View in documentation](test_tokenization_common.py_docs.md)

### `space_between_special_tokens`

Occurrences: 5

Context: ...kenizer = True     test_rust_tokenizer = True     space_between_special_tokens = False     from_pretrained_kwargs = None     fro...

[View in documentation](test_tokenization_common.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 5

Context: ...              decoded = tokenizer.decode(encoded, spaces_between_special_tokens=self.space_between_special_tokens)               ...

[View in documentation](test_tokenization_common.py_docs.md)

### `special_sentence`

Occurrences: 9

Context: ...     special_token = "<my_new_token>"             special_sentence = f"Hey this is a {special_token} token"         ...

[View in documentation](test_tokenization_common.py_docs.md)

### `special_token`

Occurrences: 58

Context: ...vert_tokens_to_string(special_tokens)         for special_token in special_tokens:             self.assertIn(spec...

[View in documentation](test_tokenization_common.py_docs.md)

### `special_token_id`

Occurrences: 11

Context: ...t_text, add_special_tokens=False)                 special_token_id = tokenizer.encode(special_token, add_special_tok...

[View in documentation](test_tokenization_common.py_docs.md)

### `special_token_str`

Occurrences: 2

Context: ...the user has requested to change.                 special_token_str = special_token.content                 new_speci...

[View in documentation](test_tokenization_common.py_docs.md)

### `special_tokens`

Occurrences: 8

Context: ...          tokenizer.add_tokens([SPECIAL_TOKEN_1], special_tokens=True)                 tokenizer.add_special_token...

[View in documentation](test_tokenization_common.py_docs.md)

### `special_tokens_list`

Occurrences: 4

Context: ... tokens defined in the original tokenizer         special_tokens_list = SpecialTokensMixin.SPECIAL_TOKENS_ATTRIBUTES.co...

[View in documentation](test_tokenization_common.py_docs.md)

### `special_tokens_map`

Occurrences: 23

Context: ...ertSequenceEqual(                     tokenizer_p.special_tokens_map.items(),                     tokenizer_r.special_...

[View in documentation](test_tokenization_common.py_docs.md)

### `special_tokens_mask`

Occurrences: 20

Context: ...ncoded_sequence_dict["input_ids"]                 special_tokens_mask = encoded_sequence_dict["special_tokens_mask"]   ...

[View in documentation](test_tokenization_common.py_docs.md)

### `special_tokens_string`

Occurrences: 3

Context: ...ial_tokens = tokenizer.all_special_tokens         special_tokens_string = tokenizer.convert_tokens_to_string(special_toke...

[View in documentation](test_tokenization_common.py_docs.md)

### `special_tokens_string_rust`

Occurrences: 2

Context: ...tokenizer = self.get_rust_tokenizer()             special_tokens_string_rust = rust_tokenizer.convert_tokens_to_string(special...

[View in documentation](test_tokenization_common.py_docs.md)

### `split_special_tokens`

Occurrences: 6

Context: ..._name, additional_special_tokens=[special_token], split_special_tokens=True, **kwargs                 )                 ...

[View in documentation](test_tokenization_common.py_docs.md)

### `src_lang`

Occurrences: 1

Context: ...     return_tensors="pt",                         src_lang="en_XX",  # this should be ignored (for all but m...

[View in documentation](test_tokenization_common.py_docs.md)

### `src_text`

Occurrences: 4

Context: ...ll definitely require truncation.                 src_text = [                     " UN Chief Says There Is ...

[View in documentation](test_tokenization_common.py_docs.md)

### `src_texts`

Occurrences: 2

Context: ...er.prepare_seq2seq_batch(                         src_texts=src_text,                         tgt_texts=tgt_t...

[View in documentation](test_tokenization_common.py_docs.md)

### `strftime_now`

Occurrences: 1

Context: ...trftime(self):         strftime_template = """{{- strftime_now("%Y-%m-%d") }}""".strip()          dummy_conversa...

[View in documentation](test_tokenization_common.py_docs.md)

### `strftime_output`

Occurrences: 3

Context: ...{tokenizer.__class__.__name__}"):                 strftime_output = tokenizer.apply_chat_template(                 ...

[View in documentation](test_tokenization_common.py_docs.md)

### `strftime_template`

Occurrences: 2

Context: ..._jinja     def test_jinja_strftime(self):         strftime_template = """{{- strftime_now("%Y-%m-%d") }}""".strip()  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `string_sequence`

Occurrences: 6

Context: ...{tokenizer.__class__.__name__}"):                 string_sequence = "Testing the prepare_for_model method."        ...

[View in documentation](test_tokenization_common.py_docs.md)

### `string_sequences`

Occurrences: 2

Context: ...         for tokenizer in tokenizers:             string_sequences = ["Testing the prepare_for_model method.", "Test...

[View in documentation](test_tokenization_common.py_docs.md)

### `string_to_check`

Occurrences: 8

Context: ..._vocab_string) - 1024, 1024):                     string_to_check = input_full_vocab_string[chunk : chunk + 1024]  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `subword_sampling_found`

Occurrences: 3

Context: ...ens_list, 2)      # check of sampling is done     subword_sampling_found = False     for combination in combinations:     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `takewhile`

Occurrences: 3

Context: ...lections import OrderedDict from itertools import takewhile from pathlib import Path from typing import TYPE_...

[View in documentation](test_tokenization_common.py_docs.md)

### `target_func`

Occurrences: 1

Context: ...bprocess(             test_case=self,             target_func=_test_subword_regularization_tokenizer,          ...

[View in documentation](test_tokenization_common.py_docs.md)

### `target_type`

Occurrences: 2

Context: ...s__.__name__}"):                 for return_type, target_type in zip(tokenizer_return_type, output_tensor_type)...

[View in documentation](test_tokenization_common.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...me = tempfile.mkdtemp()      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_tokenization_common.py_docs.md)

### `temp_dir`

Occurrences: 2

Context: ..._and_eos(expected, tokenizer_class, expected_eos, temp_dir):             tokenizer = tokenizer_class.from_pr...

[View in documentation](test_tokenization_common.py_docs.md)

### `tempfile`

Occurrences: 27

Context: ...ort json import os import re import shutil import tempfile import traceback import unittest from collections...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_add_special_tokens`

Occurrences: 1

Context: ...qual(tokens[-2], tokenizer.pad_token_id)      def test_add_special_tokens(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_add_tokens`

Occurrences: 1

Context: ...al_tokens_map.items(),                 )      def test_add_tokens(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_add_tokens_tokenizer`

Occurrences: 1

Context: ...         )      # TODO @ArthurZ Nuke this     def test_add_tokens_tokenizer(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_added_token_are_matched_longest_first`

Occurrences: 1

Context: ...               )      @require_tokenizers     def test_added_token_are_matched_longest_first(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_added_token_serializable`

Occurrences: 1

Context: ...id_100", tokens)      @require_tokenizers     def test_added_token_serializable(self):         # TODO this is tested 10_000 times...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_added_tokens_do_lower_case`

Occurrences: 1

Context: ...               shutil.rmtree(tmpdirname)      def test_added_tokens_do_lower_case(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_added_tokens_serialization`

Occurrences: 1

Context: ...token in output_tokens_reloaded_unsplit)      def test_added_tokens_serialization(self):         # Utility to test the added vocab ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_alignment_methods`

Occurrences: 1

Context: ...or, tokenizer_r.batch_encode_plus, None)      def test_alignment_methods(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_batch_encode_dynamic_overflowing`

Occurrences: 1

Context: ...s["special_tokens_mask"]), added_tokens)      def test_batch_encode_dynamic_overflowing(self):         """         When calling batch_enc...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_batch_encode_plus_batch_sequence_length`

Occurrences: 1

Context: ...ncoded_sequences_1, encoded_sequences_2)      def test_batch_encode_plus_batch_sequence_length(self):         # Tests that all encoded values ha...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_batch_encode_plus_overflowing_tokens`

Occurrences: 1

Context: ...rtEqual(input_dict, prepared_input_dict)      def test_batch_encode_plus_overflowing_tokens(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_batch_encode_plus_padding`

Occurrences: 1

Context: ... tokenizer.from_pretrained(tmp_dir_name)      def test_batch_encode_plus_padding(self):         # Test that padded sequences are e...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_build_inputs_with_special_tokens`

Occurrences: 1

Context: ...    self.assertEqual(output_p, output_r)      def test_build_inputs_with_special_tokens(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...enizer.convert_ids_to_tokens(ind), word)      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_case`

Occurrences: 1

Context: ...rgs)          run_test_in_subprocess(             test_case=self,             target_func=_test_subword_regul...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_chat_template`

Occurrences: 1

Context: ...utput.sequence_ids())      @require_jinja     def test_chat_template(self):         dummy_template = "{% for message i...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_chat_template_batched`

Occurrences: 1

Context: ...enizer.chat_template)      @require_jinja     def test_chat_template_batched(self):         dummy_template = "{% for message i...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_chat_template_dict`

Occurrences: 1

Context: ...:",                 )      @require_jinja     def test_chat_template_dict(self):         dummy_template_1 = "{{'a'}}"      ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_chat_template_dict_saving`

Occurrences: 1

Context: ...t2, output2_via_dict)      @require_jinja     def test_chat_template_dict_saving(self):         dummy_template_1 = "{{'a'}}"      ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_chat_template_file_priority`

Occurrences: 1

Context: ...enizer.chat_template)      @require_jinja     def test_chat_template_file_priority(self):         dummy_template1 = "a"         dumm...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_chat_template_return_assistant_tokens_mask`

Occurrences: 1

Context: ...3)      @require_torch     @require_jinja     def test_chat_template_return_assistant_tokens_mask(self):         dummy_template = (             "{%...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_chat_template_return_assistant_tokens_mask_truncated`

Occurrences: 1

Context: ...(),                 )      @require_jinja     def test_chat_template_return_assistant_tokens_mask_truncated(self):         dummy_template = (             "{%...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_chat_template_save_loading`

Occurrences: 1

Context: ...e, return_dict=False)      @require_jinja     def test_chat_template_save_loading(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_compare_add_special_tokens`

Occurrences: 1

Context: ....assertSequenceEqual(tokens_r, tokens_p)      def test_compare_add_special_tokens(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_compare_prepare_for_model`

Occurrences: 1

Context: ...ith) - simple_num_special_tokens_to_add)      def test_compare_prepare_for_model(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_compare_pretokenized_inputs`

Occurrences: 1

Context: ...lf.assertEqual(tokens[key].shape[-1], 6)      def test_compare_pretokenized_inputs(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_continue_final_message`

Occurrences: 1

Context: ...t),                 )      @require_jinja     def test_continue_final_message(self):         dummy_template = """         {%- f...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_continue_final_message_with_decoy_earlier_message`

Occurrences: 1

Context: ...e",                 )      @require_jinja     def test_continue_final_message_with_decoy_earlier_message(self):         """Regression test for chat templa...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_continue_final_message_with_trim`

Occurrences: 1

Context: ...e",                 )      @require_jinja     def test_continue_final_message_with_trim(self):         """Regression test for chat templa...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_conversion_reversible`

Occurrences: 1

Context: ....assertEqual(len(vocab), len(tokenizer))      def test_conversion_reversible(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_convert_tokens_to_string_format`

Occurrences: 1

Context: ...ir(os.path.join(tmp_dir, "checkpoint")))      def test_convert_tokens_to_string_format(self):         tokenizers = self.get_tokenizers(f...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_create_token_type_ids`

Occurrences: 1

Context: ...ssertEqual(output_p[key], output_r[key])      def test_create_token_type_ids(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_embedded_special_tokens`

Occurrences: 1

Context: ...              shutil.rmtree(tmpdirname2)      def test_embedded_special_tokens(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_empty_input_string`

Occurrences: 1

Context: ...izer.add_prefix_space, add_prefix_space)      def test_empty_input_string(self):         empty_input_string = ""         to...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_encode_decode_fast_slow_all_tokens`

Occurrences: 1

Context: ..."     )     @slow     @require_read_token     def test_encode_decode_fast_slow_all_tokens(self):         if self.rust_tokenizer_class is no...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_encode_decode_with_spaces`

Occurrences: 1

Context: ..._2, output_text)      @require_tokenizers     def test_encode_decode_with_spaces(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_encode_input_type`

Occurrences: 1

Context: ...o_decode)}",                         )      # def test_encode_input_type(self):     #     tokenizers = self.get_tokenizers...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_encode_plus_with_padding`

Occurrences: 1

Context: ...parameterized.expand([(True,), (False,)])     def test_encode_plus_with_padding(self, use_padding_as_call_kwarg: bool):         "...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_fast_only_inputs`

Occurrences: 1

Context: ...   self.assertFalse(tokenizer_p.is_fast)      def test_fast_only_inputs(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...okenizer.init_kwargs["random_argument"])      def test_get_vocab(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_internal_consistency`

Occurrences: 1

Context: ...assertTrue(special_token not in decoded)      def test_internal_consistency(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_is_fast`

Occurrences: 1

Context: ..."decoder_input_ids", batch_encoder_only)      def test_is_fast(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_jinja_loopcontrols`

Occurrences: 1

Context: ... that no error raised      @require_jinja     def test_jinja_loopcontrols(self):         break_template = """         {%- f...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_jinja_strftime`

Occurrences: 1

Context: ...reak after first iter      @require_jinja     def test_jinja_strftime(self):         strftime_template = """{{- strftim...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_mask_output`

Occurrences: 1

Context: ...E][DEF]", "[ABC][SAMPLE][DEF]".lower()])      def test_mask_output(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_max_length_equal`

Occurrences: 1

Context: ...al_tokens_to_add(True)                 )      def test_max_length_equal(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_maximum_encoding_length_pair_input`

Occurrences: 1

Context: ...owing_tokens, sequence[-(2 + stride) :])      def test_maximum_encoding_length_pair_input(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_maximum_encoding_length_single_input`

Occurrences: 1

Context: ...) - len(sequences)                     )      def test_maximum_encoding_length_single_input(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_model_input_names_signature`

Occurrences: 1

Context: ...nizer_slow_1, encoding_tokenizer_slow_3)      def test_model_input_names_signature(self):         accepted_model_main_input_names = ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_np_encode_plus_sent_to_model`

Occurrences: 1

Context: ...uence_fast)      @require_torch     @slow     def test_np_encode_plus_sent_to_model(self):         from transformers import MODEL_MAP...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_num_special_tokens_to_add_equal`

Occurrences: 1

Context: ...enceEqual(input_p[key], input_r[key][0])      def test_num_special_tokens_to_add_equal(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_number_of_added_tokens`

Occurrences: 1

Context: ...okenizer.chat_template, dummy_template2)      def test_number_of_added_tokens(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_offsets_mapping`

Occurrences: 1

Context: ...tEqual(len(tokenizer_r), vocab_size + 8)      def test_offsets_mapping(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_padding`

Occurrences: 1

Context: ...    self.assertEqual(output_p, output_r)      def test_padding(self, max_length=50):         if not self.test_sl...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_padding_different_model_input_name`

Occurrences: 1

Context: ...ut_r, input_p, max_length, pad_token_id)      def test_padding_different_model_input_name(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_padding_side_in_kwargs`

Occurrences: 1

Context: ...ual(encoded_sequence, filtered_sequence)      def test_padding_side_in_kwargs(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_padding_to_multiple_of`

Occurrences: 1

Context: ...coded_sequence, truncated_sequence_left)      def test_padding_to_multiple_of(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_padding_warning_message_fast_tokenizer`

Occurrences: 1

Context: ...ention_mask, left_padded_attention_mask)      def test_padding_warning_message_fast_tokenizer(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_padding_with_attention_mask`

Occurrences: 1

Context: ..._to_multiple_of=8,                     )      def test_padding_with_attention_mask(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_prepare_for_model`

Occurrences: 1

Context: ...Equal(output[key], output_sequence[key])      def test_prepare_for_model(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_prepare_seq2seq_batch`

Occurrences: 1

Context: ...ncode_plus() (fast)")      @require_torch     def test_prepare_seq2seq_batch(self):         if not self.test_seq2seq:         ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...coded_sequences_batch)                 )      def test_pretokenized_inputs(self):         # Test when inputs are pretokenize...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_right_and_left_padding`

Occurrences: 1

Context: ...         **kwargs,                     )      def test_right_and_left_padding(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_right_and_left_truncation`

Occurrences: 1

Context: ...(encoded_sequence, padded_sequence_left)      def test_right_and_left_truncation(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...n(parameter_name, tokenizer.init_kwargs)      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 30

Context: ...r_class = None     test_slow_tokenizer = True     test_rust_tokenizer = True     space_between_special_tokens = False  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_rust_tokenizer_add_prefix_space`

Occurrences: 1

Context: ...parameterized.expand([(True,), (False,)])     def test_rust_tokenizer_add_prefix_space(self, add_prefix_space):         if not self.test...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_rust_tokenizer_signature`

Occurrences: 1

Context: ...s[0] in accepted_model_main_input_names)      def test_rust_tokenizer_signature(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_save_and_load_tokenizer`

Occurrences: 1

Context: ...f.assertIsNone(getattr(tokenizer, attr))      def test_save_and_load_tokenizer(self):         # safety check on max_len default ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...in_input_name="inputs"                 )      def test_save_pretrained(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_save_sentencepiece_tokenizer`

Occurrences: 1

Context: ...ce_ignore_case,             },         )      def test_save_sentencepiece_tokenizer(self) -> None:         if not self.test_sentencep...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_save_slow_from_fast_and_reload_fast`

Occurrences: 1

Context: ...      self.assertIsInstance(string, str)      def test_save_slow_from_fast_and_reload_fast(self):         if not self.test_slow_tokenizer or...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_saving_tokenizer_trainer`

Occurrences: 1

Context: ...                    )      @require_torch     def test_saving_tokenizer_trainer(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_sentencepiece`

Occurrences: 10

Context: ...set to True to test a sentencepiece tokenizer     test_sentencepiece = False      # set to True to ignore casing when ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_sentencepiece_ignore_case`

Occurrences: 16

Context: ..._model_kwargs = inputs["sp_model_kwargs"]         test_sentencepiece_ignore_case = inputs["test_sentencepiece_ignore_case"]       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_sentencepiece_tokenize_and_convert_tokens_to_string`

Occurrences: 2

Context: ...   ]      # TODO: this test can be combined with `test_sentencepiece_tokenize_and_convert_tokens_to_string` after the latter is extended to all tokenizers. ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_sentencepiece_tokenize_and_decode`

Occurrences: 1

Context: ...kens_string, special_tokens_string_rust)      def test_sentencepiece_tokenize_and_decode(self):         if not self.test_sentencepiece:   ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_separate_tokenizers`

Occurrences: 1

Context: ...        cm.records[0].message,         )      def test_separate_tokenizers(self):         # This tests that tokenizers don't...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_sequence_ids`

Occurrences: 1

Context: ...lf.assertIn(0, output["token_type_ids"])      def test_sequence_ids(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 45

Context: ..._class = None     rust_tokenizer_class = None     test_slow_tokenizer = True     test_rust_tokenizer = True     space_b...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_special_token_addition`

Occurrences: 1

Context: ..._dir_4                                 )      def test_special_token_addition(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_special_tokens_initialization`

Occurrences: 1

Context: ...al(python_output[key], rust_output[key])      def test_special_tokens_initialization(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_special_tokens_initialization_with_non_empty_additional_special_tokens`

Occurrences: 1

Context: ...ssertTrue(special_token_id in cr_output)      def test_special_tokens_initialization_with_non_empty_additional_special_tokens(self):         # This test no longer support rust...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_special_tokens_map_equal`

Occurrences: 1

Context: ...air, tokenizer_p.max_len_sentences_pair)      def test_special_tokens_map_equal(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_special_tokens_mask`

Occurrences: 1

Context: ...f.assertEqual(encoded_masked, encoded_1)      def test_special_tokens_mask(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_special_tokens_mask_input_pairs`

Occurrences: 1

Context: ...ual(encoded_sequence, filtered_sequence)      def test_special_tokens_mask_input_pairs(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_split_special_tokens`

Occurrences: 1

Context: ...kenizer_class.from_pretrained(tmp_dir_2)      def test_split_special_tokens(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_subword_regularization_tokenizer`

Occurrences: 1

Context: ....assertEqual(slow_decoded, fast_decoded)      def test_subword_regularization_tokenizer(self) -> None:         if not self.test_sentencep...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_swap_special_token`

Occurrences: 1

Context: ...special_tokens=True), formatted_input)      # def test_swap_special_token(self):     #     tokenizers = self.get_tokenizers...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_token_type_ids`

Occurrences: 1

Context: ...f.assertEqual(len(sequences), len(mask))      def test_token_type_ids(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_tokenization_clip`

Occurrences: 1

Context: ...attr(copied, "_tokenizer") and "tests.models.clip.test_tokenization_clip.CLIPTokenizationTest" in str(             args[0]...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_tokenization_python_rust_equals`

Occurrences: 1

Context: ....assertIn(None, pair_batch_sequence_ids)      def test_tokenization_python_rust_equals(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_tokenize_special_tokens`

Occurrences: 1

Context: ...the latter is extended to all tokenizers.     def test_tokenize_special_tokens(self):         """Test `tokenize` with special to...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_tokenizer_fast_store_full_signature`

Occurrences: 1

Context: ...n(parameter_name, tokenizer.init_kwargs)      def test_tokenizer_fast_store_full_signature(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_tokenizer_initialization_with_conflicting_key`

Occurrences: 1

Context: ...kens, ["<other>", "<another>", "<tok>"])      def test_tokenizer_initialization_with_conflicting_key(self):         get_tokenizer_func = self.get_rust...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_tokenizer_mismatch_warning`

Occurrences: 1

Context: ...ertEqual(expected_result, decoded_input)      def test_tokenizer_mismatch_warning(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_tokenizer_slow_store_full_signature`

Occurrences: 1

Context: ...re.parameters["tokenizer_file"].default)      def test_tokenizer_slow_store_full_signature(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_tokenizers_common_ids_setters`

Occurrences: 1

Context: ...elf.assertTrue(hasattr(tokenizer, attr))      def test_tokenizers_common_ids_setters(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_tokenizers_common_properties`

Occurrences: 1

Context: ...     self.assertListEqual(ids, rust_ids)      def test_tokenizers_common_properties(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_tokenizers_special_tokens_properties_unset`

Occurrences: 1

Context: ...parameterized.expand([(True,), (False,)])     def test_tokenizers_special_tokens_properties_unset(self, verbose):         tokenizers = self.get_tok...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_torch_encode_plus_sent_to_model`

Occurrences: 1

Context: ...: "<PAD>"})      @require_torch     @slow     def test_torch_encode_plus_sent_to_model(self):         import torch          from transfo...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_training_new_tokenizer`

Occurrences: 1

Context: ...                    ),                 )      def test_training_new_tokenizer(self):         # This feature only exists for fas...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_training_new_tokenizer_with_special_tokens_change`

Occurrences: 1

Context: ...s_map, new_tokenizer.special_tokens_map)      def test_training_new_tokenizer_with_special_tokens_change(self):         # This feature only exists for fas...

[View in documentation](test_tokenization_common.py_docs.md)

### `test_truncation_side_in_kwargs`

Occurrences: 1

Context: ...         **kwargs,                     )      def test_truncation_side_in_kwargs(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_common.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...torch_available,     logging, ) from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tgt_text`

Occurrences: 3

Context: ...ns of people.",                 ]                 tgt_text = [                     "Şeful ONU declară că nu ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tgt_texts`

Occurrences: 2

Context: ...      src_texts=src_text,                         tgt_texts=tgt_text,                         max_length=3,  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `this`

Occurrences: 45

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](test_tokenization_common.py_docs.md)

### `tmp_dir`

Occurrences: 18

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 tokenizer_utils.save_pretrained(...

[View in documentation](test_tokenization_common.py_docs.md)

### `tmp_dir_name`

Occurrences: 26

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir_name:                     save_files = tokenizer.save_...

[View in documentation](test_tokenization_common.py_docs.md)

### `token_id_to_test_setters`

Occurrences: 6

Context: ...    vocab = tokenizer.get_vocab()                 token_id_to_test_setters = next(iter(vocab.values()))                 toke...

[View in documentation](test_tokenization_common.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ...agged                 # respectively with 0 and 1 token_ids                 # (regardless of whether the mode...

[View in documentation](test_tokenization_common.py_docs.md)

### `token_sequence`

Occurrences: 13

Context: ...level tokenizers are feeling good                 token_sequence = sequence.split()                 # sequence_no_...

[View in documentation](test_tokenization_common.py_docs.md)

### `token_sequence_batch`

Occurrences: 4

Context: ...strip() + " " + sequence.strip()]                 token_sequence_batch = [s.split() for s in sequence_batch]            ...

[View in documentation](test_tokenization_common.py_docs.md)

### `token_sequence_pair_batch`

Occurrences: 4

Context: ...quence.strip())                 ]                 token_sequence_pair_batch = [tuple(s.split() for s in pair) for pair in seq...

[View in documentation](test_tokenization_common.py_docs.md)

### `token_to_chars`

Occurrences: 8

Context: ...x + 1                 )                  # Assert token_to_chars                 self.assertEqual(encoding.token_t...

[View in documentation](test_tokenization_common.py_docs.md)

### `token_to_sequence`

Occurrences: 9

Context: ...x + 1                 )                  # Assert token_to_sequence                 self.assertEqual(encoding.token_t...

[View in documentation](test_tokenization_common.py_docs.md)

### `token_to_test_setters`

Occurrences: 3

Context: ...ters = next(iter(vocab.values()))                 token_to_test_setters = tokenizer.convert_ids_to_tokens(               ...

[View in documentation](test_tokenization_common.py_docs.md)

### `token_to_word`

Occurrences: 8

Context: ...tokens(0)), num_tokens)                  # Assert token_to_word                 self.assertEqual(encoding.token_t...

[View in documentation](test_tokenization_common.py_docs.md)

### `token_type_ids`

Occurrences: 17

Context: ...!= "PreTrainedTokenizer"                     and "token_type_ids" in tokenizer.model_input_names                 )...

[View in documentation](test_tokenization_common.py_docs.md)

### `token_type_padding_idx`

Occurrences: 3

Context: ...ding_idx = tokenizer.pad_token_id                 token_type_padding_idx = tokenizer.pad_token_type_id                  en...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...test_in_subprocess,     slow, ) from transformers.tokenization_utils import AddedToken   if is_torch_available():     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenized_sequence`

Occurrences: 3

Context: ...        # special tokens exactly.                 tokenized_sequence = "".join(tokenizer.tokenize(sequence_with_specia...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_class`

Occurrences: 24

Context: ...string(tokens))   class TokenizerTesterMixin:     tokenizer_class = None     rust_tokenizer_class = None     test_s...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_classes`

Occurrences: 3

Context: ...uence.lower() for sequence in sequences]          tokenizer_classes = [self.tokenizer_class]         if self.test_rus...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_config`

Occurrences: 23

Context: ...                    with open(Path(tmp_dir_name, "tokenizer_config.json"), "r") as fp:                         token...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_cr`

Occurrences: 2

Context: ...h `additional_special_tokens`                     tokenizer_cr = self.get_rust_tokenizer(                       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_fast`

Occurrences: 15

Context: ...= tokenizer_mapping[configuration][0]             tokenizer_fast = tokenizer_mapping[configuration][1]            ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_file`

Occurrences: 8

Context: ...tokenizer_class.__init__)          self.assertIn("tokenizer_file", signature.parameters)         self.assertIsNone...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def tokenizer_integration_test_util(         self,         expected_encoding: dict,  ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_kwargs_left`

Occurrences: 3

Context: ...              # Test left padding                 tokenizer_kwargs_left = {                     "max_length": sequence_le...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_kwargs_right`

Occurrences: 3

Context: ...             # Test right padding                 tokenizer_kwargs_right = {                     "max_length": sequence_le...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_list`

Occurrences: 3

Context: ...ut just one. Can never do slow from fast.         tokenizer_list = []         if self.test_slow_tokenizer:        ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_mapping`

Occurrences: 4

Context: ... dict["PreTrainedConfig", "PreTrainedModel"],     tokenizer_mapping: dict["PreTrainedConfig", tuple["PreTrainedTokeni...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_old`

Occurrences: 2

Context: ...iles in a temporary directory                     tokenizer_old = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_p`

Occurrences: 91

Context: ... if self.test_slow_tokenizer:                     tokenizer_p = self.get_tokenizer(pretrained_name, padding_sid...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_p_files`

Occurrences: 6

Context: ...er_r.save_pretrained(tmpdirname2)                 tokenizer_p_files = tokenizer_p.save_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_path`

Occurrences: 3

Context: ... only legacy save will check this                 tokenizer_path = "tokenizer_config.json"                 with op...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_pp`

Occurrences: 8

Context: ...er_r.from_pretrained(tmpdirname2)                 tokenizer_pp = tokenizer_p.from_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_py`

Occurrences: 8

Context: ...=True, **kwargs                 )                 tokenizer_py = self.get_tokenizer(                     pretrai...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_r`

Occurrences: 149

Context: ...son="No fast tokenizer defined")                  tokenizer_r = self.get_rust_tokenizer(pretrained_name)       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_r_files`

Occurrences: 10

Context: ...tmpdirname2 = tempfile.mkdtemp()                  tokenizer_r_files = tokenizer_r.save_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_return_type`

Occurrences: 6

Context: ...ng(self):         empty_input_string = ""         tokenizer_return_type = []         output_tensor_type = []          if ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_rp`

Occurrences: 8

Context: ...g loads correctly in the same way                 tokenizer_rp = tokenizer_r.from_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_rust`

Occurrences: 4

Context: ....__name__} ({pretrained_name})"):                 tokenizer_rust = self.get_rust_tokenizer(                     pr...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_slow`

Occurrences: 6

Context: ...n="test_slow_tokenizer is set to False")          tokenizer_slow = self.get_tokenizer()         # check correct be...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_utils`

Occurrences: 2

Context: ...f.get_tokenizer()))          for tokenizer_class, tokenizer_utils in tokenizer_list:             with tempfile.Temp...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizer_without_change_in_init`

Occurrences: 5

Context: ...(special_tokens_map + additional)                 tokenizer_without_change_in_init = tokenizer_class.from_pretrained(tmp_dir)       ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokenizers_list`

Occurrences: 34

Context: ...lse cls.from_pretrained_id         )          cls.tokenizers_list = []         if cls.test_rust_tokenizer:         ...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokens_list`

Occurrences: 5

Context: ...ece_ignore_case:         text = text.lower()      tokens_list = []     for _ in range(5):         tokens_list.a...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokens_p`

Occurrences: 7

Context: ...al_tokens=True,                 )                 tokens_p = tokenizer_p.encode_plus(                     se...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokens_r`

Occurrences: 7

Context: ... = "A, <mask> AllenNLP sentence."                 tokens_r = tokenizer_r.encode_plus(                     se...

[View in documentation](test_tokenization_common.py_docs.md)

### `tokens_with_offsets`

Occurrences: 8

Context: ... pair"                  # No pair                 tokens_with_offsets = tokenizer_r.encode_plus(                     te...

[View in documentation](test_tokenization_common.py_docs.md)

### `toks_after_adding`

Occurrences: 7

Context: ...trip=True) for tok in new_toks])                  toks_after_adding = tokenizer.tokenize(text)                 toks_a...

[View in documentation](test_tokenization_common.py_docs.md)

### `toks_before_adding`

Occurrences: 6

Context: ...CCCCDDDDDDDD l " + special_token                  toks_before_adding = tokenizer.tokenize(text)  # toks before adding ...

[View in documentation](test_tokenization_common.py_docs.md)

### `toks_ids`

Occurrences: 5

Context: ...        # toks_str = [t[1] for t in toks]         toks_ids = [t[0] for t in toks]          # Ensure consiste...

[View in documentation](test_tokenization_common.py_docs.md)

### `toks_str`

Occurrences: 1

Context: ...gth:                 toks = toks + toks         # toks_str = [t[1] for t in toks]         toks_ids = [t[0] f...

[View in documentation](test_tokenization_common.py_docs.md)

### `torch`

Occurrences: 8

Context: ... AddedToken   if is_torch_available():     import torch     import torch.nn as nn   if TYPE_CHECKING:    ...

[View in documentation](test_tokenization_common.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...is_torch_available():     import torch     import torch.nn as nn   if TYPE_CHECKING:     from transformers i...

[View in documentation](test_tokenization_common.py_docs.md)

### `total_length`

Occurrences: 5

Context: ...(seq_0, add_special_tokens=False)                 total_length = len(sequence)                  self.assertGreat...

[View in documentation](test_tokenization_common.py_docs.md)

### `traceback`

Occurrences: 2

Context: ...os import re import shutil import tempfile import traceback import unittest from collections import OrderedDi...

[View in documentation](test_tokenization_common.py_docs.md)

### `train_new_from_iterator`

Occurrences: 3

Context: ...ust_tokenizer()         new_tokenizer = tokenizer.train_new_from_iterator(SMALL_TRAINING_CORPUS, 100)          # Test we ca...

[View in documentation](test_tokenization_common.py_docs.md)

### `training_args`

Occurrences: 2

Context: ...lass.from_pretrained(tmp_dir)                     training_args = TrainingArguments(output_dir=tmp_dir, do_train=...

[View in documentation](test_tokenization_common.py_docs.md)

### `transformers`

Occurrences: 16

Context: ...on  from parameterized import parameterized  from transformers import (     AlbertTokenizer,     AlbertTokenizer...

[View in documentation](test_tokenization_common.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...able,     is_torch_available,     logging, ) from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_tokenization_common.py_docs.md)

### `transformers.tokenization_utils`

Occurrences: 1

Context: ...rch,     run_test_in_subprocess,     slow, ) from transformers.tokenization_utils import AddedToken   if is_torch_available():     ...

[View in documentation](test_tokenization_common.py_docs.md)

### `truncated_first_sequence`

Occurrences: 4

Context: ...     )                         )                  truncated_first_sequence = tokenizer.encode(seq_0, add_special_tokens=Fals...

[View in documentation](test_tokenization_common.py_docs.md)

### `truncated_longest_sequence`

Occurrences: 3

Context: ...ens=False)[:-2]                 )                 truncated_longest_sequence = (                     truncated_first_sequence ...

[View in documentation](test_tokenization_common.py_docs.md)

### `truncated_second_sequence`

Occurrences: 4

Context: ...al_tokens=False                 )                 truncated_second_sequence = (                     tokenizer.encode(seq_0, a...

[View in documentation](test_tokenization_common.py_docs.md)

### `truncated_sequence`

Occurrences: 30

Context: ...er, PreTrainedTokenizerFast):                     truncated_sequence = information["input_ids"][0]                    ...

[View in documentation](test_tokenization_common.py_docs.md)

### `truncated_sequence_left`

Occurrences: 6

Context: ...okenizer.truncation_side = "left"                 truncated_sequence_left = tokenizer.encode(                     sequence,...

[View in documentation](test_tokenization_common.py_docs.md)

### `truncated_sequence_left_length`

Occurrences: 4

Context: ...al_tokens=False                 )                 truncated_sequence_left_length = len(truncated_sequence_left)                 se...

[View in documentation](test_tokenization_common.py_docs.md)

### `truncated_sequence_length`

Occurrences: 4

Context: ...al_tokens=False                 )                 truncated_sequence_length = len(truncated_sequence)                 self.as...

[View in documentation](test_tokenization_common.py_docs.md)

### `truncated_sequence_right`

Occurrences: 6

Context: ...kenizer.truncation_side = "right"                 truncated_sequence_right = tokenizer.encode(sequence, truncation=True, add...

[View in documentation](test_tokenization_common.py_docs.md)

### `truncated_sequence_right_length`

Occurrences: 4

Context: ...n=True, add_special_tokens=False)                 truncated_sequence_right_length = len(truncated_sequence_right)                 s...

[View in documentation](test_tokenization_common.py_docs.md)

### `truncation_position`

Occurrences: 3

Context: ...=dummy_template                 )                 truncation_position = full_encoding.char_to_token(chat_string.index("...

[View in documentation](test_tokenization_common.py_docs.md)

### `truncation_side`

Occurrences: 16

Context: ...izer_r = self.get_rust_tokenizer(pretrained_name, truncation_side="left", **kwargs)                     self.assert...

[View in documentation](test_tokenization_common.py_docs.md)

### `truncation_size`

Occurrences: 7

Context: ...with the padding flag set to True                 truncation_size = 3                 tokenizer.truncation_side = "...

[View in documentation](test_tokenization_common.py_docs.md)

### `truncation_state`

Occurrences: 8

Context: ...g: {padding_state}"):                         for truncation_state in [True, "longest_first", "only_first"]:        ...

[View in documentation](test_tokenization_common.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ls import takewhile from pathlib import Path from typing import TYPE_CHECKING, Any, Union  from parameteri...

[View in documentation](test_tokenization_common.py_docs.md)

### `underline_func`

Occurrences: 5

Context: ...se_cache = kwargs.pop("use_cache", True)          underline_func = func         if "functools" in str(func):      ...

[View in documentation](test_tokenization_common.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...rt shutil import tempfile import traceback import unittest from collections import OrderedDict from itertool...

[View in documentation](test_tokenization_common.py_docs.md)

### `unk_token`

Occurrences: 4

Context: ...                "eos_token",                     "unk_token",                     "sep_token",               ...

[View in documentation](test_tokenization_common.py_docs.md)

### `unlabeled`

Occurrences: 1

Context: ...pre-train deep bidirectional representations from unlabeled text by jointly "                 "conditioning o...

[View in documentation](test_tokenization_common.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...s(func)     def wrapper(*args, **kwargs):         use_cache = kwargs.pop("use_cache", True)          underlin...

[View in documentation](test_tokenization_common.py_docs.md)

### `use_cache_if_possible`

Occurrences: 1

Context: ...rs import PreTrainedConfig, PreTrainedModel   def use_cache_if_possible(func):     @functools.wraps(func)     def wrapper...

[View in documentation](test_tokenization_common.py_docs.md)

### `use_cpu`

Occurrences: 1

Context: ...iningArguments(output_dir=tmp_dir, do_train=True, use_cpu=True)                     trainer = Trainer(model...

[View in documentation](test_tokenization_common.py_docs.md)

### `use_fast`

Occurrences: 3

Context: ...elf.get_rust_tokenizer(pretrained_name, **kwargs, use_fast=True)                     tokenizer_old.save_pret...

[View in documentation](test_tokenization_common.py_docs.md)

### `use_padding_as_call_kwarg`

Occurrences: 3

Context: ...e,)])     def test_encode_plus_with_padding(self, use_padding_as_call_kwarg: bool):         """         This test checks that...

[View in documentation](test_tokenization_common.py_docs.md)

### `user_defined_symbols`

Occurrences: 1

Context: ...                        # Fast tokenizer may have user_defined_symbols and control_symbols added, unlike slow           ...

[View in documentation](test_tokenization_common.py_docs.md)

### `vocab_dict`

Occurrences: 3

Context: ...{tokenizer.__class__.__name__}"):                 vocab_dict = tokenizer.get_vocab()                 self.asse...

[View in documentation](test_tokenization_common.py_docs.md)

### `vocab_file`

Occurrences: 2

Context: ...rained_id = None     from_pretrained_vocab_key = "vocab_file"     test_seq2seq = True      # set to True to te...

[View in documentation](test_tokenization_common.py_docs.md)

### `vocab_size`

Occurrences: 15

Context: ...{tokenizer.__class__.__name__}"):                 vocab_size = tokenizer.vocab_size                 all_size =...

[View in documentation](test_tokenization_common.py_docs.md)

### `with_prefix_space`

Occurrences: 3

Context: ..._txt      def get_clean_sequence(self, tokenizer, with_prefix_space=False, max_length=20, min_length=5) -> tuple[str,...

[View in documentation](test_tokenization_common.py_docs.md)

### `with_special_tokens`

Occurrences: 8

Context: ...xt, add_special_tokens=False)                     with_special_tokens = tokenizer_r.tokenize(text, add_special_tokens=T...

[View in documentation](test_tokenization_common.py_docs.md)

### `word_to_chars`

Occurrences: 17

Context: ...ndex), last_word_index)                  # Assert word_to_chars                 self.assertEqual(encoding.word_to...

[View in documentation](test_tokenization_common.py_docs.md)

### `word_to_tokens`

Occurrences: 17

Context: ...ndex), last_word_index)                  # Assert word_to_tokens                 self.assertEqual(encoding.word_to...

[View in documentation](test_tokenization_common.py_docs.md)

### `wrapper`

Occurrences: 2

Context: ...ossible(func):     @functools.wraps(func)     def wrapper(*args, **kwargs):         use_cache = kwargs.pop(...

[View in documentation](test_tokenization_common.py_docs.md)

