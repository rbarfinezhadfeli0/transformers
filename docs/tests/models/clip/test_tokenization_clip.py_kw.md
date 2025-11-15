# Keywords: test_tokenization_clip.py

**File**: `tests/models/clip/test_tokenization_clip.py`
**Keywords extracted**: 60

---

## Keyword Index

### `CLIPTokenizationTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class CLIPTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_clip.py_docs.md)

### `CLIPTokenizer`

Occurrences: 4

Context: ...port os import unittest  from transformers import CLIPTokenizer, CLIPTokenizerFast from transformers.models.clip....

[View in documentation](test_tokenization_clip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_clip.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...IPTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "openai/clip-vit-base-...

[View in documentation](test_tokenization_clip.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...kenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class CLIPTokenizationTest(...

[View in documentation](test_tokenization_clip.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ... of the tokenizer.         with self.assertRaises(TypeError) as context:             self.get_rust_tokenizer(...

[View in documentation](test_tokenization_clip.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...transformers.models.clip.tokenization_clip import VOCAB_FILES_NAMES from transformers.testing_utils import require_ft...

[View in documentation](test_tokenization_clip.py_docs.md)

### `add_prefix_space`

Occurrences: 1

Context: ...hat the offsets are well adapted to the argument `add_prefix_space`         for tokenizer, pretrained_name, kwargs i...

[View in documentation](test_tokenization_clip.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ... = tokenizer_r(text, return_offsets_mapping=True, add_special_tokens=False)                 self.assertEqual(encoding....

[View in documentation](test_tokenization_clip.py_docs.md)

### `backend_tokenizer`

Occurrences: 1

Context: ...ception.args[0].startswith(                 "The `backend_tokenizer` provided does not match the expected format."   ...

[View in documentation](test_tokenization_clip.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ..._tokens_map)         text = "lower newer"         bpe_tokens = ["lo", "w", "er</w>", "n", "e", "w", "er</w>"] ...

[View in documentation](test_tokenization_clip.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...2, 16, 20]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      @require_ft...

[View in documentation](test_tokenization_clip.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...me or cls.tmpdirname         return CLIPTokenizer.from_pretrained(pretrained_name, **kwargs)      @classmethod     ...

[View in documentation](test_tokenization_clip.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "openai/clip-vit-base-patch32"     tokenizer_cl...

[View in documentation](test_tokenization_clip.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...PTokenizerFast     test_rust_tokenizer = True     from_pretrained_kwargs = {}     test_seq2seq = False      @classmethod  ...

[View in documentation](test_tokenization_clip.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "lower new...

[View in documentation](test_tokenization_clip.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 5

Context: ...trained_name, **kwargs)      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_clip.py_docs.md)

### `get_tokenizer`

Occurrences: 2

Context: ...rite("\n".join(merges))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_clip.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ...t_tokens = tokens + [tokenizer.unk_token]         input_bpe_tokens = [10, 2, 16, 9, 3, 2, 16, 20]         self.asser...

[View in documentation](test_tokenization_clip.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "lower newer"         output_text = "lower newe...

[View in documentation](test_tokenization_clip.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + [tokenizer.unk_token]         input_bp...

[View in documentation](test_tokenization_clip.py_docs.md)

### `json`

Occurrences: 2

Context: ...ons and # limitations under the License.   import json import os import unittest  from transformers impo...

[View in documentation](test_tokenization_clip.py_docs.md)

### `line_break_unicodes`

Occurrences: 2

Context: ...cal on unicode of line break type                 line_break_unicodes = [                     "\u000a",  # (line feed, ...

[View in documentation](test_tokenization_clip.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_clip.py_docs.md)

### `offset_mapping`

Occurrences: 4

Context: ...=False)                 self.assertEqual(encoding.offset_mapping[0], (0, len(text_of_1_token)))                 se...

[View in documentation](test_tokenization_clip.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...izer):         input_text = "lower newer"         output_text = "lower newer"         return input_text, output...

[View in documentation](test_tokenization_clip.py_docs.md)

### `pretrained_name`

Occurrences: 17

Context: ...es))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_clip.py_docs.md)

### `require_ftfy`

Occurrences: 3

Context: ...ILES_NAMES from transformers.testing_utils import require_ftfy, require_tokenizers  from ...test_tokenization_co...

[View in documentation](test_tokenization_clip.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...m transformers.testing_utils import require_ftfy, require_tokenizers  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_clip.py_docs.md)

### `return_offsets_mapping`

Occurrences: 2

Context: ...   )                 encoding = tokenizer_r(text, return_offsets_mapping=True, add_special_tokens=False)                 s...

[View in documentation](test_tokenization_clip.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...-patch32"     tokenizer_class = CLIPTokenizer     rust_tokenizer_class = CLIPTokenizerFast     test_rust_tokenizer = Tru...

[View in documentation](test_tokenization_clip.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...   test_seq2seq = False      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_clip.py_docs.md)

### `spaces_unicodes`

Occurrences: 2

Context: ...dentical on unicode of space type                 spaces_unicodes = [                     "\u0009",  # (horizontal ...

[View in documentation](test_tokenization_clip.py_docs.md)

### `special_tokens_map`

Occurrences: 4

Context: ...: 0.2", "l o", "lo w</w>", "e r</w>"]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file ...

[View in documentation](test_tokenization_clip.py_docs.md)

### `test_added_tokens_do_lower_case`

Occurrences: 1

Context: ...reason="CLIP always lower cases letters")     def test_added_tokens_do_lower_case(self):         pass ...

[View in documentation](test_tokenization_clip.py_docs.md)

### `test_check_encoding_slow_fast`

Occurrences: 1

Context: ...ns), input_bpe_tokens)      @require_ftfy     def test_check_encoding_slow_fast(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_clip.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = CLIPTokenizer(self.voc...

[View in documentation](test_tokenization_clip.py_docs.md)

### `test_log_warning`

Occurrences: 1

Context: ...len(text_of_1_token)),                 )      def test_log_warning(self):         # Test related to the breaking cha...

[View in documentation](test_tokenization_clip.py_docs.md)

### `test_offsets_mapping_with_different_add_prefix_space_argument`

Occurrences: 1

Context: ...qual(text_tokenized_s, text_tokenized_r)      def test_offsets_mapping_with_different_add_prefix_space_argument(self):         # Test which aims to verify that t...

[View in documentation](test_tokenization_clip.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...     rust_tokenizer_class = CLIPTokenizerFast     test_rust_tokenizer = True     from_pretrained_kwargs = {}     test_s...

[View in documentation](test_tokenization_clip.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ... import require_ftfy, require_tokenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_clip.py_docs.md)

### `test_tokenization_python_rust_equals`

Occurrences: 2

Context: ...           )         )      @require_ftfy     def test_tokenization_python_rust_equals(self):         super().test_tokenization_python_r...

[View in documentation](test_tokenization_clip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_clip import VOCAB_FILES_NAMES from transformers.testing_utils import require_ftfy, require_tokenizers  from ......

[View in documentation](test_tokenization_clip.py_docs.md)

### `text_tokenized_r`

Occurrences: 8

Context: ...ed_s = tokenizer_s.tokenize(text)                 text_tokenized_r = tokenizer_r.tokenize(text)                  sel...

[View in documentation](test_tokenization_clip.py_docs.md)

### `text_tokenized_s`

Occurrences: 8

Context: ...ho!!to?'d'd''d of a cat to-$''d."                 text_tokenized_s = tokenizer_s.tokenize(text)                 text...

[View in documentation](test_tokenization_clip.py_docs.md)

### `tokenization_clip`

Occurrences: 1

Context: ..., CLIPTokenizerFast from transformers.models.clip.tokenization_clip import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_clip.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...retrained_id = "openai/clip-vit-base-patch32"     tokenizer_class = CLIPTokenizer     rust_tokenizer_class = CLIPTo...

[View in documentation](test_tokenization_clip.py_docs.md)

### `tokenizer_r`

Occurrences: 9

Context: ...enizer(pretrained_name, **kwargs)                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_clip.py_docs.md)

### `tokenizer_s`

Occurrences: 5

Context: ....__name__} ({pretrained_name})"):                 tokenizer_s = self.get_tokenizer(pretrained_name, **kwargs)  ...

[View in documentation](test_tokenization_clip.py_docs.md)

### `tokenizers_list`

Occurrences: 2

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_clip.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...se.   import json import os import unittest  from transformers import CLIPTokenizer, CLIPTokenizerFast from tran...

[View in documentation](test_tokenization_clip.py_docs.md)

### `transformers.models.clip.tokenization_clip`

Occurrences: 1

Context: ...mers import CLIPTokenizer, CLIPTokenizerFast from transformers.models.clip.tokenization_clip import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_clip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...p.tokenization_clip import VOCAB_FILES_NAMES from transformers.testing_utils import require_ftfy, require_tokenizers  from ......

[View in documentation](test_tokenization_clip.py_docs.md)

### `unicode_seq`

Occurrences: 6

Context: ...-left mark)                 ]                 for unicode_seq in spaces_unicodes:                     text_toke...

[View in documentation](test_tokenization_clip.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...under the License.   import json import os import unittest  from transformers import CLIPTokenizer, CLIPToke...

[View in documentation](test_tokenization_clip.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ...>", "e r</w>"]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join...

[View in documentation](test_tokenization_clip.py_docs.md)

### `use_fast`

Occurrences: 2

Context: ...             pretrained_name,                     use_fast=True,                 )                 encoding ...

[View in documentation](test_tokenization_clip.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ..._tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_clip.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...toftext|>", "<|endoftext|>"]  # fmt: skip         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_clip.py_docs.md)

