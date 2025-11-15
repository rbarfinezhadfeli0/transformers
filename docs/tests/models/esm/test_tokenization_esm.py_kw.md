# Keywords: test_tokenization_esm.py

**File**: `tests/models/esm/test_tokenization_esm.py`
**Keywords extracted**: 45

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...s_token": "[EOS]"}), 2)         self.assertRaises(AssertionError, tokenizer.add_special_tokens, {"additional_speci...

[View in documentation](test_tokenization_esm.py_docs.md)

### `ESMTokenizationTest`

Occurrences: 1

Context: ...eTrainedTokenizerBase   @require_tokenizers class ESMTokenizationTest(unittest.TestCase):     tokenizer_class = EsmToke...

[View in documentation](test_tokenization_esm.py_docs.md)

### `EsmTokenizer`

Occurrences: 2

Context: ...ls.esm.tokenization_esm import VOCAB_FILES_NAMES, EsmTokenizer from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_esm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_esm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...izers from transformers.tokenization_utils import PreTrainedTokenizer from transformers.tokenization_utils_base import ...

[View in documentation](test_tokenization_esm.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ... from transformers.tokenization_utils_base import PreTrainedTokenizerBase   @require_tokenizers class ESMTokenizationTest(u...

[View in documentation](test_tokenization_esm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ire_tokenizers class ESMTokenizationTest(unittest.TestCase):     tokenizer_class = EsmTokenizer      @classm...

[View in documentation](test_tokenization_esm.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...m transformers.models.esm.tokenization_esm import VOCAB_FILES_NAMES, EsmTokenizer from transformers.testing_utils imp...

[View in documentation](test_tokenization_esm.py_docs.md)

### `add_special_tokens`

Occurrences: 5

Context: ...cab_size + 3)          self.assertEqual(tokenizer.add_special_tokens({}), 0)         self.assertEqual(tokenizer.add_sp...

[View in documentation](test_tokenization_esm.py_docs.md)

### `add_tokens`

Occurrences: 3

Context: ...len(tokenizer)         self.assertEqual(tokenizer.add_tokens(""), 0)         self.assertEqual(tokenizer.add_to...

[View in documentation](test_tokenization_esm.py_docs.md)

### `additional_special_tokens`

Occurrences: 6

Context: ...s(AssertionError, tokenizer.add_special_tokens, {"additional_special_tokens": "<testtoken1>"})         self.assertEqual(token...

[View in documentation](test_tokenization_esm.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...  self.assertEqual(tokenizer.add_special_tokens({"bos_token": "[BOS]", "eos_token": "[EOS]"}), 2)         sel...

[View in documentation](test_tokenization_esm.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ..."V", "S"])         self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [4, 5, 6, 7, 8])      def test_tokenizer...

[View in documentation](test_tokenization_esm.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...enizer.add_special_tokens({"bos_token": "[BOS]", "eos_token": "[EOS]"}), 2)         self.assertRaises(Asserti...

[View in documentation](test_tokenization_esm.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...cls.tmpdirname         return cls.tokenizer_class.from_pretrained(pretrained_name, **kwargs)      def test_tokenize...

[View in documentation](test_tokenization_esm.py_docs.md)

### `get_tokenizer`

Occurrences: 2

Context: ...ist[PreTrainedTokenizerBase]:         return [cls.get_tokenizer(**kwargs)]      @classmethod     def get_tokenize...

[View in documentation](test_tokenization_esm.py_docs.md)

### `get_tokenizers`

Occurrences: 2

Context: ....join([x + "\n" for x in vocab_tokens]))      def get_tokenizers(cls, **kwargs) -> list[PreTrainedTokenizerBase]: ...

[View in documentation](test_tokenization_esm.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...kens_batch = tokenizer(seq_batch, padding=False)["input_ids"]          self.assertListEqual(tokens_batch, [[0...

[View in documentation](test_tokenization_esm.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...gs)]      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs) -> PreTrainedTokenizer:         p...

[View in documentation](test_tokenization_esm.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...mTokenizer from transformers.testing_utils import require_tokenizers from transformers.tokenization_utils import PreTr...

[View in documentation](test_tokenization_esm.py_docs.md)

### `seq_batch`

Occurrences: 4

Context: ... = self.tokenizer_class(self.vocab_file)          seq_batch = ["LAGVS", "WCB"]         tokens_batch = tokeniz...

[View in documentation](test_tokenization_esm.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...er_class = EsmTokenizer      @classmethod     def setUpClass(cls):         super().setUpClass()          cls.t...

[View in documentation](test_tokenization_esm.py_docs.md)

### `special_tokens_map`

Occurrences: 3

Context: ...)         self.assertIn("<testtoken3>", tokenizer.special_tokens_map["additional_special_tokens"])         self.assert...

[View in documentation](test_tokenization_esm.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...limitations under the License.   import os import tempfile import unittest  from transformers.models.esm.tok...

[View in documentation](test_tokenization_esm.py_docs.md)

### `test_add_tokens`

Occurrences: 1

Context: ...assertEqual(token_2[0], SPECIAL_TOKEN_2)      def test_add_tokens(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_esm.py_docs.md)

### `test_tokenize_special_tokens`

Occurrences: 1

Context: ... 6, 7, 8, 2], [0, 22, 23, 25, 2, 1, 1]])      def test_tokenize_special_tokens(self):         """Test `tokenize` with special to...

[View in documentation](test_tokenization_esm.py_docs.md)

### `test_tokenizer_call_no_pad`

Occurrences: 1

Context: ...izer.encode(seq), [0, 4, 5, 6, 7, 8, 2])      def test_tokenizer_call_no_pad(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_esm.py_docs.md)

### `test_tokenizer_call_pad`

Occurrences: 1

Context: ... 4, 5, 6, 7, 8, 2], [0, 22, 23, 25, 2]])      def test_tokenizer_call_pad(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_esm.py_docs.md)

### `test_tokenizer_encode_single`

Occurrences: 1

Context: ..._tokens_to_ids(tokens), [4, 5, 6, 7, 8])      def test_tokenizer_encode_single(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_esm.py_docs.md)

### `test_tokenizer_single_example`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def test_tokenizer_single_example(self):         tokenizer = self.tokenizer_class(s...

[View in documentation](test_tokenization_esm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...VOCAB_FILES_NAMES, EsmTokenizer from transformers.testing_utils import require_tokenizers from transformers.token...

[View in documentation](test_tokenization_esm.py_docs.md)

### `tokenization_esm`

Occurrences: 1

Context: ...ile import unittest  from transformers.models.esm.tokenization_esm import VOCAB_FILES_NAMES, EsmTokenizer from trans...

[View in documentation](test_tokenization_esm.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...utils import require_tokenizers from transformers.tokenization_utils import PreTrainedTokenizer from transformers.toke...

[View in documentation](test_tokenization_esm.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...tils import PreTrainedTokenizer from transformers.tokenization_utils_base import PreTrainedTokenizerBase   @require_tokeniz...

[View in documentation](test_tokenization_esm.py_docs.md)

### `tokenizer_class`

Occurrences: 7

Context: ...class ESMTokenizationTest(unittest.TestCase):     tokenizer_class = EsmTokenizer      @classmethod     def setUpCla...

[View in documentation](test_tokenization_esm.py_docs.md)

### `tokens_batch`

Occurrences: 4

Context: ...le)          seq_batch = ["LAGVS", "WCB"]         tokens_batch = tokenizer(seq_batch, padding=False)["input_ids"...

[View in documentation](test_tokenization_esm.py_docs.md)

### `transformers.models.esm.tokenization_esm`

Occurrences: 1

Context: ...  import os import tempfile import unittest  from transformers.models.esm.tokenization_esm import VOCAB_FILES_NAMES, EsmTokenizer from trans...

[View in documentation](test_tokenization_esm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...n_esm import VOCAB_FILES_NAMES, EsmTokenizer from transformers.testing_utils import require_tokenizers from transformers.token...

[View in documentation](test_tokenization_esm.py_docs.md)

### `transformers.tokenization_utils`

Occurrences: 1

Context: ...mers.testing_utils import require_tokenizers from transformers.tokenization_utils import PreTrainedTokenizer from transformers.toke...

[View in documentation](test_tokenization_esm.py_docs.md)

### `transformers.tokenization_utils_base`

Occurrences: 1

Context: ...okenization_utils import PreTrainedTokenizer from transformers.tokenization_utils_base import PreTrainedTokenizerBase   @require_tokeniz...

[View in documentation](test_tokenization_esm.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...r the License.   import os import tempfile import unittest  from transformers.models.esm.tokenization_esm im...

[View in documentation](test_tokenization_esm.py_docs.md)

### `vocab_file`

Occurrences: 8

Context: ...", "<null_1>", "<mask>"]  # fmt: skip         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_esm.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ... = self.tokenizer_class(self.vocab_file)          vocab_size = len(tokenizer)         self.assertEqual(tokeniz...

[View in documentation](test_tokenization_esm.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...      cls.tmpdirname = tempfile.mkdtemp()         vocab_tokens: list[str] = ["<cls>", "<pad>", "<eos>", "<unk>",...

[View in documentation](test_tokenization_esm.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...th open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:             vocab_writer.write("".join([x + "\n"...

[View in documentation](test_tokenization_esm.py_docs.md)

