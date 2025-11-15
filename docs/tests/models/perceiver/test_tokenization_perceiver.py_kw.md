# Keywords: test_tokenization_perceiver.py

**File**: `tests/models/perceiver/test_tokenization_perceiver.py`
**Keywords extracted**: 90

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ... import cached_property  from transformers import AddedToken, BatchEncoding, PerceiverTokenizer  from ...test_...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...ed_property  from transformers import AddedToken, BatchEncoding, PerceiverTokenizer  from ...test_tokenization_co...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `PerceiverTokenizationTest`

Occurrences: 1

Context: ...zation_common import TokenizerTesterMixin   class PerceiverTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `PerceiverTokenizer`

Occurrences: 5

Context: ...om transformers import AddedToken, BatchEncoding, PerceiverTokenizer  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...tils in tokenizer_list:             with tempfile.TemporaryDirectory() as tmp_dir:                 tokenizer_utils.sav...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...erTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "deepmind/language-per...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...okenizer  from ...test_tokenization_common import TokenizerTesterMixin   class PerceiverTokenizationTest(TokenizerTester...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `UnicodeDecodeError`

Occurrences: 1

Context: ..._up_tokenization_spaces=False)             except UnicodeDecodeError:                 pass             toks.append((i,...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `a_new_additional_special_token`

Occurrences: 4

Context: ...ed_tokens = added_tokens_extra_ids + [AddedToken("a_new_additional_special_token", lstrip=True)]                 tokenizer = token...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `add_special_tokens`

Occurrences: 7

Context: ...filter(lambda t: [t[0]] == tokenizer.encode(t[1], add_special_tokens=False), toks))         if max_length is not None ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ... UNwant\u00e9d,running"                 tokenizer.add_tokens(["bim", "bambam"])                 additional_spe...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `added_tokens_extra_ids`

Occurrences: 4

Context: ...er_config = json.load(json_file)                  added_tokens_extra_ids = [f"<extra_id_{i}>" for i in range(125)]        ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `additional_special_tokens`

Occurrences: 15

Context: ...zer.add_tokens(["bim", "bambam"])                 additional_special_tokens = tokenizer.additional_special_tokens            ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `after_tokenizer`

Occurrences: 6

Context: ...izer.save_pretrained(tmpdirname)                  after_tokenizer = tokenizer.__class__.from_pretrained(tmpdirname)...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `after_tokens`

Occurrences: 4

Context: ...ass__.from_pretrained(tmpdirname)                 after_tokens = after_tokenizer.encode(sample_text, add_special...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `an_additional_special_token`

Occurrences: 5

Context: ...= added_tokens_extra_ids + [                     "an_additional_special_token"                 ]                 tokenizer_conf...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...ds.shape)         self.assertEqual((2, 38), batch.attention_mask.shape)      def test_empty_target_text(self):    ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `before_tokens`

Occurrences: 4

Context: ...ery happy, UNwant\u00e9d,running"                 before_tokens = tokenizer.encode(sample_text, add_special_token...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import AddedToken, BatchEncodi...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ... try:                 tok = tokenizer.decode([i], clean_up_tokenization_spaces=False)             except UnicodeDecodeError:    ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...                 tokenizer_without_change_in_init.convert_ids_to_tokens(                         tokenizer_without_change...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...                 tokenizer_without_change_in_init.convert_tokens_to_ids(["an_additional_special_token"])                 ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ... "t", "[SEP]"]                 string = tokenizer.convert_tokens_to_string(tokens)                  self.assertIsInstance(st...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...oder_input_ids", batch)         self.assertNotIn("decoder_attention_mask", batch)      def test_max_length_integration(sel...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `decoder_input_ids`

Occurrences: 2

Context: ...         # check if input_ids are returned and no decoder_input_ids         self.assertIn("input_ids", batch)        ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...      tokenizers = self.get_tokenizers(fast=True, do_lower_case=True)         for tokenizer in tokenizers:       ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `encoded_ids`

Occurrences: 6

Context: ...€."         encoded = tokenizer(src_text)         encoded_ids = [4, 91, 116, 111, 105, 117, 106, 107, 38, 232, ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `expected_src_tokens`

Occurrences: 2

Context: ..., "Another paragraph for summarization."]         expected_src_tokens = [4, 71, 38, 114, 117, 116, 109, 38, 118, 103, 1...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `extra_id_`

Occurrences: 1

Context: ...le)                  added_tokens_extra_ids = [f"<extra_id_{i}>" for i in range(125)]                  specia...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `extra_ids`

