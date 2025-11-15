# Keywords: test_tokenization_t5.py

**File**: `tests/models/t5/test_tokenization_t5.py`
**Keywords extracted**: 159

---

## Keyword Index

### `AddedToken`

Occurrences: 8

Context: ...perty  from transformers import SPIECE_UNDERLINE, AddedToken, BatchEncoding, T5Tokenizer, T5TokenizerFast from...

[View in documentation](test_tokenization_t5.py_docs.md)

### `ArthurZucker`

Occurrences: 1

Context: ..., split="train+test+validation")          # TODO @ArthurZucker fix the 3 commented tests with #23909         inp...

[View in documentation](test_tokenization_t5.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ...transformers import SPIECE_UNDERLINE, AddedToken, BatchEncoding, T5Tokenizer, T5TokenizerFast from transformers.t...

[View in documentation](test_tokenization_t5.py_docs.md)

### `CommonSpmIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class CommonSpmIntegrationTests(unittest.TestCase):     """     A class that regr...

[View in documentation](test_tokenization_t5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 Google T5 Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_tokenization_t5.py_docs.md)

### `NormalizerSpec`

Occurrences: 2

Context: ...outputs match sp_model's         # `sentencepiece.NormalizerSpec.add_dummy_prefix` attribute         input_ids = s...

[View in documentation](test_tokenization_t5.py_docs.md)

### `SPIECE_UNDERLINE`

Occurrences: 19

Context: ... import cached_property  from transformers import SPIECE_UNDERLINE, AddedToken, BatchEncoding, T5Tokenizer, T5Tokeni...

[View in documentation](test_tokenization_t5.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = T5Tokeniz...

[View in documentation](test_tokenization_t5.py_docs.md)

### `SentencePieceVocabulary`

Occurrences: 3

Context: ...ets import load_dataset         from seqio import SentencePieceVocabulary          ds = load_dataset("facebook/xnli", "all_...

[View in documentation](test_tokenization_t5.py_docs.md)

### `T5TokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class T5TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_t5.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...tils in tokenizer_list:             with tempfile.TemporaryDirectory() as tmp_dir:                 tokenizer_utils.sav...

[View in documentation](test_tokenization_t5.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...T5TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google-t5/t5-small"  ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_t5.py_docs.md)

### `a_new_additional_special_token`

Occurrences: 4

Context: ...ed_tokens = added_tokens_extra_ids + [AddedToken("a_new_additional_special_token", lstrip=True)]                 tokenizer = token...

[View in documentation](test_tokenization_t5.py_docs.md)

### `add_dummy_prefix`

Occurrences: 1

Context: ...p_model's         # `sentencepiece.NormalizerSpec.add_dummy_prefix` attribute         input_ids = self.tokenizer.enc...

[View in documentation](test_tokenization_t5.py_docs.md)

### `add_prefix_space`

Occurrences: 4

Context: ...      slow_ = self.get_tokenizer(pretrained_name, add_prefix_space=False, legacy=False)         fast_ = self.get_rus...

[View in documentation](test_tokenization_t5.py_docs.md)

### `add_special_tokens`

Occurrences: 15

Context: ...tokens)          ids = tokenizer.encode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(s...

[View in documentation](test_tokenization_t5.py_docs.md)

### `add_tokens`

Occurrences: 3

Context: ...acy=False, from_slow=True)         slow_tokenizer.add_tokens(AddedToken("<new_token_test_>", rstrip=False, lst...

[View in documentation](test_tokenization_t5.py_docs.md)

### `added_tokens`

Occurrences: 4

Context: ....__name__} ({pretrained_name})"):                 added_tokens = [f"<extra_id_{i}>" for i in range(100)] + [Adde...

[View in documentation](test_tokenization_t5.py_docs.md)

### `added_tokens_extra_ids`

Occurrences: 4

Context: ...er_config = json.load(json_file)                  added_tokens_extra_ids = [f"<extra_id_{i}>" for i in range(100)]        ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `additional_special_tokens`

Occurrences: 11

Context: ...t_tokenizer(                     pretrained_name, additional_special_tokens=added_tokens, **kwargs                 )         ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `all_languages`

Occurrences: 1

Context: ...lary          ds = load_dataset("facebook/xnli", "all_languages", split="train+test+validation")          # TODO ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `an_additional_special_token`

Occurrences: 6

Context: ...= added_tokens_extra_ids + [                     "an_additional_special_token"                 ]                 tokenizer_conf...

[View in documentation](test_tokenization_t5.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...ids.shape)         self.assertEqual((2, 9), batch.attention_mask.shape)      def test_empty_target_text(self):    ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ...7, 347, 3, 12, 66, 46, 72, 80, 6, 0, 4])          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_t5.py_docs.md)

### `batch_with_eos_added`

Occurrences: 2

Context: ...       tokenizer = self.t5_base_tokenizer         batch_with_eos_added = tokenizer(["hi</s>", "I went to the gym</s>", "...

[View in documentation](test_tokenization_t5.py_docs.md)

### `batch_without_eos_added`

Occurrences: 2

Context: ...i</s>", "I went to the gym</s>", "</s>"])         batch_without_eos_added = tokenizer(["hi", "I went to the gym", ""])     ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...tra_ids=0)         tokenizer.add_special_tokens({"bos_token": AddedToken("<bos>")})         input_ids = token...

[View in documentation](test_tokenization_t5.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import SPIECE_UNDERLINE, Added...

[View in documentation](test_tokenization_t5.py_docs.md)

### `cc_all`

Occurrences: 1

Context: ...small")         vocab_path = "gs://t5-data/vocabs/cc_all.32000/sentencepiece.model"         t5x_tokenizer ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 3

Context: ...2, 80, 6, 0, 4])          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_t5.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ..., "est"])          self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [285, 46, 10, 170, 382])          tokens...

