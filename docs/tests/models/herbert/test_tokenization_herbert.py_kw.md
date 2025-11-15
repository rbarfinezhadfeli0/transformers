# Keywords: test_tokenization_herbert.py

**File**: `tests/models/herbert/test_tokenization_herbert.py`
**Keywords extracted**: 51

---

## Keyword Index

### `HerbertTokenizationTest`

Occurrences: 1

Context: ...n   @require_sacremoses @require_tokenizers class HerbertTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `HerbertTokenizer`

Occurrences: 2

Context: ...port os import unittest  from transformers import HerbertTokenizer, HerbertTokenizerFast from transformers.models.he...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `HerbertTokenizerFast`

Occurrences: 2

Context: ...ttest  from transformers import HerbertTokenizer, HerbertTokenizerFast from transformers.models.herbert.tokenization_her...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ogle AI Language Team Authors, Allegro.pl and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rtTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "allegro/herbert-base-...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_sacremoses @require_tokenizers class H...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...ormers.models.herbert.tokenization_herbert import VOCAB_FILES_NAMES from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ...tokens)          ids = tokenizer.encode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(s...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...self.merges_file)          text = "lower"         bpe_tokens = ["low", "er</w>"]         tokens = tokenizer.to...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...kens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...6, 17, 23]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      def test_ru...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...lu sekwencji", add_special_tokens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `f_data`

Occurrences: 2

Context: ...sample_text_no_unicode.txt", encoding="utf-8") as f_data:             cls._data = f_data.read().replace("\...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...s(self):         tokenizer = self.tokenizer_class.from_pretrained("allegro/herbert-base-cased")          text = tok...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "allegro/herbert-base-cased"     tokenizer_clas...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...             fp.write("\n".join(merges))      def get_input_output_texts(self, tokenizer):         input_text = "lower new...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "lower,newer"          toke...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import get_tests_dir, require_sacremoses, require_tokenizers, slow  fr...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...nizer is set to False")          tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenize...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ...        input_tokens = tokens + ["<unk>"]         input_bpe_tokens = [16, 17, 23]         self.assertListEqual(token...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "lower newer"         output_text = "lower newe...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + ["<unk>"]         input_bpe_tokens = [...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `json`

Occurrences: 2

Context: ...ons and # limitations under the License.   import json import os import unittest  from transformers impo...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `merges_file`

Occurrences: 5

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...izer):         input_text = "lower newer"         output_text = "lower newer"         return input_text, output...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `require_sacremoses`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sacremoses, require_tokenizers, slow  from ...test_tokenizat...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...g_utils import get_tests_dir, require_sacremoses, require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `rust_tokenizer`

Occurrences: 5

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...cased"     tokenizer_class = HerbertTokenizer     rust_tokenizer_class = HerbertTokenizerFast     test_rust_tokenizer = ...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...    tokens = tokenizer.tokenize(sequence)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_herbert.py_docs.md)

### `sample_text_no_unicode`

Occurrences: 1

Context: ...rs         with open(f"{get_tests_dir()}/fixtures/sample_text_no_unicode.txt", encoding="utf-8") as f_data:             cl...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...t_rust_tokenizer = True      @classmethod     def setUpClass(cls):         super().setUpClass()          # Use...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = self.tokenizer_class(v...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ..._to_ids(input_tokens), input_bpe_tokens)      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...  rust_tokenizer_class = HerbertTokenizerFast     test_rust_tokenizer = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...assertListEqual(ids, rust_ids)      @slow     def test_sequence_builders(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ire_sacremoses, require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_sacremoses...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `test_training_new_tokenizer`

Occurrences: 1

Context: ...nizer is modified). Will fix later"     )     def test_training_new_tokenizer(self):         pass ...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `test_training_new_tokenizer_with_special_tokens_change`

Occurrences: 1

Context: ...nizer is modified). Will fix later"     )     def test_training_new_tokenizer_with_special_tokens_change(self):         pass      @unittest.skip(         ...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...erbert import VOCAB_FILES_NAMES from transformers.testing_utils import get_tests_dir, require_sacremoses, require...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `tokenization_herbert`

Occurrences: 1

Context: ...ertTokenizerFast from transformers.models.herbert.tokenization_herbert import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ..._pretrained_id = "allegro/herbert-base-cased"     tokenizer_class = HerbertTokenizer     rust_tokenizer_class = Her...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...se.   import json import os import unittest  from transformers import HerbertTokenizer, HerbertTokenizerFast fro...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `transformers.models.herbert.tokenization_herbert`

Occurrences: 1

Context: ...mport HerbertTokenizer, HerbertTokenizerFast from transformers.models.herbert.tokenization_herbert import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...okenization_herbert import VOCAB_FILES_NAMES from transformers.testing_utils import get_tests_dir, require_sacremoses, require...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...under the License.   import json import os import unittest  from transformers import HerbertTokenizer, Herbe...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `vocab_file`

Occurrences: 5

Context: ...3", "lo w 1456", "e r</w> 1789", ""]          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_herbert.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...  ",</w>",             "<unk>",         ]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_herbert.py_docs.md)