Occurrences: 2

Context: ... There is a conflict between the default value of extra_ids and adding a new special token through additional...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...okenizer(self):         return PerceiverTokenizer.from_pretrained("deepmind/language-perceiver")      @classmethod ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "deepmind/language-perceiver"     tokenizer_cla...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `functools`

Occurrences: 1

Context: ...mport shutil import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `get_clean_sequence`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_clean_sequence(self, tokenizer, with_prefix_space=False, max_len...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 1

Context: ...izer_list.append((self.rust_tokenizer_class, self.get_rust_tokenizer()))          for tokenizer_class, tokenizer_utils...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `get_tokenizer`

Occurrences: 2

Context: ...nd/language-perceiver")      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs) -> Perceiver...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `get_tokenizers`

Occurrences: 4

Context: ...are sure the test works         tokenizers = self.get_tokenizers()         for tokenizer in tokenizers:           ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...36, 178, 52, 5]         self.assertEqual(encoded["input_ids"], encoded_ids)          # decoding         decod...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `json`

Occurrences: 11

Context: ...ions and # limitations under the License.  import json import os import re import shutil import tempfile...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `json_file`

Occurrences: 4

Context: ... "special_tokens_map.json"), encoding="utf-8") as json_file:                     special_tokens_map = json.lo...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `max_len`

Occurrences: 1

Context: ...d_load_tokenizer(self):         # safety check on max_len default value so we are sure the test works      ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `max_length`

Occurrences: 6

Context: ...equence(self, tokenizer, with_prefix_space=False, max_length=20, min_length=5) -> tuple[str, list]:         # ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `min_length`

Occurrences: 4

Context: ...okenizer, with_prefix_space=False, max_length=20, min_length=5) -> tuple[str, list]:         # XXX The default...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `model_max_length`

Occurrences: 5

Context: ..."):                 self.assertNotEqual(tokenizer.model_max_length, 42)          # Now let's start the test         ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `new_added_tokens`

Occurrences: 2

Context: ...ial_tokens in the from_pretrained                 new_added_tokens = added_tokens_extra_ids + [AddedToken("a_new_add...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `new_additional_special_token`

Occurrences: 2

Context: ...                additional_special_tokens.append("new_additional_special_token")                 tokenizer.add_special_tokens(  ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ...            output_txt = " " + output_txt         output_ids = tokenizer.encode(output_txt, add_special_tokens...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `output_txt`

Occurrences: 7

Context: ... t in toks]          # Ensure consistency         output_txt = tokenizer.decode(toks_ids, clean_up_tokenizatio...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `perceiver_tokenizer`

Occurrences: 6

Context: ...ned(cls.tmpdirname)      @cached_property     def perceiver_tokenizer(self):         return PerceiverTokenizer.from_pre...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...er")      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs) -> PerceiverTokenizer:         pr...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `replace_additional_special_tokens`

Occurrences: 1

Context: ...onal_special_tokens": additional_special_tokens}, replace_additional_special_tokens=False                 )                 before_to...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        batch = tokenizer(src_text, padding=True, return_tensors="pt")         self.assertIsInstance(batch, BatchE...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...okenizer:             tokenizer_list.append((self.rust_tokenizer_class, self.get_rust_tokenizer()))          for tokeniz...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `sample_text`

Occurrences: 6

Context: ... tmpdirname = tempfile.mkdtemp()                  sample_text = " He is very happy, UNwant\u00e9d,running"     ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `save_and_load_tokenizer`

Occurrences: 1

Context: ...["input_ids"].shape[1])      # cannot use default save_and_load_tokenizer test method because tokenizer has no vocab     de...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...okenizer = PerceiverTokenizer()         tokenizer.save_pretrained(cls.tmpdirname)      @cached_property     def per...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()         tokeni...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `shutil`

Occurrences: 3

Context: ... License.  import json import os import re import shutil import tempfile import unittest from functools im...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `special_tokens_map`

Occurrences: 6

Context: ...                 with open(os.path.join(tmp_dir, "special_tokens_map.json"), encoding="utf-8") as json_file:          ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `src_text`

Occurrences: 6

Context: ...     tokenizer = self.perceiver_tokenizer         src_text = "Unicode €."         encoded = tokenizer(src_te...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...ort json import os import re import shutil import tempfile import unittest from functools import cached_prop...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `test_conversion_reversible`

Occurrences: 1

Context: ...ttest.skip(reason="vocab does not exist")     def test_conversion_reversible(self):         pass      def test_convert_tokens_...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `test_convert_tokens_to_string_format`

Occurrences: 1

Context: ...onversion_reversible(self):         pass      def test_convert_tokens_to_string_format(self):         # The default common tokenizer tes...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `test_decode_invalid_byte_id`

Occurrences: 1

Context: ...                    ),                 )      def test_decode_invalid_byte_id(self):         tokenizer = self.perceiver_tokeniz...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `test_empty_target_text`

Occurrences: 1

Context: ...ual((2, 38), batch.attention_mask.shape)      def test_empty_target_text(self):         tokenizer = self.perceiver_tokeniz...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...son="tokenizer does not have vocabulary")     def test_get_vocab(self):         pass      @unittest.skip(reason="i...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `test_max_length_integration`

Occurrences: 1

Context: ...rtNotIn("decoder_attention_mask", batch)      def test_max_length_integration(self):         tokenizer = self.perceiver_tokeniz...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `test_multibytes_char`

Occurrences: 1

Context: ...e)         return output_txt, output_ids      def test_multibytes_char(self):         tokenizer = self.perceiver_tokeniz...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `test_prepare_batch_integration`

