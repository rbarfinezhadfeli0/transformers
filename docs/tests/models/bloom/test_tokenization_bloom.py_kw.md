# Keywords: test_tokenization_bloom.py

**File**: `tests/models/bloom/test_tokenization_bloom.py`
**Keywords extracted**: 60

---

## Keyword Index

### `BloomTokenizationTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class BloomTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `BloomTokenizerFast`

Occurrences: 5

Context: ...ets import load_dataset  from transformers import BloomTokenizerFast from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...omTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "bigscience/tokenizer"...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...kenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class BloomTokenizationTest...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...p2, max_length=max_length)                 except ValueError:                     self.fail("Bloom Tokenizer s...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `add_prefix_space`

Occurrences: 2

Context: ...     tokenizer_w_prefix = self.get_rust_tokenizer(add_prefix_space=True)         tokenizer_wo_prefix = self.get_rust...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `all_languages`

Occurrences: 1

Context: ...zer()         ds = load_dataset("facebook/xnli", "all_languages", split="test", streaming=True)          sample_d...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...puted_tokens)          decoded_tokens = tokenizer.batch_decode(computed_tokens)         self.assertListEqual(dec...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `batch_encode_plus`

Occurrences: 5

Context: ..., 35433, 2]]          computed_tokens = tokenizer.batch_encode_plus(INPUT_SENTENCES)["input_ids"]         self.assert...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...key = "tokenizer_file"     special_tokens_map = {"bos_token": "<s>", "eos_token": "</s>", "unk_token": "<unk>...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...t))         predicted_text = [tokenizer.decode(x, clean_up_tokenization_spaces=False) for x in output_tokens]         self.asser...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `computed_tokens`

Occurrences: 3

Context: ...7, 132619, 3478, 368, 109586, 35433, 2]]          computed_tokens = tokenizer.batch_encode_plus(INPUT_SENTENCES)["i...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...r the License.  import copy import unittest  from datasets import load_dataset  from transformers import Blo...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `decoded_tokens`

Occurrences: 2

Context: ...istEqual(TARGET_TOKENS, computed_tokens)          decoded_tokens = tokenizer.batch_decode(computed_tokens)        ...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `encode_plus`

Occurrences: 3

Context: ...ength=max_length)                     tokenizer_r.encode_plus(s, max_length=max_length)                      to...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...e"     special_tokens_map = {"bos_token": "<s>", "eos_token": "</s>", "unk_token": "<unk>", "pad_token": "<pa...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...tUpClass()         tokenizer = BloomTokenizerFast.from_pretrained("bigscience/tokenizer")         tokenizer.save_pr...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "bigscience/tokenizer"     slow_tokenizer_class...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `from_pretrained_vocab_key`

Occurrences: 1

