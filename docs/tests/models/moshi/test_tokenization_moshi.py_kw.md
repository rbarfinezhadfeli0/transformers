# Keywords: test_tokenization_moshi.py

**File**: `tests/models/moshi/test_tokenization_moshi.py`
**Keywords extracted**: 104

---

## Keyword Index

### `AddedToken`

Occurrences: 9

Context: ...m transformers import (     SPIECE_UNDERLINE,     AddedToken,     AutoTokenizer,     PreTrainedTokenizerFast, ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `ArthurZucker`

Occurrences: 3

Context: ...ef test_alignment_methods(self):         # TODO: @ArthurZucker - alignment is broken         pass      def test_...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...mport (     SPIECE_UNDERLINE,     AddedToken,     AutoTokenizer,     PreTrainedTokenizerFast,     SpecialTokensMi...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `CommonSpmIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class CommonSpmIntegrationTests(unittest.TestCase):     """     A class that regr...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `MoshiConverter`

Occurrences: 3

Context: ...) from transformers.convert_slow_tokenizer import MoshiConverter from transformers.testing_utils import (     get_...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `MoshiIntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class MoshiIntegrationTest(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `MoshiTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class MoshiTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 6

Context: ...UNDERLINE,     AddedToken,     AutoTokenizer,     PreTrainedTokenizerFast,     SpecialTokensMixin, ) from transformers.conv...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `SMALL_TRAINING_CORPUS`

Occurrences: 4

Context: ...torch, )  from ...test_tokenization_common import SMALL_TRAINING_CORPUS, TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = PreTraine...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `SpecialTokensMixin`

Occurrences: 2

Context: ...  AutoTokenizer,     PreTrainedTokenizerFast,     SpecialTokensMixin, ) from transformers.convert_slow_tokenizer impor...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...hiTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = ["kmhf/hf-moshiko"]   ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...tokenization_common import SMALL_TRAINING_CORPUS, TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `add_eos_token`

Occurrences: 3

Context: ...zer = self.rust_tokenizer          fast_tokenizer.add_eos_token = False         fast = fast_tokenizer.encode("A s...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `add_special_tokens`

Occurrences: 3

Context: ...pecial_token_id = tokenizer_r.encode("<special>", add_special_tokens=False)[0]                  self.assertTrue(specia...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `added_tokens`

Occurrences: 3

Context: ....__name__} ({pretrained_name})"):                 added_tokens = [AddedToken("<special>", lstrip=True)]         ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `additional_special_tokens`

Occurrences: 2

Context: ..._pretrained(                     pretrained_name, additional_special_tokens=added_tokens, **kwargs                 )         ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `all_special_tokens_extended`

Occurrences: 11

Context: ...  self.assertSequenceEqual(             tokenizer.all_special_tokens_extended,             new_tokenizer.all_special_tokens_ext...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...8, 188, 152],                 ],                 "attention_mask": [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], long_attention...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ... 12, 66, 46, 72, 80, 6, 0, 4],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...vocab_file=SAMPLE_VOCAB).converted(),             bos_token="<s>",             unk_token="<unk>",            ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `bytefallback_tokens`

Occurrences: 3

Context: ...a test")          # bytefallback showcase         bytefallback_tokens = [260, 235, 152, 163, 234, 184, 191, 13340, 235,...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `checkpoint_name`

Occurrences: 2

Context: ...    @classmethod     def setUpClass(cls):         checkpoint_name = "kmhf/hf-moshiko"         cls.rust_tokenizer = ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `class_signature`

Occurrences: 2

Context: ...         # Test with a special tokens map         class_signature = inspect.signature(tokenizer.__class__)         ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `cls_id`

Occurrences: 2

Context: ...zer.cls_token: "<cls>"}             )             cls_id = new_tokenizer.get_vocab()["<cls>"]             ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...nspect.signature(tokenizer.__class__)         if "cls_token" in class_signature.parameters:             new_t...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...cls>")             self.assertEqual(new_tokenizer.cls_token_id, cls_id)          # Create a new mapping from the...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...0, 4],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...Fast,     SpecialTokensMixin, ) from transformers.convert_slow_tokenizer import MoshiConverter from transformers.testing_u...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [285, 46, 10, 170, 382],    ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `decoded_input`

Occurrences: 4

Context: ....assertEqual(len(inputs["input_ids"]), 2)         decoded_input = new_tokenizer.decode(inputs["input_ids"][0], sk...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `eos_token`

Occurrences: 3

Context: ..."<s>",             unk_token="<unk>",             eos_token="</s>",         )         tokenizer.pad_token = t...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `expected_result`

Occurrences: 4

Context: ...input_ids"][0], skip_special_tokens=True)         expected_result = "This is the first sentence"          self.asse...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `fast_tokenizer`

Occurrences: 12

