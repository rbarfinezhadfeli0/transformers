# Keywords: test_tokenization_layoutlm.py

**File**: `tests/models/layoutlm/test_tokenization_layoutlm.py`
**Keywords extracted**: 34

---

## Keyword Index

### `LayoutLMTokenizationTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class LayoutLMTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `LayoutLMTokenizer`

Occurrences: 3

Context: ...port os import unittest  from transformers import LayoutLMTokenizer, LayoutLMTokenizerFast from transformers.models.l...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...LMTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/layoutlm-ba...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...kenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class LayoutLMTokenizationT...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...mers.models.layoutlm.tokenization_layoutlm import VOCAB_FILES_NAMES from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ... "##ing"])         self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [7, 4, 5, 10, 8, 9])      @unittest.skip...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...decoder_prefix token make sure it is prepended to decoder_input_ids"""         pass ...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `decoder_prefix`

Occurrences: 1

Context: ...f you are training a seq2seq model that expects a decoder_prefix token make sure it is prepended to decoder_input_...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...r cls.tmpdirname         return LayoutLMTokenizer.from_pretrained(pretrained_name, **kwargs)      def get_input_out...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/layoutlm-base-uncased"     tokenizer...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "UNwant\u0...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...or x in vocab_tokens]))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         pre...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "UNwant\u00e9d,running"         output_text = "...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...     input_text = "UNwant\u00e9d,running"         output_text = "unwanted, running"         return input_text, ...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...s]))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         pretrained_name = pretra...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_tokenizers  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...ased"     tokenizer_class = LayoutLMTokenizer     rust_tokenizer_class = LayoutLMTokenizerFast     test_rust_tokenizer =...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...n_special_tokens = True      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `space_between_special_tokens`

Occurrences: 1

Context: ...MTokenizerFast     test_rust_tokenizer = True     space_between_special_tokens = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ... rust_tokenizer_class = LayoutLMTokenizerFast     test_rust_tokenizer = True     space_between_special_tokens = True   ...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `test_special_tokens_as_you_expect`

Occurrences: 1

Context: ... [7, 4, 5, 10, 8, 9])      @unittest.skip     def test_special_tokens_as_you_expect(self):         """If you are training a seq2seq m...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ....testing_utils import require_tokenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...youtlm import VOCAB_FILES_NAMES from transformers.testing_utils import require_tokenizers  from ...test_tokenizat...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `tokenization_layoutlm`

Occurrences: 1

Context: ...LMTokenizerFast from transformers.models.layoutlm.tokenization_layoutlm import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...rained_id = "microsoft/layoutlm-base-uncased"     tokenizer_class = LayoutLMTokenizer     rust_tokenizer_class = La...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...er the License.   import os import unittest  from transformers import LayoutLMTokenizer, LayoutLMTokenizerFast f...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `transformers.models.layoutlm.tokenization_layoutlm`

Occurrences: 1

Context: ...ort LayoutLMTokenizer, LayoutLMTokenizerFast from transformers.models.layoutlm.tokenization_layoutlm import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...kenization_layoutlm import VOCAB_FILES_NAMES from transformers.testing_utils import require_tokenizers  from ...test_tokenizat...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...limitations under the License.   import os import unittest  from transformers import LayoutLMTokenizer, Layo...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...low",             "lowest",         ]         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...Class(cls):         super().setUpClass()          vocab_tokens = [             "[UNK]",             "[CLS]",    ...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_tokenization_layoutlm.py_docs.md)

