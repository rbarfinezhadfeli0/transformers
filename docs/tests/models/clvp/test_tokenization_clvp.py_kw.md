# Keywords: test_tokenization_clvp.py

**File**: `tests/models/clvp/test_tokenization_clvp.py`
**Keywords extracted**: 93

---

## Keyword Index

### `ClvpTokenizationTest`

Occurrences: 1

Context: ..._common import TokenizerTesterMixin, slow   class ClvpTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `ClvpTokenizer`

Occurrences: 7

Context: ...port os import unittest  from transformers import ClvpTokenizer  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `DistilBert`

Occurrences: 1

Context: ...eneral-purpose architectures (BERT, RoBERTa, XLM, DistilBert, XLNet...) for Natural "             "Language Un...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...   "models and deep interoperability between Jax, PyTorch and TensorFlow.",             "BERT is designed t...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `Sennrich`

Occurrences: 1

Context: ...     super().setUpClass()          # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...nd deep interoperability between Jax, PyTorch and TensorFlow.",             "BERT is designed to pre-train dee...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...vpTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "susnato/clvp_dev"    ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...okenizer  from ...test_tokenization_common import TokenizerTesterMixin, slow   class ClvpTokenizationTest(TokenizerTeste...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...ple input tests                 self.assertRaises(ValueError, tokenizer_r.encode, s, max_length=max_length, pa...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `add_bos_token`

Occurrences: 1

Context: ...nizers = [self.get_tokenizer(do_lower_case=False, add_bos_token=True)]         for tokenizer in tokenizers:      ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `add_prefix_space`

Occurrences: 7

Context: ..._tokenizer = False     from_pretrained_kwargs = {"add_prefix_space": True}     test_seq2seq = False     test_sentenc...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `add_special_tokens`

Occurrences: 9

Context: ...000, 1000, 1000, 1000]                  tokenizer.add_special_tokens({"cls_token": special_token})                 enc...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ..."input_ids"])         self.assertTrue(0 in out_s["attention_mask"])          # s2         # test automatic padding...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...      ValueError,                     tokenizer_r.batch_encode_plus,                     s2,                     max_...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ..._tokens_map)         text = "lower newer"         bpe_tokens = ["l", "o", "w", "er", "[SPACE]", "n", "e", "w",...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ...]                  tokenizer.add_special_tokens({"cls_token": special_token})                 encoded_special...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `clvp_dev`

Occurrences: 3