Context: ...      def test_fast_special_tokens(self):         fast_tokenizer = self.rust_tokenizer          fast_tokenizer.add...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...mpdirname         return cls.rust_tokenizer_class.from_pretrained(pretrained_name, **kwargs)      @unittest.skip(re...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = ["kmhf/hf-moshiko"]     rust_tokenizer_class = ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...enizer = False     test_rust_tokenizer = True     from_pretrained_kwargs = {}      @classmethod     def setUpClass(cls):  ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 3

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def get_rust_tokenizer(cls, pretrained_name=None, **kwargs) -> PreTraine...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...rter from transformers.testing_utils import (     get_tests_dir,     nested_simplify,     require_sentencepiece, ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...             )             cls_id = new_tokenizer.get_vocab()["<cls>"]             self.assertEqual(new_token...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ...ferent 🤗."])         self.assertEqual(len(inputs["input_ids"]), 2)         decoded_input = new_tokenizer.deco...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `input_text`

Occurrences: 6

Context: ...enizer.from_pretrained("kmhf/hf-moshiko")         input_text = "Hey<eos>. \t\t \n\nyou  é  @#😈  🤗!       , 123...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ions and # limitations under the License.  import inspect import unittest  from transformers import (     S...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `integration_tests`

Occurrences: 1

Context: ...e)         return cls      @require_torch     def integration_tests(self):         inputs = self.tokenizer(          ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `long_attention_mask`

Occurrences: 2

Context: ...          return_tensors="pt",         )          long_attention_mask = [1] * 21          # fmt: off         self.asser...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `max_len_sentences_pair`

Occurrences: 2

Context: ...ngle_sentence)         self.assertEqual(tokenizer.max_len_sentences_pair, new_tokenizer.max_len_sentences_pair)          #...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `max_len_single_sentence`

Occurrences: 2

Context: ...n-pair inputs.         self.assertEqual(tokenizer.max_len_single_sentence, new_tokenizer.max_len_single_sentence)         s...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...o_add(True))          # Check we have the correct max_length for both pair and non-pair inputs.         self.a...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `nested_simplify`

Occurrences: 2

Context: ...ers.testing_utils import (     get_tests_dir,     nested_simplify,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `new_id`

Occurrences: 2

Context: ...ecial_token], new_special_token)                  new_id = new_tokenizer.get_vocab()[new_special_token]   ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `new_special_token`

Occurrences: 3

Context: ...cial_token in special_tokens_map:                 new_special_token = getattr(new_tokenizer, token)                 s...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `new_special_token_str`

Occurrences: 4

Context: ...token_str = special_token.content                 new_special_token_str = special_tokens_map[special_token_str]          ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `new_tokenizer`

Occurrences: 26

Context: ...    tokenizer = self.get_rust_tokenizer()         new_tokenizer = tokenizer.train_new_from_iterator(SMALL_TRAININ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 4

Context: ...n-pair inputs.         self.assertEqual(tokenizer.num_special_tokens_to_add(False), new_tokenizer.num_special_tokens_to_add(F...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...    eos_token="</s>",         )         tokenizer.pad_token = tokenizer.eos_token         tokenizer.save_pret...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `pretrained_name`

Occurrences: 7

Context: ...(cls.tmpdirname)      def get_rust_tokenizer(cls, pretrained_name=None, **kwargs) -> PreTrainedTokenizerFast:      ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `r_output`

Occurrences: 2

Context: ...okens, **kwargs                 )                 r_output = tokenizer_r.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `require_sentencepiece`

Occurrences: 4

Context: ...ort (     get_tests_dir,     nested_simplify,     require_sentencepiece,     require_tokenizers,     require_torch, )  fr...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `require_tokenizers`

Occurrences: 4

Context: ...  nested_simplify,     require_sentencepiece,     require_tokenizers,     require_torch, )  from ...test_tokenization_...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch, )  from ...test_tokenization_common import SMALL...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...Hello.", "But ird and ปี   ird   ด"],             return_tensors="pt",         )          long_attention_mask = [1...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `rust_tokenizer`

Occurrences: 22

Context: ...  checkpoint_name = "kmhf/hf-moshiko"         cls.rust_tokenizer = AutoTokenizer.from_pretrained(checkpoint_name) ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 3

Context: ...     from_pretrained_id = ["kmhf/hf-moshiko"]     rust_tokenizer_class = PreTrainedTokenizerFast      test_slow_tokenize...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...pad_token = tokenizer.eos_token         tokenizer.save_pretrained(cls.tmpdirname)      def get_rust_tokenizer(cls, ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `setUpClass`

Occurrences: 3

Context: ..._pretrained_kwargs = {}      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `single_word`

Occurrences: 2

Context: ....normalized                         and candidate.single_word == special_token.single_word                     ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ...ut = new_tokenizer.decode(inputs["input_ids"][0], skip_special_tokens=True)         expected_result = "This is the firs...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `special_token`

Occurrences: 23

Context: ...tr(tokenizer, token) is not None:                 special_token = getattr(tokenizer, token)                 speci...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `special_token_id`

Occurrences: 2

Context: ..."Hey this is a <special> token")                  special_token_id = tokenizer_r.encode("<special>", add_special_tok...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `special_token_str`

Occurrences: 2

Context: ...the user has requested to change.                 special_token_str = special_token.content                 new_speci...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `special_tokens_list`

Occurrences: 4

Context: ... tokens defined in the original tokenizer         special_tokens_list = SpecialTokensMixin.SPECIAL_TOKENS_ATTRIBUTES.co...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `special_tokens_map`

Occurrences: 13

Context: ...        )          self.assertDictEqual(tokenizer.special_tokens_map, new_tokenizer.special_tokens_map)      def test_...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_added_tokens_do_lower_case`

Occurrences: 1

Context: ...ucker - alignment is broken         pass      def test_added_tokens_do_lower_case(self):         # TODO: @ArthurZucker         pass...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_added_tokens_serialization`

