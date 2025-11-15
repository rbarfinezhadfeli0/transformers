# Keywords: test_tokenization_roc_bert.py

**File**: `tests/models/roc_bert/test_tokenization_roc_bert.py`
**Keywords extracted**: 114

---

## Keyword Index

### `BasicTokenizer`

Occurrences: 9

Context: ...ation_bert.BertTokenizationTest.test_chinese with BasicTokenizer->RoCBertBasicTokenizer     def test_chinese(self)...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `BertTokenizationTest`

Occurrences: 16

Context: ...n, filter_non_english   @require_tokenizers class BertTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rtTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "weiweishi/roc-bert-ba...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin, filter_non_english   @require_tokenizers class B...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `WordpieceTokenizer`

Occurrences: 1

Context: ...ertTokenizationTest.test_wordpiece_tokenizer with WordpieceTokenizer->RoCBertWordpieceTokenizer     def test_wordpiece...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `add_special_tokens`

Occurrences: 9

Context: ... return_offsets_mapping=True,                     add_special_tokens=True,                 )                  do_lower...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...kens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...   [                         ((0, 0), tokenizer_r.cls_token),                         ((0, 1), "A"),         ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 5

Context: ...    [e[1] for e in expected_results], tokenizer_r.convert_ids_to_tokens(tokens["input_ids"])                 )           ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ..."是", "谁"])         self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [5, 6, 2, 5, 7, 8])         self.assertL...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `convert_tokens_to_pronunciation_ids`

Occurrences: 2

Context: ... 5, 7, 8])         self.assertListEqual(tokenizer.convert_tokens_to_pronunciation_ids(tokens), [5, 6, 2, 5, 7, 8])      # Copied from t...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `convert_tokens_to_shape_ids`

Occurrences: 2

Context: ... 5, 7, 8])         self.assertListEqual(tokenizer.convert_tokens_to_shape_ids(tokens), [5, 6, 2, 5, 7, 8])         self.assertL...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `do_lower_case`

Occurrences: 13