Context: ...test.TestCase):     from_pretrained_id = "susnato/clvp_dev"     tokenizer_class = ClvpTokenizer     test_rus...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ..., 19]         self.assertListEqual(rust_tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      # Copied fr...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `do_lower_case`

Occurrences: 2

Context: ...nizers: list[ClvpTokenizer] = self.get_tokenizers(do_lower_case=False)         for tokenizer in tokenizers:      ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `encode_plus`

Occurrences: 3

Context: ...        self.assertRaises(ValueError, tokenizer_r.encode_plus, s, max_length=max_length, padding="max_length") ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `encoded_sequence`

Occurrences: 3

Context: ...quence_1 = "This one too please."                 encoded_sequence = tokenizer.encode(sequence_0, add_special_tokens...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `encoded_sequence_dict`

Occurrences: 3

Context: ...ence_1, add_special_tokens=False)                 encoded_sequence_dict = tokenizer.encode_plus(                     sequ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `encoded_sequence_w_special`

Occurrences: 3

Context: ...kens_mask=True,                 )                 encoded_sequence_w_special = encoded_sequence_dict["input_ids"]             ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `encoded_special_token`

Occurrences: 3

Context: ...ens({"cls_token": special_token})                 encoded_special_token = tokenizer.encode(                     [special_...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...lazy dog.",         ]          # fmt: off         expected_encoding = {'input_ids': [[144,  43,  32,  87,  26, 173,  ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `filtered_sequence`

Occurrences: 4

Context: ...len(encoded_sequence_w_special))                  filtered_sequence = [                     (x if not special_tokens_...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...me or cls.tmpdirname         return ClvpTokenizer.from_pretrained(pretrained_name, **kwargs)      # Copied from tra...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "susnato/clvp_dev"     tokenizer_class = ClvpTo...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...ClvpTokenizer     test_rust_tokenizer = False     from_pretrained_kwargs = {"add_prefix_space": True}     test_seq2seq = F...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `get_input_output_texts`

Occurrences: 2

Context: ....gpt2.test_tokenization_gpt2.GPT2TokenizationTest.get_input_output_texts     def get_input_output_texts(self, tokenizer): ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 3

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer(add_prefix_space=True)          sequence = "lower...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ....gpt2.test_tokenization_gpt2.GPT2TokenizationTest.get_tokenizer with GPT2->Clvp     @classmethod     def get_toke...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `get_tokenizers`

Occurrences: 2

Context: ...):         tokenizers: list[ClvpTokenizer] = self.get_tokenizers(do_lower_case=False)         for tokenizer in tok...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `input_bpe_tokens`

Occurrences: 4

Context: ...ens = tokens + [rust_tokenizer.unk_token]         input_bpe_tokens = [14, 15, 10, 9, 3, 2, 15, 19]         self.asse...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ...ax_length padding         self.assertEqual(out_s["input_ids"].shape[-1], 30)         self.assertTrue(pad_toke...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "lower newer"         output_text = "lower[SPAC...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `input_tokens`

Occurrences: 4

Context: ...ids)          # Testing the unknown token         input_tokens = tokens + [rust_tokenizer.unk_token]         inp...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `json`

Occurrences: 3

Context: ...ons and # limitations under the License.   import json import os import unittest  from transformers impo...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `max_length`

Occurrences: 25

Context: ...ationTest.test_padding     def test_padding(self, max_length=15):         for tokenizer, pretrained_name, kwar...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `merges_file`

Occurrences: 3

Context: ...th.join(cls.tmpdirname, "vocab.json")         cls.merges_file = os.path.join(cls.tmpdirname, "merges.txt")     ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `model_name`

Occurrences: 1

Context: ...s=sequences, expected_encoding=expected_encoding, model_name="susnato/clvp_dev", padding=True         ) ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `out_p`

Occurrences: 4

Context: ...True, truncate=True, return_tensors="np")         out_p = tokenizer(*p, padding="max_length", max_length=...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `out_s`

Occurrences: 4

Context: ...   pad_token_id = tokenizer.pad_token_id          out_s = tokenizer(s, padding="max_length", max_length=3...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...izer):         input_text = "lower newer"         output_text = "lower[SPACE]newer"         return input_text, ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ... = ClvpTokenizer.from_pretrained(self.tmpdirname, pad_token="<pad>")          # Simple input         s = "Thi...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...ng", "This is a simple pair"),         ]          pad_token_id = tokenizer.pad_token_id          out_s = tokeniz...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `pretrained_name`

Occurrences: 7

Context: ...>Clvp     @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ...     add_special_tokens=True,                     return_special_tokens_mask=True,                 )                 encoded_s...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...tokenizer(s, padding="max_length", max_length=30, return_tensors="np")         out_s2 = tokenizer(s2, padding=True...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...ong other place         output = tokenizer(seq_0, return_token_type_ids=True, add_special_tokens=True)         self.asser...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...cial_tokens=False, add_prefix_space=True)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `rust_tokenizer`

Occurrences: 7

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer(add_prefix_space=True) ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...tokenize(sequence, add_prefix_space=True)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_clvp.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...iece_ignore_case = True      @classmethod     def setUpClass(cls):         super().setUpClass()          # Ada...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...decoded = tokenizer.decode(encoded_special_token, skip_special_tokens=True)                 self.assertTrue(special_tok...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `special_token`

Occurrences: 4

Context: ...{tokenizer.__class__.__name__}"):                 special_token = "[SPECIAL_TOKEN]"                 special_token...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `special_token_box`

Occurrences: 2

Context: ...special_token = "[SPECIAL_TOKEN]"                 special_token_box = [1000, 1000, 1000, 1000]                  token...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `special_tokens_map`

Occurrences: 3

Context: ..."\u0120l o", "\u0120lo w", "e r", ""]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `special_tokens_mask`

Occurrences: 4

Context: ...ncoded_sequence_dict["input_ids"]                 special_tokens_mask = encoded_sequence_dict["special_tokens_mask"]   ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `test_add_special_tokens`

Occurrences: 2

Context: ..._tokenization_layoutxlm.LayoutXLMTokenizationTest.test_add_special_tokens     def test_add_special_tokens(self):         to...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...lf.assertIn(0, output["token_type_ids"])      def test_full_tokenizer(self):         tokenizer = ClvpTokenizer(self.voc...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `test_outputs_with_numbers`

Occurrences: 1

Context: ...put_tokens), input_bpe_tokens)      @slow     def test_outputs_with_numbers(self):         text = "hello and this is an examp...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `test_padding`

Occurrences: 2

Context: ....gpt2.test_tokenization_gpt2.GPT2TokenizationTest.test_padding     def test_padding(self, max_length=15):       ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `test_padding_if_pad_token_set_slow`

Occurrences: 2

Context: ....gpt2.test_tokenization_gpt2.GPT2TokenizationTest.test_padding_if_pad_token_set_slow     def test_padding_if_pad_token_set_slow(self):...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 2

