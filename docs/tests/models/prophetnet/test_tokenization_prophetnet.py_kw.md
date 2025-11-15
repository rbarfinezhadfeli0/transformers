# Keywords: test_tokenization_prophetnet.py

**File**: `tests/models/prophetnet/test_tokenization_prophetnet.py`
**Keywords extracted**: 61

---

## Keyword Index

### `BasicTokenizer`

Occurrences: 10

Context: ...ormers.models.bert.tokenization_bert import (     BasicTokenizer,     WordpieceTokenizer,     _is_control,     _is...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...port os import unittest  from transformers import BatchEncoding from transformers.models.bert.tokenization_bert i...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Inc. team, The Microsoft Research team. # # Licen...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `ProphetNetTokenizationTest`

Occurrences: 1

Context: ...zation_common import TokenizerTesterMixin   class ProphetNetTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `ProphetNetTokenizer`

Occurrences: 2

Context: ...tokenization_prophetnet import VOCAB_FILES_NAMES, ProphetNetTokenizer from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...etTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/prophetnet-...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ch, slow  from ...test_tokenization_common import TokenizerTesterMixin   class ProphetNetTokenizationTest(TokenizerTeste...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ....models.prophetnet.tokenization_prophetnet import VOCAB_FILES_NAMES, ProphetNetTokenizer from transformers.testing_ut...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `WordpieceTokenizer`

Occurrences: 2

Context: ...okenization_bert import (     BasicTokenizer,     WordpieceTokenizer,     _is_control,     _is_punctuation,     _is_wh...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...     text = tokenizer.encode("sequence builders", add_special_tokens=False)         text_2 = tokenizer.encode("multi-s...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ids.shape)         self.assertEqual((2, 9), batch.attention_mask.shape)      def test_is_whitespace(self):        ...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...kens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ... "##ing"])         self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [9, 6, 7, 12, 10, 11])      def test_chi...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `do_lower_case`

Occurrences: 8

Context: ...r_lower(self):         tokenizer = BasicTokenizer(do_lower_case=True)          self.assertListEqual(             ...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...quence build", add_special_tokens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `expected_src_tokens`

Occurrences: 2

Context: ..., "Another paragraph for summarization."]         expected_src_tokens = [1037, 2146, 20423, 2005, 7680, 7849, 3989, 101...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...h(self):         tokenizer = self.tokenizer_class.from_pretrained("microsoft/prophetnet-large-uncased")          sr...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/prophetnet-large-uncased"     tokeni...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ....join([x + "\n" for x in vocab_tokens]))      def get_input_output_texts(self, tokenizer):         input_text = "UNwant\u0...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...batch, BatchEncoding)         result = list(batch.input_ids.numpy()[0])         self.assertListEqual(expected...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "UNwant\u00e9d,running"         output_text = "...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `never_split`

Occurrences: 1

Context: ...  tokenizer = BasicTokenizer(do_lower_case=False, never_split=["[UNK]"])          self.assertListEqual(        ...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...     input_text = "UNwant\u00e9d,running"         output_text = "unwanted, running"         return input_text, ...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...tTokenizer from transformers.testing_utils import require_torch, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...        batch = tokenizer(src_text, padding=True, return_tensors="pt")         self.assertIsInstance(batch, BatchE...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `src_text`

Occurrences: 2

Context: ...ed("microsoft/prophetnet-large-uncased")          src_text = ["A long paragraph for summarization.", "Anothe...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `strip_accents`

Occurrences: 4

Context: ...   tokenizer = BasicTokenizer(do_lower_case=True, strip_accents=False)          self.assertListEqual(            ...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_basic_tokenizer_lower`

Occurrences: 1

Context: ...8zz"), ["ah", "\u535a", "\u63a8", "zz"])      def test_basic_tokenizer_lower(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_basic_tokenizer_lower_strip_accents_default`

Occurrences: 1

Context: ...nizer.tokenize("H\u00e9llo"), ["hello"])      def test_basic_tokenizer_lower_strip_accents_default(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_basic_tokenizer_lower_strip_accents_false`

Occurrences: 1

Context: ...nizer.tokenize("H\u00e9llo"), ["hello"])      def test_basic_tokenizer_lower_strip_accents_false(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_basic_tokenizer_lower_strip_accents_true`

Occurrences: 1

Context: ....tokenize("H\u00e9llo"), ["h\u00e9llo"])      def test_basic_tokenizer_lower_strip_accents_true(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_basic_tokenizer_no_lower`

Occurrences: 1

Context: ...nizer.tokenize("H\u00e9llo"), ["hello"])      def test_basic_tokenizer_no_lower(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_basic_tokenizer_no_lower_strip_accents_false`

Occurrences: 1

Context: ..."!", "how", "Are", "yoU", "?"]         )      def test_basic_tokenizer_no_lower_strip_accents_false(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_basic_tokenizer_no_lower_strip_accents_true`

Occurrences: 1

Context: ..."!", "how", "Are", "yoU", "?"]         )      def test_basic_tokenizer_no_lower_strip_accents_true(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_basic_tokenizer_respects_never_split_tokens`

Occurrences: 1

Context: ..."!", "how", "Are", "yoU", "?"]         )      def test_basic_tokenizer_respects_never_split_tokens(self):         tokenizer = BasicTokenizer(do_lowe...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_chinese`

Occurrences: 1

Context: ...s_to_ids(tokens), [9, 6, 7, 12, 10, 11])      def test_chinese(self):         tokenizer = BasicTokenizer()      ...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_is_control`

Occurrences: 1

Context: ...   self.assertFalse(_is_whitespace("-"))      def test_is_control(self):         self.assertTrue(_is_control("\u000...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_is_punctuation`

Occurrences: 1

Context: ...     self.assertFalse(_is_control("\r"))      def test_is_punctuation(self):         self.assertTrue(_is_punctuation("-...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_is_whitespace`

Occurrences: 1

Context: ...qual((2, 9), batch.attention_mask.shape)      def test_is_whitespace(self):         self.assertTrue(_is_whitespace(" "...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_prepare_batch`

Occurrences: 1

Context: ...]", "runn", "##ing"])      @require_torch     def test_prepare_batch(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...ed"     tokenizer_class = ProphetNetTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...ertFalse(_is_punctuation(" "))      @slow     def test_sequence_builders(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...testing_utils import require_torch, slow  from ...test_tokenization_common import TokenizerTesterMixin   class ProphetNetTok...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `test_wordpiece_tokenizer`

Occurrences: 1

Context: ...", "Are", "yoU", "?", "[UNK]"]         )      def test_wordpiece_tokenizer(self):         vocab_tokens = ["[UNK]", "[CLS]", ...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ILES_NAMES, ProphetNetTokenizer from transformers.testing_utils import require_torch, slow  from ...test_tokeniza...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `tokenization_bert`

Occurrences: 1

Context: ...mport BatchEncoding from transformers.models.bert.tokenization_bert import (     BasicTokenizer,     WordpieceTokeniz...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `tokenization_prophetnet`

Occurrences: 1

Context: ...whitespace, ) from transformers.models.prophetnet.tokenization_prophetnet import VOCAB_FILES_NAMES, ProphetNetTokenizer fro...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `tokenizer_class`

Occurrences: 4

Context: ...ned_id = "microsoft/prophetnet-large-uncased"     tokenizer_class = ProphetNetTokenizer     test_rust_tokenizer = F...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...er the License.   import os import unittest  from transformers import BatchEncoding from transformers.models.ber...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `transformers.models.bert.tokenization_bert`

Occurrences: 1

Context: ...test  from transformers import BatchEncoding from transformers.models.bert.tokenization_bert import (     BasicTokenizer,     WordpieceTokeniz...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `transformers.models.prophetnet.tokenization_prophetnet`

Occurrences: 1

Context: ...,     _is_punctuation,     _is_whitespace, ) from transformers.models.prophetnet.tokenization_prophetnet import VOCAB_FILES_NAMES, ProphetNetTokenizer fro...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mport VOCAB_FILES_NAMES, ProphetNetTokenizer from transformers.testing_utils import require_torch, slow  from ...test_tokeniza...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...limitations under the License.   import os import unittest  from transformers import BatchEncoding from tran...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...      tokenizer = WordpieceTokenizer(vocab=vocab, unk_token="[UNK]")          self.assertListEqual(tokenizer....

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...low",             "lowest",         ]         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `vocab_tokens`

Occurrences: 4

Context: ...Class(cls):         super().setUpClass()          vocab_tokens = [             "[UNK]",             "[CLS]",    ...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_tokenization_prophetnet.py_docs.md)