[View in documentation](test_tokenization_t5.py_docs.md)

### `cr_output`

Occurrences: 3

Context: ...("Hey this is a <special> token")                 cr_output = tokenizer_cr.encode("Hey this is a <special> to...

[View in documentation](test_tokenization_t5.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...   def test_integration_seqio(self):         from datasets import load_dataset         from seqio import Sen...

[View in documentation](test_tokenization_t5.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...oder_input_ids", batch)         self.assertNotIn("decoder_attention_mask", batch)      def test_max_length(self):         ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `decoder_input_ids`

Occurrences: 2

Context: ...         # check if input_ids are returned and no decoder_input_ids         self.assertIn("input_ids", batch)        ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `edge_case`

Occurrences: 10

Context: ...=False, lstrip=False, normalized=False))          edge_case = "Hey!<new_token_test_>. How</s>Hey <new_token_t...

[View in documentation](test_tokenization_t5.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...71, 307, 8986, 21, 4505, 1635, 1707, 5, tokenizer.eos_token_id]         batch = tokenizer(src_text, padding=True...

[View in documentation](test_tokenization_t5.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[31220, 7, 41, 14034, 801, 38, 3...

[View in documentation](test_tokenization_t5.py_docs.md)

### `expected_src_tokens`

Occurrences: 4

Context: ..., "Another paragraph for summarization."]         expected_src_tokens = [71, 307, 8986, 21, 4505, 1635, 1707, 5, tokeni...

[View in documentation](test_tokenization_t5.py_docs.md)

### `expected_tgt_tokens`

Occurrences: 2

Context: ...1, 307, 8986, 21, 4505, 1635, 1707, 5, 1]         expected_tgt_tokens = [20698, 13, 8, 1499, 5, 1]          batch = tok...

[View in documentation](test_tokenization_t5.py_docs.md)

### `extra_id`

Occurrences: 1

Context: ...ut after the extra id is the same as if         # extra_id was not there         input_ids = self.tokenizer....

[View in documentation](test_tokenization_t5.py_docs.md)

### `extra_id_`

Occurrences: 6

Context: ...ined_name})"):                 added_tokens = [f"<extra_id_{i}>" for i in range(100)] + [AddedToken("<special...

[View in documentation](test_tokenization_t5.py_docs.md)

### `extra_ids`

Occurrences: 8

Context: ...f):         tokenizer = T5Tokenizer(SAMPLE_VOCAB, extra_ids=10)         sentinel_tokens = tokenizer.get_senti...

