# Keywords: test_tokenization_mpnet.py

**File**: `tests/models/mpnet/test_tokenization_mpnet.py`
**Keywords extracted**: 35

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Inc. team, Microsoft Corporation. # # Licensed un...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `MPNetTokenizerFast`

Occurrences: 2

Context: ...port os import unittest  from transformers import MPNetTokenizerFast from transformers.models.mpnet.tokenization_mpnet...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `MPNetTokenizerTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class MPNetTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...MPNetTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/mpnet-base"...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class MPNetTokenizerTest(To...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...ansformers.models.mpnet.tokenization_mpnet import VOCAB_FILES_NAMES, MPNetTokenizer from transformers.testing_utils i...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...     text = tokenizer.encode("sequence builders", add_special_tokens=False)         text_2 = tokenizer.encode("multi-s...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...kens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ... "##ing"])         self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [9, 6, 7, 12, 10, 11])      @slow     de...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...quence build", add_special_tokens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...s(self):         tokenizer = self.tokenizer_class.from_pretrained("microsoft/mpnet-base")          text = tokenizer...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/mpnet-base"     tokenizer_class = MP...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ....join([x + "\n" for x in vocab_tokens]))      def get_input_output_texts(self, tokenizer):         input_text = "UNwant\u0...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "UNwant\u00e9d,running"         output_text = "...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...     input_text = "UNwant\u00e9d,running"         output_text = "unwanted, running"         return input_text, ...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tTokenizer from transformers.testing_utils import require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...et-base"     tokenizer_class = MPNetTokenizer     rust_tokenizer_class = MPNetTokenizerFast     test_rust_tokenizer = Tr...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...n_special_tokens = True      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `space_between_special_tokens`

Occurrences: 1

Context: ...tTokenizerFast     test_rust_tokenizer = True     space_between_special_tokens = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...    rust_tokenizer_class = MPNetTokenizerFast     test_rust_tokenizer = True     space_between_special_tokens = True   ...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...okens), [9, 6, 7, 12, 10, 11])      @slow     def test_sequence_builders(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ng_utils import require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...CAB_FILES_NAMES, MPNetTokenizer from transformers.testing_utils import require_tokenizers, slow  from ...test_tok...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `tokenization_mpnet`

Occurrences: 1

Context: ...MPNetTokenizerFast from transformers.models.mpnet.tokenization_mpnet import VOCAB_FILES_NAMES, MPNetTokenizer from tra...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...  from_pretrained_id = "microsoft/mpnet-base"     tokenizer_class = MPNetTokenizer     rust_tokenizer_class = MPNet...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...er the License.   import os import unittest  from transformers import MPNetTokenizerFast from transformers.model...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `transformers.models.mpnet.tokenization_mpnet`

Occurrences: 1

Context: ... from transformers import MPNetTokenizerFast from transformers.models.mpnet.tokenization_mpnet import VOCAB_FILES_NAMES, MPNetTokenizer from tra...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...net import VOCAB_FILES_NAMES, MPNetTokenizer from transformers.testing_utils import require_tokenizers, slow  from ...test_tok...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...limitations under the License.   import os import unittest  from transformers import MPNetTokenizerFast from...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...low",             "lowest",         ]         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...Class(cls):         super().setUpClass()          vocab_tokens = [             "[UNK]",             "[CLS]",    ...

[View in documentation](test_tokenization_mpnet.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_tokenization_mpnet.py_docs.md)

