# Keywords: test_tokenization_gpt2.py

**File**: `tests/models/gpt2/test_tokenization_gpt2.py`
**Keywords extracted**: 95

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 6

Context: ...port os import unittest  from transformers import AutoTokenizer, GPT2Tokenizer, GPT2TokenizerFast from transforme...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `GPT2TokenizationTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class GPT2TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `OPTTokenizationTest`

Occurrences: 1

Context: ...sequence)),         )   @require_tokenizers class OPTTokenizationTest(unittest.TestCase):     def test_serialize_deseri...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `Sennrich`

Occurrences: 1

Context: ...     super().setUpClass()          # Adapted from Sennrich et al. 2015 and https://github.com/rsennrich/subw...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...T2TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "openai-community/gpt2...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...kenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class GPT2TokenizationTest(...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...transformers.models.gpt2.tokenization_gpt2 import VOCAB_FILES_NAMES from transformers.testing_utils import require_ti...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...ple input tests                 self.assertRaises(ValueError, tokenizer_r.encode, s, max_length=max_length, pa...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `add_bos_token`

Occurrences: 2

Context: ..._pretrained(self.tmpdirname, bos_token=bos_token, add_bos_token=True)          s = "This is a simple input"      ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `add_prefix_space`

Occurrences: 7

Context: ...t_tokenizer = True     from_pretrained_kwargs = {"add_prefix_space": True}     test_seq2seq = False      @classmetho...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `add_special_tokens`

Occurrences: 5

Context: ...l tokens         ids = tokenizer.encode(sequence, add_special_tokens=False, add_prefix_space=True)         rust_ids = ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ..."input_ids"])         self.assertTrue(0 in out_s["attention_mask"])          # s2         # test automatic padding...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...de(out_s.input_ids)         decode_s2 = tokenizer.batch_decode(out_s2.input_ids)          self.assertTrue(decode...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...      ValueError,                     tokenizer_r.batch_encode_plus,                     s2,                     max_...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `bos_token`

Occurrences: 6

Context: ...)      def test_add_bos_token_slow(self):         bos_token = "$$$"         tokenizer = GPT2Tokenizer.from_pr...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...le input 1", "This is a simple input 2"]          bos_token_id = tokenizer.bos_token_id          out_s = tokeniz...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ..._tokens_map)         text = "lower newer"         bpe_tokens = ["\u0120low", "er", "\u0120", "n", "e", "w", "e...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `convert_tiktoken_to_fast`

Occurrences: 2

Context: ...   from transformers.integrations.tiktoken import convert_tiktoken_to_fast          encoding = encoding_name_for_model("gpt2...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...2, 15, 19]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      def test_ru...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `decode_s`

Occurrences: 2

Context: ...bos_token_id for o in out_s2.input_ids))          decode_s = tokenizer.decode(out_s.input_ids)         decod...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...lemented         tokenizers = [self.get_tokenizer(do_lower_case=False, add_bos_token=True)]         for tokenizer...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `encode_plus`

Occurrences: 3

Context: ...        self.assertRaises(ValueError, tokenizer_r.encode_plus, s, max_length=max_length, padding="max_length") ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `encoded_sequence`

Occurrences: 3

Context: ...quence_1 = "This one too please."                 encoded_sequence = tokenizer.encode(sequence_0, add_special_tokens...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `encoded_sequence_dict`

Occurrences: 3

Context: ...ence_1, add_special_tokens=False)                 encoded_sequence_dict = tokenizer.encode_plus(                     sequ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `encoded_sequence_w_special`

Occurrences: 3

Context: ...kens_mask=True,                 )                 encoded_sequence_w_special = encoded_sequence_dict["input_ids"]             ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `encoding_name_for_model`

Occurrences: 2

Context: ...tion_tiktoken(self):         from tiktoken import encoding_name_for_model          from transformers.integrations.tiktoken ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `filtered_sequence`

Occurrences: 4

Context: ...len(encoded_sequence_w_special))                  filtered_sequence = [                     (x if not special_tokens_...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...me or cls.tmpdirname         return GPT2Tokenizer.from_pretrained(pretrained_name, **kwargs)      @classmethod     ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "openai-community/gpt2"     tokenizer_class = G...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...2TokenizerFast     test_rust_tokenizer = True     from_pretrained_kwargs = {"add_prefix_space": True}     test_seq2seq = F...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `from_slow`

Occurrences: 2

Context: ...utoTokenizer.from_pretrained("facebook/opt-350m", from_slow=True)         text = "A photo of a cat"          ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         input_text = "lower new...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 4

Context: ...trained_name, **kwargs)      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `get_tokenizer`

Occurrences: 3

Context: ...rite("\n".join(merges))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `get_tokenizers`

Occurrences: 1

Context: ...d_bos_token(self):         # TODO: change to self.get_tokenizers() when the fast version is implemented         to...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ... "bos"         tokenizer.bos_token_id = tokenizer.get_vocab()["bos"]          text = "A photo of a cat"      ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `input_bpe_tokens`

Occurrences: 4

Context: ...t_tokens = tokens + [tokenizer.unk_token]         input_bpe_tokens = [14, 15, 10, 9, 3, 2, 15, 19]         self.asse...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...ax_length padding         self.assertEqual(out_s["input_ids"].shape[-1], 30)         self.assertTrue(pad_toke...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "lower newer"         output_text = "lower newe...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `input_tokens`

Occurrences: 4

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens + [tokenizer.unk_token]         input_bp...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `is_fast`

Occurrences: 1

Context: ...rained("./tok")         self.assertTrue(tokenizer.is_fast)         tokens_ids = tokenizer.encode(          ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `json`

Occurrences: 2

Context: ...ons and # limitations under the License.   import json import os import unittest  from transformers impo...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `max_length`

Occurrences: 25

Context: ... string)         pass      def test_padding(self, max_length=15):         for tokenizer, pretrained_name, kwar...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `merges_file`

Occurrences: 4

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `out_p`

Occurrences: 4

Context: ...True, truncate=True, return_tensors="np")         out_p = tokenizer(*p, padding="max_length", max_length=...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `out_s`

Occurrences: 7

Context: ...   pad_token_id = tokenizer.pad_token_id          out_s = tokenizer(s, padding="max_length", max_length=3...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...izer):         input_text = "lower newer"         output_text = "lower newer"         return input_text, output...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ... = GPT2Tokenizer.from_pretrained(self.tmpdirname, pad_token="<pad>")          # Simple input         s = "Thi...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...ng", "This is a simple pair"),         ]          pad_token_id = tokenizer.pad_token_id          out_s = tokeniz...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `pretrained_name`

Occurrences: 11

Context: ...es))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `require_tiktoken`

Occurrences: 2

Context: ...ILES_NAMES from transformers.testing_utils import require_tiktoken, require_tokenizers  from ...test_tokenization_co...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...ansformers.testing_utils import require_tiktoken, require_tokenizers  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ...     add_special_tokens=True,                     return_special_tokens_mask=True,                 )                 encoded_s...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...tokenizer(s, padding="max_length", max_length=30, return_tensors="np")         out_s2 = tokenizer(s2, padding=True...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...cial_tokens=False, add_prefix_space=True)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `rust_tokenizer`

Occurrences: 11

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer(add_prefix_space=True) ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...ity/gpt2"     tokenizer_class = GPT2Tokenizer     rust_tokenizer_class = GPT2TokenizerFast     test_rust_tokenizer = Tru...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...tokenize(sequence, add_prefix_space=True)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...s, [2, 250, 1345, 9, 10, 4758])         tokenizer.save_pretrained("test_opt")          tokenizer = AutoTokenizer.fr...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...   test_seq2seq = False      @classmethod     def setUpClass(cls):         super().setUpClass()          # Ada...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `special_tokens_map`

Occurrences: 4

Context: ..."\u0120l o", "\u0120lo w", "e r", ""]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `special_tokens_mask`

Occurrences: 4

Context: ...ncoded_sequence_dict["input_ids"]                 special_tokens_mask = encoded_sequence_dict["special_tokens_mask"]   ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_add_bos_token_slow`