[View in documentation](test_tokenization_t5.py_docs.md)

### `fast_ids`

Occurrences: 4

Context: ...ext = "<pad> Today is<unk> nice day</s>"          fast_ids = self.t5_base_tokenizer_fast(src_text, add_speci...

[View in documentation](test_tokenization_t5.py_docs.md)

### `fast_text`

Occurrences: 2

Context: ...     self.assertEqual(tgt_ids, slow_ids)          fast_text = self.t5_base_tokenizer_fast.decode(fast_ids)   ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `fast_token_type_ids`

Occurrences: 2

Context: ..."A second paragraph for summarization."]          fast_token_type_ids = self.t5_base_tokenizer_fast(             src_te...

[View in documentation](test_tokenization_t5.py_docs.md)

### `fast_tokenizer`

Occurrences: 8

Context: ...rained("google-t5/t5-base", legacy=False)         fast_tokenizer = T5TokenizerFast.from_pretrained("google-t5/t5-b...

[View in documentation](test_tokenization_t5.py_docs.md)

### `from_pretrained`

Occurrences: 14

Context: ..._base_tokenizer(self):         return T5Tokenizer.from_pretrained("google-t5/t5-base")      @cached_property     de...

[View in documentation](test_tokenization_t5.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google-t5/t5-small"     tokenizer_class = T5To...

[View in documentation](test_tokenization_t5.py_docs.md)

### `from_slow`

Occurrences: 4

Context: ...additional_special_tokens=added_tokens, **kwargs, from_slow=True                 )                 tokenizer_...

[View in documentation](test_tokenization_t5.py_docs.md)

### `functools`

Occurrences: 1

Context: ...os import re import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 8

Context: ...trained_name, **kwargs)      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs) -> T5Tokeniz...

[View in documentation](test_tokenization_t5.py_docs.md)

### `get_sentinel_token_ids`

Occurrences: 2

Context: ...10)         self.assertListEqual(sorted(tokenizer.get_sentinel_token_ids()), sorted(range(1000, 1010)))      def test_get_...

[View in documentation](test_tokenization_t5.py_docs.md)

### `get_sentinel_tokens`

Occurrences: 2

Context: ...extra_ids=10)         sentinel_tokens = tokenizer.get_sentinel_tokens()         self.assertEqual(len(sentinel_tokens), ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_seqio, require_to...

[View in documentation](test_tokenization_t5.py_docs.md)

### `get_tokenizer`

Occurrences: 10

Context: ...      token_id = 1          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_t5.py_docs.md)

### `hard_case`

Occurrences: 4

Context: ...izer.tokenize(edge_case), EXPECTED_SLOW)          hard_case = "Hey! <new_token_test_>. How</s>   Hey   <new_t...

[View in documentation](test_tokenization_t5.py_docs.md)

### `hf_tokenizer`

Occurrences: 6

Context: ...ieceVocabulary(vocab_path, extra_ids=300)         hf_tokenizer = T5Tokenizer.from_pretrained("google/umt5-small"...

[View in documentation](test_tokenization_t5.py_docs.md)

### `input_ids`

Occurrences: 35

Context: ...       self.assertListEqual(batch_with_eos_added["input_ids"], batch_without_eos_added["input_ids"])      def...

[View in documentation](test_tokenization_t5.py_docs.md)

### `input_texts`

Occurrences: 3

Context: ...ker fix the 3 commented tests with #23909         input_texts = [             "Bonjour <extra_id_0>.",         ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `json`

Occurrences: 11

Context: ...sions and # limitations under the License. import json import os import re import tempfile import unitte...

[View in documentation](test_tokenization_t5.py_docs.md)

### `json_file`

Occurrences: 4

Context: ... "special_tokens_map.json"), encoding="utf-8") as json_file:                     special_tokens_map = json.lo...

