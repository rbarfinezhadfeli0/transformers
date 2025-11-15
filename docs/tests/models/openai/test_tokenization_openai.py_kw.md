# Keywords: test_tokenization_openai.py

**File**: `tests/models/openai/test_tokenization_openai.py`
**Keywords extracted**: 45

---

## Keyword Index

### `BasicTokenizer`

Occurrences: 1

Context: ...t"     """Tests OpenAIGPTTokenizer that uses BERT BasicTokenizer."""      tokenizer_class = OpenAIGPTTokenizer    ...

[View in documentation](test_tokenization_openai.py_docs.md)

### `OpenAIGPTTokenizationTest`

Occurrences: 2

Context: ... TokenizerTesterMixin   @require_tokenizers class OpenAIGPTTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_openai.py_docs.md)

### `OpenAIGPTTokenizationTestWithSpacy`

Occurrences: 1

Context: ...ire_ftfy @require_spacy @require_tokenizers class OpenAIGPTTokenizationTestWithSpacy(OpenAIGPTTokenizationTest):     """Tests OpenAIGP...

[View in documentation](test_tokenization_openai.py_docs.md)

### `OpenAIGPTTokenizer`

Occurrences: 5

Context: ...port os import unittest  from transformers import OpenAIGPTTokenizer, OpenAIGPTTokenizerFast from transformers.models....

[View in documentation](test_tokenization_openai.py_docs.md)

### `Sennrich`

Occurrences: 1

Context: ...     super().setUpClass()          # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_tokenization_openai.py_docs.md)

### `SpaCy`

Occurrences: 1

Context: ...nTest):     """Tests OpenAIGPTTokenizer that uses SpaCy and ftfy."""      pass ...

[View in documentation](test_tokenization_openai.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...PTTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "openai-community/open...

[View in documentation](test_tokenization_openai.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...kenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class OpenAIGPTTokenization...

[View in documentation](test_tokenization_openai.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...sformers.models.openai.tokenization_openai import VOCAB_FILES_NAMES from transformers.testing_utils import require_ft...

[View in documentation](test_tokenization_openai.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...ple input tests                 self.assertRaises(ValueError, tokenizer_r.encode, s, max_length=max_length, pa...

[View in documentation](test_tokenization_openai.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...      ValueError,                     tokenizer_r.batch_encode_plus,                     s2,                     max_...

[View in documentation](test_tokenization_openai.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...self.merges_file)          text = "lower"         bpe_tokens = ["low", "er</w>"]         tokens = tokenizer.to...

[View in documentation](test_tokenization_openai.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...4, 15, 20]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      def test_pa...

[View in documentation](test_tokenization_openai.py_docs.md)

### `encode_plus`

Occurrences: 2

Context: ...        self.assertRaises(ValueError, tokenizer_r.encode_plus, s, max_length=max_length, padding="max_length") ...

[View in documentation](test_tokenization_openai.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "openai-community/openai-gpt"     """Tests Open...

[View in documentation](test_tokenization_openai.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...             fp.write("\n".join(merges))      def get_input_output_texts(self, tokenizer):         return "lower newer", "...

[View in documentation](test_tokenization_openai.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 1

Context: ...ined_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwargs)                  # Sim...

[View in documentation](test_tokenization_openai.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ...        input_tokens = tokens + ["<unk>"]         input_bpe_tokens = [14, 15, 20]         self.assertListEqual(token...

[View in documentation](test_tokenization_openai.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + ["<unk>"]         input_bpe_tokens = [...

[View in documentation](test_tokenization_openai.py_docs.md)

### `json`

Occurrences: 2

Context: ...ons and # limitations under the License.   import json import os import unittest  from transformers impo...

[View in documentation](test_tokenization_openai.py_docs.md)

### `max_length`

Occurrences: 19

Context: ...s), input_bpe_tokens)      def test_padding(self, max_length=15):         for tokenizer, pretrained_name, kwar...

[View in documentation](test_tokenization_openai.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_openai.py_docs.md)

### `pretrained_name`

Occurrences: 3

Context: ...ding(self, max_length=15):         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_openai.py_docs.md)

### `require_ftfy`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_ftfy, require_spacy, require_tokenizers  from ...test_...

[View in documentation](test_tokenization_openai.py_docs.md)

### `require_spacy`

Occurrences: 2

Context: ...m transformers.testing_utils import require_ftfy, require_spacy, require_tokenizers  from ...test_tokenization_co...

[View in documentation](test_tokenization_openai.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...testing_utils import require_ftfy, require_spacy, require_tokenizers  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_openai.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ..."""      tokenizer_class = OpenAIGPTTokenizer     rust_tokenizer_class = OpenAIGPTTokenizerFast     test_rust_tokenizer ...

[View in documentation](test_tokenization_openai.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...   test_seq2seq = False      @classmethod     def setUpClass(cls):         super().setUpClass()          # Ada...

[View in documentation](test_tokenization_openai.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...     return "lower newer", "lower newer"      def test_full_tokenizer(self):         tokenizer = OpenAIGPTTokenizer(sel...

[View in documentation](test_tokenization_openai.py_docs.md)

### `test_padding`

Occurrences: 1

Context: ..._to_ids(input_tokens), input_bpe_tokens)      def test_padding(self, max_length=15):         for tokenizer, pret...

[View in documentation](test_tokenization_openai.py_docs.md)

### `test_padding_different_model_input_name`

Occurrences: 1

Context: ...(reason="tokenizer has no padding token")     def test_padding_different_model_input_name(self):         pass   @require_ftfy @require_spac...

[View in documentation](test_tokenization_openai.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...rust_tokenizer_class = OpenAIGPTTokenizerFast     test_rust_tokenizer = True     test_seq2seq = False      @classmethod...

[View in documentation](test_tokenization_openai.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ..._ftfy, require_spacy, require_tokenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_openai.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...openai import VOCAB_FILES_NAMES from transformers.testing_utils import require_ftfy, require_spacy, require_token...

[View in documentation](test_tokenization_openai.py_docs.md)

### `tokenization_openai`

Occurrences: 1

Context: ...IGPTTokenizerFast from transformers.models.openai.tokenization_openai import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_openai.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...TTokenizer that uses BERT BasicTokenizer."""      tokenizer_class = OpenAIGPTTokenizer     rust_tokenizer_class = O...

[View in documentation](test_tokenization_openai.py_docs.md)

### `tokenizer_r`

Occurrences: 7

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_openai.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_openai.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...se.   import json import os import unittest  from transformers import OpenAIGPTTokenizer, OpenAIGPTTokenizerFast...

[View in documentation](test_tokenization_openai.py_docs.md)

### `transformers.models.openai.tokenization_openai`

Occurrences: 1

Context: ...t OpenAIGPTTokenizer, OpenAIGPTTokenizerFast from transformers.models.openai.tokenization_openai import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_openai.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...tokenization_openai import VOCAB_FILES_NAMES from transformers.testing_utils import require_ftfy, require_spacy, require_token...

[View in documentation](test_tokenization_openai.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...under the License.   import json import os import unittest  from transformers import OpenAIGPTTokenizer, Ope...

[View in documentation](test_tokenization_openai.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ... 0.2", "l o", "lo w", "e r</w>", ""]          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_openai.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...ider</w>",             "<unk>",         ]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_openai.py_docs.md)