Context: ...(self):         tokenizer = RoCBertBasicTokenizer(do_lower_case=True)          self.assertListEqual(             ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `encode_plus`

Occurrences: 2

Context: ...P sentence."                 tokens = tokenizer_r.encode_plus(                     sentence,                   ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ....encode("你是谁", add_special_tokens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `ensure_ascii`

Occurrences: 2

Context: ...         json.dump(word_shape, word_shape_writer, ensure_ascii=False)         with open(cls.word_pronunciation_f...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `expected_results`

Occurrences: 3

Context: ...er_r, "do_lower_case") else False                 expected_results = (                     [                        ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `expected_tokens`

Occurrences: 3

Context: ...haracter is not preceded by "##".                 expected_tokens = [                     f"##{token}" if idx != 0 ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `filter_non_english`

Occurrences: 2

Context: ..._tokenization_common import TokenizerTesterMixin, filter_non_english   @require_tokenizers class BertTokenizationTest(...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `from_pretrained_filter`

Occurrences: 1

Context: ...False     space_between_special_tokens = True     from_pretrained_filter = filter_non_english      @classmethod     def se...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "weiweishi/roc-bert-base-zh"     tokenizer_clas...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 4

Context: ...rust_tokenizer:             rust_tokenizer = self.get_rust_tokenizer()             self.assertListEqual(              ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `get_tokenizer`

Occurrences: 3

Context: ...f test_clean_text(self):         tokenizer = self.get_tokenizer()          # Example taken from the issue https:/...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `get_tokenizers`

Occurrences: 1

Context: ...repare_for_model(self):         tokenizers = self.get_tokenizers(do_lower_case=False)         for tokenizer in tok...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `ids_without_spe_char_p`

Occurrences: 4

Context: ...nizer(pretrained_name, **kwargs)                  ids_without_spe_char_p = tokenizer_p.encode(text_with_chinese_char, add_...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `ids_without_spe_char_r`

Occurrences: 4

Context: ...e_char, add_special_tokens=False)                 ids_without_spe_char_r = tokenizer_r.encode(text_with_chinese_char, add_...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...al_tokens=True                 )                  input_dict = tokenizer.encode_plus(string_sequence, add_spec...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...sults], tokenizer_r.convert_ids_to_tokens(tokens["input_ids"])                 )                 self.assertE...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `json`

Occurrences: 3

Context: ...ons and # limitations under the License.   import json import os import unittest  from transformers.mode...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `list_of_common_chinese_char`

Occurrences: 5

Context: ...test_change_tokenize_chinese_chars(self):         list_of_common_chinese_char = ["的", "人", "有"]         text_with_chinese_char ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...               sentence = f"A, naïve {tokenizer_r.mask_token} AllenNLP sentence."                 tokens = tok...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `never_split`

Occurrences: 1

Context: ...izer = RoCBertBasicTokenizer(do_lower_case=False, never_split=["[UNK]"])          self.assertListEqual(        ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `offset_mapping`

Occurrences: 1

Context: ...rtEqual([e[0] for e in expected_results], tokens["offset_mapping"])      # Copied from tests.models.bert.test_toke...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `prepare_for_model`

Occurrences: 1

Context: ...)                 prepared_input_dict = tokenizer.prepare_for_model(                     tokens_ids, tokens_shape_ids...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `prepared_input_dict`

Occurrences: 2

Context: ...kens_to_pronunciation_ids(tokens)                 prepared_input_dict = tokenizer.prepare_for_model(                   ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `pretrained_name`

Occurrences: 9

Context: ..._special_characters(self):         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tespace, ) from transformers.testing_utils import require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...                    sentence,                     return_attention_mask=False,                     return_token_type_ids=...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ... return_token_type_ids=False,                     return_offsets_mapping=True,                     add_special_tokens=True...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ... return_attention_mask=False,                     return_token_type_ids=False,                     return_offsets_mapping...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `roc_bert`

Occurrences: 1

Context: ...port os import unittest  from transformers.models.roc_bert.tokenization_roc_bert import (     VOCAB_FILES_NA...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `rust_tokenizer`

Occurrences: 2

Context: ...         if self.test_rust_tokenizer:             rust_tokenizer = self.get_rust_tokenizer()             self.asse...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...se-zh"     tokenizer_class = RoCBertTokenizer     rust_tokenizer_class = None     test_rust_tokenizer = False     space_...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `sep_token`

Occurrences: 2

Context: ...."),                         ((0, 0), tokenizer_r.sep_token),                     ]                     if no...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...er = filter_non_english      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `space_between_special_tokens`

Occurrences: 1

Context: ..._class = None     test_rust_tokenizer = False     space_between_special_tokens = True     from_pretrained_filter = filter_non_en...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `string_sequence`

Occurrences: 3

Context: ...{tokenizer.__class__.__name__}"):                 string_sequence = "你好，你是谁"                 tokens = tokenizer.tok...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `strip_accents`

Occurrences: 4

Context: ...nizer = RoCBertBasicTokenizer(do_lower_case=True, strip_accents=False)          self.assertListEqual(            ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_basic_tokenizer_lower`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_basic_tokenizer_lower_strip_accents_default`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_default with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_basic_tokenizer_lower_strip_accents_false`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_false with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_basic_tokenizer_lower_strip_accents_true`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_true with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_basic_tokenizer_no_lower`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_basic_tokenizer_no_lower_strip_accents_false`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower_strip_accents_false with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_basic_tokenizer_no_lower_strip_accents_true`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower_strip_accents_true with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_basic_tokenizer_respects_never_split_tokens`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_respects_never_split_tokens with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_change_tokenize_chinese_chars`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_change_tokenize_chinese_chars     def test_change_tokenize_chinese_chars(self):...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_chinese`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_chinese with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_clean_text`

Occurrences: 1

Context: ...  self.assertFalse(_is_punctuation(" "))      def test_clean_text(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...ronunciation_writer, ensure_ascii=False)      def test_full_tokenizer(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_is_control`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_is_control     def test_is_control(self):         self.asser...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_is_punctuation`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_is_punctuation     def test_is_punctuation(self):         self.a...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_is_whitespace`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_is_whitespace     def test_is_whitespace(self):         self.as...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_offsets_with_special_characters`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_offsets_with_special_characters     def test_offsets_with_special_characters(self...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_prepare_for_model`

Occurrences: 1

Context: ..._pair == [1] + text + [2] + text_2 + [2]      def test_prepare_for_model(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 2

Context: ...BertTokenizer     rust_tokenizer_class = None     test_rust_tokenizer = False     space_between_special_tokens = True  ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...t_spe_char_r, expected_tokens)      @slow     def test_sequence_builders(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_tokenization_bert`

Occurrences: 15

Context: ...2, 5, 7, 8])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_chinese with BasicToken...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ng_utils import require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin, filter_non_english  ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `test_wordpiece_tokenizer`

Occurrences: 2

Context: ....bert.test_tokenization_bert.BertTokenizationTest.test_wordpiece_tokenizer with WordpieceTokenizer->RoCBertWordpieceTokenize...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ctuation,     _is_whitespace, ) from transformers.testing_utils import require_tokenizers, slow  from ...test_tok...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower`

Occurrences: 1

Context: ...h", "\u535a", "\u63a8", "zz"])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_default`

Occurrences: 1

Context: ...nize("H\u00e9llo"), ["hello"])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_default with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_false`

Occurrences: 1

Context: ...nize("H\u00e9llo"), ["hello"])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_false with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_true`

Occurrences: 1

Context: ..."H\u00e9llo"), ["h\u00e9llo"])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_lower_strip_accents_true with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower`

Occurrences: 1

Context: ...nize("H\u00e9llo"), ["hello"])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower_strip_accents_false`

Occurrences: 1

Context: ..., "Are", "yoU", "?"]         )      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower_strip_accents_false with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower_strip_accents_true`

Occurrences: 1

Context: ..., "Are", "yoU", "?"]         )      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_no_lower_strip_accents_true with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_respects_never_split_tokens`

Occurrences: 1

Context: ..., "Are", "yoU", "?"]         )      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_basic_tokenizer_respects_never_split_tokens with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_change_tokenize_chinese_chars`

Occurrences: 1

Context: ...ts], tokens["offset_mapping"])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_change_tokenize_chinese_chars     def test_change_tokenize_chinese_chars(self):...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_chinese`

Occurrences: 1

Context: ...s(tokens), [5, 6, 2, 5, 7, 8])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_chinese with BasicTokenizer->RoCBertBasicTokenizer     de...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_is_control`

Occurrences: 1

Context: ...sertFalse(_is_whitespace("-"))      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_is_control     def test_is_control(self):         self.asser...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_is_punctuation`

Occurrences: 1

Context: ...assertFalse(_is_control("\r"))      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_is_punctuation     def test_is_punctuation(self):         self.a...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_is_whitespace`

Occurrences: 1

Context: ...), ["[UNK]", "runn", "##ing"])      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_is_whitespace     def test_is_whitespace(self):         self.as...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_offsets_with_special_characters`

Occurrences: 1

Context: ..., [], ["[UNK]"]]             )      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_offsets_with_special_characters     def test_offsets_with_special_characters(self...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_wordpiece_tokenizer`

Occurrences: 1

Context: ..."yoU", "?", "[UNK]"]         )      # Copied from tests.models.bert.test_tokenization_bert.BertTokenizationTest.test_wordpiece_tokenizer with WordpieceTokenizer->RoCBertWordpieceTokenize...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `text_with_chinese_char`

Occurrences: 5

Context: ..._of_common_chinese_char = ["的", "人", "有"]         text_with_chinese_char = "".join(list_of_common_chinese_char)         fo...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tokenization_roc_bert`

Occurrences: 1

Context: ...mport unittest  from transformers.models.roc_bert.tokenization_roc_bert import (     VOCAB_FILES_NAMES,     RoCBertBasicT...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tokenize_chinese_chars`

Occurrences: 2

Context: ..._} ({pretrained_name})"):                 kwargs["tokenize_chinese_chars"] = True                 tokenizer_p = self.get_t...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ..._pretrained_id = "weiweishi/roc-bert-base-zh"     tokenizer_class = RoCBertTokenizer     rust_tokenizer_class = Non...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tokenizer_p`

Occurrences: 6

Context: ...["tokenize_chinese_chars"] = True                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)  ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tokenizer_r`

Occurrences: 18

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tokenizers_list`

Occurrences: 2

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tokens_ids`

Occurrences: 2

Context: ...kenizer.tokenize(string_sequence)                 tokens_ids = tokenizer.convert_tokens_to_ids(tokens)        ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tokens_proun_ids`

Occurrences: 2

Context: ...nvert_tokens_to_shape_ids(tokens)                 tokens_proun_ids = tokenizer.convert_tokens_to_pronunciation_ids(t...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tokens_shape_ids`

Occurrences: 2

Context: ...zer.convert_tokens_to_ids(tokens)                 tokens_shape_ids = tokenizer.convert_tokens_to_shape_ids(tokens)  ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tokens_without_spe_char_p`

Occurrences: 4

Context: ...to_tokens(ids_without_spe_char_r)                 tokens_without_spe_char_p = tokenizer_p.convert_ids_to_tokens(ids_without_s...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `tokens_without_spe_char_r`

Occurrences: 4

Context: ..._char, add_special_tokens=False)                  tokens_without_spe_char_r = tokenizer_r.convert_ids_to_tokens(ids_without_s...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `transformers.models.roc_bert.tokenization_roc_bert`

Occurrences: 1

Context: ...se.   import json import os import unittest  from transformers.models.roc_bert.tokenization_roc_bert import (     VOCAB_FILES_NAMES,     RoCBertBasicT...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...,     _is_punctuation,     _is_whitespace, ) from transformers.testing_utils import require_tokenizers, slow  from ...test_tok...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...under the License.   import json import os import unittest  from transformers.models.roc_bert.tokenization_r...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...okenizer = RoCBertWordpieceTokenizer(vocab=vocab, unk_token="[UNK]")          self.assertListEqual(tokenizer....

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `vocab_file`

Occurrences: 5

Context: ...        word_pronunciation[value] = i         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `vocab_tokens`

Occurrences: 5

Context: ...Class(cls):         super().setUpClass()          vocab_tokens = ["[UNK]", "[CLS]", "[SEP]", "[PAD]", "[MASK]", ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `word_pronunciation`

Occurrences: 3

Context: ...", "b", "c", "d"]         word_shape = {}         word_pronunciation = {}         for i, value in enumerate(vocab_toke...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `word_pronunciation_file`

Occurrences: 5

Context: ...VOCAB_FILES_NAMES["word_shape_file"])         cls.word_pronunciation_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `word_pronunciation_writer`

Occurrences: 2

Context: ...ord_pronunciation_file, "w", encoding="utf-8") as word_pronunciation_writer:             json.dump(word_pronunciation, word_p...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `word_shape`

Occurrences: 3

Context: ..., "你", "好", "是", "谁", "a", "b", "c", "d"]         word_shape = {}         word_pronunciation = {}         for ...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `word_shape_file`

Occurrences: 5

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.word_shape_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

### `word_shape_writer`

Occurrences: 2

Context: ...en(cls.word_shape_file, "w", encoding="utf-8") as word_shape_writer:             json.dump(word_shape, word_shape_wri...

[View in documentation](test_tokenization_roc_bert.py_docs.md)

