# Keywords: test_tokenization_tapas.py

**File**: `tests/models/tapas/test_tokenization_tapas.py`
**Keywords extracted**: 245

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ...ed import parameterized  from transformers import AddedToken, is_mlx_available, is_torch_available from transf...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `BasicTokenizer`

Occurrences: 10

Context: ...ization_tapas import (     VOCAB_FILES_NAMES,     BasicTokenizer,     TapasTokenizer,     WordpieceTokenizer,     ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `BatchEncoding`

Occurrences: 4

Context: ...            self.assertEqual(len(value) % 8, 0, f"BatchEncoding.{key} is not multiple of 8")                     ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `DataFrame`

Occurrences: 7

Context: ...for tok in range(1, length)]}          table = pd.DataFrame.from_dict(data)          return table      def ge...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `MODEL_MAPPING`

Occurrences: 2

Context: ...   import torch          from transformers import MODEL_MAPPING, TOKENIZER_MAPPING          MODEL_TOKENIZER_MAPPI...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...ith_special_tokens.__qualname__.split(".")[0] != "PreTrainedTokenizer"                     and "token_type_ids" in toke...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `TapasTokenizationTest`

Occurrences: 1

Context: ...pings   @require_tokenizers @require_pandas class TapasTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `TapasTokenizer`

Occurrences: 12

Context: ... (     VOCAB_FILES_NAMES,     BasicTokenizer,     TapasTokenizer,     WordpieceTokenizer,     _is_control,     _is...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...asTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/tapas-large-fi...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ... slow, )  from ...test_tokenization_common import TokenizerTesterMixin, filter_non_english, merge_model_tokenizer_mappin...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...raise an error             with self.assertRaises(ValueError):                 tokenizer.encode(table=table, q...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `WordpieceTokenizer`

Occurrences: 2

Context: ...AMES,     BasicTokenizer,     TapasTokenizer,     WordpieceTokenizer,     _is_control,     _is_punctuation,     _is_wh...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `add_prefix_space`

Occurrences: 1

Context: ...n_special_tokens_mask=True,                     # add_prefix_space=False,                 )                 encoded_...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `add_special_tokens`

Occurrences: 27

Context: ...gth=5,         empty_table: bool = False,         add_special_tokens: bool = True,         return_table_and_query: boo...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ...dddddddd"]                 added_toks = tokenizer.add_tokens(new_toks)                 vocab_size_2 = tokenize...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `added_toks`

Occurrences: 2

Context: ...aaa bbbbbb", "cccccccccdddddddd"]                 added_toks = tokenizer.add_tokens(new_toks)                 ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `after_tokenizer`

Occurrences: 3

Context: ...izer.save_pretrained(tmpdirname)                  after_tokenizer = tokenizer.__class__.from_pretrained(tmpdirname)...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `after_tokens`

Occurrences: 2

Context: ...ass__.from_pretrained(tmpdirname)                 after_tokens = after_tokenizer.encode(table, sample_text, add_...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `after_vocab`

Occurrences: 2

Context: ...e_text, add_special_tokens=False)                 after_vocab = after_tokenizer.get_vocab()                 sel...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `all_size`

Occurrences: 3

Context: ...vocab_size = tokenizer.vocab_size                 all_size = len(tokenizer)                  self.assertNotE...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `attached_sequences`

Occurrences: 3

Context: ... query, add_special_tokens=False)                 attached_sequences = tokenizer.encode(table, query, add_special_toke...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...= left_padded_token_type_ids                  if "attention_mask" in tokenizer.model_input_names:                 ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `batch_encode_plus`

Occurrences: 14

Context: ...    # Tests that all call wrap to encode_plus and batch_encode_plus         tokenizers = self.get_tokenizers(do_lower...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `batch_encoded_sequence`

Occurrences: 2

Context: ...e, sequence, return_tensors="pt")                 batch_encoded_sequence = tokenizer.batch_encode_plus(table, [sequence, s...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `before_tokens`

Occurrences: 2

Context: ...ery happy, UNwant\u00e9d,running"                 before_tokens = tokenizer.encode(table, sample_text, add_specia...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `before_vocab`

Occurrences: 2

Context: ...e_text, add_special_tokens=False)                 before_vocab = tokenizer.get_vocab()                 tokenizer...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...l_tokens=False)          encoded_pair = tokenizer.build_inputs_with_special_tokens(text, text_2)          assert encoded_pair == [10...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 3

Context: ...h=5,     ):         toks = [tokenizer.decode([i], clean_up_tokenization_spaces=False) for i in range(len(tokenizer))]          i...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...   [                         ((0, 0), tokenizer_r.cls_token),                         ((0, 1), "A"),         ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `column_ids`

Occurrences: 4

Context: ...       segment_ids = token_type_ids[:, 0]         column_ids = token_type_ids[:, 1]         row_ids = token_ty...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...in the MODEL_TOKENIZER_MAPPING")                  config_class, model_class = MODEL_TOKENIZER_MAPPING[tokenizer....

[View in documentation](test_tokenization_tapas.py_docs.md)

### `convert_batch_encode_plus_format_to_encode_plus`

Occurrences: 4

Context: ...qual(                     encoded_sequences, self.convert_batch_encode_plus_format_to_encode_plus(encoded_sequences_batch)                 )       ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...    [e[1] for e in expected_results], tokenizer_r.convert_ids_to_tokens(tokens["input_ids"])                 )           ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...enize(input_text)                 ids = tokenizer.convert_tokens_to_ids(tokens)                 ids_2 = tokenizer.encode(...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `do_lower_case`

Occurrences: 28

Context: ...wer casing         tokenizer = self.get_tokenizer(do_lower_case=True)         rust_tokenizer = self.get_rust_toke...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `drop_rows_to_fit`

Occurrences: 3

Context: ...able, query=queries[0], max_length=i, truncation="drop_rows_to_fit")          for i in range(12, 512):             n...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `dropped_encoded_inputs`

