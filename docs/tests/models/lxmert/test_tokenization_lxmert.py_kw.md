# Keywords: test_tokenization_lxmert.py

**File**: `tests/models/lxmert/test_tokenization_lxmert.py`
**Keywords extracted**: 36

---

## Keyword Index

### `LxmertTokenizationTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class LxmertTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `LxmertTokenizer`

Occurrences: 2

Context: ...port os import unittest  from transformers import LxmertTokenizer, LxmertTokenizerFast from transformers.models.ber...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `LxmertTokenizerFast`

Occurrences: 2

Context: ...ittest  from transformers import LxmertTokenizer, LxmertTokenizerFast from transformers.models.bert.tokenization_bert i...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rtTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "unc-nlp/lxmert-base-u...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...kenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class LxmertTokenizationTes...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...tokens)          ids = tokenizer.encode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(s...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ... "##ing"])         self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [7, 4, 5, 10, 8, 9])      def test_rust_...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "unc-nlp/lxmert-base-uncased"     tokenizer_cla...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ....join([x + "\n" for x in vocab_tokens]))      def get_input_output_texts(self, tokenizer):         input_text = "UNwant\u0...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "I was born in 92000, and t...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...nizer is set to False")          tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenize...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "UNwant\u00e9d,running"         output_text = "...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...     input_text = "UNwant\u00e9d,running"         output_text = "unwanted, running"         return input_text, ...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_tokenizers  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `rust_tokenizer`

Occurrences: 5

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...ncased"     tokenizer_class = LxmertTokenizer     rust_tokenizer_class = LxmertTokenizerFast     test_rust_tokenizer = T...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...    tokens = tokenizer.tokenize(sequence)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...n_special_tokens = True      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `space_between_special_tokens`

Occurrences: 1

Context: ...tTokenizerFast     test_rust_tokenizer = True     space_between_special_tokens = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...ens_to_ids(tokens), [7, 4, 5, 10, 8, 9])      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...   rust_tokenizer_class = LxmertTokenizerFast     test_rust_tokenizer = True     space_between_special_tokens = True   ...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ....testing_utils import require_tokenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_bert import VOCAB_FILES_NAMES from transformers.testing_utils import require_tokenizers  from ...test_tokenizat...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `tokenization_bert`

Occurrences: 1

Context: ...LxmertTokenizerFast from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...pretrained_id = "unc-nlp/lxmert-base-uncased"     tokenizer_class = LxmertTokenizer     rust_tokenizer_class = Lxme...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...er the License.   import os import unittest  from transformers import LxmertTokenizer, LxmertTokenizerFast from ...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `transformers.models.bert.tokenization_bert`

Occurrences: 1

Context: ... import LxmertTokenizer, LxmertTokenizerFast from transformers.models.bert.tokenization_bert import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...t.tokenization_bert import VOCAB_FILES_NAMES from transformers.testing_utils import require_tokenizers  from ...test_tokenizat...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...limitations under the License.   import os import unittest  from transformers import LxmertTokenizer, Lxmert...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...low",             "lowest",         ]         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...Class(cls):         super().setUpClass()          vocab_tokens = [             "[UNK]",             "[CLS]",    ...

[View in documentation](test_tokenization_lxmert.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_tokenization_lxmert.py_docs.md)