Context: ...enizer = True     test_slow_tokenizer = False     from_pretrained_vocab_key = "tokenizer_file"     special_tokens_map = {"bos...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 6

Context: ...trained(cls.tmpdirname)      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         _kw...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `here`

Occurrences: 1

Context: ...  """         Tests the tokenizer downloaded from here:             - https://huggingface.co/bigscience/...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...s = tokenizer.batch_encode_plus(INPUT_SENTENCES)["input_ids"]         self.assertListEqual(TARGET_TOKENS, com...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `input_text`

Occurrences: 3

Context: ...(iter(ds))["premise"]  # pick up one data         input_text = list(sample_data.values())          output_toke...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...import copy import unittest  from datasets import load_dataset  from transformers import BloomTokenizerFast from...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `max_length`

Occurrences: 29

Context: ...ens, INPUT_SENTENCES)      def test_padding(self, max_length=6):         for tokenizer, pretrained_name, kwarg...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `output_tokens`

Occurrences: 2

Context: ... input_text = list(sample_data.values())          output_tokens = list(map(tokenizer.encode, input_text))        ...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...<s>", "eos_token": "</s>", "unk_token": "<unk>", "pad_token": "<pad>"}      @classmethod     def setUpClass(c...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `predicted_text`

Occurrences: 2

Context: ...= list(map(tokenizer.encode, input_text))         predicted_text = [tokenizer.decode(x, clean_up_tokenization_spac...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `pretrained_name`

Occurrences: 7

Context: ...     @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         _kwargs = copy.deepcopy(...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import require_tokenizers  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...ce/tokenizer"     slow_tokenizer_class = None     rust_tokenizer_class = BloomTokenizerFast     tokenizer_class = BloomT...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `sample_data`

Occurrences: 2

Context: ...anguages", split="test", streaming=True)          sample_data = next(iter(ds))["premise"]  # pick up one data  ...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...trained("bigscience/tokenizer")         tokenizer.save_pretrained(cls.tmpdirname)      @classmethod     def get_rus...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..., "pad_token": "<pad>"}      @classmethod     def setUpClass(cls):         super().setUpClass()         tokeni...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...  from_pretrained_id = "bigscience/tokenizer"     slow_tokenizer_class = None     rust_tokenizer_class = BloomTokenizerF...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `special_tokens_map`

Occurrences: 2

Context: ... from_pretrained_vocab_key = "tokenizer_file"     special_tokens_map = {"bos_token": "<s>", "eos_token": "</s>", "unk_...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `test_add_prefix_space_fast`

Occurrences: 1

Context: ...ertListEqual(predicted_text, input_text)      def test_add_prefix_space_fast(self):         tokenizer_w_prefix = self.get_rust...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `test_encode_decode_with_spaces`

Occurrences: 1

Context: ...low tokenizer. Bloom does not have one!")     def test_encode_decode_with_spaces(self):         return      def test_encodings_fro...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `test_encodings_from_sample_data`

Occurrences: 1

Context: ...decode_with_spaces(self):         return      def test_encodings_from_sample_data(self):         """         Assert that the create...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `test_encodings_from_xnli_dataset`

Occurrences: 1

Context: ... padding="max_length",                 )      def test_encodings_from_xnli_dataset(self):         """         Tests the tokenizer do...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `test_padding`

Occurrences: 1

Context: ...stEqual(decoded_tokens, INPUT_SENTENCES)      def test_padding(self, max_length=6):         for tokenizer, pretr...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...Fast     tokenizer_class = BloomTokenizerFast     test_rust_tokenizer = True     test_slow_tokenizer = False     from_p...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...mTokenizerFast     test_rust_tokenizer = True     test_slow_tokenizer = False     from_pretrained_vocab_key = "tokenize...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ....testing_utils import require_tokenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import BloomTokenizerFast from transformers.testing_utils import require_tokenizers  from ...test_tokenizat...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...    rust_tokenizer_class = BloomTokenizerFast     tokenizer_class = BloomTokenizerFast     test_rust_tokenizer = Tr...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `tokenizer_file`

Occurrences: 1

Context: ...okenizer = False     from_pretrained_vocab_key = "tokenizer_file"     special_tokens_map = {"bos_token": "<s>", "e...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `tokenizer_r`

Occurrences: 14

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `tokenizer_w_prefix`

Occurrences: 2

Context: ...    def test_add_prefix_space_fast(self):         tokenizer_w_prefix = self.get_rust_tokenizer(add_prefix_space=True) ...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `tokenizer_wo_prefix`

Occurrences: 2

Context: ...get_rust_tokenizer(add_prefix_space=True)         tokenizer_wo_prefix = self.get_rust_tokenizer(add_prefix_space=False)...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `tokens_w_prefix`

Occurrences: 2

Context: ...et_rust_tokenizer(add_prefix_space=False)         tokens_w_prefix = tokenizer_w_prefix.tokenize("Hey")         toke...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `tokens_wo_prefix`

Occurrences: 2

Context: ...efix = tokenizer_w_prefix.tokenize("Hey")         tokens_wo_prefix = tokenizer_wo_prefix.tokenize("Hey")         sel...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...unittest  from datasets import load_dataset  from transformers import BloomTokenizerFast from transformers.testi...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import BloomTokenizerFast from transformers.testing_utils import require_tokenizers  from ...test_tokenizat...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...imitations under the License.  import copy import unittest  from datasets import load_dataset  from transfor...

[View in documentation](test_tokenization_bloom.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ..._map = {"bos_token": "<s>", "eos_token": "</s>", "unk_token": "<unk>", "pad_token": "<pad>"}      @classmetho...

[View in documentation](test_tokenization_bloom.py_docs.md)