Occurrences: 2

Context: ...table, query=queries[0], truncation=True)         dropped_encoded_inputs = tokenizer.encode(table=table, query=queries[0],...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `empty_table`

Occurrences: 8

Context: ...     max_length=20,         min_length=5,         empty_table: bool = False,         add_special_tokens: bool =...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `empty_tokens`

Occurrences: 2

Context: ...oken.")                 else:                     empty_tokens = tokenizer(table, padding=True, pad_to_multiple_...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `encode_plus`

Occurrences: 20

Context: ...P sentence."                 tokens = tokenizer_r.encode_plus(                     sentence,                   ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...quence build", add_special_tokens=False)          encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `encoded_sequence`

Occurrences: 26

Context: ...dx = tokenizer.pad_token_type_id                  encoded_sequence = tokenizer.encode_plus(table, sequence, return_s...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `encoded_sequence_dict`

Occurrences: 6

Context: ...le, "", add_special_tokens=False)                 encoded_sequence_dict = tokenizer.encode_plus(                     tabl...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `encoded_sequence_w_special`

Occurrences: 6

Context: ...ix_space=False,                 )                 encoded_sequence_w_special = encoded_sequence_dict["input_ids"]             ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `encoded_sequences`

Occurrences: 7

Context: ...rrectly pads",                 ]                  encoded_sequences = [tokenizer.encode_plus(table, sequence) for seq...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `encoded_sequences_batch`

Occurrences: 6