Context: ....gpt2.test_tokenization_gpt2.GPT2TokenizationTest.test_rust_and_python_full_tokenizers     def test_rust_and_python_full_tokenizers(self...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...clvp_dev"     tokenizer_class = ClvpTokenizer     test_rust_tokenizer = False     from_pretrained_kwargs = {"add_prefix...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `test_sentencepiece_ignore_case`

Occurrences: 1

Context: ...prefix_space": True}     test_seq2seq = False     test_sentencepiece_ignore_case = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `test_special_tokens_mask_input_pairs_and_bos_token`

Occurrences: 2

Context: ....gpt2.test_tokenization_gpt2.GPT2TokenizationTest.test_special_tokens_mask_input_pairs_and_bos_token     def test_special_tokens_mask_input_pairs_and_...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `test_token_type_ids`

Occurrences: 1

Context: ...ual(encoded_sequence, filtered_sequence)      def test_token_type_ids(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...  from transformers import ClvpTokenizer  from ...test_tokenization_common import TokenizerTesterMixin, slow   class ClvpTok...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `test_tokenization_layoutxlm`

Occurrences: 1

Context: ...# Copied from transformers.tests.models.layoutxlm.test_tokenization_layoutxlm.LayoutXLMTokenizationTest.test_add_special_tokens...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...okens=False), EXPECTED_OUTPUT)      @slow     def test_tokenizer_integration(self):         sequences = [             "Transfo...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `token_ids`

Occurrences: 1

Context: ... 1 are tagged         # respectively with 0 and 1 token_ids         # (regardless of whether the model use to...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ial_tokens=True)         self.assertIn(0, output["token_type_ids"])      def test_full_tokenizer(self):         to...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...:     from_pretrained_id = "susnato/clvp_dev"     tokenizer_class = ClvpTokenizer     test_rust_tokenizer = False  ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...                }         # fmt: on          self.tokenizer_integration_test_util(             sequences=sequences, expected_encodi...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `tokenizer_r`

Occurrences: 7

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...se.   import json import os import unittest  from transformers import ClvpTokenizer  from ...test_tokenization_c...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `transformers.tests.models.gpt2.test_tokenization_gpt2.GPT2TokenizationTest.get_input_output_texts`

Occurrences: 1

Context: ...ned(pretrained_name, **kwargs)      # Copied from transformers.tests.models.gpt2.test_tokenization_gpt2.GPT2TokenizationTest.get_input_output_texts     def get_input_output_texts(self, tokenizer): ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `transformers.tests.models.gpt2.test_tokenization_gpt2.GPT2TokenizationTest.get_tokenizer`

Occurrences: 1

Context: ...   fp.write("\n".join(merges))      # Copied from transformers.tests.models.gpt2.test_tokenization_gpt2.GPT2TokenizationTest.get_tokenizer with GPT2->Clvp     @classmethod     def get_toke...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `transformers.tests.models.gpt2.test_tokenization_gpt2.GPT2TokenizationTest.test_padding`

Occurrences: 1

Context: ...put_tokens), input_bpe_tokens)      # Copied from transformers.tests.models.gpt2.test_tokenization_gpt2.GPT2TokenizationTest.test_padding     def test_padding(self, max_length=15):       ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `transformers.tests.models.gpt2.test_tokenization_gpt2.GPT2TokenizationTest.test_padding_if_pad_token_set_slow`

Occurrences: 1

Context: ...max_length",                 )      # Copied from transformers.tests.models.gpt2.test_tokenization_gpt2.GPT2TokenizationTest.test_padding_if_pad_token_set_slow     def test_padding_if_pad_token_set_slow(self):...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `transformers.tests.models.gpt2.test_tokenization_gpt2.GPT2TokenizationTest.test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...(special_token not in decoded)      # Copied from transformers.tests.models.gpt2.test_tokenization_gpt2.GPT2TokenizationTest.test_rust_and_python_full_tokenizers     def test_rust_and_python_full_tokenizers(self...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `transformers.tests.models.gpt2.test_tokenization_gpt2.GPT2TokenizationTest.test_special_tokens_mask_input_pairs_and_bos_token`

Occurrences: 1

Context: ...n out_p2["attention_mask"][1])      # Copied from transformers.tests.models.gpt2.test_tokenization_gpt2.GPT2TokenizationTest.test_special_tokens_mask_input_pairs_and_bos_token     def test_special_tokens_mask_input_pairs_and_...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `transformers.tests.models.layoutxlm.test_tokenization_layoutxlm.LayoutXLMTokenizationTest.test_add_special_tokens`

Occurrences: 1

Context: ...return input_text, output_text      # Copied from transformers.tests.models.layoutxlm.test_tokenization_layoutxlm.LayoutXLMTokenizationTest.test_add_special_tokens     def test_add_special_tokens(self):         to...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...under the License.   import json import os import unittest  from transformers import ClvpTokenizer  from ......

[View in documentation](test_tokenization_clvp.py_docs.md)

### `unk_token`

Occurrences: 3

Context: ...w", "e r", ""]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `unlabeled`

Occurrences: 1

Context: ...pre-train deep bidirectional representations from unlabeled text by jointly "             "conditioning on bo...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ..._tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join(cls.tmpdirname, "vocab.json")     ...

[View in documentation](test_tokenization_clvp.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...text|>",             "[SPACE]",         ]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_clvp.py_docs.md)

