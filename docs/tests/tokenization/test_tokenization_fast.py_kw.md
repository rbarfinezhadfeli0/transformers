# Keywords: test_tokenization_fast.py

**File**: `tests/tokenization/test_tokenization_fast.py`
**Keywords extracted**: 94

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 10

Context: ...empfile import unittest  from transformers import AutoTokenizer, LlamaTokenizerFast, PreTrainedTokenizerFast from...

[View in documentation](test_tokenization_fast.py_docs.md)

### `DeepSeek`

Occurrences: 1

Context: ... no slow fallback         model_id = "deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B"          with tempfile.Temp...

[View in documentation](test_tokenization_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2019 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_tokenization_fast.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 10

Context: ...unittest  from transformers import AutoTokenizer, LlamaTokenizerFast, PreTrainedTokenizerFast from transformers.testin...

[View in documentation](test_tokenization_fast.py_docs.md)

### `PreTrainedTokenizationFastTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class PreTrainedTokenizationFastTest(TokenizerTesterMixin, unittest.TestCase):     rus...

[View in documentation](test_tokenization_fast.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 15

Context: ...formers import AutoTokenizer, LlamaTokenizerFast, PreTrainedTokenizerFast from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_fast.py_docs.md)

### `ReduceMutableBorrowTests`

Occurrences: 1

Context: ...er["model"]["vocab"])   @require_tokenizers class ReduceMutableBorrowTests(unittest.TestCase):     def test_async_share_toke...

[View in documentation](test_tokenization_fast.py_docs.md)

### `SaulLu`

Occurrences: 1

Context: ...rdlevel"]         cls.bytelevel_bpe_model_name = "SaulLu/dummy-tokenizer-bytelevel-bpe"          # Inclusi...