Occurrences: 1

Context: ...unittest.skip(reason="No slow tokenizer")     def test_added_tokens_serialization(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_alignment_methods`

Occurrences: 1

Context: ...ertEqual(expected_result, decoded_input)      def test_alignment_methods(self):         # TODO: @ArthurZucker - alignment ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_edge_case_tabulation`

Occurrences: 1

Context: ...perly handle the special tokens.     """      def test_edge_case_tabulation(self):         fast_tokenizer = AutoTokenizer.fro...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_encode_decode_with_spaces`

Occurrences: 1

Context: ...unittest.skip(reason="No slow tokenizer")     def test_encode_decode_with_spaces(self):         pass      def test_full_tokenizer(...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_fast_special_tokens`

Occurrences: 1

Context: ...          },         )         # fmt: on      def test_fast_special_tokens(self):         fast_tokenizer = self.rust_tokeniz...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...e_decode_with_spaces(self):         pass      def test_full_tokenizer(self):         tokenizer = PreTrainedTokenizerFas...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_no_differences_decode`

Occurrences: 1

Context: ...okenizer.encode("<s>"), [607, 266, 578])      def test_no_differences_decode(self):         rust_tokenizer = self.rust_tokeniz...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 5

Context: ...okenizerFast      test_slow_tokenizer = False     test_rust_tokenizer = True     from_pretrained_kwargs = {}      @clas...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_rust_tokenizer_signature`

Occurrences: 1

Context: ...'t have tokenizer_file in its signature")     def test_rust_tokenizer_signature(self):         pass      @unittest.skip(reason="N...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_simple_encode_decode`

Occurrences: 1

Context: ...elf.rust_tokenizer.add_eos_token = False      def test_simple_encode_decode(self):         rust_tokenizer = self.rust_tokeniz...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...st_tokenizer_class = PreTrainedTokenizerFast      test_slow_tokenizer = False     test_rust_tokenizer = True     from_p...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_special_tokens_initialization`

Occurrences: 1

Context: ...           ".",             ],         )      def test_special_tokens_initialization(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...require_tokenizers,     require_torch, )  from ...test_tokenization_common import SMALL_TRAINING_CORPUS, TokenizerTesterMixi...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_training_new_tokenizer`

Occurrences: 1

Context: ...assertTrue(special_token_id in r_output)      def test_training_new_tokenizer(self):         # This feature only exists for fas...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `test_training_new_tokenizer_with_special_tokens_change`

Occurrences: 1

Context: ...s_map, new_tokenizer.special_tokens_map)      def test_training_new_tokenizer_with_special_tokens_change(self):         # This feature only exists for fas...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...tokenizer import MoshiConverter from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `that`

Occurrences: 5

Context: ...pected_result, decoded_input)          # We check that the parameters of the tokenizer remained the same...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `tokenizer_file`

Occurrences: 1

Context: ...skip(reason="PreTrainedTokenizerFast doesn't have tokenizer_file in its signature")     def test_rust_tokenizer_si...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `tokenizer_object`

Occurrences: 2

Context: ... tokenizer = PreTrainedTokenizerFast(             tokenizer_object=MoshiConverter(vocab_file=SAMPLE_VOCAB).converted...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `tokenizer_r`

Occurrences: 3

Context: ...Token("<special>", lstrip=True)]                  tokenizer_r = self.rust_tokenizer_class.from_pretrained(     ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `train_new_from_iterator`

Occurrences: 3

Context: ...ust_tokenizer()         new_tokenizer = tokenizer.train_new_from_iterator(SMALL_TRAINING_CORPUS, 100)          # Test we ca...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...he License.  import inspect import unittest  from transformers import (     SPIECE_UNDERLINE,     AddedToken,   ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...inedTokenizerFast,     SpecialTokensMixin, ) from transformers.convert_slow_tokenizer import MoshiConverter from transformers.testing_u...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...convert_slow_tokenizer import MoshiConverter from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...tations under the License.  import inspect import unittest  from transformers import (     SPIECE_UNDERLINE,...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ...erted(),             bos_token="<s>",             unk_token="<unk>",             eos_token="</s>",         ) ...

[View in documentation](test_tokenization_moshi.py_docs.md)

### `vocab_file`

Occurrences: 2

Context: ...Fast(             tokenizer_object=MoshiConverter(vocab_file=SAMPLE_VOCAB).converted(),             bos_token=...

[View in documentation](test_tokenization_moshi.py_docs.md)