[View in documentation](test_tokenization_t5.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...gration_seqio(self):         from datasets import load_dataset         from seqio import SentencePieceVocabulary...

[View in documentation](test_tokenization_t5.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...ts = tokenizer(             text_target=tgt_text, max_length=32, padding="max_length", truncation=True, return...

[View in documentation](test_tokenization_t5.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="google-t5/t5-base",             revision="5a7ff2...

[View in documentation](test_tokenization_t5.py_docs.md)

### `new_added_tokens`

Occurrences: 2

Context: ...ial_tokens in the from_pretrained                 new_added_tokens = added_tokens_extra_ids + [AddedToken("a_new_add...

[View in documentation](test_tokenization_t5.py_docs.md)

### `new_token_test_`

Occurrences: 15

Context: ...e)         slow_tokenizer.add_tokens(AddedToken("<new_token_test_>", rstrip=False, lstrip=False, normalized=False))...

[View in documentation](test_tokenization_t5.py_docs.md)

### `out_type`

Occurrences: 9

Context: ...   sp_tokens = tokenizer.sp_model.encode("</s>>", out_type=str)         self.assertEqual(sp_tokens, ["<", "/...

[View in documentation](test_tokenization_t5.py_docs.md)

### `p_output`

Occurrences: 3

Context: ...kens, **kwargs                 )                  p_output = tokenizer_p.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_t5.py_docs.md)

### `pretrained_name`

Occurrences: 18

Context: ...se")      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs) -> T5Tokenizer:         pretraine...

[View in documentation](test_tokenization_t5.py_docs.md)

### `r_output`

Occurrences: 4

Context: ...("Hey this is a <special> token")                 r_output = tokenizer_r.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_t5.py_docs.md)

### `remove_extra_whitespaces`

Occurrences: 1

Context: ... are eaten         # sentencepiece.NormalizerSpec.remove_extra_whitespaces attribute         input_ids = self.tokenizer.enco...

[View in documentation](test_tokenization_t5.py_docs.md)

### `require_sentencepiece`

Occurrences: 3

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_seqio, require_tokenizers, slow  from .....

[View in documentation](test_tokenization_t5.py_docs.md)

### `require_seqio`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_seqio, require_tokenizers, slow  from ...test_tokenizat...

[View in documentation](test_tokenization_t5.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ..._tests_dir, require_sentencepiece, require_seqio, require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_t5.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...        batch = tokenizer(src_text, padding=True, return_tensors="pt")         self.assertIsInstance(batch, BatchE...

[View in documentation](test_tokenization_t5.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ... src_text_1, src_text_2, add_special_tokens=True, return_token_type_ids=True         ).token_type_ids         slow_token_...

[View in documentation](test_tokenization_t5.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_t5.py_docs.md)

### `rust_tokenizer`

Occurrences: 5

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "...

[View in documentation](test_tokenization_t5.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 3

Context: ...5/t5-small"     tokenizer_class = T5Tokenizer     rust_tokenizer_class = T5TokenizerFast     test_rust_tokenizer = True ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...    tokens = tokenizer.tokenize(sequence)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_t5.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...zer = T5Tokenizer(SAMPLE_VOCAB)         tokenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_i...

[View in documentation](test_tokenization_t5.py_docs.md)

### `sentinel_tokens`

Occurrences: 8

Context: ...= T5Tokenizer(SAMPLE_VOCAB, extra_ids=10)         sentinel_tokens = tokenizer.get_sentinel_tokens()         self.as...

[View in documentation](test_tokenization_t5.py_docs.md)

### `seqio`

Occurrences: 1

Context: ...   from datasets import load_dataset         from seqio import SentencePieceVocabulary          ds = load...

[View in documentation](test_tokenization_t5.py_docs.md)

### `setUpClass`

Occurrences: 3

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ... self.assertEqual(slow_.decode(EXPECTED_WO_SPACE, skip_special_tokens=True), inputs)         self.assertEqual(         ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `slow_ids`

Occurrences: 2

Context: ...text, add_special_tokens=False).input_ids         slow_ids = self.t5_base_tokenizer(src_text, add_special_to...

[View in documentation](test_tokenization_t5.py_docs.md)

### `slow_text`

Occurrences: 2

Context: ...f.t5_base_tokenizer_fast.decode(fast_ids)         slow_text = self.t5_base_tokenizer.decode(fast_ids)        ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `slow_token_type_ids`

Occurrences: 3

Context: ...en_type_ids=True         ).token_type_ids         slow_token_type_ids = self.t5_base_tokenizer(             src_text_1,...

[View in documentation](test_tokenization_t5.py_docs.md)

### `slow_tokenizer`

Occurrences: 4

Context: ...er special tokens + space transformations         slow_tokenizer = T5Tokenizer.from_pretrained("google-t5/t5-base"...

[View in documentation](test_tokenization_t5.py_docs.md)

### `sp_encode`

Occurrences: 4

Context: ...sertEqual(input_ids, [7, 4, 156, 86, 20])         sp_encode = self.tokenizer.sp_model.encode(". Hello")      ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `sp_model`

Occurrences: 12

Context: ...se", legacy=False)          sp_tokens = tokenizer.sp_model.encode("</s>>", out_type=str)         self.assert...

[View in documentation](test_tokenization_t5.py_docs.md)

### `sp_tokens`

Occurrences: 3

Context: ...ained("google-t5/t5-base", legacy=False)          sp_tokens = tokenizer.sp_model.encode("</s>>", out_type=str...

[View in documentation](test_tokenization_t5.py_docs.md)

### `special_token_id`

Occurrences: 4

Context: ..."Hey this is a <special> token")                  special_token_id = tokenizer_r.encode("<special>", add_special_tok...

[View in documentation](test_tokenization_t5.py_docs.md)

### `special_tokens_map`

Occurrences: 6

Context: ...                 with open(os.path.join(tmp_dir, "special_tokens_map.json"), encoding="utf-8") as json_file:          ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `src_text`

Occurrences: 9

Context: ...       tokenizer = self.t5_base_tokenizer         src_text = ["A long paragraph for summarization.", "Anothe...

[View in documentation](test_tokenization_t5.py_docs.md)

### `t5_base_tokenizer`

Occurrences: 10

Context: ...       ],         )      @cached_property     def t5_base_tokenizer(self):         return T5Tokenizer.from_pretrained...

[View in documentation](test_tokenization_t5.py_docs.md)

### `t5_base_tokenizer_fast`

Occurrences: 4

Context: ...google-t5/t5-base")      @cached_property     def t5_base_tokenizer_fast(self):         return T5TokenizerFast.from_pretra...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...e License. import json import os import re import tempfile import unittest from functools import cached_prop...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_add_dummy_prefix`

Occurrences: 1

Context: ...it....         cls.tokenizer = tokenizer      def test_add_dummy_prefix(self):         # make sure `'▁'` is prepended, an...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_add_prefix_space`

Occurrences: 1

Context: ...izer.tokenize(hard_case), EXPECTED_FAST)      def test_add_prefix_space(self):         pretrained_name = "google-t5/t5-ba...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_character_after_special_token`

Occurrences: 1

Context: ...paces are eaten by spm even if not start      def test_character_after_special_token(self):         # Make sure that `tokenizer.tokeni...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_empty_target_text`

Occurrences: 1

Context: ...qual((2, 9), batch.attention_mask.shape)      def test_empty_target_text(self):         tokenizer = self.t5_base_tokenizer...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_eos_in_input`

Occurrences: 1

Context: ...tEqual(batch.input_ids.shape, (2, 8001))      def test_eos_in_input(self):         tokenizer = self.t5_base_tokenizer...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_eos_treatment`

Occurrences: 1

Context: ...     self.assertListEqual(ids, rust_ids)      def test_eos_treatment(self):         tokenizer = self.t5_base_tokenizer...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_fast_and_slow_same_result`

Occurrences: 1

Context: ...rtEqual(len(slow_token_type_ids[0]), 18)      def test_fast_and_slow_same_result(self):         src_text = "<pad> Today is <unk> n...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_fast_slow_edge_cases`

Occurrences: 1

Context: ...izer.sp_model.encode("▁", out_type=str))      def test_fast_slow_edge_cases(self):         # We are testing spaces before and...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...rtEqual(len(self.get_tokenizer()), 1101)      def test_full_tokenizer(self):         tokenizer = T5Tokenizer(SAMPLE_VOC...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_get_sentinel_token_ids`

Occurrences: 1

Context: ... not None for token in sentinel_tokens])      def test_get_sentinel_token_ids(self):         tokenizer = T5Tokenizer(SAMPLE_VOC...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_get_sentinel_token_ids_for_fasttokenizer`

Occurrences: 1

Context: ... not None for token in sentinel_tokens])      def test_get_sentinel_token_ids_for_fasttokenizer(self):         tokenizer = T5TokenizerFast(SAMPLE...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_get_sentinel_tokens`

Occurrences: 1

Context: ...7c194c7e32ec1ccbf04642cca99b",         )      def test_get_sentinel_tokens(self):         tokenizer = T5Tokenizer(SAMPLE_VOC...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_get_sentinel_tokens_for_fasttokenizer`

Occurrences: 1

Context: ...token_ids()), sorted(range(1000, 1010)))      def test_get_sentinel_tokens_for_fasttokenizer(self):         tokenizer = T5TokenizerFast(SAMPLE...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_integration_seqio`

Occurrences: 1

Context: ...o run tokenizer integration tests",     )     def test_integration_seqio(self):         from datasets import load_dataset ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_max_length`

Occurrences: 1

Context: ...rtNotIn("decoder_attention_mask", batch)      def test_max_length(self):         tokenizer = self.t5_base_tokenizer...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_outputs_not_longer_than_maxlen`

Occurrences: 1

Context: ...Equal(32, targets["input_ids"].shape[1])      def test_outputs_not_longer_than_maxlen(self):         tokenizer = self.t5_base_tokenizer...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_prepare_batch`

Occurrences: 1

Context: ...], batch_without_eos_added["input_ids"])      def test_prepare_batch(self):         tokenizer = self.t5_base_tokenizer...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_remove_extra_whitespaces`

Occurrences: 1

Context: ...izer.sp_model.encode("▁", out_type=str))      def test_remove_extra_whitespaces(self):         # make sure the extra spaces are e...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 4

Context: ...er     rust_tokenizer_class = T5TokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True      @classm...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...elf):         tokenizer_list = []         if self.test_slow_tokenizer:             tokenizer_list.append((self.tokenize...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_some_edge_cases`

Occurrences: 1

Context: ...token_ids()), sorted(range(1000, 1010)))      def test_some_edge_cases(self):         tokenizer = T5Tokenizer.from_pretr...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_special_tokens_initialization`

Occurrences: 1

Context: ...   self.assertEqual(tgt_text, slow_text)      def test_special_tokens_initialization(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_special_tokens_initialization_with_non_empty_additional_special_tokens`

Occurrences: 1

Context: ...ssertTrue(special_token_id in cr_output)      def test_special_tokens_initialization_with_non_empty_additional_special_tokens(self):         tokenizer_list = []         if sel...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_special_tokens_strip`

Occurrences: 1

Context: ...", "ll", "o", ",", "<extra_id_0>", ","])      def test_special_tokens_strip(self):         input_ids = self.tokenizer.encode(...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_token_type_ids`

Occurrences: 1

Context: ...expected_tgt_tokens, batch["labels"][0])      def test_token_type_ids(self):         src_text_1 = ["A first paragraph f...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_tokenization_common`

Occurrences: 2

Context: ... require_seqio, require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...mon` since T5 has no max length     @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...self.assertEqual(len(vocab_keys), 1_101)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_t5.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...g, T5Tokenizer, T5TokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `text_target`

Occurrences: 2

Context: ...       ]         targets = tokenizer(             text_target=tgt_text, max_length=32, padding="max_length", tr...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tgt_ids`

Occurrences: 3

Context: ...xt = "<pad> Today is <unk> nice day </s>"         tgt_ids = [0, 1960, 19, 2, 1245, 239, 1]         tgt_text...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tgt_text`

Occurrences: 7

Context: ...       tokenizer = self.t5_base_tokenizer         tgt_text = [             "Summary of the text.",          ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `that`

Occurrences: 8

Context: ...        # the following checks allow us to verify that our test works as expected, i.e. that the tokeniz...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tmp_dir`

Occurrences: 8

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 tokenizer_utils.save_pretrained(...

[View in documentation](test_tokenization_t5.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...t_id_to_token``."""         token = "<s>"         token_id = 1          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_t5.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...tokens=True, return_token_type_ids=True         ).token_type_ids         slow_token_type_ids = self.t5_base_tokeni...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tokenizer_class`

Occurrences: 7

Context: ...    from_pretrained_id = "google-t5/t5-small"     tokenizer_class = T5Tokenizer     rust_tokenizer_class = T5Tokeni...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tokenizer_config`

Occurrences: 6

Context: ...                 with open(os.path.join(tmp_dir, "tokenizer_config.json"), encoding="utf-8") as json_file:          ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tokenizer_cr`

Occurrences: 2

Context: ...okens, **kwargs                 )                 tokenizer_cr = self.get_rust_tokenizer(                     pr...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...0, 0, 0, 0, 0, 0, 0]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tokenizer_list`

Occurrences: 4

Context: ...on_empty_additional_special_tokens(self):         tokenizer_list = []         if self.test_slow_tokenizer:        ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tokenizer_p`

Occurrences: 2

Context: ... from_slow=True                 )                 tokenizer_p = self.tokenizer_class.from_pretrained(          ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tokenizer_r`

Occurrences: 3

Context: ...Token("<special>", lstrip=True)]                  tokenizer_r = self.get_rust_tokenizer(                     pr...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tokenizer_utils`

Occurrences: 2

Context: ..._rust_tokenizer()))          for tokenizer_class, tokenizer_utils in tokenizer_list:             with tempfile.Temp...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tokenizer_without_change_in_init`

Occurrences: 5

Context: ...# "special_tokens_map.json" files                 tokenizer_without_change_in_init = tokenizer_class.from_pretrained(               ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_t5.py_docs.md)

### `tqdm`

Occurrences: 5

Context: ... replace `_` then strip         ]          import tqdm          # Test with umt5         vocab_path = "g...

[View in documentation](test_tokenization_t5.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ttest from functools import cached_property  from transformers import SPIECE_UNDERLINE, AddedToken, BatchEncodin...

[View in documentation](test_tokenization_t5.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... BatchEncoding, T5Tokenizer, T5TokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...t json import os import re import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_tokenization_t5.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_t5.py_docs.md)

### `vocab_path`

Occurrences: 4

Context: ...    import tqdm          # Test with umt5         vocab_path = "gs://t5-data/vocabs/umt5.256000/sentencepiece....

[View in documentation](test_tokenization_t5.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 1000)         self.assertEqual(len(self.get_toke...

[View in documentation](test_tokenization_t5.py_docs.md)

