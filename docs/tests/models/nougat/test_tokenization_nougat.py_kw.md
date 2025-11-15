# Keywords: test_tokenization_nougat.py

**File**: `tests/models/nougat/test_tokenization_nougat.py`
**Keywords extracted**: 74

---

## Keyword Index

### `GitHub`

Occurrences: 4

Context: ...t the authors recently updated the numbers on the GitHub page https://github.com/allenai/s2orc\n\n###### A...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `MarkdownCompatibleTest`

Occurrences: 1

Context: ...de_decode_with_spaces(self):         pass   class MarkdownCompatibleTest(unittest.TestCase):     def test_equation_tag(sel...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `NougatPostProcessingTest`

Occurrences: 1

Context: ...tr), expected_output)   @require_tokenizers class NougatPostProcessingTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `NougatTokenizationTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class NougatTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `NougatTokenizerFast`

Occurrences: 9

Context: ...rt copy import unittest  from transformers import NougatTokenizerFast from transformers.models.nougat.tokenization_noug...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 1

Context: ...eason="NougatTokenizerFast directly inherits from PreTrainedTokenizerFast")     def test_prepare_for_model(self):         p...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...atTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/nougat-base"...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `TestNormalizeListLikeLines`

Occurrences: 1

Context: ..._compatible(input_text), expected_output)   class TestNormalizeListLikeLines(unittest.TestCase):     def test_two_level_lines(...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...kenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class NougatTokenizationTes...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...r2, max_length=max_length)                 except ValueError:                     self.fail("Nougat Tokenizer ...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `batch_encode_plus`

Occurrences: 4

Context: ...ngth=max_length)                      tokenizer_r.batch_encode_plus(sentence2, max_length=max_length)                ...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...key = "tokenizer_file"     special_tokens_map = {"bos_token": "<s>", "eos_token": "</s>", "unk_token": "<unk>...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `correct_tables`

Occurrences: 2

Context: ...d{table}"         self.assertEqual(self.tokenizer.correct_tables(input_str), expected_output)      def test_correc...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `encode_plus`

Occurrences: 3

Context: ...ength=max_length)                     tokenizer_r.encode_plus(sentence1, max_length=max_length)                ...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...e"     special_tokens_map = {"bos_token": "<s>", "eos_token": "</s>", "unk_token": "<unk>", "pad_token": "<pa...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `excepted_output`

Occurrences: 4

Context: ... input_text = "(3.2) \\[Equation Text\\]"         excepted_output = "\\[Equation Text \\tag{3.2}\\]"         self.a...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `expected_output`

Occurrences: 22

Context: ...  input_text = r"This is \bm{bold} text."         expected_output = r"This is \mathbf{bold} text."         self.ass...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `fix_markdown`

Occurrences: 1

Context: ...ual(self.tokenizer.post_process_single(input_str, fix_markdown=False), expected_output) ...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...UpClass()         tokenizer = NougatTokenizerFast.from_pretrained("facebook/nougat-base")         tokenizer.save_pr...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/nougat-base"     slow_tokenizer_class...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `from_pretrained_vocab_key`

Occurrences: 1

Context: ...enizer = True     test_slow_tokenizer = False     from_pretrained_vocab_key = "tokenizer_file"     special_tokens_map = {"bos...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...trained(cls.tmpdirname)      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         _kw...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `input_str`

Occurrences: 12

Context: ...ase):     def test_two_level_lines(self):         input_str = "* Item 1 * Item 2"         expected_output = "...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `input_text`

Occurrences: 14

Context: ...stCase):     def test_equation_tag(self):         input_text = "(3.2) \\[Equation Text\\]"         excepted_ou...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `markdown_compatible`

Occurrences: 8

Context: ...ers.models.nougat.tokenization_nougat_fast import markdown_compatible, normalize_list_like_lines from transformers.test...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `max_length`

Occurrences: 29

Context: ...ained_name, **kwargs)      def test_padding(self, max_length=6):         for tokenizer, pretrained_name, kwarg...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `normalize_list_like_lines`

Occurrences: 4

Context: ...enization_nougat_fast import markdown_compatible, normalize_list_like_lines from transformers.testing_utils import require_le...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...<s>", "eos_token": "</s>", "unk_token": "<unk>", "pad_token": "<pad>"}      @classmethod     def setUpClass(c...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `post_process_single`

Occurrences: 1

Context: ...oqa: E231         self.assertEqual(self.tokenizer.post_process_single(input_str, fix_markdown=False), expected_output) ...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `pretrained_name`

Occurrences: 7

Context: ...     @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         _kwargs = copy.deepcopy(...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `require_levenshtein`

Occurrences: 2

Context: ...like_lines from transformers.testing_utils import require_levenshtein, require_nltk, require_tokenizers  from ...test_t...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `require_nltk`

Occurrences: 2

Context: ...formers.testing_utils import require_levenshtein, require_nltk, require_tokenizers  from ...test_tokenization_co...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...g_utils import require_levenshtein, require_nltk, require_tokenizers  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: .../nougat-base"     slow_tokenizer_class = None     rust_tokenizer_class = NougatTokenizerFast     tokenizer_class = Nouga...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...trained("facebook/nougat-base")         tokenizer.save_pretrained(cls.tmpdirname)      @classmethod     def get_rus...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...gatPostProcessingTest(unittest.TestCase):     def setUp(self):         super().setUp()         self.token...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..., "pad_token": "<pad>"}      @classmethod     def setUpClass(cls):         super().setUpClass()         tokeni...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...  from_pretrained_id = "facebook/nougat-base"     slow_tokenizer_class = None     rust_tokenizer_class = NougatTokenizer...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `special_tokens_map`

Occurrences: 2

Context: ... from_pretrained_vocab_key = "tokenizer_file"     special_tokens_map = {"bos_token": "<s>", "eos_token": "</s>", "unk_...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_algorithm_code_block`

