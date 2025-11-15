# Keywords: test_tokenization_mobilebert.py

**File**: `tests/models/mobilebert/test_tokenization_mobilebert.py`
**Keywords extracted**: 111

---

## Keyword Index

### `BasicTokenizer`

Occurrences: 10

Context: ...nization_bert import (     VOCAB_FILES_NAMES,     BasicTokenizer,     WordpieceTokenizer,     _is_control,     _is...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `BertTokenizationTest`

Occurrences: 20

Context: ...ied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.get_input_output_texts     def get_input_output_t...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `MobileBERTTokenizationTest`

Occurrences: 1

Context: ...n, filter_non_english   @require_tokenizers class MobileBERTTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `MobileBertTokenizer`

Occurrences: 2

Context: ...port os import unittest  from transformers import MobileBertTokenizer, MobileBertTokenizerFast from transformers.models...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `MobileBertTokenizerFast`

Occurrences: 2

Context: ...st  from transformers import MobileBertTokenizer, MobileBertTokenizerFast from transformers.models.bert.tokenization_bert i...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...RTTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "mobilebert-uncased"  ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin, filter_non_english   @require_tokenizers class M...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `WordpieceTokenizer`

Occurrences: 2

Context: ... (     VOCAB_FILES_NAMES,     BasicTokenizer,     WordpieceTokenizer,     _is_control,     _is_punctuation,     _is_wh...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `add_special_tokens`

Occurrences: 11

Context: ...tokens)          ids = tokenizer.encode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(s...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...kens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...   [                         ((0, 0), tokenizer_r.cls_token),                         ((0, 1), "A"),         ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 5

Context: ...    [e[1] for e in expected_results], tokenizer_r.convert_ids_to_tokens(tokens["input_ids"])                 )           ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ... "##ing"])         self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [9, 6, 7, 12, 10, 11])      # Copied fro...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `do_lower_case`

Occurrences: 14

Context: ...wer casing         tokenizer = self.get_tokenizer(do_lower_case=True)         rust_tokenizer = self.get_rust_toke...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...P sentence."                 tokens = tokenizer_r.encode_plus(                     sentence,                   ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...quence build", add_special_tokens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `expected_results`

Occurrences: 3

