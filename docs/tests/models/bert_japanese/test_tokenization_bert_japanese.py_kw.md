# Keywords: test_tokenization_bert_japanese.py

**File**: `tests/models/bert_japanese/test_tokenization_bert_japanese.py`
**Keywords extracted**: 104

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...port os import unittest  from transformers import AutoTokenizer from transformers.models.bert.tokenization_bert i...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `AutoTokenizerCustomTest`

Occurrences: 1

Context: ...t + [3] + text_2 + [3]   @custom_tokenizers class AutoTokenizerCustomTest(unittest.TestCase):     def test_tokenizer_bert_j...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `BertJapaneseCharacterTokenizationTest`

Occurrences: 1

Context: ...t + [3] + text_2 + [3]   @custom_tokenizers class BertJapaneseCharacterTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `BertJapaneseTokenizationTest`

Occurrences: 1

Context: ...t TokenizerTesterMixin   @custom_tokenizers class BertJapaneseTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `BertJapaneseTokenizer`

Occurrences: 7

Context: ...bert_japanese import (     VOCAB_FILES_NAMES,     BertJapaneseTokenizer,     CharacterTokenizer,     JumanppTokenizer,   ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `BertTokenizer`

Occurrences: 2

Context: ...transformers.models.bert.tokenization_bert import BertTokenizer from transformers.models.bert_japanese.tokenizati...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `BertTokenizerMismatchTest`

Occurrences: 1

Context: ...nstance(tokenizer, BertJapaneseTokenizer)   class BertTokenizerMismatchTest(unittest.TestCase):     def test_tokenizer_mismat...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `CharacterTokenizer`

Occurrences: 2

Context: ...VOCAB_FILES_NAMES,     BertJapaneseTokenizer,     CharacterTokenizer,     JumanppTokenizer,     MecabTokenizer,     Su...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `JumanppTokenizer`

Occurrences: 6

Context: ...ertJapaneseTokenizer,     CharacterTokenizer,     JumanppTokenizer,     MecabTokenizer,     SudachiTokenizer,     Wo...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `MecabTokenizer`

Occurrences: 7

Context: ...    CharacterTokenizer,     JumanppTokenizer,     MecabTokenizer,     SudachiTokenizer,     WordpieceTokenizer, ) ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 2

Context: ...Tokenizer(mecab_dic="unidic_lite")         except ModuleNotFoundError:             return          self.assertListEqual...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: .../mecab/dic/jumandic"             )         except RuntimeError:             # if dict doesn't exist in the syste...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `SudachiTokenizer`

Occurrences: 9

Context: ...er,     JumanppTokenizer,     MecabTokenizer,     SudachiTokenizer,     WordpieceTokenizer, ) from transformers.test...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...seTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "cl-tohoku/bert-base-j...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 3

Context: ...ojection  from ...test_tokenization_common import TokenizerTesterMixin   @custom_tokenizers class BertJapaneseTokenizati...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `WordpieceTokenizer`

Occurrences: 2

Context: ...er,     MecabTokenizer,     SudachiTokenizer,     WordpieceTokenizer, ) from transformers.testing_utils import custom_...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `add_special_tokens`

Occurrences: 5

Context: ...izer)         ids = tokenizer.encode(output_text, add_special_tokens=False)         text = tokenizer.decode(ids, clean...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `bert_japanese`

Occurrences: 1

Context: ...ert import BertTokenizer from transformers.models.bert_japanese.tokenization_bert_japanese import (     VOCAB_FIL...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 4

Context: ...kens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...okens=False)         text = tokenizer.decode(ids, clean_up_tokenization_spaces=False)         return text, ids      def test_pre...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ...世界", "。"])         self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [3, 12, 10, 14, 4, 9, 12, 10, 14])      ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `custom_tokenizers`

Occurrences: 4

Context: ...kenizer, ) from transformers.testing_utils import custom_tokenizers, require_jumanpp, require_sudachi_projection  fro...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `do_lower_case`

Occurrences: 4

Context: ...r_lower(self):         tokenizer = MecabTokenizer(do_lower_case=True, mecab_dic="ipadic")          self.assertLis...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `encoded_pair`

Occurrences: 4

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `encoded_sentence`

Occurrences: 4

Context: ...e("どういたしまして。", add_special_tokens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...(self):         tokenizer = BertJapaneseTokenizer.from_pretrained("nlp-waseda/roberta-base-japanese-with-auto-juman...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `from_pretrained_id`

Occurrences: 2

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "cl-tohoku/bert-base-japanese"     tokenizer_cl...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `get_clean_sequence`

Occurrences: 1

Context: ..."         return input_text, output_text      def get_clean_sequence(self, tokenizer):         input_text, output_text...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `get_input_output_texts`

Occurrences: 3

Context: ....join([x + "\n" for x in vocab_tokens]))      def get_input_output_texts(self, tokenizer):         input_text = "こんにちは、世界。...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...or x in vocab_tokens]))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         ret...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `input_text`

Occurrences: 5

Context: ... get_input_output_texts(self, tokenizer):         input_text = "こんにちは、世界。 \nこんばんは、世界。"         output_text = "...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `jumanpp_kwargs`

Occurrences: 1

Context: ...  self.vocab_file, word_tokenizer_type="jumanpp", jumanpp_kwargs={"trim_whitespace": True}         )          text...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `mecab_dic`