Occurrences: 1

Context: ...compatible(input_text), expected_output)      def test_algorithm_code_block(self):         input_text = "```python\nprint('He...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_bold_formatting`

Occurrences: 1

Context: ...compatible(input_text), excepted_output)      def test_bold_formatting(self):         input_text = r"This is \bm{bold} t...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_correct_tables_basic`

Occurrences: 1

Context: ....from_pretrained("facebook/nougat-base")      def test_correct_tables_basic(self):         input_str = "\\begin{table} \\begi...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_correct_tables_high_count`

Occurrences: 1

Context: ...rect_tables(input_str), expected_output)      def test_correct_tables_high_count(self):         input_str = "\\begin{tabular}" * 2...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_encode_decode_with_spaces`

Occurrences: 1

Context: ...ow tokenizer. Nougat does not have one!")     def test_encode_decode_with_spaces(self):         pass   class MarkdownCompatibleTes...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_equation_tag`

Occurrences: 1

Context: ...arkdownCompatibleTest(unittest.TestCase):     def test_equation_tag(self):         input_text = "(3.2) \\[Equation Te...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_equation_tag_letters`

Occurrences: 1

Context: ...compatible(input_text), excepted_output)      def test_equation_tag_letters(self):         input_text = "(18a) \\[Equation Te...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_escape_characters`

Occurrences: 1

Context: ...compatible(input_text), expected_output)      def test_escape_characters(self):         input_text = r"Escaped characters ...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_nested_lines`

Occurrences: 1

Context: ..._like_lines(input_str), expected_output)      def test_nested_lines(self):         input_str = "- I. Item 1 - I.1 Sub...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_nested_tags`

Occurrences: 1

Context: ...compatible(input_text), expected_output)      def test_nested_tags(self):         input_text = r"This is a super nes...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_padding`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def test_padding(self, max_length=6):         for tokenizer, pretr...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_postprocess_as_nougat_no_markdown`

Occurrences: 1

Context: ...   @require_levenshtein     @require_nltk     def test_postprocess_as_nougat_no_markdown(self):         input_str = "# Nougat: Neural Opti...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_prepare_for_model`

Occurrences: 1

Context: ...y inherits from PreTrainedTokenizerFast")     def test_prepare_for_model(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...st does not support pretokenized inputs")     def test_pretokenized_inputs(self):         pass      @unittest.skip(reason="N...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...ast     tokenizer_class = NougatTokenizerFast     test_rust_tokenizer = True     test_slow_tokenizer = False     from_p...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_rust_tokenizer_signature`

Occurrences: 1

Context: ...ot have tokenizer_file in its signature")     def test_rust_tokenizer_signature(self):         pass      @unittest.skip(reason="N...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...tTokenizerFast     test_rust_tokenizer = True     test_slow_tokenizer = False     from_pretrained_vocab_key = "tokenize...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_three_level_lines`

Occurrences: 1

Context: ..._like_lines(input_str), expected_output)      def test_three_level_lines(self):         input_str = "- I. Item 1 - II. Ite...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...shtein, require_nltk, require_tokenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_two_level_lines`

Occurrences: 1

Context: ...ormalizeListLikeLines(unittest.TestCase):     def test_two_level_lines(self):         input_str = "* Item 1 * Item 2"   ...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `test_url_conversion`

Occurrences: 1

Context: ...compatible(input_text), expected_output)      def test_url_conversion(self):         input_text = "Visit my website at ...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ible, normalize_list_like_lines from transformers.testing_utils import require_levenshtein, require_nltk, require...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `tokenization_nougat_fast`

Occurrences: 1

Context: ...ugatTokenizerFast from transformers.models.nougat.tokenization_nougat_fast import markdown_compatible, normalize_list_like_l...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...   rust_tokenizer_class = NougatTokenizerFast     tokenizer_class = NougatTokenizerFast     test_rust_tokenizer = T...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `tokenizer_file`

Occurrences: 2

Context: ...okenizer = False     from_pretrained_vocab_key = "tokenizer_file"     special_tokens_map = {"bos_token": "<s>", "e...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `tokenizer_r`

Occurrences: 13

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...r the License.  import copy import unittest  from transformers import NougatTokenizerFast from transformers.mode...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `transformers.models.nougat.tokenization_nougat_fast`

Occurrences: 1

Context: ...from transformers import NougatTokenizerFast from transformers.models.nougat.tokenization_nougat_fast import markdown_compatible, normalize_list_like_l...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rkdown_compatible, normalize_list_like_lines from transformers.testing_utils import require_levenshtein, require_nltk, require...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...imitations under the License.  import copy import unittest  from transformers import NougatTokenizerFast fro...

[View in documentation](test_tokenization_nougat.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ..._map = {"bos_token": "<s>", "eos_token": "</s>", "unk_token": "<unk>", "pad_token": "<pad>"}      @classmetho...

[View in documentation](test_tokenization_nougat.py_docs.md)