Context: ...er_r, "do_lower_case") else False                 expected_results = (                     [                        ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `expected_tokens`

Occurrences: 3

Context: ...haracter is not preceded by "##".                 expected_tokens = [                     f"##{token}" if idx != 0 ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `filter_non_english`

Occurrences: 2

Context: ..._tokenization_common import TokenizerTesterMixin, filter_non_english   @require_tokenizers class MobileBERTTokenizatio...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...s(self):         tokenizer = self.tokenizer_class.from_pretrained("google/mobilebert-uncased")          text = toke...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `from_pretrained_filter`

Occurrences: 1

Context: ... True     space_between_special_tokens = True     from_pretrained_filter = filter_non_english     pre_trained_model_path =...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "mobilebert-uncased"     tokenizer_class = Mobi...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `get_input_output_texts`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.get_input_output_texts     def get_input_output_texts(self, tokenizer): ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 8

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "UNwant\u00e9d,running"    ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...nizer is set to False")          tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenize...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `ids_without_spe_char_p`

Occurrences: 4

Context: ...nizer(pretrained_name, **kwargs)                  ids_without_spe_char_p = tokenizer_p.encode(text_with_chinese_char, add_...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `ids_without_spe_char_r`

Occurrences: 4

Context: ...e_char, add_special_tokens=False)                 ids_without_spe_char_r = tokenizer_r.encode(text_with_chinese_char, add_...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...sults], tokenizer_r.convert_ids_to_tokens(tokens["input_ids"])                 )                 self.assertE...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "UNwant\u00e9d,running"         output_text = "...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `list_of_common_chinese_char`

Occurrences: 5

Context: ...test_change_tokenize_chinese_chars(self):         list_of_common_chinese_char = ["的", "人", "有"]         text_with_chinese_char ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...               sentence = f"A, naïve {tokenizer_r.mask_token} AllenNLP sentence."                 tokens = tok...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `never_split`

Occurrences: 1

Context: ...  tokenizer = BasicTokenizer(do_lower_case=False, never_split=["[UNK]"])          self.assertListEqual(        ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `offset_mapping`

Occurrences: 1

Context: ...rtEqual([e[0] for e in expected_results], tokens["offset_mapping"])      # Copied from tests.models.bert.test_toke...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...     input_text = "UNwant\u00e9d,running"         output_text = "unwanted, running"         return input_text, ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `pre_trained_model_path`

Occurrences: 2

Context: ...  from_pretrained_filter = filter_non_english     pre_trained_model_path = "google/mobilebert-uncased"      @classmethod  ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `pretrained_name`

Occurrences: 9

Context: ..._special_characters(self):         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tespace, ) from transformers.testing_utils import require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...                    sentence,                     return_attention_mask=False,                     return_token_type_ids=...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ... return_token_type_ids=False,                     return_offsets_mapping=True,                     add_special_tokens=True...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ... return_attention_mask=False,                     return_token_type_ids=False,                     return_offsets_mapping...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `rust_ids`

Occurrences: 8

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `rust_tokenizer`

Occurrences: 12

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...ed"     tokenizer_class = MobileBertTokenizer     rust_tokenizer_class = MobileBertTokenizerFast     test_rust_tokenizer...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `rust_tokens`

Occurrences: 4

Context: ...    tokens = tokenizer.tokenize(sequence)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `sep_token`

Occurrences: 2

Context: ...."),                         ((0, 0), tokenizer_r.sep_token),                     ]                     if no...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...gle/mobilebert-uncased"      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `space_between_special_tokens`

Occurrences: 1

Context: ...tTokenizerFast     test_rust_tokenizer = True     space_between_special_tokens = True     from_pretrained_filter = filter_non_en...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `strip_accents`

Occurrences: 4

Context: ...   tokenizer = BasicTokenizer(do_lower_case=True, strip_accents=False)          self.assertListEqual(            ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_basic_tokenizer_lower`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower     def test_basic_tokenizer_lower(self):        ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_basic_tokenizer_lower_strip_accents_default`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_default     def test_basic_tokenizer_lower_strip_accents_...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_basic_tokenizer_lower_strip_accents_false`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_false     def test_basic_tokenizer_lower_strip_accents_...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_basic_tokenizer_lower_strip_accents_true`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_true     def test_basic_tokenizer_lower_strip_accents_...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_basic_tokenizer_no_lower`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower     def test_basic_tokenizer_no_lower(self):     ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_basic_tokenizer_no_lower_strip_accents_false`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower_strip_accents_false     def test_basic_tokenizer_no_lower_strip_accen...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_basic_tokenizer_no_lower_strip_accents_true`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower_strip_accents_true     def test_basic_tokenizer_no_lower_strip_accen...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_basic_tokenizer_respects_never_split_tokens`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_respects_never_split_tokens     def test_basic_tokenizer_respects_never_split...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_change_tokenize_chinese_chars`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_change_tokenize_chinese_chars     def test_change_tokenize_chinese_chars(self):...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_chinese`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_chinese     def test_chinese(self):         tokenizer = B...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_clean_text`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_clean_text     def test_clean_text(self):         tokenizer ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_full_tokenizer`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_full_tokenizer     def test_full_tokenizer(self):         tokeni...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_is_control`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_is_control     def test_is_control(self):         self.asser...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_is_punctuation`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_is_punctuation     def test_is_punctuation(self):         self.a...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_is_whitespace`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_is_whitespace     def test_is_whitespace(self):         self.as...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_offsets_with_special_characters`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_offsets_with_special_characters     def test_offsets_with_special_characters(self...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_rust_and_python_full_tokenizers     def test_rust_and_python_full_tokenizers(self...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...ust_tokenizer_class = MobileBertTokenizerFast     test_rust_tokenizer = True     space_between_special_tokens = True   ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_sequence_builders`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_sequence_builders with google-bert/bert-base-uncased->google/mobile...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_tokenization_bert`

Occurrences: 20

Context: ...st         ]      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.get_input_output_texts     d...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ng_utils import require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin, filter_non_english  ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `test_wordpiece_tokenizer`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_wordpiece_tokenizer     def test_wordpiece_tokenizer(self):         v...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ctuation,     _is_whitespace, ) from transformers.testing_utils import require_tokenizers, slow  from ...test_tok...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.get_input_output_texts`

Occurrences: 1

Context: ... cls.tokenizers_list         ]      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.get_input_output_texts     def get_input_output_texts(self, tokenizer): ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower`

Occurrences: 1

Context: ...h", "\u535a", "\u63a8", "zz"])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower     def test_basic_tokenizer_lower(self):        ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_default`

Occurrences: 1

Context: ...nize("H\u00e9llo"), ["hello"])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_default     def test_basic_tokenizer_lower_strip_accents_...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_false`

Occurrences: 1

Context: ...nize("H\u00e9llo"), ["hello"])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_false     def test_basic_tokenizer_lower_strip_accents_...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_true`

Occurrences: 1

Context: ..."H\u00e9llo"), ["h\u00e9llo"])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_true     def test_basic_tokenizer_lower_strip_accents_...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower`

Occurrences: 1

Context: ...nize("H\u00e9llo"), ["hello"])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower     def test_basic_tokenizer_no_lower(self):     ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower_strip_accents_false`

Occurrences: 1

Context: ..., "Are", "yoU", "?"]         )      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower_strip_accents_false     def test_basic_tokenizer_no_lower_strip_accen...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower_strip_accents_true`

Occurrences: 1

Context: ..., "Are", "yoU", "?"]         )      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower_strip_accents_true     def test_basic_tokenizer_no_lower_strip_accen...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_respects_never_split_tokens`

