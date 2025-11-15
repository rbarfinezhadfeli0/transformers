# Keywords: test_tokenization_bartpho.py

**File**: `tests/models/bartpho/test_tokenization_bartpho.py`
**Keywords extracted**: 36

---

## Keyword Index

### `BartphoTokenizer`

Occurrences: 5

Context: ...ho.tokenization_bartpho import VOCAB_FILES_NAMES, BartphoTokenizer from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `BartphoTokenizerTest`

Occurrences: 1

Context: ...("fixtures/test_sentencepiece_bpe.model")   class BartphoTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. team. # Licensed under the Apache License, V...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rtphoTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "vinai/bartpho-syllabl...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ests_dir  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...ormers.models.bartpho.tokenization_bartpho import VOCAB_FILES_NAMES, BartphoTokenizer from transformers.testing_utils...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...s_map)         text = "This is a là test"         bpe_tokens = "▁This ▁is ▁a ▁l à ▁t est".split()         toke...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ..., 7, 8, 3]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens) ...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...or cls.tmpdirname         return BartphoTokenizer.from_pretrained(pretrained_name, **kwargs)      def get_input_out...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "vinai/bartpho-syllable"     tokenizer_class = ...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "This is a...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...oTokenizer from transformers.testing_utils import get_tests_dir  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...trained(cls.tmpdirname)      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ...t_tokens = tokens + [tokenizer.unk_token]         input_bpe_tokens = [4, 5, 6, 3, 3, 7, 8, 3]         self.assertLis...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "This is a là test"         output_text = "This...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + [tokenizer.unk_token]         input_bp...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `monolingual_vocab_file`

Occurrences: 5

Context: ..._tokens_map = {"unk_token": "<unk>"}          cls.monolingual_vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...         input_text = "This is a là test"         output_text = "This is a<unk><unk> test"         return input...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...ame)      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...file, **cls.special_tokens_map)         tokenizer.save_pretrained(cls.tmpdirname)      @classmethod     def get_tok...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `special_tokens_map`

Occurrences: 4

Context: ...= dict(zip(vocab, range(len(vocab))))         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.monolingual...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = BartphoTokenizer(SAMPL...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...lable"     tokenizer_class = BartphoTokenizer     test_rust_tokenizer = False     test_sentencepiece = True      @class...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...tphoTokenizer     test_rust_tokenizer = False     test_sentencepiece = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `test_sentencepiece_bpe`

Occurrences: 1

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece_bpe.model")   class BartphoTokenizerTest(TokenizerTes...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...rmers.testing_utils import get_tests_dir  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...B_FILES_NAMES, BartphoTokenizer from transformers.testing_utils import get_tests_dir  from ...test_tokenization_c...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `tokenization_bartpho`

Occurrences: 1

Context: ...import unittest  from transformers.models.bartpho.tokenization_bartpho import VOCAB_FILES_NAMES, BartphoTokenizer from t...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...from_pretrained_id = "vinai/bartpho-syllable"     tokenizer_class = BartphoTokenizer     test_rust_tokenizer = Fals...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `transformers.models.bartpho.tokenization_bartpho`

Occurrences: 1

Context: ...er the License.   import os import unittest  from transformers.models.bartpho.tokenization_bartpho import VOCAB_FILES_NAMES, BartphoTokenizer from t...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...o import VOCAB_FILES_NAMES, BartphoTokenizer from transformers.testing_utils import get_tests_dir  from ...test_tokenization_c...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...limitations under the License.   import os import unittest  from transformers.models.bartpho.tokenization_ba...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ...(len(vocab))))         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.monolingual_vocab_file = ...

[View in documentation](test_tokenization_bartpho.py_docs.md)

### `vocab_tokens`

Occurrences: 3

Context: ...cab = ["▁This", "▁is", "▁a", "▁t", "est"]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         cls...

[View in documentation](test_tokenization_bartpho.py_docs.md)