Occurrences: 6

Context: ...file, word_tokenizer_type="mecab", mecab_kwargs={"mecab_dic": "ipadic"}         )          text = "ｱｯﾌﾟﾙストア" ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `mecab_kwargs`

Occurrences: 1

Context: ...    self.vocab_file, word_tokenizer_type="mecab", mecab_kwargs={"mecab_dic": "ipadic"}         )          text =...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `mecab_option`

Occurrences: 1

Context: ...        do_lower_case=True, normalize_text=False, mecab_option="-d /usr/local/lib/mecab/dic/jumandic"           ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `normalize_text`

Occurrences: 4

Context: ...cabTokenizer(                 do_lower_case=True, normalize_text=False, mecab_option="-d /usr/local/lib/mecab/dic/...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `normalized_nouns`

Occurrences: 2

Context: ...ore", sudachi_split_mode="A", sudachi_projection="normalized_nouns"         )          self.assertListEqual(tokenize...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `output_text`

Occurrences: 6

Context: ...     input_text = "こんにちは、世界。 \nこんばんは、世界。"         output_text = "こんにちは 、 世界 。 こんばんは 、 世界 。"         return inpu...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `pretrained_name`

Occurrences: 1

Context: ...s]))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         return BertJapaneseToken...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `require_jumanpp`

Occurrences: 7

Context: ...nsformers.testing_utils import custom_tokenizers, require_jumanpp, require_sudachi_projection  from ...test_tokeniz...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `require_sudachi_projection`

Occurrences: 11

Context: ..._utils import custom_tokenizers, require_jumanpp, require_sudachi_projection  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `setUpClass`

Occurrences: 4

Context: ...n_special_tokens = True      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `space_between_special_tokens`

Occurrences: 1

Context: ...neseTokenizer     test_rust_tokenizer = False     space_between_special_tokens = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `subword_tokenizer`

Occurrences: 4

Context: ...roberta-base-japanese-with-auto-jumanpp")         subword_tokenizer = tokenizer.subword_tokenizer          tokens = s...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `subword_tokenizer_type`

Occurrences: 2

Context: ...JapaneseTokenizer.from_pretrained(cls.tmpdirname, subword_tokenizer_type="character", **kwargs)      def get_input_output_...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `sudachi_dict_type`

Occurrences: 8

Context: ..._core(self):         tokenizer = SudachiTokenizer(sudachi_dict_type="core")          # fmt: off         self.assertLi...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `sudachi_kwargs`

Occurrences: 2

Context: ...  self.vocab_file, word_tokenizer_type="sudachi", sudachi_kwargs={"sudachi_split_mode": "B"}         )          se...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `sudachi_projection`

Occurrences: 2

Context: ...sudachi_dict_type="core", sudachi_split_mode="A", sudachi_projection="normalized_nouns"         )          self.assert...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `sudachi_split_mode`

Occurrences: 5

Context: ...izer = SudachiTokenizer(sudachi_dict_type="core", sudachi_split_mode="A")          self.assertListEqual(tokenizer.toke...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_character_tokenizer`

Occurrences: 1

Context: ... 3, 4, 8, 4, 7, 11, 9, 10, 12]         )      def test_character_tokenizer(self):         vocab_tokens = ["[UNK]", "[CLS]", ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_full_tokenizer`

Occurrences: 2

Context: ...f):         pass  # TODO add if relevant      def test_full_tokenizer(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_jumanpp_full_tokenizer_with_jumanpp_kwargs_trim_whitespace`

Occurrences: 1

Context: ...た", "。"],         )      @require_jumanpp     def test_jumanpp_full_tokenizer_with_jumanpp_kwargs_trim_whitespace(self):         tokenizer = self.tokenizer_class( ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_jumanpp_tokenizer`

Occurrences: 1

Context: ...た", "。"],         )      @require_jumanpp     def test_jumanpp_tokenizer(self):         tokenizer = JumanppTokenizer()    ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_jumanpp_tokenizer_ext`

Occurrences: 1

Context: ... 4, 9, 12, 10, 14])      @require_jumanpp     def test_jumanpp_tokenizer_ext(self):         tokenizer = JumanppTokenizer()    ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_jumanpp_tokenizer_lower`

Occurrences: 1

Context: ... "。"])  # fmt: skip      @require_jumanpp     def test_jumanpp_tokenizer_lower(self):         tokenizer = JumanppTokenizer(do_lo...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_jumanpp_tokenizer_no_normalize`

