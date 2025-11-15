# Keywords: test_tokenization_codegen.py

**File**: `tests/models/codegen/test_tokenization_codegen.py`
**Keywords extracted**: 90

---

## Keyword Index

### `CodeGen`

Occurrences: 1

Context: ...kenization with byte-level         # And get both CodeGen and Roberta to work at the same time (mostly an i...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `CodeGenTokenizationTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class CodeGenTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `CodeGenTokenizer`

Occurrences: 7

Context: ...port re import unittest  from transformers import CodeGenTokenizer, CodeGenTokenizerFast from transformers.models.co...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `CodeGenTokenizerFast`

Occurrences: 3

Context: ...ttest  from transformers import CodeGenTokenizer, CodeGenTokenizerFast from transformers.models.codegen.tokenization_cod...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `DistilBert`

Occurrences: 1

Context: ...purpose architectures (BERT, GPT-2, RoBERTa, XLM, DistilBert, XLNet...) for Natural "             "Language Un...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... languages and deep interoperability between Jax, PyTorch and TensorFlow.",             "BERT is designed t...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `Sennrich`

Occurrences: 1

Context: ...     super().setUpClass()          # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...nd deep interoperability between Jax, PyTorch and TensorFlow.",             "BERT is designed to pre-train dee...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...enTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "Salesforce/codegen-35...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class CodeGenTokenizationTe...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...ormers.models.codegen.tokenization_codegen import VOCAB_FILES_NAMES from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...ple input tests                 self.assertRaises(ValueError, tokenizer_r.encode, s, max_length=max_length, pa...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `add_bos_token`

Occurrences: 1

Context: ..._pretrained(self.tmpdirname, bos_token=bos_token, add_bos_token=True)          s = "This is a simple input"      ...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `add_prefix_space`

Occurrences: 7

Context: ...t_tokenizer = True     from_pretrained_kwargs = {"add_prefix_space": True}     test_seq2seq = False      @classmetho...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...l tokens         ids = tokenizer.encode(sequence, add_special_tokens=False, add_prefix_space=True)         rust_ids = ...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ..."input_ids"])         self.assertTrue(0 in out_s["attention_mask"])          # s2         # test automatic padding...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...de(out_s.input_ids)         decode_s2 = tokenizer.batch_decode(out_s2.input_ids)          self.assertTrue(decode...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...      ValueError,                     tokenizer_r.batch_encode_plus,                     s2,                     max_...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `bos_token`

Occurrences: 5

Context: ...)      def test_add_bos_token_slow(self):         bos_token = "$$$"         tokenizer = CodeGenTokenizer.from...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...le input 1", "This is a simple input 2"]          bos_token_id = tokenizer.bos_token_id          out_s = tokeniz...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ..._tokens_map)         text = "lower newer"         bpe_tokens = ["\u0120low", "er", "\u0120", "n", "e", "w", "e...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...2, 15, 19]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      def test_ru...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `decode_s`

Occurrences: 2

Context: ...bos_token_id for o in out_s2.input_ids))          decode_s = tokenizer.decode(out_s.input_ids)         decod...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `decoded_sequences`

Occurrences: 4

