# Keywords: test_tokenization_deberta.py

**File**: `tests/models/deberta/test_tokenization_deberta.py`
**Keywords extracted**: 57

---

## Keyword Index

### `DebertaTokenizationTest`

Occurrences: 1

Context: ...zation_common import TokenizerTesterMixin   class DebertaTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `DebertaTokenizer`

Occurrences: 2

Context: ...port os import unittest  from transformers import DebertaTokenizer, DebertaTokenizerFast from transformers.models.de...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `DebertaTokenizerFast`

Occurrences: 2

Context: ...ttest  from transformers import DebertaTokenizer, DebertaTokenizerFast from transformers.models.deberta.tokenization_deb...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `Sennrich`

Occurrences: 1

Context: ...     super().setUpClass()          # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...taTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/deberta-bas...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ort slow  from ...test_tokenization_common import TokenizerTesterMixin   class DebertaTokenizationTest(TokenizerTesterMi...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...ormers.models.deberta.tokenization_deberta import VOCAB_FILES_NAMES from transformers.testing_utils import slow  from...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `add_prefix_space`

Occurrences: 2

Context: ...    "sequence builders", add_special_tokens=True, add_prefix_space=False         )         encoded_pair_from_decode ...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ...     text = tokenizer.encode("sequence builders", add_special_tokens=False)         text_2 = tokenizer.encode("multi-s...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..., 0, 0, 0, 0]                 ],                 'attention_mask': [                     [1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ..._tokenizer()         text = "lower newer"         bpe_tokens = ["l", "o", "w", "er", "\u0120", "n", "e", "w", ...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...e         )          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...2, 15, 19]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      def test_to...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `decoded_sequences`

Occurrences: 2

Context: ... = tokenizer(sequences, padding=True)             decoded_sequences = [tokenizer.decode(seq, skip_special_tokens=True...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `encoded_pair_from_decode`

Occurrences: 2

Context: ...ns=True, add_prefix_space=False         )         encoded_pair_from_decode = tokenizer.encode(             "sequence builder...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...s=True, add_prefix_space=False         )          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `encoded_text_from_decode`

Occurrences: 2

Context: ...quence build", add_special_tokens=False)          encoded_text_from_decode = tokenizer.encode(             "sequence builder...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `expected_decoded_sequence`

Occurrences: 2

Context: ...             }             # fmt: on              expected_decoded_sequence = [                 "ALBERT: A Lite BERT for Self...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `expected_encoding`

Occurrences: 2

Context: ..."input_ids"]]              # fmt: off             expected_encoding = {                 'input_ids': [               ...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `expected_token_type_ids`

Occurrences: 2

Context: ...       tokd = tokenizer("Hello", "World")         expected_token_type_ids = [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1]        ...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...cls.tmpdirname         return cls.tokenizer_class.from_pretrained(pretrained_name, **kwargs)      def get_input_out...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/deberta-base"     tokenizer_class = ...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "lower new...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `get_tokenizer`

Occurrences: 3

Context: ...rite("\n".join(merges))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ...t_tokens = tokens + [tokenizer.unk_token]         input_bpe_tokens = [0, 1, 2, 15, 10, 9, 3, 2, 15, 19]         self...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...q, skip_special_tokens=True) for seq in encoding["input_ids"]]              # fmt: off             expected_e...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "lower newer"         output_text = "lower newe...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + [tokenizer.unk_token]         input_bp...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `json`

Occurrences: 2

Context: ...ons and # limitations under the License.   import json import os import unittest  from transformers impo...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `merges_file`

Occurrences: 3

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...izer):         input_text = "lower newer"         output_text = "lower newer"         return input_text, output...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...es))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ...bertaTokenizer     test_rust_tokenizer = True     rust_tokenizer_class = DebertaTokenizerFast      @classmethod     def ...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ... = DebertaTokenizerFast      @classmethod     def setUpClass(cls):         super().setUpClass()          # Ada...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...       decoded_sequences = [tokenizer.decode(seq, skip_special_tokens=True) for seq in encoding["input_ids"]]          ...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `slow`

Occurrences: 3

Context: ...ILES_NAMES from transformers.testing_utils import slow  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `special_tokens_map`

Occurrences: 2

Context: ..."\u0120l o", "\u0120lo w", "e r", ""]         cls.special_tokens_map = {"unk_token": "[UNK]"}          cls.vocab_file ...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 2

Context: ...-base"     tokenizer_class = DebertaTokenizer     test_rust_tokenizer = True     rust_tokenizer_class = DebertaTokenize...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...ds"], expected_token_type_ids)      @slow     def test_sequence_builders(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `test_token_type_ids`

Occurrences: 1

Context: ..._to_ids(input_tokens), input_bpe_tokens)      def test_token_type_ids(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...m transformers.testing_utils import slow  from ...test_tokenization_common import TokenizerTesterMixin   class DebertaTokeni...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...ir == encoded_pair_from_decode      @slow     def test_tokenizer_integration(self):         tokenizer_classes = [self.tokenize...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...eberta import VOCAB_FILES_NAMES from transformers.testing_utils import slow  from ...test_tokenization_common imp...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...1, 1, 1, 1, 1]         self.assertListEqual(tokd["token_type_ids"], expected_token_type_ids)      @slow     def te...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `tokenization_deberta`

Occurrences: 1

Context: ...rtaTokenizerFast from transformers.models.deberta.tokenization_deberta import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `tokenizer_class`

Occurrences: 6

Context: ...from_pretrained_id = "microsoft/deberta-base"     tokenizer_class = DebertaTokenizer     test_rust_tokenizer = True...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `tokenizer_classes`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         tokenizer_classes = [self.tokenizer_class]         if self.test_rus...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...se.   import json import os import unittest  from transformers import DebertaTokenizer, DebertaTokenizerFast fro...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `transformers.models.deberta.tokenization_deberta`

Occurrences: 1

Context: ...mport DebertaTokenizer, DebertaTokenizerFast from transformers.models.deberta.tokenization_deberta import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...okenization_deberta import VOCAB_FILES_NAMES from transformers.testing_utils import slow  from ...test_tokenization_common imp...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...under the License.   import json import os import unittest  from transformers import DebertaTokenizer, Deber...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ...w", "e r", ""]         cls.special_tokens_map = {"unk_token": "[UNK]"}          cls.vocab_file = os.path.join...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ..._tokens_map = {"unk_token": "[UNK]"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_deberta.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...120wider",             "[UNK]",         ]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_deberta.py_docs.md)