Occurrences: 1

Context: ..."。"],)  # fmt: skip      @require_jumanpp     def test_jumanpp_tokenizer_no_normalize(self):         tokenizer = JumanppTokenizer(norma...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_jumanpp_tokenizer_trim_whitespace`

Occurrences: 1

Context: ..."。"],)  # fmt: skip      @require_jumanpp     def test_jumanpp_tokenizer_trim_whitespace(self):         tokenizer = JumanppTokenizer(trim_...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_maximum_encoding_length_pair_input`

Occurrences: 2

Context: ...f):         pass  # TODO add if relevant      def test_maximum_encoding_length_pair_input(self):         pass  # TODO add if relevant      ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_maximum_encoding_length_single_input`

Occurrences: 2

Context: ...f):         pass  # TODO add if relevant      def test_maximum_encoding_length_single_input(self):         pass  # TODO add if relevant      ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_mecab_full_tokenizer_with_mecab_kwargs`

Occurrences: 1

Context: ...ens), [3, 12, 10, 14, 4, 9, 12, 10, 14])      def test_mecab_full_tokenizer_with_mecab_kwargs(self):         tokenizer = self.tokenizer_class( ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_mecab_tokenizer_ipadic`

Occurrences: 1

Context: ...elf.assertListEqual(tokens, ["アップルストア"])      def test_mecab_tokenizer_ipadic(self):         tokenizer = MecabTokenizer(mecab_d...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_mecab_tokenizer_lower`

Occurrences: 1

Context: ...が", "発売", "さ", "れ", "た", "。"],         )      def test_mecab_tokenizer_lower(self):         tokenizer = MecabTokenizer(do_lowe...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_mecab_tokenizer_no_normalize`

Occurrences: 1

Context: ...売", "さ", "れた", "\u3000", "。"],         )      def test_mecab_tokenizer_no_normalize(self):         tokenizer = MecabTokenizer(normali...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_mecab_tokenizer_unidic`

Occurrences: 1

Context: ...が", "発売", "さ", "れ", "た", "。"],         )      def test_mecab_tokenizer_unidic(self):         try:             import unidic    ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_mecab_tokenizer_unidic_lite`

Occurrences: 1

Context: ...が", "発売", "さ", "れ", "た", "。"],         )      def test_mecab_tokenizer_unidic_lite(self):         try:             tokenizer = Mecab...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_mecab_tokenizer_with_option`

Occurrences: 1

Context: ...が", "発売", "さ", "れ", "た", "。"],         )      def test_mecab_tokenizer_with_option(self):         try:             tokenizer = Mecab...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 2

Context: ...n_spaces=False)         return text, ids      def test_pretokenized_inputs(self):         pass  # TODO add if relevant      ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 2

Context: ..."     tokenizer_class = BertJapaneseTokenizer     test_rust_tokenizer = False     space_between_special_tokens = True  ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_sentencepiece_tokenizer`

Occurrences: 1

Context: ..."##ばんは", "[UNK]", "こんにちは"])  # fmt: skip      def test_sentencepiece_tokenizer(self):         tokenizer = BertJapaneseTokenizer....

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_sequence_builders`

Occurrences: 2

Context: ..."▁こん", "ばん", "▁に", "ち", "▁は", "▁こんにちは"])      def test_sequence_builders(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_sudachi_full_tokenizer_with_sudachi_kwargs_split_mode_B`

Occurrences: 1

Context: ...国人参政権"])      @require_sudachi_projection     def test_sudachi_full_tokenizer_with_sudachi_kwargs_split_mode_B(self):         tokenizer = self.tokenizer_class( ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_sudachi_full_tokenizer_with_sudachi_kwargs_sudachi_projection`

Occurrences: 1

Context: ...", "。"])      @require_sudachi_projection     def test_sudachi_full_tokenizer_with_sudachi_kwargs_sudachi_projection(self):         tokenizer = self.tokenizer_class( ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_sudachi_tokenizer_core`

Occurrences: 1