Context: ...      encoding = tokenizer(sequences)             decoded_sequences = [tokenizer.decode(seq, skip_special_tokens=True...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `decoded_text`

Occurrences: 2

Context: ...|endoftext|>"), "^'''", '^"""', "\n\n\n"]         decoded_text = tokenizer.decode(input_ids, truncate_before_pat...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `encode_plus`

Occurrences: 2

Context: ...        self.assertRaises(ValueError, tokenizer_r.encode_plus, s, max_length=max_length, padding="max_length") ...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `encoding_data`

Occurrences: 4

Context: ...} # noqa: E501             # fmt: on              encoding_data = encoding.data             self.assertDictEqual(...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `expected_encoding`

Occurrences: 4

Context: ..."input_ids"]]              # fmt: off             expected_encoding = {'input_ids': [[41762, 364, 357, 36234, 1900, 3...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `expected_truncated_text`

Occurrences: 2

Context: ...sult = a\nelse:\n    result = b\n\n\n\n#"         expected_truncated_text = "\nif len_a > len_b:\n      result = a\nelse:\n...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...or cls.tmpdirname         return CodeGenTokenizer.from_pretrained(pretrained_name, **kwargs)      @classmethod     ...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "Salesforce/codegen-350M-mono"     tokenizer_cl...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...nTokenizerFast     test_rust_tokenizer = True     from_pretrained_kwargs = {"add_prefix_space": True}     test_seq2seq = F...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "lower new...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 4

Context: ...trained_name, **kwargs)      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `get_tokenizer`

Occurrences: 2

Context: ...rite("\n".join(merges))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `input_bpe_tokens`

Occurrences: 4

Context: ...t_tokens = tokens + [tokenizer.unk_token]         input_bpe_tokens = [14, 15, 10, 9, 3, 2, 15, 19]         self.asse...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `input_ids`

Occurrences: 20

Context: ...ax_length padding         self.assertEqual(out_s["input_ids"].shape[-1], 30)         self.assertTrue(pad_toke...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "lower newer"         output_text = "lower newe...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `input_tokens`

Occurrences: 4

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + [tokenizer.unk_token]         input_bp...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `json`

Occurrences: 2

Context: ...ons and # limitations under the License.   import json import os import re import unittest  from transfo...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `len_a`

Occurrences: 2

Context: ...esforce/codegen-350M-mono")          text = "\nif len_a > len_b:\n    result = a\nelse:\n    result = b\n...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `len_b`

Occurrences: 2

Context: ...codegen-350M-mono")          text = "\nif len_a > len_b:\n    result = a\nelse:\n    result = b\n\n\n\n#"...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `max_length`

Occurrences: 25

Context: ... string)         pass      def test_padding(self, max_length=15):         for tokenizer, pretrained_name, kwar...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `out_p`

Occurrences: 4

Context: ...True, truncate=True, return_tensors="np")         out_p = tokenizer(*p, padding="max_length", max_length=...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `out_s`

Occurrences: 7

Context: ...   pad_token_id = tokenizer.pad_token_id          out_s = tokenizer(s, padding="max_length", max_length=3...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...izer):         input_text = "lower newer"         output_text = "lower newer"         return input_text, output...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...CodeGenTokenizer.from_pretrained(self.tmpdirname, pad_token="<pad>")          # Simple input         s = "Thi...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...ng", "This is a simple pair"),         ]          pad_token_id = tokenizer.pad_token_id          out_s = tokeniz...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `pretrained_name`

Occurrences: 11

Context: ...es))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...tokenizer(s, padding="max_length", max_length=30, return_tensors="np")         out_s2 = tokenizer(s2, padding=True...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `return_token_type_ids`

Occurrences: 4

Context: ...         # Custom test since this tokenizer takes return_token_type_ids as an init argument for backward compatibility.  ...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...cial_tokens=False, add_prefix_space=True)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `rust_tokenizer`

Occurrences: 7

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer(add_prefix_space=True) ...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ...-mono"     tokenizer_class = CodeGenTokenizer     rust_tokenizer_class = CodeGenTokenizerFast     test_rust_tokenizer = ...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...tokenize(sequence, add_prefix_space=True)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_codegen.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...   test_seq2seq = False      @classmethod     def setUpClass(cls):         super().setUpClass()          # Ada...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...       decoded_sequences = [tokenizer.decode(seq, skip_special_tokens=True) for seq in encoding["input_ids"]]          ...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `special_tokens_map`

Occurrences: 4

Context: ..."\u0120l o", "\u0120lo w", "e r", ""]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file ...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `test_add_bos_token_slow`

Occurrences: 1

Context: ...rtTrue(0 in out_p2["attention_mask"][1])      def test_add_bos_token_slow(self):         bos_token = "$$$"         tokenize...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = CodeGenTokenizer(self....

[View in documentation](test_tokenization_codegen.py_docs.md)

### `test_padding`

Occurrences: 1

Context: ... a space before the string)         pass      def test_padding(self, max_length=15):         for tokenizer, pret...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `test_padding_different_model_input_name`

Occurrences: 1

Context: ...(reason="tokenizer has no padding token")     def test_padding_different_model_input_name(self):         pass      @slow     def test_token...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `test_padding_if_pad_token_set_slow`

Occurrences: 1

Context: ... padding="max_length",                 )      def test_padding_if_pad_token_set_slow(self):         tokenizer = CodeGenTokenizer.from_...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...s), input_bpe_tokens)      @unittest.skip     def test_pretokenized_inputs(self, *args, **kwargs):         # It's very diffi...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ..._to_ids(input_tokens), input_bpe_tokens)      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 4

Context: ...  rust_tokenizer_class = CodeGenTokenizerFast     test_rust_tokenizer = True     from_pretrained_kwargs = {"add_prefix_...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ng_utils import require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...input_name(self):         pass      @slow     def test_tokenizer_integration(self):         # Custom test since this tokenizer...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `test_truncation`

Occurrences: 1

Context: ...os_token) for d in decode_s2))      @slow     def test_truncation(self):         tokenizer = CodeGenTokenizer.from_...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...odegen import VOCAB_FILES_NAMES from transformers.testing_utils import require_tokenizers, slow  from ...test_tok...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...7586, 21831, 18045, 625, 262, 16931, 3290, 13]], 'token_type_ids': [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, ...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `tokenization_codegen`

Occurrences: 1

Context: ...GenTokenizerFast from transformers.models.codegen.tokenization_codegen import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `tokenizer_class`

Occurrences: 6

Context: ...retrained_id = "Salesforce/codegen-350M-mono"     tokenizer_class = CodeGenTokenizer     rust_tokenizer_class = Cod...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `tokenizer_classes`

Occurrences: 4

Context: ...fox jumps over the lazy dog.",         ]          tokenizer_classes = [self.tokenizer_class]         if self.test_rus...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `tokenizer_r`

Occurrences: 7

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...rt json import os import re import unittest  from transformers import CodeGenTokenizer, CodeGenTokenizerFast fro...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `transformers.models.codegen.tokenization_codegen`

Occurrences: 1

Context: ...mport CodeGenTokenizer, CodeGenTokenizerFast from transformers.models.codegen.tokenization_codegen import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...okenization_codegen import VOCAB_FILES_NAMES from transformers.testing_utils import require_tokenizers, slow  from ...test_tok...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `truncate_before_pattern`

Occurrences: 1

Context: ...       decoded_text = tokenizer.decode(input_ids, truncate_before_pattern=truncation_pattern)         self.assertEqual(deco...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `truncation_pattern`

Occurrences: 2

Context: ...       input_ids = tokenizer.encode(text)         truncation_pattern = ["^#", re.escape("<|endoftext|>"), "^'''", '^""...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...License.   import json import os import re import unittest  from transformers import CodeGenTokenizer, CodeG...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `unk_token`

Occurrences: 3

Context: ...w", "e r", ""]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `unlabeled`

Occurrences: 1

Context: ...pre-train deep bidirectional representations from unlabeled text by jointly "             "conditioning on bo...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ..._tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_codegen.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...",             "<|endoftext|>",         ]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_codegen.py_docs.md)