Occurrences: 1

Context: ...de("e è é ê ë")), "[CLS]e è é ê ë[SEP]")      def test_prepare_batch_integration(self):         tokenizer = self.perceiver_tokeniz...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...p(reason="inputs cannot be pretokenized")     def test_pretokenized_inputs(self):         # inputs cannot be pretokenized si...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 2

Context: ...ver"     tokenizer_class = PerceiverTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `test_save_and_load_tokenizer`

Occurrences: 1

Context: ...est method because tokenizer has no vocab     def test_save_and_load_tokenizer(self):         # safety check on max_len default ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...elf):         tokenizer_list = []         if self.test_slow_tokenizer:             tokenizer_list.append((self.tokenize...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `test_special_tokens_initialization_with_non_empty_additional_special_tokens`

Occurrences: 1

Context: ...list of the arg additional_special_tokens     def test_special_tokens_initialization_with_non_empty_additional_special_tokens(self):         tokenizer_list = []         if sel...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...Token, BatchEncoding, PerceiverTokenizer  from ...test_tokenization_common import TokenizerTesterMixin   class PerceiverToke...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...       ]         targets = tokenizer(             text_target=tgt_text, max_length=32, padding="max_length", tr...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `tgt_text`

Occurrences: 2

Context: ...     tokenizer = self.perceiver_tokenizer         tgt_text = [             "Summary of the text.",          ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `tmp_dir`

Occurrences: 8

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 tokenizer_utils.save_pretrained(...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `tokenizer_class`

Occurrences: 6

Context: ...pretrained_id = "deepmind/language-perceiver"     tokenizer_class = PerceiverTokenizer     test_rust_tokenizer = Fa...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `tokenizer_config`

Occurrences: 6

Context: ...                 with open(os.path.join(tmp_dir, "tokenizer_config.json"), encoding="utf-8") as json_file:          ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `tokenizer_list`

Occurrences: 4

Context: ...on_empty_additional_special_tokens(self):         tokenizer_list = []         if self.test_slow_tokenizer:        ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `tokenizer_utils`

Occurrences: 2

Context: ..._rust_tokenizer()))          for tokenizer_class, tokenizer_utils in tokenizer_list:             with tempfile.Temp...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `tokenizer_without_change_in_init`

Occurrences: 4

Context: ...# "special_tokens_map.json" files                 tokenizer_without_change_in_init = tokenizer_class.from_pretrained(               ...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `toks_ids`

Occurrences: 5

Context: ...        # toks_str = [t[1] for t in toks]         toks_ids = [t[0] for t in toks]          # Ensure consiste...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `toks_str`

Occurrences: 1

Context: ...gth:                 toks = toks + toks         # toks_str = [t[1] for t in toks]         toks_ids = [t[0] f...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ttest from functools import cached_property  from transformers import AddedToken, BatchEncoding, PerceiverTokeni...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...os import re import shutil import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_tokenization_perceiver.py_docs.md)

### `with_prefix_space`

Occurrences: 2

Context: ...rgs)      def get_clean_sequence(self, tokenizer, with_prefix_space=False, max_length=20, min_length=5) -> tuple[str,...

[View in documentation](test_tokenization_perceiver.py_docs.md)

