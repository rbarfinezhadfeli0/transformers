# Keywords: test_tokenization_canine.py

**File**: `tests/models/canine/test_tokenization_canine.py`
**Keywords extracted**: 117

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ...torch from transformers.tokenization_utils import AddedToken  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_canine.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ... import cached_property  from transformers import BatchEncoding, CanineTokenizer from transformers.testing_utils ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `CanineModel`

Occurrences: 2

Context: ...e(self):         pass      @unittest.skip(reason="CanineModel does not support the get_input_embeddings nor the...

[View in documentation](test_tokenization_canine.py_docs.md)

### `CanineTokenizationTest`

Occurrences: 1

Context: ...zation_common import TokenizerTesterMixin   class CanineTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_canine.py_docs.md)

### `CanineTokenizer`

Occurrences: 9

Context: ...property  from transformers import BatchEncoding, CanineTokenizer from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_canine.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2021 Google AI and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_tokenization_canine.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...ns": [new_token]})                  with tempfile.TemporaryDirectory() as tmp_dir_name:                     tokenizer....

[View in documentation](test_tokenization_canine.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...neTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "nielsr/canine-s"     ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...dedToken  from ...test_tokenization_common import TokenizerTesterMixin   class CanineTokenizationTest(TokenizerTesterMix...

[View in documentation](test_tokenization_canine.py_docs.md)

### `add_special_tokens`

Occurrences: 13

Context: ...    before_tokens = tokenizer.encode(sample_text, add_special_tokens=False)                 tokenizer.save_pretrained(...

[View in documentation](test_tokenization_canine.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...L_TOKEN_2 = chr(0xE006)                 tokenizer.add_tokens([SPECIAL_TOKEN_1], special_tokens=True)          ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `additional_special_token`

Occurrences: 2

Context: ...     additional_special_token_id = 0xE006         additional_special_token = chr(additional_special_token_id)         setatt...

[View in documentation](test_tokenization_canine.py_docs.md)

### `additional_special_token_id`

Occurrences: 4

Context: ...r, "additional_special_tokens_ids"), [])          additional_special_token_id = 0xE006         additional_special_token = chr(a...

[View in documentation](test_tokenization_canine.py_docs.md)

### `additional_special_tokens`

Occurrences: 17

Context: ...ry happy, UNwant\u00e9d,running"                  additional_special_tokens = tokenizer.additional_special_tokens            ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `additional_special_tokens_ids`

Occurrences: 4

Context: ..._id_to_test_setters)          setattr(tokenizer, "additional_special_tokens_ids", [])         self.assertListEqual(getattr(tokeni...

[View in documentation](test_tokenization_canine.py_docs.md)

### `after_tokenizer`

Occurrences: 6

Context: ...izer.save_pretrained(tmpdirname)                  after_tokenizer = tokenizer.__class__.from_pretrained(tmpdirname)...

[View in documentation](test_tokenization_canine.py_docs.md)

### `after_tokens`

Occurrences: 4

Context: ...ass__.from_pretrained(tmpdirname)                 after_tokens = after_tokenizer.encode(sample_text, add_special...

[View in documentation](test_tokenization_canine.py_docs.md)

### `an_additional_special_token`

Occurrences: 1

Context: ..._special_tokens)                 # self.assertIn("an_additional_special_token",tokenizer_without_change_in_init.get_vocab()) # ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...ds.shape)         self.assertEqual((2, 39), batch.attention_mask.shape)      @require_torch     def test_encoding_...

[View in documentation](test_tokenization_canine.py_docs.md)

### `attributes_list`

Occurrences: 2

Context: ...{tokenizer.__class__.__name__}"):                 attributes_list = [                     "bos_token",             ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `before_tokens`

Occurrences: 4

Context: ...ery happy, UNwant\u00e9d,running"                 before_tokens = tokenizer.encode(sample_text, add_special_token...

[View in documentation](test_tokenization_canine.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...         attributes_list = [                     "bos_token",                     "eos_token",               ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import BatchEncoding, CanineTo...

[View in documentation](test_tokenization_canine.py_docs.md)

### `canine_tokenizer`

Occurrences: 4

Context: ...ned(cls.tmpdirname)      @cached_property     def canine_tokenizer(self):         return CanineTokenizer.from_pretra...

[View in documentation](test_tokenization_canine.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...t = tokenizer.decode(ids + encoded_special_token, clean_up_tokenization_spaces=False)                 encoded = tokenizer.encode...

[View in documentation](test_tokenization_canine.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...)                  tokenizer.add_special_tokens({"cls_token": special_token})                 encoded_special...

[View in documentation](test_tokenization_canine.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...                 tokenizer_without_change_in_init.convert_ids_to_tokens(                         tokenizer_without_change...

[View in documentation](test_tokenization_canine.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...                 tokenizer_without_change_in_init.convert_tokens_to_ids([new_token_1])                     ),            ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `do_lower_case`

Occurrences: 6

Context: ...s(self):         tokenizers = self.get_tokenizers(do_lower_case=False)         for tokenizer in tokenizers:      ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `encoded_special_token`

Occurrences: 3

Context: ...ens({"cls_token": special_token})                 encoded_special_token = tokenizer.encode(special_token, add_special_tok...

[View in documentation](test_tokenization_canine.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...                "bos_token",                     "eos_token",                     "unk_token",               ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `expected_src_tokens`

Occurrences: 2

Context: ... "You never know what you're gonna get."]         expected_src_tokens = [57344, 76, 105, 102, 101, 32, 105, 115, 32, 10...

[View in documentation](test_tokenization_canine.py_docs.md)

### `extra_ids`

Occurrences: 2

Context: ...n_init = tokenizer_class.from_pretrained(tmp_dir, extra_ids=0)                 self.assertIn(new_token_1, tok...

[View in documentation](test_tokenization_canine.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...e_tokenizer(self):         return CanineTokenizer.from_pretrained("google/canine-s")      @classmethod     def get_...

[View in documentation](test_tokenization_canine.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "nielsr/canine-s"     tokenizer_class = CanineT...

[View in documentation](test_tokenization_canine.py_docs.md)

### `functools`

Occurrences: 1

Context: ...mport shutil import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `get_clean_sequence`

Occurrences: 1

Context: ...name__}"):                 input_text, ids = self.get_clean_sequence(tokenizer)                  # a special token for...

[View in documentation](test_tokenization_canine.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...est.skip(reason="CanineModel does not support the get_input_embeddings nor the get_vocab method")     def test_np_encode...

[View in documentation](test_tokenization_canine.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 1

Context: ...izer_list.append((self.rust_tokenizer_class, self.get_rust_tokenizer()))          for tokenizer_class, tokenizer_utils...

[View in documentation](test_tokenization_canine.py_docs.md)

### `get_tokenizer`

Occurrences: 2

Context: ...ined("google/canine-s")      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs) -> CanineTok...

[View in documentation](test_tokenization_canine.py_docs.md)

### `get_tokenizers`

Occurrences: 8

Context: ...are sure the test works         tokenizers = self.get_tokenizers()         for tokenizer in tokenizers:           ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...l_special_token",tokenizer_without_change_in_init.get_vocab()) # ByT5Tokenization no vocab                 se...

[View in documentation](test_tokenization_canine.py_docs.md)

### `input_encoded`

Occurrences: 2

Context: ...(text, add_special_tokens=False)                  input_encoded = tokenizer.encode(input_text, add_special_tokens...

[View in documentation](test_tokenization_canine.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...atch, BatchEncoding)          result = list(batch.input_ids.numpy()[0])          self.assertListEqual(expecte...

[View in documentation](test_tokenization_canine.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...{tokenizer.__class__.__name__}"):                 input_text, ids = self.get_clean_sequence(tokenizer)        ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `json`

Occurrences: 11

Context: ...ions and # limitations under the License.  import json import os import shutil import tempfile import un...

[View in documentation](test_tokenization_canine.py_docs.md)

### `json_file`

Occurrences: 4

Context: ... "special_tokens_map.json"), encoding="utf-8") as json_file:                     special_tokens_map = json.lo...

[View in documentation](test_tokenization_canine.py_docs.md)

### `mask_token`

Occurrences: 1

Context: ...                "cls_token",                     "mask_token",                 ]          token_to_test_setter...

[View in documentation](test_tokenization_canine.py_docs.md)

### `max_len`

Occurrences: 1

Context: ...d_load_tokenizer(self):         # safety check on max_len default value so we are sure the test works      ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...ts = tokenizer(             text_target=tgt_text, max_length=32, padding="max_length", truncation=True, return...

[View in documentation](test_tokenization_canine.py_docs.md)

### `model_max_length`

Occurrences: 5

Context: ..."):                 self.assertNotEqual(tokenizer.model_max_length, 42)          # Now let's start the test         ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `new_added_tokens`

Occurrences: 2

Context: ...ial_tokens in the from_pretrained                 new_added_tokens = [AddedToken(new_token_2, lstrip=True)]         ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `new_additional_special_token`

Occurrences: 3

Context: ...cial token for Canine as follows:                 new_additional_special_token = chr(0xE007)                 additional_special_...

[View in documentation](test_tokenization_canine.py_docs.md)

### `new_token`

Occurrences: 4

Context: ...               NEW_TOKEN = 0xE006                 new_token = chr(NEW_TOKEN)                  new_token = Add...

[View in documentation](test_tokenization_canine.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...                "sep_token",                     "pad_token",                     "cls_token",               ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...-s")      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs) -> CanineTokenizer:         pretr...

[View in documentation](test_tokenization_canine.py_docs.md)

### `replace_additional_special_tokens`

Occurrences: 1

Context: ...onal_special_tokens": additional_special_tokens}, replace_additional_special_tokens=False                 )                 before_to...

[View in documentation](test_tokenization_canine.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...eTokenizer from transformers.testing_utils import require_tokenizers, require_torch from transformers.tokenization_uti...

[View in documentation](test_tokenization_canine.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...sformers.testing_utils import require_tokenizers, require_torch from transformers.tokenization_utils import Added...

[View in documentation](test_tokenization_canine.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        batch = tokenizer(src_text, padding=True, return_tensors="pt")         self.assertIsInstance(batch, BatchE...

[View in documentation](test_tokenization_canine.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...okenizer:             tokenizer_list.append((self.rust_tokenizer_class, self.get_rust_tokenizer()))          for tokeniz...

[View in documentation](test_tokenization_canine.py_docs.md)

### `sample_text`

Occurrences: 6

Context: ... tmpdirname = tempfile.mkdtemp()                  sample_text = " He is very happy, UNwant\u00e9d,running"     ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `save_and_load_tokenizer`

Occurrences: 1

Context: ...["input_ids"].shape[1])      # cannot use default save_and_load_tokenizer test method because tokenizer has no vocab     de...

[View in documentation](test_tokenization_canine.py_docs.md)

### `save_pretrained`

Occurrences: 5

Context: ...  tokenizer = CanineTokenizer()         tokenizer.save_pretrained(cls.tmpdirname)      @cached_property     def can...

[View in documentation](test_tokenization_canine.py_docs.md)

### `sep_token`

Occurrences: 1

Context: ...                "unk_token",                     "sep_token",                     "pad_token",               ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()         tokeni...

[View in documentation](test_tokenization_canine.py_docs.md)

### `shutil`

Occurrences: 3

Context: ... under the License.  import json import os import shutil import tempfile import unittest from functools im...

[View in documentation](test_tokenization_canine.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...              decoded = tokenizer.decode(encoded, skip_special_tokens=True)                 self.assertTrue(special_tok...

[View in documentation](test_tokenization_canine.py_docs.md)

### `space_between_special_tokens`

Occurrences: 2

Context: ...    input = "hello world"                 if self.space_between_special_tokens:                     output = "[CLS] hello world ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 1

Context: ...              decoded = tokenizer.decode(encoded, spaces_between_special_tokens=self.space_between_special_tokens)               ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `special_token`

Occurrences: 5

Context: ...           SPECIAL_TOKEN = 0xE005                 special_token = chr(SPECIAL_TOKEN)                  tokenizer.a...

[View in documentation](test_tokenization_canine.py_docs.md)

### `special_token_id`

Occurrences: 2

Context: ...t_text, add_special_tokens=False)                 special_token_id = tokenizer.encode(special_token, add_special_tok...

[View in documentation](test_tokenization_canine.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...          tokenizer.add_tokens([SPECIAL_TOKEN_1], special_tokens=True)                 tokenizer.add_special_token...

[View in documentation](test_tokenization_canine.py_docs.md)

### `special_tokens_map`

Occurrences: 6

Context: ...                 with open(os.path.join(tmp_dir, "special_tokens_map.json"), encoding="utf-8") as json_file:          ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `src_text`

Occurrences: 4

Context: ...        tokenizer = self.canine_tokenizer         src_text = ["Life is like a box of chocolates.", "You neve...

[View in documentation](test_tokenization_canine.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ...ense.  import json import os import shutil import tempfile import unittest from functools import cached_prop...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_add_special_tokens`

Occurrences: 1

Context: ...               shutil.rmtree(tmpdirname)      def test_add_special_tokens(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_add_tokens_tokenizer`

Occurrences: 1

Context: ...amely all possible unicode code points)")     def test_add_tokens_tokenizer(self):         pass      # CanineTokenizer does n...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_added_token_serializable`

Occurrences: 1

Context: ...SPECIAL_TOKEN_2)      @require_tokenizers     def test_added_token_serializable(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_added_tokens_do_lower_case`

Occurrences: 1

Context: ...r does not support do_lower_case = True")     def test_added_tokens_do_lower_case(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_conversion_reversible`

Occurrences: 1

Context: ...anineTokenizer does not have vocabulary")     def test_conversion_reversible(self):         pass ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_encode_decode_with_spaces`

Occurrences: 1

Context: ...               )      @require_tokenizers     def test_encode_decode_with_spaces(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_encoding_keys`

Occurrences: 1

Context: ...attention_mask.shape)      @require_torch     def test_encoding_keys(self):         tokenizer = self.canine_tokenizer ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...anineTokenizer does not have vocabulary")     def test_get_vocab(self):         pass      @unittest.skip(reason="i...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_max_length_integration`

Occurrences: 1

Context: ...ken_type_ids", batch)      @require_torch     def test_max_length_integration(self):         tokenizer = self.canine_tokenizer ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_np_encode_plus_sent_to_model`

Occurrences: 1

Context: ...put_embeddings nor the get_vocab method")     def test_np_encode_plus_sent_to_model(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_prepare_batch_integration`

Occurrences: 1

Context: ...     return tokenizer      @require_torch     def test_prepare_batch_integration(self):         tokenizer = self.canine_tokenizer ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ... since ids depend on whole input string")     def test_pretokenized_inputs(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 2

Context: ...nine-s"     tokenizer_class = CanineTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_save_and_load_tokenizer`

Occurrences: 1

Context: ...est method because tokenizer has no vocab     def test_save_and_load_tokenizer(self):         # safety check on max_len default ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...elf):         tokenizer_list = []         if self.test_slow_tokenizer:             tokenizer_list.append((self.tokenize...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_special_tokens_initialization_with_non_empty_additional_special_tokens`

Occurrences: 1

Context: ... tokenizer.from_pretrained(tmp_dir_name)      def test_special_tokens_initialization_with_non_empty_additional_special_tokens(self):         tokenizer_list = []         if sel...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ers.tokenization_utils import AddedToken  from ...test_tokenization_common import TokenizerTesterMixin   class CanineTokeniz...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_tokenize_special_tokens`

Occurrences: 1

Context: ...assertTrue(special_token not in decoded)      def test_tokenize_special_tokens(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_tokenizers_common_ids_setters`

Occurrences: 2

Context: ...tput, output.lower()])      # cannot use default `test_tokenizers_common_ids_setters` method because tokenizer has no vocab     def te...

[View in documentation](test_tokenization_canine.py_docs.md)

### `test_torch_encode_plus_sent_to_model`

Occurrences: 1

Context: ...put_embeddings nor the get_vocab method")     def test_torch_encode_plus_sent_to_model(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_tokenization_canine.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... BatchEncoding, CanineTokenizer from transformers.testing_utils import require_tokenizers, require_torch from tra...

[View in documentation](test_tokenization_canine.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...       ]         targets = tokenizer(             text_target=tgt_text, max_length=32, padding="max_length", tr...

[View in documentation](test_tokenization_canine.py_docs.md)

### `tgt_text`

Occurrences: 2

Context: ...        tokenizer = self.canine_tokenizer         tgt_text = [             "What's the weater?",            ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `tmp_dir`

Occurrences: 8

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 tokenizer_utils.save_pretrained(...

[View in documentation](test_tokenization_canine.py_docs.md)

### `tmp_dir_name`

Occurrences: 3

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir_name:                     tokenizer.save_pretrained(tm...

[View in documentation](test_tokenization_canine.py_docs.md)

### `token_id_to_test_setters`

Occurrences: 3

Context: ...   ]          token_to_test_setters = "a"         token_id_to_test_setters = ord(token_to_test_setters)          for attr in...

[View in documentation](test_tokenization_canine.py_docs.md)

### `token_to_test_setters`

Occurrences: 3

Context: ...         "mask_token",                 ]          token_to_test_setters = "a"         token_id_to_test_setters = ord(toke...

[View in documentation](test_tokenization_canine.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...         # check if input_ids, attention_mask and token_type_ids are returned         self.assertIn("input_ids", b...

[View in documentation](test_tokenization_canine.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...quire_tokenizers, require_torch from transformers.tokenization_utils import AddedToken  from ...test_tokenization_comm...

[View in documentation](test_tokenization_canine.py_docs.md)

### `tokenizer_class`

Occurrences: 6

Context: ...):     from_pretrained_id = "nielsr/canine-s"     tokenizer_class = CanineTokenizer     test_rust_tokenizer = False...

[View in documentation](test_tokenization_canine.py_docs.md)

### `tokenizer_config`

Occurrences: 6

Context: ...                 with open(os.path.join(tmp_dir, "tokenizer_config.json"), encoding="utf-8") as json_file:          ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `tokenizer_list`

Occurrences: 4

Context: ...on_empty_additional_special_tokens(self):         tokenizer_list = []         if self.test_slow_tokenizer:        ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `tokenizer_utils`

Occurrences: 2

Context: ..._rust_tokenizer()))          for tokenizer_class, tokenizer_utils in tokenizer_list:             with tempfile.Temp...

[View in documentation](test_tokenization_canine.py_docs.md)

### `tokenizer_without_change_in_init`

Occurrences: 5

Context: ...# "special_tokens_map.json" files                 tokenizer_without_change_in_init = tokenizer_class.from_pretrained(tmp_dir, extra_...

[View in documentation](test_tokenization_canine.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ttest from functools import cached_property  from transformers import BatchEncoding, CanineTokenizer from transf...

[View in documentation](test_tokenization_canine.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers import BatchEncoding, CanineTokenizer from transformers.testing_utils import require_tokenizers, require_torch from tra...

[View in documentation](test_tokenization_canine.py_docs.md)

### `transformers.tokenization_utils`

Occurrences: 1

Context: ...ils import require_tokenizers, require_torch from transformers.tokenization_utils import AddedToken  from ...test_tokenization_comm...

[View in documentation](test_tokenization_canine.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...on import os import shutil import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_tokenization_canine.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...                "eos_token",                     "unk_token",                     "sep_token",               ...

[View in documentation](test_tokenization_canine.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...     @unittest.skip(reason="tokenizer has a fixed vocab_size (namely all possible unicode code points)")     d...

[View in documentation](test_tokenization_canine.py_docs.md)