Context: ...       )      @require_sudachi_projection     def test_sudachi_tokenizer_core(self):         tokenizer = SudachiTokenizer(sudac...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_sudachi_tokenizer_lower`

Occurrences: 1

Context: ...", "。"])      @require_sudachi_projection     def test_sudachi_tokenizer_lower(self):         tokenizer = SudachiTokenizer(do_lo...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_sudachi_tokenizer_no_normalize`

Occurrences: 1

Context: ...mt: skip      @require_sudachi_projection     def test_sudachi_tokenizer_no_normalize(self):         tokenizer = SudachiTokenizer(norma...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_sudachi_tokenizer_projection`

Occurrences: 1

Context: ... "##権"])      @require_sudachi_projection     def test_sudachi_tokenizer_projection(self):         tokenizer = SudachiTokenizer(     ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_sudachi_tokenizer_split_mode_A`

Occurrences: 1

Context: ... fmt: on      @require_sudachi_projection     def test_sudachi_tokenizer_split_mode_A(self):         tokenizer = SudachiTokenizer(sudac...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_sudachi_tokenizer_split_mode_B`

Occurrences: 1

Context: ...", "権"])      @require_sudachi_projection     def test_sudachi_tokenizer_split_mode_B(self):         tokenizer = SudachiTokenizer(sudac...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_sudachi_tokenizer_split_mode_C`

Occurrences: 1

Context: ... "参政権"])      @require_sudachi_projection     def test_sudachi_tokenizer_split_mode_C(self):         tokenizer = SudachiTokenizer(sudac...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_sudachi_tokenizer_trim_whitespace`

Occurrences: 1

Context: ...mt: skip      @require_sudachi_projection     def test_sudachi_tokenizer_trim_whitespace(self):         tokenizer = SudachiTokenizer(trim_...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...uire_jumanpp, require_sudachi_projection  from ...test_tokenization_common import TokenizerTesterMixin   @custom_tokenizers ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_tokenizer_bert_japanese`

Occurrences: 1

Context: ...toTokenizerCustomTest(unittest.TestCase):     def test_tokenizer_bert_japanese(self):         EXAMPLE_BERT_JAPANESE_ID = "cl-toh...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_tokenizer_mismatch_warning`

Occurrences: 1

Context: ...TokenizerMismatchTest(unittest.TestCase):     def test_tokenizer_mismatch_warning(self):         EXAMPLE_BERT_JAPANESE_ID = "cl-toh...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `test_wordpiece_tokenizer`

Occurrences: 1

Context: ...見つける", "の", "が", "大変です", "。"],         )      def test_wordpiece_tokenizer(self):         vocab_tokens = ["[UNK]", "[CLS]", ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...izer,     WordpieceTokenizer, ) from transformers.testing_utils import custom_tokenizers, require_jumanpp, requir...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `this`

Occurrences: 8

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `tokenization_bert`

Occurrences: 1

Context: ...mport AutoTokenizer from transformers.models.bert.tokenization_bert import BertTokenizer from transformers.models.ber...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `tokenization_bert_japanese`

Occurrences: 1

Context: ...tTokenizer from transformers.models.bert_japanese.tokenization_bert_japanese import (     VOCAB_FILES_NAMES,     BertJapaneseT...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `tokenizer_class`

Occurrences: 10

Context: ...retrained_id = "cl-tohoku/bert-base-japanese"     tokenizer_class = BertJapaneseTokenizer     test_rust_tokenizer =...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...er the License.   import os import unittest  from transformers import AutoTokenizer from transformers.models.ber...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `transformers.models.bert.tokenization_bert`

Occurrences: 1

Context: ...test  from transformers import AutoTokenizer from transformers.models.bert.tokenization_bert import BertTokenizer from transformers.models.ber...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `transformers.models.bert_japanese.tokenization_bert_japanese`

Occurrences: 1

Context: ....bert.tokenization_bert import BertTokenizer from transformers.models.bert_japanese.tokenization_bert_japanese import (     VOCAB_FILES_NAMES,     BertJapaneseT...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... SudachiTokenizer,     WordpieceTokenizer, ) from transformers.testing_utils import custom_tokenizers, require_jumanpp, requir...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `trim_whitespace`

Occurrences: 3

Context: ...space(self):         tokenizer = SudachiTokenizer(trim_whitespace=True, sudachi_dict_type="core")          self.ass...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `unidic`

Occurrences: 5

Context: ...zer_unidic(self):         try:             import unidic              self.assertTrue(                 os....

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `unidic_lite`

Occurrences: 1

Context: ...            tokenizer = MecabTokenizer(mecab_dic="unidic_lite")         except ModuleNotFoundError:            ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...limitations under the License.   import os import unittest  from transformers import AutoTokenizer from tran...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ...      tokenizer = WordpieceTokenizer(vocab=vocab, unk_token="[UNK]")          self.assertListEqual(tokenizer....

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `vocab_file`

Occurrences: 12

Context: ...    "猫",             "です",         ]          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `vocab_tokens`

Occurrences: 8

Context: ...Class(cls):         super().setUpClass()          vocab_tokens = [             "[UNK]",             "[CLS]",    ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `vocab_writer`

Occurrences: 4

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

### `word_tokenizer_type`

Occurrences: 4

Context: ...elf.tokenizer_class(             self.vocab_file, word_tokenizer_type="mecab", mecab_kwargs={"mecab_dic": "ipadic"}    ...

[View in documentation](test_tokenization_bert_japanese.py_docs.md)