Context: ...uence) for sequence in sequences]                 encoded_sequences_batch = tokenizer.batch_encode_plus(table, sequences, p...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `encoded_sequences_batch_padded`

Occurrences: 2

Context: ...e in sequences                 ]                  encoded_sequences_batch_padded = tokenizer.batch_encode_plus(table, sequences, p...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `encoded_sequences_padded`

Occurrences: 2

Context: ...en_padding(tokenizer, sequences)                  encoded_sequences_padded = [                     tokenizer.encode_plus(tab...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `encoded_special_token`

Occurrences: 3

Context: ...ens({"cls_token": special_token})                 encoded_special_token = tokenizer.encode(input_table, special_token, ad...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...r.vocab_size - 1)                  new_toks_2 = {"eos_token": ">>>>|||<||<<|<<", "pad_token": "<<<<<|||>|>>>>...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...            self.assertEqual(tokens[0], tokenizer.eos_token_id)                 self.assertEqual(tokens[-2], tok...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `expected_results`

Occurrences: 14

Context: ...er_r, "do_lower_case") else False                 expected_results = (                     [                        ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `filter_non_english`

Occurrences: 2

Context: ..._tokenization_common import TokenizerTesterMixin, filter_non_english, merge_model_tokenizer_mappings   @require_tokeni...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `filtered_sequence`

Occurrences: 6

Context: ...len(encoded_sequence_w_special))                  filtered_sequence = [                     (x if not special_tokens_...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `first_ten_tokens`

Occurrences: 2

Context: ...                 # Build sequence                 first_ten_tokens = list(tokenizer.get_vocab().keys())[:10]        ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `from_dict`

Occurrences: 6

Context: ... range(1, length)]}          table = pd.DataFrame.from_dict(data)          return table      def get_table_an...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...s(self):         tokenizer = self.tokenizer_class.from_pretrained("google/tapas-base-finetuned-wtq")          empty...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `from_pretrained_filter`

Occurrences: 1

Context: ...False     space_between_special_tokens = True     from_pretrained_filter = filter_non_english     test_seq2seq = False    ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/tapas-large-finetuned-sqa"     tokenize...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `from_records`

Occurrences: 1

Context: ... the drivers names?"         table = pd.DataFrame.from_records(data[1:], columns=data[0])          tokenizer = T...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `get_clean_sequence`

Occurrences: 1

Context: ...n(toks[:3])          return table, query      def get_clean_sequence(         self,         tokenizer: TapasTokenizer,...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...       is_using_common_embeddings = hasattr(model.get_input_embeddings(), "weight")                 assert (            ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `get_input_output_texts`

Occurrences: 2

Context: ....join([x + "\n" for x in vocab_tokens]))      def get_input_output_texts(self, tokenizer):         input_text = "UNwant\u0...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 5

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "UNwant\u00e9d,running"    ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `get_table`

Occurrences: 25

Context: ...ter_non_english     test_seq2seq = False      def get_table(         self,         tokenizer: TapasTokenizer,...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `get_table_and_query`

Occurrences: 3

Context: ...me.from_dict(data)          return table      def get_table_and_query(         self,         tokenizer: TapasTokenizer,...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `get_tokenizer`

Occurrences: 4

Context: ...nizer is set to False")          tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenize...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `get_tokenizers`

Occurrences: 20

Context: ...:         tokenizers: list[TapasTokenizer] = self.get_tokenizers(do_lower_case=False)         for tokenizer in tok...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `get_vocab`

Occurrences: 3

Context: ...s=False)                 before_vocab = tokenizer.get_vocab()                 tokenizer.save_pretrained(tmpdi...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...          self.assertIn(parameter_name, tokenizer.init_kwargs)      def test_special_tokens_mask_input_pairs(se...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `input_ids`

Occurrences: 28

Context: ...sults], tokenizer_r.convert_ids_to_tokens(tokens["input_ids"])                 )                 self.assertE...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `input_table`

Occurrences: 2

Context: ...{tokenizer.__class__.__name__}"):                 input_table = self.get_table(tokenizer, length=0)            ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `input_text`

Occurrences: 5

Context: ... get_input_output_texts(self, tokenizer):         input_text = "UNwant\u00e9d,running"         output_text = "...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...sions and # limitations under the License. import inspect import os import shutil import tempfile import un...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...onfig = config_class()                  if config.is_encoder_decoder or config.pad_token_id is None:                  ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `is_mlx_available`

Occurrences: 2

Context: ...rameterized  from transformers import AddedToken, is_mlx_available, is_torch_available from transformers.models.tapa...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...transformers import AddedToken, is_mlx_available, is_torch_available from transformers.models.tapas.tokenization_tapas...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `is_using_common_embeddings`

Occurrences: 2

Context: ...lary size in its embedding matrix                 is_using_common_embeddings = hasattr(model.get_input_embeddings(), "weight")...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `left_padded_attention_mask`

Occurrences: 2

Context: ...ed_sequence["attention_mask"]                     left_padded_attention_mask = left_padded_sequence["attention_mask"]         ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `left_padded_input_ids`

Occurrences: 3

Context: ...equence, **tokenizer_kwargs_left)                 left_padded_input_ids = left_padded_sequence["input_ids"]              ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `left_padded_sequence`

Occurrences: 5

Context: ...gs_left["padding_side"] = "left"                  left_padded_sequence = tokenizer.encode_plus(table, sequence, **tokeni...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `left_padded_sequence_length`

Occurrences: 2

Context: ...d_sequence["special_tokens_mask"]                 left_padded_sequence_length = len(left_padded_input_ids)                  ass...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `left_padded_special_tokens_mask`

Occurrences: 2

Context: ...left_padded_sequence["input_ids"]                 left_padded_special_tokens_mask = left_padded_sequence["special_tokens_mask"]    ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `left_padded_token_type_ids`

Occurrences: 2

Context: ...ed_sequence["token_type_ids"]                     left_padded_token_type_ids = left_padded_sequence["token_type_ids"]         ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...               sentence = f"A, naïve {tokenizer_r.mask_token} AllenNLP sentence."                 tokens = tok...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `max_len`

Occurrences: 1

Context: ...d_load_tokenizer(self):         # safety check on max_len default value so we are sure the test works      ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `max_length`

Occurrences: 32

Context: ...kenizer,         with_prefix_space=False,         max_length=20,         min_length=5,         empty_table: bo...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `max_question_length`

Occurrences: 3

Context: ...le = pd.DataFrame.from_dict(data)          # test max_question_length         tokenizer = TapasTokenizer.from_pretraine...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `maximum_length`

Occurrences: 4

Context: ...quences_batch)                 )                  maximum_length = len(                     max([encoded_sequence[...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `merge_model_tokenizer_mappings`

Occurrences: 2

Context: ... import TokenizerTesterMixin, filter_non_english, merge_model_tokenizer_mappings   @require_tokenizers @require_pandas class Tapas...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `min_length`

Occurrences: 4

Context: ...refix_space=False,         max_length=20,         min_length=5,         empty_table: bool = False,         add...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `min_question_length`

Occurrences: 3

Context: ....input_ids[:2], expected_results)          # test min_question_length         tokenizer = TapasTokenizer.from_pretraine...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `mlx.core`

Occurrences: 1

Context: ...        if is_mlx_available():             import mlx.core as mx              tokenizer_return_type.append("...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...OKENIZER_MAPPING")                  config_class, model_class = MODEL_TOKENIZER_MAPPING[tokenizer.__class__]   ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...                 if "token_type_ids" in tokenizer.model_input_names:                     token_type_ids = encoded_seq...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ase-finetuned-wtq", model_max_length=512)         model_inputs = tokenizer(table, query, padding="max_length")  ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `model_max_length`

Occurrences: 5

Context: ..."):                 self.assertNotEqual(tokenizer.model_max_length, 42)          # Now let's start the test         ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `never_split`

Occurrences: 1

Context: ...  tokenizer = BasicTokenizer(do_lower_case=False, never_split=["[UNK]"])          self.assertListEqual(        ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `new_encoded_inputs`

Occurrences: 7

Context: ...t")          for i in range(12, 512):             new_encoded_inputs = tokenizer.encode(                 table=table, ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `new_toks`

Occurrences: 6

Context: ...ssertEqual(vocab_size, all_size)                  new_toks = ["aaaaa bbbbbb", "cccccccccdddddddd"]          ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... This should not fail                  with torch.no_grad():  # saves some time                     model(*...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `no_padding`

Occurrences: 3

Context: ...input_ids)                  # Test 'longest' and 'no_padding' don't do anything                 tokenizer.padd...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `normal_tokens`

Occurrences: 6

Context: ...g=True, pad_to_multiple_of=8)                     normal_tokens = tokenizer(table, "This is a sample input", padd...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `not_padded_input_ids`

Occurrences: 6

Context: ...kens_mask=True,                 )                 not_padded_input_ids = not_padded_sequence["input_ids"]               ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `not_padded_sequence`

Occurrences: 6

Context: ...tokenizer.padding_side = "right"                  not_padded_sequence = tokenizer.encode_plus(                     tabl...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `not_padded_sequence_length`

Occurrences: 4

Context: ...d_sequence["special_tokens_mask"]                 not_padded_sequence_length = len(not_padded_input_ids)                  asse...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `not_padded_special_tokens_mask`

Occurrences: 4

Context: ...not_padded_sequence["input_ids"]                  not_padded_special_tokens_mask = not_padded_sequence["special_tokens_mask"]     ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 1

Context: ...lf.assertEqual(                         tokenizer.num_special_tokens_to_add(pair=True), len(attached_sequences) - len(sequenc...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import numpy as np import pandas as pd from parameterized impo...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `offset_mapping`

Occurrences: 1

Context: ...rtEqual([e[0] for e in expected_results], tokens["offset_mapping"])      def test_add_special_tokens(self):       ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `output_ids`

Occurrences: 6

Context: ...)             query = " ".join(toks[:3])          output_ids = tokenizer.encode(table, query, add_special_toke...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `output_tensor_type`

Occurrences: 7

Context: ...     ]         tokenizer_return_type = []         output_tensor_type = []          if is_torch_available():           ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `output_text`

Occurrences: 4

Context: ...     input_text = "UNwant\u00e9d,running"         output_text = "unwanted, running"         return input_text, ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `output_txt`

Occurrences: 3

Context: ...y, add_special_tokens=add_special_tokens)         output_txt = tokenizer.decode(output_ids)          assert le...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ...    empty_tokens = tokenizer(table, padding=True, pad_to_multiple_of=8)                     normal_tokens = tokenizer(...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...   new_toks_2 = {"eos_token": ">>>>|||<||<<|<<", "pad_token": "<<<<<|||>|>>>>|>"}                 added_toks_...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `pad_token_id`

Occurrences: 9

Context: ...           self.assertEqual(tokens[-2], tokenizer.pad_token_id)      @require_tokenizers     def test_encode_dec...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `pad_token_type_id`

Occurrences: 1

Context: ...               token_type_padding_idx = tokenizer.pad_token_type_id                  encoded_sequence = tokenizer.enc...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `padded_sequence`

Occurrences: 6

Context: ...ce_length = len(encoded_sequence)                 padded_sequence = tokenizer.encode(                     table, se...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `padded_sequence_left`

Occurrences: 6

Context: ...  tokenizer.padding_side = "left"                 padded_sequence_left = tokenizer.encode(table, sequence, padding="long...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `padded_sequence_left_length`

Occurrences: 4

Context: ...ble, sequence, padding="longest")                 padded_sequence_left_length = len(padded_sequence_left)                 asser...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `padded_sequence_length`

Occurrences: 4

Context: ...ng="max_length"                 )                 padded_sequence_length = len(padded_sequence)                 assert seq...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `padded_sequence_right`

Occurrences: 6

Context: ... tokenizer.padding_side = "right"                 padded_sequence_right = tokenizer.encode(table, sequence, padding=True)...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `padded_sequence_right_length`

Occurrences: 4

Context: ...de(table, sequence, padding=True)                 padded_sequence_right_length = len(padded_sequence_right)                 asse...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `padding_idx`

Occurrences: 6

Context: ...                padding_size = 10                 padding_idx = tokenizer.pad_token_id                 token_ty...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `padding_side`

Occurrences: 12

Context: ...ding' don't do anything                 tokenizer.padding_side = "right"                  not_padded_sequence = ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `padding_size`

Occurrences: 20

Context: ...ken_padding(tokenizer, sequence)                  padding_size = 10                 padding_idx = tokenizer.pad_...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `pandas`

Occurrences: 1

Context: ...mpfile import unittest  import numpy as np import pandas as pd from parameterized import parameterized  fr...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `parameter_name`

Occurrences: 2

Context: ...    tokenizer = self.get_tokenizer()          for parameter_name, parameter in signature.parameters.items():      ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...test  import numpy as np import pandas as pd from parameterized import parameterized  from transformers import Ad...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...ittest.skip(         reason="TAPAS cannot handle `prepare_for_model` without passing by `encode_plus` or `batch_encod...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `pretrained_name`

Occurrences: 3

Context: ..._special_characters(self):         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `require_pandas`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     require_pandas,     require_tokenizers,     require_torch,     s...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...rs.testing_utils import (     require_pandas,     require_tokenizers,     require_torch,     slow, )  from ...test_tok...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...(     require_pandas,     require_tokenizers,     require_torch,     slow, )  from ...test_tokenization_common im...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...                    sentence,                     return_attention_mask=False,                     return_token_type_ids=...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ... return_token_type_ids=False,                     return_offsets_mapping=True,                     add_special_tokens=True...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 7

Context: ...sequence = tokenizer.encode_plus(table, sequence, return_special_tokens_mask=True)                 input_ids = encoded_sequenc...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `return_table_and_query`

Occurrences: 2

Context: ...         add_special_tokens: bool = True,         return_table_and_query: bool = False,     ):         toks = [tokenizer.d...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...sequence = tokenizer.encode_plus(table, sequence, return_tensors="pt")                 batch_encoded_sequence = to...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ... return_attention_mask=False,                     return_token_type_ids=False,                     return_offsets_mapping...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `return_type`

Occurrences: 6

Context: ...et_table(tokenizer, length=0)                 for return_type, target_type in zip(tokenizer_return_type, output...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `right_padded_attention_mask`

Occurrences: 2

Context: ...ed_sequence["attention_mask"]                     right_padded_attention_mask = right_padded_sequence["attention_mask"]        ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `right_padded_input_ids`

Occurrences: 3

Context: ...quence, **tokenizer_kwargs_right)                 right_padded_input_ids = right_padded_sequence["input_ids"]             ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `right_padded_sequence`

Occurrences: 5

Context: ..._right["padding_side"] = "right"                  right_padded_sequence = tokenizer.encode_plus(table, sequence, **tokeni...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `right_padded_sequence_length`

Occurrences: 2

Context: ...d_sequence["special_tokens_mask"]                 right_padded_sequence_length = len(right_padded_input_ids)                  as...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `right_padded_special_tokens_mask`

Occurrences: 2

Context: ...ght_padded_sequence["input_ids"]                  right_padded_special_tokens_mask = right_padded_sequence["special_tokens_mask"]   ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `right_padded_token_type_ids`

Occurrences: 2

Context: ...ed_sequence["token_type_ids"]                     right_padded_token_type_ids = right_padded_sequence["token_type_ids"]        ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `row_ids`

Occurrences: 4

Context: ...        column_ids = token_type_ids[:, 1]         row_ids = token_type_ids[:, 2]          expected_results ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `rust_ids`

Occurrences: 8

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `rust_tokenizer`

Occurrences: 10

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `rust_tokens`

Occurrences: 4

Context: ...    tokens = tokenizer.tokenize(sequence)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_tapas.py_docs.md)

### `sample_text`

Occurrences: 3

Context: ... tmpdirname = tempfile.mkdtemp()                  sample_text = " He is very happy, UNwant\u00e9d,running"     ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...= tokenizer.get_vocab()                 tokenizer.save_pretrained(tmpdirname)                  after_tokenizer = to...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `segment_ids`

Occurrences: 4

Context: ... np.array(model_inputs["token_type_ids"])         segment_ids = token_type_ids[:, 0]         column_ids = token...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `sep_token`

Occurrences: 2

Context: ...."),                         ((0, 0), tokenizer_r.sep_token),                     ]                     if no...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `sequence_length`

Occurrences: 18

Context: ...d_sequence["special_tokens_mask"]                 sequence_length = len(input_ids)                  # Test 'longest...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ... output_txt, output_ids      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...nder the License. import inspect import os import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...decoded = tokenizer.decode(encoded_special_token, skip_special_tokens=True)                 self.assertTrue(special_tok...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `space_between_special_tokens`

Occurrences: 3

Context: ...apasTokenizer     test_rust_tokenizer = False     space_between_special_tokens = True     from_pretrained_filter = filter_non_en...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 1

Context: ...              decoded = tokenizer.decode(encoded, spaces_between_special_tokens=self.space_between_special_tokens)               ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `special_token`

Occurrences: 4

Context: ...f.get_table(tokenizer, length=0)                  special_token = "[SPECIAL_TOKEN]"                  tokenizer.ad...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `special_tokens_mask`

Occurrences: 18

Context: ...s = encoded_sequence["input_ids"]                 special_tokens_mask = encoded_sequence["special_tokens_mask"]        ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `strip_accents`

Occurrences: 4

Context: ...   tokenizer = BasicTokenizer(do_lower_case=True, strip_accents=False)          self.assertListEqual(            ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `target_type`

Occurrences: 6

Context: ...nizer, length=0)                 for return_type, target_type in zip(tokenizer_return_type, output_tensor_type)...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...se. import inspect import os import shutil import tempfile import unittest  import numpy as np import pandas...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_add_special_tokens`

Occurrences: 1

Context: ...cted_results], tokens["offset_mapping"])      def test_add_special_tokens(self):         tokenizers: list[TapasTokenizer] =...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_add_tokens_tokenizer`

Occurrences: 1

Context: ...assertTrue(special_token not in decoded)      def test_add_tokens_tokenizer(self):         tokenizers: list[TapasTokenizer] =...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_basic_tokenizer_lower`

Occurrences: 1

Context: ...8zz"), ["ah", "\u535a", "\u63a8", "zz"])      def test_basic_tokenizer_lower(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_basic_tokenizer_lower_strip_accents_default`

Occurrences: 1

Context: ...nizer.tokenize("H\u00e9llo"), ["hello"])      def test_basic_tokenizer_lower_strip_accents_default(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_basic_tokenizer_lower_strip_accents_false`

Occurrences: 1

Context: ...nizer.tokenize("H\u00e9llo"), ["hello"])      def test_basic_tokenizer_lower_strip_accents_false(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_basic_tokenizer_lower_strip_accents_true`

Occurrences: 1

Context: ....tokenize("H\u00e9llo"), ["h\u00e9llo"])      def test_basic_tokenizer_lower_strip_accents_true(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_basic_tokenizer_no_lower`

Occurrences: 1

Context: ...nizer.tokenize("H\u00e9llo"), ["hello"])      def test_basic_tokenizer_no_lower(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_basic_tokenizer_no_lower_strip_accents_false`

Occurrences: 1

Context: ..."!", "how", "Are", "yoU", "?"]         )      def test_basic_tokenizer_no_lower_strip_accents_false(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_basic_tokenizer_no_lower_strip_accents_true`

Occurrences: 1

Context: ..."!", "how", "Are", "yoU", "?"]         )      def test_basic_tokenizer_no_lower_strip_accents_true(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_basic_tokenizer_respects_never_split_tokens`

Occurrences: 1

Context: ..."!", "how", "Are", "yoU", "?"]         )      def test_basic_tokenizer_respects_never_split_tokens(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_batch_encode_plus_batch_sequence_length`

Occurrences: 1

Context: ...ncoded_sequences_1, encoded_sequences_2)      def test_batch_encode_plus_batch_sequence_length(self):         # Tests that all encoded values ha...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_batch_encode_plus_overflowing_tokens`

Occurrences: 1

Context: ...lus does not handle overflowing tokens.")     def test_batch_encode_plus_overflowing_tokens(self):         pass      def test_batch_encode_pl...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_batch_encode_plus_padding`

Occurrences: 1

Context: ...s_overflowing_tokens(self):         pass      def test_batch_encode_plus_padding(self):         # Test that padded sequences are e...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...) - len(sequences)                     )      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_chat_template`

Occurrences: 1

Context: ...test.skip(reason="Chat is not supported")     def test_chat_template(self):         pass      @unittest.skip("Chat is ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_chat_template_batched`

Occurrences: 1

Context: ...n't play well with table/layout models.")     def test_chat_template_batched(self):         pass      def test_chinese(self): ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_chat_template_return_assistant_tokens_mask`

Occurrences: 1

Context: ...  @unittest.skip("Chat is not supported")     def test_chat_template_return_assistant_tokens_mask(self):         pass      @unittest.skip("Chat is ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_chat_template_return_assistant_tokens_mask_truncated`

Occurrences: 1

Context: ...  @unittest.skip("Chat is not supported")     def test_chat_template_return_assistant_tokens_mask_truncated(self):         pass      def test_empty_input_str...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_chinese`

Occurrences: 1

Context: ...hat_template_batched(self):         pass      def test_chinese(self):         tokenizer = BasicTokenizer()      ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_clean_text`

Occurrences: 1

Context: ...  self.assertFalse(_is_punctuation(" "))      def test_clean_text(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_empty_input_string`

Occurrences: 1

Context: ...okens_mask_truncated(self):         pass      def test_empty_input_string(self):         sequences = [             "Testing...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_encode_decode_with_spaces`

Occurrences: 1

Context: ...er.pad_token_id)      @require_tokenizers     def test_encode_decode_with_spaces(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_encode_plus_with_padding`

Occurrences: 1

Context: ...parameterized.expand([(True,), (False,)])     def test_encode_plus_with_padding(self, use_padding_as_call_kwarg: bool):         t...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...ded_inputs), expected_results)      @slow     def test_full_tokenizer(self):         data = [             ["Pos", "No",...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_internal_consistency`

Occurrences: 1

Context: ...ntion_mask == left_padded_attention_mask      def test_internal_consistency(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_is_control`

Occurrences: 1

Context: ...   self.assertFalse(_is_whitespace("-"))      def test_is_control(self):         self.assertTrue(_is_control("\u000...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_is_punctuation`

Occurrences: 1

Context: ...     self.assertFalse(_is_control("\r"))      def test_is_punctuation(self):         self.assertTrue(_is_punctuation("-...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_is_whitespace`

Occurrences: 1

Context: ...X running"), ["[UNK]", "runn", "##ing"])      def test_is_whitespace(self):         self.assertTrue(_is_whitespace(" "...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_mask_output`

Occurrences: 1

Context: ...   self.assertEqual(text_2, output_text)      def test_mask_output(self):         tokenizers = self.get_tokenizers(f...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_maximum_encoding_length_pair_input`

Occurrences: 1

Context: ...S tokenizer only handles two sequences.")     def test_maximum_encoding_length_pair_input(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_maximum_encoding_length_single_input`

Occurrences: 1

Context: ...S tokenizer only handles two sequences.")     def test_maximum_encoding_length_single_input(self):         pass      def test_number_of_added...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_min_max_question_length`

Occurrences: 1

Context: ...l(len(new_encoded_inputs), 20)      @slow     def test_min_max_question_length(self):         data = {             "Actors": ["B...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_np_encode_plus_sent_to_model`

Occurrences: 1

Context: ..."Doesn't support returning Numpy arrays")     def test_np_encode_plus_sent_to_model(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_number_of_added_tokens`

Occurrences: 1

Context: ..._length_single_input(self):         pass      def test_number_of_added_tokens(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_offsets_with_special_characters`

Occurrences: 1

Context: ...ed_pair == [101] + text + [102] + text_2      def test_offsets_with_special_characters(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_padding_to_multiple_of`

Occurrences: 1

Context: ...coded_sequences_batch)                 )      def test_padding_to_multiple_of(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_prepare_for_model`

Occurrences: 1

Context: ...ncode_plus` or `batch_encode_plus`"     )     def test_prepare_for_model(self):         pass      def test_tokenizer_slow_...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...AS doesn't handle pre-tokenized inputs.")     def test_pretokenized_inputs(self):         pass      @slow     def test_tapas...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_right_and_left_padding`

Occurrences: 1

Context: ..._and_left_truncation(self):         pass      def test_right_and_left_padding(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_right_and_left_truncation`

Occurrences: 1

Context: ... @unittest.skip(reason="Not implemented")     def test_right_and_left_truncation(self):         pass      def test_right_and_left_...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...ned-sqa"     tokenizer_class = TapasTokenizer     test_rust_tokenizer = False     space_between_special_tokens = True  ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_save_and_load_tokenizer`

Occurrences: 1

Context: ...ual(encoded_sequence, filtered_sequence)      def test_save_and_load_tokenizer(self):         # safety check on max_len default ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...EMPTY]"], ["[UNK]"]]         )      @slow     def test_sequence_builders(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_special_tokens_mask`

Occurrences: 1

Context: ...ual(encoded_sequence, filtered_sequence)      def test_special_tokens_mask(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_special_tokens_mask_input_pairs`

Occurrences: 1

Context: ...n(parameter_name, tokenizer.init_kwargs)      def test_special_tokens_mask_input_pairs(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_tapas_integration_test`

Occurrences: 1

Context: ...put_ids[:2], expected_results)      @slow     def test_tapas_integration_test(self):         data = {             "Actors": ["B...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_tapas_truncation_integration_test`

Occurrences: 1

Context: ...zed_inputs(self):         pass      @slow     def test_tapas_truncation_integration_test(self):         data = {             "Actors": ["B...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_token_type_ids`

Occurrences: 1

Context: ...encoded_sequence == padded_sequence_left      def test_token_type_ids(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...kenizers,     require_torch,     slow, )  from ...test_tokenization_common import TokenizerTesterMixin, filter_non_english, ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_tokenizer_slow_store_full_signature`

Occurrences: 1

Context: ...st_prepare_for_model(self):         pass      def test_tokenizer_slow_store_full_signature(self):         signature = inspect.signature(self...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_torch_encode_plus_sent_to_model`

Occurrences: 1

Context: ...e_ids"][0])      @require_torch     @slow     def test_torch_encode_plus_sent_to_model(self):         import torch          from transfo...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `test_wordpiece_tokenizer`

Occurrences: 1

Context: ...", "Are", "yoU", "?", "[UNK]"]         )      def test_wordpiece_tokenizer(self):         vocab_tokens = ["[UNK]", "[CLS]", ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ctuation,     _is_whitespace, ) from transformers.testing_utils import (     require_pandas,     require_tokenize...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `token_ids`

Occurrences: 1

Context: ...agged                 # respectively with 0 and 1 token_ids                 # (regardless of whether the mode...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `token_type_ids`

Occurrences: 20

Context: ...t_padded_special_tokens_mask                  if "token_type_ids" in tokenizer.model_input_names:                 ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `token_type_padding_idx`

Occurrences: 3

Context: ...ding_idx = tokenizer.pad_token_id                 token_type_padding_idx = tokenizer.pad_token_type_id                  en...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `tokenization_tapas`

Occurrences: 1

Context: ...is_torch_available from transformers.models.tapas.tokenization_tapas import (     VOCAB_FILES_NAMES,     BasicTokenize...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...ained_id = "google/tapas-large-finetuned-sqa"     tokenizer_class = TapasTokenizer     test_rust_tokenizer = False ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `tokenizer_kwargs_left`

Occurrences: 3

Context: ...              # Test left padding                 tokenizer_kwargs_left = {                     "max_length": sequence_le...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `tokenizer_kwargs_right`

Occurrences: 3

Context: ...             # Test right padding                 tokenizer_kwargs_right = {                     "max_length": sequence_le...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `tokenizer_r`

Occurrences: 12

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `tokenizer_return_type`

Occurrences: 8

Context: ...quence lengths correctly pads",         ]         tokenizer_return_type = []         output_tensor_type = []          if ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `torch`

Occurrences: 4

Context: ...h_encode_plus_sent_to_model(self):         import torch          from transformers import MODEL_MAPPING, ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... pd from parameterized import parameterized  from transformers import AddedToken, is_mlx_available, is_torch_ava...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `transformers.models.tapas.tokenization_tapas`

Occurrences: 1

Context: ...dToken, is_mlx_available, is_torch_available from transformers.models.tapas.tokenization_tapas import (     VOCAB_FILES_NAMES,     BasicTokenize...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...,     _is_punctuation,     _is_whitespace, ) from transformers.testing_utils import (     require_pandas,     require_tokenize...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `unittest`

Occurrences: 13

Context: ...ct import os import shutil import tempfile import unittest  import numpy as np import pandas as pd from para...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...      tokenizer = WordpieceTokenizer(vocab=vocab, unk_token="[UNK]")          self.assertListEqual(tokenizer....

[View in documentation](test_tokenization_tapas.py_docs.md)

### `use_padding_as_call_kwarg`

Occurrences: 3

Context: ...e,)])     def test_encode_plus_with_padding(self, use_padding_as_call_kwarg: bool):         tokenizers = self.get_tokenizers(...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...low",             "lowest",         ]         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...lf.get_table(tokenizer, length=0)                 vocab_size = tokenizer.vocab_size                 all_size =...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `vocab_tokens`

Occurrences: 4

Context: ...Class(cls):         super().setUpClass()          vocab_tokens = [             "[UNK]",             "[CLS]",    ...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_tokenization_tapas.py_docs.md)

### `with_prefix_space`

Occurrences: 1

Context: ... self,         tokenizer: TapasTokenizer,         with_prefix_space=False,         max_length=20,         min_length=...

[View in documentation](test_tokenization_tapas.py_docs.md)