Occurrences: 1

Context: ...rtTrue(0 in out_p2["attention_mask"][1])      def test_add_bos_token_slow(self):         bos_token = "$$$"         tokenize...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_fast_slow_equivalence`

Occurrences: 1

Context: ...tokens_ids, [2, 250, 1345, 9, 10, 4758])      def test_fast_slow_equivalence(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_full_tokenizer(self):         tokenizer = GPT2Tokenizer(self.voc...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_opt`

Occurrences: 2

Context: ... 9, 10, 4758])         tokenizer.save_pretrained("test_opt")          tokenizer = AutoTokenizer.from_pretrai...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_padding`

Occurrences: 1

Context: ... a space before the string)         pass      def test_padding(self, max_length=15):         for tokenizer, pret...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_padding_different_model_input_name`

Occurrences: 1

Context: ...(reason="tokenizer has no padding token")     def test_padding_different_model_input_name(self):         pass      def test_special_tokens_...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_padding_if_pad_token_set_slow`

Occurrences: 1

Context: ... padding="max_length",                 )      def test_padding_if_pad_token_set_slow(self):         tokenizer = GPT2Tokenizer.from_pre...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...s), input_bpe_tokens)      @unittest.skip     def test_pretokenized_inputs(self, *args, **kwargs):         # It's very diffi...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ..._to_ids(input_tokens), input_bpe_tokens)      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...     rust_tokenizer_class = GPT2TokenizerFast     test_rust_tokenizer = True     from_pretrained_kwargs = {"add_prefix_...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_serialize_deserialize_fast_opt`

