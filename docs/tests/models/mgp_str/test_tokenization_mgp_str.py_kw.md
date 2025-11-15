# Keywords: test_tokenization_mgp_str.py

**File**: `tests/models/mgp_str/test_tokenization_mgp_str.py`
**Keywords extracted**: 44

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `MgpstrTokenizationTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class MgpstrTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `MgpstrTokenizer`

Occurrences: 4

Context: ...port os import unittest  from transformers import MgpstrTokenizer from transformers.models.mgp_str.tokenization_mgp...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...trTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "alibaba-damo/mgp-str-...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...kenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class MgpstrTokenizationTes...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...ormers.models.mgp_str.tokenization_mgp_str import VOCAB_FILES_NAMES from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `add_special_tokens`

Occurrences: 3

Context: ...en = "[SPECIAL_TOKEN]"                  tokenizer.add_special_tokens({"cls_token": special_token})                 enc...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ..."                  tokenizer.add_special_tokens({"cls_token": special_token})                 encoded_special...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...ids, ids_2)                  tokens_2 = tokenizer.convert_ids_to_tokens(ids)                 self.assertNotEqual(len(toke...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...enize(input_text)                 ids = tokenizer.convert_tokens_to_ids(tokens)                 ids_2 = tokenizer.encode(...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...s(self):         tokenizers = self.get_tokenizers(do_lower_case=False)         for tokenizer in tokenizers:      ...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `encoded_special_token`

Occurrences: 3

Context: ...ens({"cls_token": special_token})                 encoded_special_token = tokenizer.encode([special_token], add_special_t...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... or cls.tmpdirname         return MgpstrTokenizer.from_pretrained(pretrained_name, **kwargs)      def get_input_out...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "alibaba-damo/mgp-str-base"     tokenizer_class...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...pstrTokenizer     test_rust_tokenizer = False     from_pretrained_kwargs = {}     test_seq2seq = False      @classmethod  ...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `get_input_output_texts`

Occurrences: 2

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "tester"  ...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...s(vocab_tokens) + "\n")      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         pre...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `get_tokenizers`

Occurrences: 2

Context: ...d_special_tokens(self):         tokenizers = self.get_tokenizers(do_lower_case=False)         for tokenizer in tok...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `input_text`

Occurrences: 5

Context: ... get_input_output_texts(self, tokenizer):         input_text = "tester"         output_text = "tester"        ...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `json`

Occurrences: 2

Context: ...ons and # limitations under the License.   import json import os import unittest  from transformers impo...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `mgp_str`

Occurrences: 1

Context: ...s import MgpstrTokenizer from transformers.models.mgp_str.tokenization_mgp_str import VOCAB_FILES_NAMES fro...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `output_text`

Occurrences: 4

Context: ...tokenizer):         input_text = "tester"         output_text = "tester"         return input_text, output_text...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...\n")      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         pretrained_name = pretra...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_tokenizers  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...   test_seq2seq = False      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...decoded = tokenizer.decode(encoded_special_token, skip_special_tokens=True)                 self.assertTrue(special_tok...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `special_token`

Occurrences: 4

Context: ...{tokenizer.__class__.__name__}"):                 special_token = "[SPECIAL_TOKEN]"                  tokenizer.ad...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `test_add_special_tokens`

Occurrences: 1

Context: ...tokens_do_lower_case(self):         pass      def test_add_special_tokens(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `test_added_tokens_do_lower_case`

Occurrences: 1

Context: ...on="MGP-STR always lower cases letters.")     def test_added_tokens_do_lower_case(self):         pass      def test_add_special_tok...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `test_internal_consistency`

Occurrences: 1

Context: ...assertTrue(special_token not in decoded)      def test_internal_consistency(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `test_maximum_encoding_length_pair_input`

Occurrences: 1

Context: ...TR tokenizer only handles one sequence.")     def test_maximum_encoding_length_pair_input(self):         pass      @unittest.skip(reason="i...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...nnot be pretokenized in MgpstrTokenizer")     def test_pretokenized_inputs(self):         pass ...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...r-base"     tokenizer_class = MgpstrTokenizer     test_rust_tokenizer = False     from_pretrained_kwargs = {}     test_...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ....testing_utils import require_tokenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...gp_str import VOCAB_FILES_NAMES from transformers.testing_utils import require_tokenizers  from ...test_tokenizat...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `tokenization_mgp_str`

Occurrences: 1

Context: ... MgpstrTokenizer from transformers.models.mgp_str.tokenization_mgp_str import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...m_pretrained_id = "alibaba-damo/mgp-str-base"     tokenizer_class = MgpstrTokenizer     test_rust_tokenizer = False...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...se.   import json import os import unittest  from transformers import MgpstrTokenizer from transformers.models.m...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `transformers.models.mgp_str.tokenization_mgp_str`

Occurrences: 1

Context: ...st  from transformers import MgpstrTokenizer from transformers.models.mgp_str.tokenization_mgp_str import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...okenization_mgp_str import VOCAB_FILES_NAMES from transformers.testing_utils import require_tokenizers  from ...test_tokenizat...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...under the License.   import json import os import unittest  from transformers import MgpstrTokenizer from tr...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ... dict(zip(vocab, range(len(vocab))))          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...u', 'v', 'w', 'x', 'y', 'z']  # fmt: skip         vocab_tokens = dict(zip(vocab, range(len(vocab))))          cl...

[View in documentation](test_tokenization_mgp_str.py_docs.md)