[View in documentation](test_tokenization_fast.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...Seek-R1-Distill-Qwen-1.5B"          with tempfile.TemporaryDirectory() as temp_dir:             tokenizer = AutoTokeni...

[View in documentation](test_tokenization_fast.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...kenizationFastTest(TokenizerTesterMixin, unittest.TestCase):     rust_tokenizer_class = PreTrainedTokenizerF...

[View in documentation](test_tokenization_fast.py_docs.md)

### `ThreadPoolExecutor`

Occurrences: 1

Context: ...on action film."          with concurrent.futures.ThreadPoolExecutor() as executor:             futures = [executor.su...

[View in documentation](test_tokenization_fast.py_docs.md)

### `Tokenizer`

Occurrences: 2

Context: ...izers_model(self):         from tokenizers import Tokenizer          sentences = ["Hello, y'all!", "How are y...

[View in documentation](test_tokenization_fast.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...okenizers  from ..test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class PreTrainedTokenizatio...

[View in documentation](test_tokenization_fast.py_docs.md)

### `TokenizerVersioningTest`

Occurrences: 1

Context: ...er)}`",             )   @require_tokenizers class TokenizerVersioningTest(unittest.TestCase):     def test_local_versioning...

[View in documentation](test_tokenization_fast.py_docs.md)

### `WordLevel`

Occurrences: 3

Context: ...rs to test different types of models (Unigram and WordLevel for the moment)         cls.tokenizers_list = [(P...

[View in documentation](test_tokenization_fast.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ..., 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `bytelevel_bpe_model_name`

Occurrences: 2

Context: ...obot-test/dummy-tokenizer-wordlevel"]         cls.bytelevel_bpe_model_name = "SaulLu/dummy-tokenizer-bytelevel-bpe"         ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `concurrent.futures`

Occurrences: 2

Context: ...ions and # limitations under the License.  import concurrent.futures import json import os import shutil import tempfi...

[View in documentation](test_tokenization_fast.py_docs.md)

### `enable_padding`

Occurrences: 1

Context: ...base")         # Enable padding         tokenizer.enable_padding(pad_id=0, pad_token="<pad>", length=512, pad_to_m...

[View in documentation](test_tokenization_fast.py_docs.md)

### `enable_truncation`

Occurrences: 1

Context: ...1, 1, 1, 1, 1]]})  # fmt: skip          tokenizer.enable_truncation(8, stride=0, strategy="longest_first", direction=...

[View in documentation](test_tokenization_fast.py_docs.md)

### `encoding_ids`

Occurrences: 2

Context: ...xt_iterator, length=1000, vocab_size=50)          encoding_ids = new_tokenizer.encode("a🤗")         self.assertE...

[View in documentation](test_tokenization_fast.py_docs.md)

### `fast_from_saved`

Occurrences: 4

Context: ...ast_tokenizer.save_pretrained(tmpdirname)         fast_from_saved = PreTrainedTokenizerFast.from_pretrained(tmpdirn...

[View in documentation](test_tokenization_fast.py_docs.md)

### `fast_tokenizer`

Occurrences: 6

Context: ...ction": "right",             },         )         fast_tokenizer = PreTrainedTokenizerFast(tokenizer_object=tokeni...

[View in documentation](test_tokenization_fast.py_docs.md)

### `fast_tokenizer_files`

Occurrences: 2

Context: ...er_config.json             tokenizer.init_kwargs["fast_tokenizer_files"] = ["tokenizer.4.0.0.json"]             tokenize...

[View in documentation](test_tokenization_fast.py_docs.md)

### `fetch`

Occurrences: 2

Context: ...utor:             futures = [executor.submit(self.fetch, tokenizer, text) for i in range(10)]            ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `from_pretrained`

Occurrences: 17

Context: ...ths]          tokenizer = PreTrainedTokenizerFast.from_pretrained(model_paths[0])         tokenizer.save_pretrained...

[View in documentation](test_tokenization_fast.py_docs.md)

### `from_pretrained_vocab_key`

Occurrences: 1

Context: ...enizer = False     test_rust_tokenizer = True     from_pretrained_vocab_key = "tokenizer_file"      @classmethod     def setU...

[View in documentation](test_tokenization_fast.py_docs.md)

### `init_kwargs`

Occurrences: 7

Context: ..._token, "<pad>")             self.assertEqual(tok.init_kwargs["max_length"], 512)             self.assertEqual(...

[View in documentation](test_tokenization_fast.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...elf.assertEqual(tok(sentences, padding = True), {'input_ids': [[8774, 6, 3, 63, 31, 1748, 55, 1, 0, 0, 0, 0,0...

[View in documentation](test_tokenization_fast.py_docs.md)

### `json`

Occurrences: 13

Context: ...er the License.  import concurrent.futures import json import os import shutil import tempfile import un...

[View in documentation](test_tokenization_fast.py_docs.md)

### `json_tokenizer`

Occurrences: 11

Context: ...pretrained("google-bert/bert-base-cased")         json_tokenizer = json.loads(tokenizer._tokenizer.to_str())      ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `longest_first`

Occurrences: 4

Context: ...okenizer.enable_truncation(8, stride=0, strategy="longest_first", direction="right")         self.assertEqual(   ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...>")             self.assertEqual(tok.init_kwargs["max_length"], 512)             self.assertEqual(tok.init_kwa...

[View in documentation](test_tokenization_fast.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...izerFast` tokenizer with no slow fallback         model_id = "deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B"    ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `model_path`

Occurrences: 2

Context: ... cls.tokenizers_list = [(PreTrainedTokenizerFast, model_path, {}) for model_path in model_paths]          toke...

[View in documentation](test_tokenization_fast.py_docs.md)

### `model_paths`

Occurrences: 3

Context: ...)         cls.test_rust_tokenizer = True          model_paths = ["robot-test/dummy-tokenizer-fast", "robot-test...

[View in documentation](test_tokenization_fast.py_docs.md)

### `new_tokenizer`

Occurrences: 8

Context: ...ext_iterator = ("a" for _ in range(1000))         new_tokenizer = tokenizer.train_new_from_iterator(text_iterator...

[View in documentation](test_tokenization_fast.py_docs.md)

### `old_tokenizer`

Occurrences: 3

Context: ...nization_utils_base.__version__ = "3.0.0"         old_tokenizer = old_transformers.models.auto.AutoTokenizer.from...

[View in documentation](test_tokenization_fast.py_docs.md)

### `old_transformers`

Occurrences: 3

Context: ... module it's used.         import transformers as old_transformers          old_transformers.tokenization_utils_base...

[View in documentation](test_tokenization_fast.py_docs.md)

### `pad_id`

Occurrences: 2

Context: ...# Enable padding         tokenizer.enable_padding(pad_id=0, pad_token="<pad>", length=512, pad_to_multiple...

[View in documentation](test_tokenization_fast.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 3

Context: ..._padding(pad_id=0, pad_token="<pad>", length=512, pad_to_multiple_of=8)         self.assertEqual(             tokenize...

[View in documentation](test_tokenization_fast.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...adding         tokenizer.enable_padding(pad_id=0, pad_token="<pad>", length=512, pad_to_multiple_of=8)       ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ast_from_saved]:             self.assertEqual(tok.pad_token_id, 0)             self.assertEqual(tok.padding_side...

[View in documentation](test_tokenization_fast.py_docs.md)

### `pad_type_id`

Occurrences: 1

Context: ...           "pad_token": "<pad>",                 "pad_type_id": 0,                 "direction": "right",       ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...pad_token_id, 0)             self.assertEqual(tok.padding_side, "right")             self.assertEqual(tok.pad_to...

[View in documentation](test_tokenization_fast.py_docs.md)

### `pretrained_name`

Occurrences: 6

Context: ...ls: Unigram and WordLevel.         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_fast.py_docs.md)

### `pretrained_vocab_files_map`

Occurrences: 1

Context: ...t_rust_tokenizer = False  # because we don't have pretrained_vocab_files_map         super().setUpClass()         cls.test_rus...

[View in documentation](test_tokenization_fast.py_docs.md)

### `require_tokenizers`

Occurrences: 4

Context: ...enizerFast from transformers.testing_utils import require_tokenizers  from ..test_tokenization_common import Tokenizer...

[View in documentation](test_tokenization_fast.py_docs.md)

### `return_value`

Occurrences: 2

Context: ... tokenizer, text) for i in range(10)]             return_value = [future.result() for future in futures]        ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 4

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     rust_tokenizer_class = PreTrainedTokenizerFast     test_slow_tokenizer...

[View in documentation](test_tokenization_fast.py_docs.md)

### `save_pretrained`

Occurrences: 8

Context: ...from_pretrained(model_paths[0])         tokenizer.save_pretrained(cls.tmpdirname)      @unittest.skip(         "We ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._key = "tokenizer_file"      @classmethod     def setUpClass(cls):         cls.test_rust_tokenizer = False  # ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `shutil`

Occurrences: 4

Context: ...t concurrent.futures import json import os import shutil import tempfile import unittest  from transformer...

[View in documentation](test_tokenization_fast.py_docs.md)

### `temp_dir`

Occurrences: 4

Context: ...B"          with tempfile.TemporaryDirectory() as temp_dir:             tokenizer = AutoTokenizer.from_pretr...

[View in documentation](test_tokenization_fast.py_docs.md)

### `tempfile`

Occurrences: 7

Context: ...utures import json import os import shutil import tempfile import unittest  from transformers import AutoTok...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_added_tokens_serialization`

Occurrences: 1

Context: ...er that is not linked to any model"     )     def test_added_tokens_serialization(self):         pass      @unittest.skip(         ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_additional_special_tokens_serialization`

Occurrences: 1

Context: ...er that is not linked to any model"     )     def test_additional_special_tokens_serialization(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_async_share_tokenizer`

Occurrences: 1

Context: ...uceMutableBorrowTests(unittest.TestCase):     def test_async_share_tokenizer(self):         # See https://github.com/huggingfa...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_class_after_save_and_reload`

Occurrences: 1

Context: ...[1, 1, 1, 1, 1, 1, 1, 1]]})  # fmt: skip      def test_class_after_save_and_reload(self):         # Model contains a `LlamaTokenizer...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_encode_decode_with_spaces`

Occurrences: 1

Context: ...er that is not linked to any model"     )     def test_encode_decode_with_spaces(self):         pass      @unittest.skip(         ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_init_from_tokenizers_model`

Occurrences: 1

Context: ...l(encoding_ids, [64, 172, 253, 97, 245])      def test_init_from_tokenizers_model(self):         from tokenizers import Tokenizer  ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_local_versioning`

Occurrences: 1

Context: ...kenizerVersioningTest(unittest.TestCase):     def test_local_versioning(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_prepare_for_model`

Occurrences: 1

Context: ...kenizer that is not linked to any model")     def test_prepare_for_model(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_repo_versioning`

Occurrences: 1

Context: ...face", json_tokenizer["model"]["vocab"])      def test_repo_versioning(self):         # This repo has two tokenizer file...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...TokenizerFast     test_slow_tokenizer = False     test_rust_tokenizer = True     from_pretrained_vocab_key = "tokenizer...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_rust_tokenizer_signature`

Occurrences: 1

Context: ...'t have tokenizer_file in its signature")     def test_rust_tokenizer_signature(self):         pass      def test_training_new_to...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...ust_tokenizer_class = PreTrainedTokenizerFast     test_slow_tokenizer = False     test_rust_tokenizer = True     from_p...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...s.testing_utils import require_tokenizers  from ..test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_tokenizer_mismatch_warning`

Occurrences: 1

Context: ...er that is not linked to any model"     )     def test_tokenizer_mismatch_warning(self):         pass      @unittest.skip(         ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_training_new_tokenizer`

Occurrences: 2

Context: ..._tokenizer_signature(self):         pass      def test_training_new_tokenizer(self):         tmpdirname_orig = self.tmpdirname ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_training_new_tokenizer_with_bytelevel`

Occurrences: 1

Context: ...       self.tmpdirname = tmpdirname_orig      def test_training_new_tokenizer_with_bytelevel(self):         tokenizer = self.rust_tokenizer_cl...

[View in documentation](test_tokenization_fast.py_docs.md)

### `test_training_new_tokenizer_with_special_tokens_change`

Occurrences: 2

Context: ...       self.tmpdirname = tmpdirname_orig      def test_training_new_tokenizer_with_special_tokens_change(self):         tmpdirname_orig = self.tmpdirname ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...erFast, PreTrainedTokenizerFast from transformers.testing_utils import require_tokenizers  from ..test_tokenizati...

[View in documentation](test_tokenization_fast.py_docs.md)

### `text_iterator`

Occurrences: 1

Context: ...new_tokenizer = tokenizer.train_new_from_iterator(text_iterator=toy_text_iterator, length=1000, vocab_size=50)   ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `tmp_dir`

Occurrences: 8

Context: ...r)          with tempfile.TemporaryDirectory() as tmp_dir:             # Hack to save this in the tokenizer...

[View in documentation](test_tokenization_fast.py_docs.md)

### `tmpdirname_orig`

Occurrences: 4

Context: ...   def test_training_new_tokenizer(self):         tmpdirname_orig = self.tmpdirname         # Here we want to test ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `to_str`

Occurrences: 5

Context: ... json_tokenizer = json.loads(tokenizer._tokenizer.to_str())         json_tokenizer["model"]["vocab"]["hugg...

[View in documentation](test_tokenization_fast.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...3, 58, 290, 225, 59, 36, 136, 962, 269, 58, 1]], 'token_type_ids': [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...ers as old_transformers          old_transformers.tokenization_utils_base.__version__ = "3.0.0"         old_tokenizer = old...

[View in documentation](test_tokenization_fast.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ...s tmp_dir:             # Hack to save this in the tokenizer_config.json             tokenizer.init_kwargs["fast_toke...

[View in documentation](test_tokenization_fast.py_docs.md)

### `tokenizer_file`

Occurrences: 2

Context: ...tokenizer = True     from_pretrained_vocab_key = "tokenizer_file"      @classmethod     def setUpClass(cls):      ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `tokenizer_object`

Occurrences: 2

Context: ...         fast_tokenizer = PreTrainedTokenizerFast(tokenizer_object=tokenizer)         tmpdirname = tempfile.mkdtemp(...

[View in documentation](test_tokenization_fast.py_docs.md)

### `tokenizers`

Occurrences: 6

Context: ...okenizer-bytelevel-bpe"          # Inclusion of 2 tokenizers to test different types of models (Unigram and Wo...

[View in documentation](test_tokenization_fast.py_docs.md)

### `tokenizers_list`

Occurrences: 3

Context: ...Unigram and WordLevel for the moment)         cls.tokenizers_list = [(PreTrainedTokenizerFast, model_path, {}) for ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `toy_text_iterator`

Occurrences: 2

Context: ...retrained(self.bytelevel_bpe_model_name)          toy_text_iterator = ("a" for _ in range(1000))         new_tokenize...

[View in documentation](test_tokenization_fast.py_docs.md)

### `train_new_from_iterator`

Occurrences: 1

Context: ...in range(1000))         new_tokenizer = tokenizer.train_new_from_iterator(text_iterator=toy_text_iterator, length=1000, voc...

[View in documentation](test_tokenization_fast.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port shutil import tempfile import unittest  from transformers import AutoTokenizer, LlamaTokenizerFast, PreTrai...

[View in documentation](test_tokenization_fast.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... LlamaTokenizerFast, PreTrainedTokenizerFast from transformers.testing_utils import require_tokenizers  from ..test_tokenizati...

[View in documentation](test_tokenization_fast.py_docs.md)

### `truncation_side`

Occurrences: 1

Context: ...ast_from_saved]:             self.assertEqual(tok.truncation_side, "right")             self.assertEqual(tok.init_k...

[View in documentation](test_tokenization_fast.py_docs.md)

### `truncation_strategy`

Occurrences: 1

Context: ...t")             self.assertEqual(tok.init_kwargs["truncation_strategy"], "longest_first")             self.assertEqual(...

[View in documentation](test_tokenization_fast.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...on import os import shutil import tempfile import unittest  from transformers import AutoTokenizer, LlamaTok...

[View in documentation](test_tokenization_fast.py_docs.md)

### `use_fast`

Occurrences: 7

Context: ...kenizer = AutoTokenizer.from_pretrained(model_id, use_fast=True)             self.assertTrue(               ...

[View in documentation](test_tokenization_fast.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...tor(text_iterator=toy_text_iterator, length=1000, vocab_size=50)          encoding_ids = new_tokenizer.encode(...

[View in documentation](test_tokenization_fast.py_docs.md)