Occurrences: 1

Context: ..., "Are", "yoU", "?"]         )      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_respects_never_split_tokens     def test_basic_tokenizer_respects_never_split...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_change_tokenize_chinese_chars`

Occurrences: 1

Context: ...ts], tokens["offset_mapping"])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_change_tokenize_chinese_chars     def test_change_tokenize_chinese_chars(self):...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_chinese`

Occurrences: 1

Context: ...assertListEqual(ids, rust_ids)      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_chinese     def test_chinese(self):         tokenizer = B...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_clean_text`

Occurrences: 1

Context: ...ertFalse(_is_punctuation(" "))      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_clean_text     def test_clean_text(self):         tokenizer ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_full_tokenizer`

Occurrences: 1

Context: ...return input_text, output_text      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_full_tokenizer     def test_full_tokenizer(self):         tokeni...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_is_control`

Occurrences: 1

Context: ...sertFalse(_is_whitespace("-"))      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_is_control     def test_is_control(self):         self.asser...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_is_punctuation`

Occurrences: 1

Context: ...assertFalse(_is_control("\r"))      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_is_punctuation     def test_is_punctuation(self):         self.a...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_is_whitespace`

Occurrences: 1

Context: ...), ["[UNK]", "runn", "##ing"])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_is_whitespace     def test_is_whitespace(self):         self.as...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_offsets_with_special_characters`

Occurrences: 1

Context: ... text + [102] + text_2 + [102]      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_offsets_with_special_characters     def test_offsets_with_special_characters(self...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...okens), [9, 6, 7, 12, 10, 11])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_rust_and_python_full_tokenizers     def test_rust_and_python_full_tokenizers(self...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_sequence_builders`

Occurrences: 1

Context: ...["[UNK]"]]         )      @slow     # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_sequence_builders with google-bert/bert-base-uncased->google/mobile...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_wordpiece_tokenizer`

Occurrences: 1

Context: ..."yoU", "?", "[UNK]"]         )      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_wordpiece_tokenizer     def test_wordpiece_tokenizer(self):         v...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `text_with_chinese_char`

Occurrences: 5

Context: ..._of_common_chinese_char = ["的", "人", "有"]         text_with_chinese_char = "".join(list_of_common_chinese_char)         fo...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tokenization_bert`

Occurrences: 1

Context: ...leBertTokenizerFast from transformers.models.bert.tokenization_bert import (     VOCAB_FILES_NAMES,     BasicTokenize...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 2

Context: ..._} ({pretrained_name})"):                 kwargs["tokenize_chinese_chars"] = True                 tokenizer_p = self.get_t...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...    from_pretrained_id = "mobilebert-uncased"     tokenizer_class = MobileBertTokenizer     rust_tokenizer_class = ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tokenizer_def`

Occurrences: 3

Context: ...]))          cls.tokenizers_list = [             (tokenizer_def[0], cls.pre_trained_model_path, tokenizer_def[2])...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tokenizer_p`

Occurrences: 6

Context: ...["tokenize_chinese_chars"] = True                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)  ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tokenizer_r`

Occurrences: 18

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tokenizers_list`

Occurrences: 4

Context: ...n([x + "\n" for x in vocab_tokens]))          cls.tokenizers_list = [             (tokenizer_def[0], cls.pre_traine...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tokens_without_spe_char_p`

Occurrences: 4

Context: ...to_tokens(ids_without_spe_char_r)                 tokens_without_spe_char_p = tokenizer_p.convert_ids_to_tokens(ids_without_s...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `tokens_without_spe_char_r`

Occurrences: 4

Context: ..._char, add_special_tokens=False)                  tokens_without_spe_char_r = tokenizer_r.convert_ids_to_tokens(ids_without_s...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...RT tokenizer."""  import os import unittest  from transformers import MobileBertTokenizer, MobileBertTokenizerFa...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `transformers.models.bert.tokenization_bert`

Occurrences: 1

Context: ...MobileBertTokenizer, MobileBertTokenizerFast from transformers.models.bert.tokenization_bert import (     VOCAB_FILES_NAMES,     BasicTokenize...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...,     _is_punctuation,     _is_whitespace, ) from transformers.testing_utils import require_tokenizers, slow  from ...test_tok...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...or the MobileBERT tokenizer."""  import os import unittest  from transformers import MobileBertTokenizer, Mo...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...      tokenizer = WordpieceTokenizer(vocab=vocab, unk_token="[UNK]")          self.assertListEqual(tokenizer....

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...low",             "lowest",         ]         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `vocab_tokens`

Occurrences: 4

Context: ...Class(cls):         super().setUpClass()          vocab_tokens = [             "[UNK]",             "[CLS]",    ...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_tokenization_mobilebert.py_docs.md)

