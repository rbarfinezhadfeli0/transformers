# Keywords: test_tokenization_biogpt.py

**File**: `tests/models/biogpt/test_tokenization_biogpt.py`
**Keywords extracted**: 37

---

## Keyword Index

### `BioGptTokenizationTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_sacremoses class BioGptTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `BioGptTokenizer`

Occurrences: 4

Context: ...gpt.tokenization_biogpt import VOCAB_FILES_NAMES, BioGptTokenizer from transformers.testing_utils import require_sa...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `Sennrich`

Occurrences: 2

Context: ...     super().setUpClass()          # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ptTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/biogpt"    ...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...es, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_sacremoses class BioGptTokenizationTes...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...sformers.models.biogpt.tokenization_biogpt import VOCAB_FILES_NAMES, BioGptTokenizer from transformers.testing_utils ...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...     text = tokenizer.encode("sequence builders", add_special_tokens=False)         text_2 = tokenizer.encode("multi-s...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...self.merges_file)          text = "lower"         bpe_tokens = ["low", "er</w>"]         tokens = tokenizer.to...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...kens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...4, 15, 20]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      @slow     d...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...quence build", add_special_tokens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ilders(self):         tokenizer = BioGptTokenizer.from_pretrained("microsoft/biogpt")          text = tokenizer.enc...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/biogpt"     tokenizer_class = BioGpt...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...             fp.write("\n".join(merges))      def get_input_output_texts(self, tokenizer):         input_text = "lower new...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ...        input_tokens = tokens + ["<unk>"]         input_bpe_tokens = [14, 15, 20]         self.assertListEqual(token...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "lower newer"         output_text = "lower newe...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + ["<unk>"]         input_bpe_tokens = [...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `json`

Occurrences: 2

Context: ...ons and # limitations under the License.   import json import os import unittest  from transformers.mode...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...izer):         input_text = "lower newer"         output_text = "lower newer"         return input_text, output...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `require_sacremoses`

Occurrences: 2

Context: ...tTokenizer from transformers.testing_utils import require_sacremoses, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()          # Ada...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         """Adapted from Sennrich et al. 20...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...biogpt"     tokenizer_class = BioGptTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...put_tokens), input_bpe_tokens)      @slow     def test_sequence_builders(self):         tokenizer = BioGptTokenizer.from_p...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ng_utils import require_sacremoses, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_sacremoses...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...AB_FILES_NAMES, BioGptTokenizer from transformers.testing_utils import require_sacremoses, slow  from ...test_tok...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `tokenization_biogpt`

Occurrences: 1

Context: ... import unittest  from transformers.models.biogpt.tokenization_biogpt import VOCAB_FILES_NAMES, BioGptTokenizer from tr...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...:     from_pretrained_id = "microsoft/biogpt"     tokenizer_class = BioGptTokenizer     test_rust_tokenizer = False...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `transformers.models.biogpt.tokenization_biogpt`

Occurrences: 1

Context: ...se.   import json import os import unittest  from transformers.models.biogpt.tokenization_biogpt import VOCAB_FILES_NAMES, BioGptTokenizer from tr...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...pt import VOCAB_FILES_NAMES, BioGptTokenizer from transformers.testing_utils import require_sacremoses, slow  from ...test_tok...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...under the License.   import json import os import unittest  from transformers.models.biogpt.tokenization_bio...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ...3", "lo w 1456", "e r</w> 1789", ""]          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_biogpt.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...ider</w>",             "<unk>",         ]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_biogpt.py_docs.md)