Occurrences: 1

Context: ...s OPTTokenizationTest(unittest.TestCase):     def test_serialize_deserialize_fast_opt(self):         # More context:         # https://...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_special_tokens_mask_input_pairs_and_bos_token`

Occurrences: 1

Context: ...ent_model_input_name(self):         pass      def test_special_tokens_mask_input_pairs_and_bos_token(self):         # TODO: change to self.get_tokeniz...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ort require_tiktoken, require_tokenizers  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_tokenization_tiktoken`

Occurrences: 1

Context: ...filtered_sequence)      @require_tiktoken     def test_tokenization_tiktoken(self):         from tiktoken import encoding_name...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `test_users_can_modify_bos`

Occurrences: 1

Context: ... because of a bug in the fast tokenizer")     def test_users_can_modify_bos(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_gpt2 import VOCAB_FILES_NAMES from transformers.testing_utils import require_tiktoken, require_tokenizers  from...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `tiktoken`

Occurrences: 2

Context: ...ef test_tokenization_tiktoken(self):         from tiktoken import encoding_name_for_model          from tran...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `tiktoken_fast_tokenizer`

Occurrences: 2

Context: ...token_to_fast(encoding, self.tmpdirname)          tiktoken_fast_tokenizer = GPT2TokenizerFast.from_pretrained(self.tmpdirna...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ... from_pretrained_id = "openai-community/gpt2"     tokenizer_class = GPT2Tokenizer     rust_tokenizer_class = GPT2To...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `tokenizer_r`

Occurrences: 7

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `tokens_ids`

Occurrences: 10

Context: ...=True)         text = "A photo of a cat"          tokens_ids = tokenizer.encode(             text,         )  ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...se.   import json import os import unittest  from transformers import AutoTokenizer, GPT2Tokenizer, GPT2Tokenize...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `transformers.integrations.tiktoken`

Occurrences: 1

Context: ...oken import encoding_name_for_model          from transformers.integrations.tiktoken import convert_tiktoken_to_fast          encoding...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2`

Occurrences: 1

Context: ...oTokenizer, GPT2Tokenizer, GPT2TokenizerFast from transformers.models.gpt2.tokenization_gpt2 import VOCAB_FILES_NAMES from transformers.testin...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...2.tokenization_gpt2 import VOCAB_FILES_NAMES from transformers.testing_utils import require_tiktoken, require_tokenizers  from...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...under the License.   import json import os import unittest  from transformers import AutoTokenizer, GPT2Toke...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `unk_token`

Occurrences: 3

Context: ...w", "e r", ""]         cls.special_tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `use_slow`

Occurrences: 1

Context: ...utoTokenizer.from_pretrained("facebook/opt-350m", use_slow=True)         text = "A photo of a cat"          ...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ..._tokens_map = {"unk_token": "<unk>"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_gpt2.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...",             "<|endoftext|>",         ]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         mer...

[View in documentation](test_tokenization_gpt2.py_docs.md)

