# Keywords: test_tokenization_roformer.py

**File**: `tests/models/roformer/test_tokenization_roformer.py`
**Keywords extracted**: 41

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `RoFormerTokenizationTest`

Occurrences: 1

Context: ...Mixin   @require_rjieba @require_tokenizers class RoFormerTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `RoFormerTokenizer`

Occurrences: 3

Context: ...empfile import unittest  from transformers import RoFormerTokenizer, RoFormerTokenizerFast from transformers.testing_...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `RoFormerTokenizerFast`

Occurrences: 3

Context: ...test  from transformers import RoFormerTokenizer, RoFormerTokenizerFast from transformers.testing_utils import require_rj...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... 4, 4, 4, 4, 4, 4, 2])              with tempfile.TemporaryDirectory() as tmp_dir:                 original.save_pretr...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...erTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "junnyu/roformer_chine...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...kenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_rjieba @require_tokenizers class RoFor...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...1266, 100]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), exp_tokens)      def test_rust_tok...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `exp_tokens`

Occurrences: 4

Context: ...t_tokens = tokens + [tokenizer.unk_token]         exp_tokens = [22943, 21332, 34431, 45904, 117, 306, 1231, 12...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...UpClass()         tokenizer = cls.tokenizer_class.from_pretrained("junnyu/roformer_chinese_base")         tokenizer...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "junnyu/roformer_chinese_small"     tokenizer_c...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `get_chinese_input_output_texts`

Occurrences: 3

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_chinese_input_output_texts(self):         input_text = "永和服装饰品有限公司,今天天气非常好" ...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...trained_name, **kwargs)      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         pre...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `get_tokenizer`

Occurrences: 2

Context: ...trained(cls.tmpdirname)      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         pre...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `input_text`

Occurrences: 6

Context: ...def get_chinese_input_output_texts(self):         input_text = "永和服装饰品有限公司,今天天气非常好"         output_text = "永和 ...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `input_tokens`

Occurrences: 4

Context: ...rtListEqual(tokens, output_text.split())          input_tokens = tokens + [tokenizer.unk_token]         exp_toke...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `output_text`

Occurrences: 6

Context: ...        input_text = "永和服装饰品有限公司,今天天气非常好"         output_text = "永和 服装 饰品 有限公司 , 今 天 天 气 非常 好"         return i...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `pretrained_name`

Occurrences: 8

Context: ...ame)      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         pretrained_name = pretra...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `require_rjieba`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import require_rjieba, require_tokenizers  from ...test_tokenization_co...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...transformers.testing_utils import require_rjieba, require_tokenizers  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `roformer_chinese_base`

Occurrences: 1

Context: ...zer = cls.tokenizer_class.from_pretrained("junnyu/roformer_chinese_base")         tokenizer.save_pretrained(cls.tmpdirnam...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `roformer_chinese_small`

Occurrences: 1

Context: ...ttest.TestCase):     from_pretrained_id = "junnyu/roformer_chinese_small"     tokenizer_class = RoFormerTokenizer     rust...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ...mall"     tokenizer_class = RoFormerTokenizer     rust_tokenizer_class = RoFormerTokenizerFast     space_between_special...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ..."junnyu/roformer_chinese_base")         tokenizer.save_pretrained(cls.tmpdirname)      @classmethod     def get_tok...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...t_rust_tokenizer = True      @classmethod     def setUpClass(cls):         super().setUpClass()         tokeni...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `space_between_special_tokens`

Occurrences: 1

Context: ... rust_tokenizer_class = RoFormerTokenizerFast     space_between_special_tokens = True     test_rust_tokenizer = True      @class...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ions and # limitations under the License.  import tempfile import unittest  from transformers import RoForme...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 2

Context: ...rFast     space_between_special_tokens = True     test_rust_tokenizer = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `test_save_slow_from_fast_and_reload_fast`

Occurrences: 1

Context: ...pecial_tokens_change(self):         pass      def test_save_slow_from_fast_and_reload_fast(self):         for cls in [RoFormerTokenizer, RoF...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...mport require_rjieba, require_tokenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_rjieba @re...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_tokenizer(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `test_training_new_tokenizer`

Occurrences: 1

Context: ... train new tokenizer via Tokenizers lib")     def test_training_new_tokenizer(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `test_training_new_tokenizer_with_special_tokens_change`

Occurrences: 1

Context: ... train new tokenizer via Tokenizers lib")     def test_training_new_tokenizer_with_special_tokens_change(self):         pass      def test_save_slow_from_...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...okenizer, RoFormerTokenizerFast from transformers.testing_utils import require_rjieba, require_tokenizers  from ....

[View in documentation](test_tokenization_roformer.py_docs.md)

### `tmp_dir`

Occurrences: 3

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 original.save_pretrained(tmp_dir...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...etrained_id = "junnyu/roformer_chinese_small"     tokenizer_class = RoFormerTokenizer     rust_tokenizer_class = Ro...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...e License.  import tempfile import unittest  from transformers import RoFormerTokenizer, RoFormerTokenizerFast f...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ort RoFormerTokenizer, RoFormerTokenizerFast from transformers.testing_utils import require_rjieba, require_tokenizers  from ....

[View in documentation](test_tokenization_roformer.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ations under the License.  import tempfile import unittest  from transformers import RoFormerTokenizer, RoFo...

[View in documentation](test_tokenization_roformer.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ...it())          input_tokens = tokens + [tokenizer.unk_token]         exp_tokens = [22943, 21332, 34431, 45904...

[View in documentation](test_tokenization_roformer.py_docs.md)

