# Keywords: test_tokenization_funnel.py

**File**: `tests/models/funnel/test_tokenization_funnel.py`
**Keywords extracted**: 40

---

## Keyword Index

### `FunnelTokenizationTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class FunnelTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `FunnelTokenizer`

Occurrences: 3

Context: ...port os import unittest  from transformers import FunnelTokenizer, FunnelTokenizerFast from transformers.models.fun...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `FunnelTokenizerFast`

Occurrences: 3

Context: ...ittest  from transformers import FunnelTokenizer, FunnelTokenizerFast from transformers.models.funnel.tokenization_funn...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...elTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "funnel-transformer/sm...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...kenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class FunnelTokenizationTes...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...sformers.models.funnel.tokenization_funnel import VOCAB_FILES_NAMES from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ... "##ing"])         self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [7, 4, 5, 10, 8, 9])      def test_token...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...s(self):         tokenizers = self.get_tokenizers(do_lower_case=False)         for tokenizer in tokenizers:      ...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... or cls.tmpdirname         return FunnelTokenizer.from_pretrained(pretrained_name, **kwargs)      @classmethod     ...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "funnel-transformer/small"     tokenizer_class ...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "UNwant\u0...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 1

Context: ...trained_name, **kwargs)      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         pre...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...or x in vocab_tokens]))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         pre...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `get_tokenizers`

Occurrences: 1

Context: ...t_token_type_ids(self):         tokenizers = self.get_tokenizers(do_lower_case=False)         for tokenizer in tok...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...,running")             sentence_len = len(inputs["input_ids"]) - 1             self.assertListEqual(inputs["t...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "UNwant\u00e9d,running"         output_text = "...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...     input_text = "UNwant\u00e9d,running"         output_text = "unwanted, running"         return input_text, ...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `pretrained_name`

Occurrences: 8

Context: ...s]))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         pretrained_name = pretra...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_tokenizers  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: .../small"     tokenizer_class = FunnelTokenizer     rust_tokenizer_class = FunnelTokenizerFast     test_rust_tokenizer = T...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `sentence_len`

Occurrences: 4

Context: ... = tokenizer("UNwant\u00e9d,running")             sentence_len = len(inputs["input_ids"]) - 1             self.a...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...n_special_tokens = True      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `space_between_special_tokens`

Occurrences: 1

Context: ...lTokenizerFast     test_rust_tokenizer = True     space_between_special_tokens = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...   rust_tokenizer_class = FunnelTokenizerFast     test_rust_tokenizer = True     space_between_special_tokens = True   ...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `test_token_type_ids`

Occurrences: 1

Context: ...ens_to_ids(tokens), [7, 4, 5, 10, 8, 9])      def test_token_type_ids(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ....testing_utils import require_tokenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...funnel import VOCAB_FILES_NAMES from transformers.testing_utils import require_tokenizers  from ...test_tokenizat...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...s"]) - 1             self.assertListEqual(inputs["token_type_ids"], [2] + [0] * sentence_len)              inputs ...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `tokenization_funnel`

Occurrences: 1

Context: ...nnelTokenizerFast from transformers.models.funnel.tokenization_funnel import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...om_pretrained_id = "funnel-transformer/small"     tokenizer_class = FunnelTokenizer     rust_tokenizer_class = Funn...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...er the License.   import os import unittest  from transformers import FunnelTokenizer, FunnelTokenizerFast from ...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `transformers.models.funnel.tokenization_funnel`

Occurrences: 1

Context: ... import FunnelTokenizer, FunnelTokenizerFast from transformers.models.funnel.tokenization_funnel import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...tokenization_funnel import VOCAB_FILES_NAMES from transformers.testing_utils import require_tokenizers  from ...test_tokenizat...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...limitations under the License.   import os import unittest  from transformers import FunnelTokenizer, Funnel...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...low",             "lowest",         ]         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...Class(cls):         super().setUpClass()          vocab_tokens = [             "<unk>",             "<cls>",    ...

[View in documentation](test_tokenization_funnel.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_tokenization_funnel.py_docs.md)

