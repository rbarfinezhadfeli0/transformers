# Keywords: test_tokenization_siglip.py

**File**: `tests/models/siglip/test_tokenization_siglip.py`
**Keywords extracted**: 123

---

## Keyword Index

### `AddedToken`

Occurrences: 4

Context: ...perty  from transformers import SPIECE_UNDERLINE, AddedToken, BatchEncoding, SiglipTokenizer from transformers...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...transformers import SPIECE_UNDERLINE, AddedToken, BatchEncoding, SiglipTokenizer from transformers.testing_utils ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `BySiglipTokenization`

Occurrences: 1

Context: ...",tokenizer_without_change_in_init.get_vocab()) # BySiglipTokenization no vocab                 self.assertEqual(       ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `CommonSpmIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class CommonSpmIntegrationTests(unittest.TestCase):     """     A class that regr...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `NormalizerSpec`

Occurrences: 2

Context: ...outputs match sp_model's         # `sentencepiece.NormalizerSpec.add_dummy_prefix` attribute         input_ids = s...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `SPIECE_UNDERLINE`

Occurrences: 19

Context: ... import cached_property  from transformers import SPIECE_UNDERLINE, AddedToken, BatchEncoding, SiglipTokenizer from ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = SiglipTok...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `SiglipTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class SiglipTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `SiglipTokenizer`

Occurrences: 10

Context: ...port SPIECE_UNDERLINE, AddedToken, BatchEncoding, SiglipTokenizer from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...tils in tokenizer_list:             with tempfile.TemporaryDirectory() as tmp_dir:                 tokenizer_utils.sav...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ipTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/siglip-base-pa...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `a_new_additional_special_token`

Occurrences: 4

Context: ...ed_tokens = added_tokens_extra_ids + [AddedToken("a_new_additional_special_token", lstrip=True)]                 tokenizer = token...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `add_dummy_prefix`

Occurrences: 1

Context: ...p_model's         # `sentencepiece.NormalizerSpec.add_dummy_prefix` attribute         input_ids = self.tokenizer.enc...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `add_special_tokens`

Occurrences: 6

Context: ...tokens)          ids = tokenizer.encode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(s...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `added_tokens`

Occurrences: 4

Context: ....__name__} ({pretrained_name})"):                 added_tokens = [f"<extra_id_{i}>" for i in range(100)] + [Adde...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `added_tokens_extra_ids`

Occurrences: 4

Context: ...er_config = json.load(json_file)                  added_tokens_extra_ids = [f"<extra_id_{i}>" for i in range(100)]        ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `additional_special_tokens`

Occurrences: 11

Context: ...t_tokenizer(                     pretrained_name, additional_special_tokens=added_tokens, **kwargs                 )         ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ...xpected_text)          special_tokens = tokenizer.all_special_tokens         special_tokens_string = tokenizer.convert...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `an_additional_special_token`

Occurrences: 6

Context: ...= added_tokens_extra_ids + [                     "an_additional_special_token"                 ]                 tokenizer_conf...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ...47, 347, 347, 12, 66, 46, 72, 80, 6, 0])          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `batch_with_eos_added`

Occurrences: 2

Context: ...        tokenizer = self.siglip_tokenizer         batch_with_eos_added = tokenizer(["hi</s>", "I went to the gym</s>", "...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `batch_without_eos_added`

Occurrences: 2

Context: ...i</s>", "I went to the gym</s>", "</s>"])         batch_without_eos_added = tokenizer(["hi", "I went to the gym", ""])     ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import SPIECE_UNDERLINE, Added...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 3

Context: ..., 72, 80, 6, 0])          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ..., "est"])          self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [66, 46, 10, 170, 382])          tokens ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 4

Context: ...string(self):         """Test ``_tokenize`` and ``convert_tokens_to_string``."""         if not self.test_sentencepiece:    ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `cr_output`

Occurrences: 3

Context: ...("Hey this is a <special> token")                 cr_output = tokenizer_cr.encode("Hey this is a <special> to...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...oder_input_ids", batch)         self.assertNotIn("decoder_attention_mask", batch)      def test_max_length(self):         ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `decoder_input_ids`

Occurrences: 2

Context: ...         # check if input_ids are returned and no decoder_input_ids         self.assertIn("input_ids", batch)        ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ... 266, 476, 8532, 270, 4460, 3949, 1682, tokenizer.eos_token_id]         batch = tokenizer(src_text, padding=True...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `expected_input_ids`

Occurrences: 2

Context: ... the background of the city.',         ]          expected_input_ids = [             [260, 638, 3293, 870, 1, 1, 1, 1,...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `expected_src_tokens`

Occurrences: 4

Context: ..., "Another paragraph for summarization."]         expected_src_tokens = [262, 266, 476, 8532, 270, 4460, 3949, 1682, to...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `expected_text`

Occurrences: 2

Context: ...     reverse_text = reverse_text.lower()          expected_text = "this is text to test the tokenizer"         se...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `expected_tgt_tokens`

Occurrences: 2

Context: ...266, 476, 8532, 270, 4460, 3949, 1682, 1]         expected_tgt_tokens = [6254, 267, 260, 1443, 1]          batch = toke...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `extra_id_`

Occurrences: 2

Context: ...ined_name})"):                 added_tokens = [f"<extra_id_{i}>" for i in range(100)] + [AddedToken("<special...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `extra_ids`

Occurrences: 1

Context: ...        tokenizer = SiglipTokenizer(SAMPLE_VOCAB, extra_ids=0, legacy=False)         tokenizer.add_special_to...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...p_tokenizer(self):         return SiglipTokenizer.from_pretrained("google/siglip-base-patch16-224")      @classmeth...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/siglip-base-patch16-224"     tokenizer_...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...additional_special_tokens=added_tokens, **kwargs, from_slow=True                 )                 tokenizer_...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `functools`

Occurrences: 1

Context: ...on import os import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 6

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "I was born in 92000, and t...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...pTokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `get_tokenizer`

Occurrences: 7

Context: ...      token_id = 1          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ...       self.assertListEqual(batch_with_eos_added["input_ids"], batch_without_eos_added["input_ids"])      def...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `json`

Occurrences: 11

Context: ...ions and # limitations under the License.  import json import os import tempfile import unittest from fu...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `json_file`

Occurrences: 4

Context: ... "special_tokens_map.json"), encoding="utf-8") as json_file:                     special_tokens_map = json.lo...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...ts = tokenizer(             text_target=tgt_text, max_length=32, padding="max_length", truncation=True, return...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `new_added_tokens`

Occurrences: 2

Context: ...ial_tokens in the from_pretrained                 new_added_tokens = added_tokens_extra_ids + [AddedToken("a_new_add...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `out_type`

Occurrences: 8

Context: ...   sp_tokens = tokenizer.sp_model.encode("</s>>", out_type=str)         self.assertEqual(sp_tokens, ["</", "...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `p_output`

Occurrences: 3

Context: ...kens, **kwargs                 )                  p_output = tokenizer_p.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `pretrained_name`

Occurrences: 9

Context: ...24")      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs) -> SiglipTokenizer:         pretr...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `r_output`

Occurrences: 4

Context: ...("Hey this is a <special> token")                 r_output = tokenizer_r.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `remove_extra_whitespaces`

Occurrences: 1

Context: ... are eaten         # sentencepiece.NormalizerSpec.remove_extra_whitespaces attribute         input_ids = self.tokenizer.enco...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `require_sentencepiece`

Occurrences: 3

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenizat...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        batch = tokenizer(src_text, padding=True, return_tensors="pt")         self.assertIsInstance(batch, BatchE...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `reverse_text`

Occurrences: 4

Context: ...if converting back to original text works         reverse_text = tokenizer.convert_tokens_to_string(tokens)     ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `rust_tokenizer`

Occurrences: 7

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...okenizer:             tokenizer_list.append((self.rust_tokenizer_class, self.get_rust_tokenizer()))          for tokeniz...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...    tokens = tokenizer.tokenize(sequence)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_siglip.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...= SiglipTokenizer(SAMPLE_VOCAB)         tokenizer.save_pretrained(cls.tmpdirname)      # Copied from tests.models.t...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `setUpClass`

Occurrences: 3

Context: ...iece_ignore_case = True      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `siglip_tokenizer`

Occurrences: 6

Context: ...       ],         )      @cached_property     def siglip_tokenizer(self):         return SiglipTokenizer.from_pretra...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `sp_model`

Occurrences: 9

Context: ...24", legacy=False)          sp_tokens = tokenizer.sp_model.encode("</s>>", out_type=str)         self.assert...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `sp_tokens`

Occurrences: 3

Context: .../siglip-base-patch16-224", legacy=False)          sp_tokens = tokenizer.sp_model.encode("</s>>", out_type=str...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `special_token`

Occurrences: 2

Context: ...vert_tokens_to_string(special_tokens)         for special_token in special_tokens:             self.assertIn(spec...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `special_token_id`

Occurrences: 4

Context: ..."Hey this is a <special> token")                  special_token_id = tokenizer_r.encode("<special>", add_special_tok...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `special_tokens`

Occurrences: 4

Context: ...assertEqual(reverse_text, expected_text)          special_tokens = tokenizer.all_special_tokens         special_to...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `special_tokens_map`

Occurrences: 6

Context: ...                 with open(os.path.join(tmp_dir, "special_tokens_map.json"), encoding="utf-8") as json_file:          ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `special_tokens_string`

Occurrences: 3

Context: ...ial_tokens = tokenizer.all_special_tokens         special_tokens_string = tokenizer.convert_tokens_to_string(special_toke...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `special_tokens_string_rust`

Occurrences: 2

Context: ...tokenizer = self.get_rust_tokenizer()             special_tokens_string_rust = rust_tokenizer.convert_tokens_to_string(special...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `src_text`

Occurrences: 6

Context: ...        tokenizer = self.siglip_tokenizer         src_text = ["A long paragraph for summarization.", "Anothe...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ... under the License.  import json import os import tempfile import unittest from functools import cached_prop...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_add_dummy_prefix`

Occurrences: 1

Context: ...     )         cls.tokenizer = tokenizer      def test_add_dummy_prefix(self):         # make sure `'▁'` is prepended, an...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 2

Context: ...models.t5.test_tokenization_t5.T5TokenizationTest.test_convert_token_and_id with T5->Siglip     def test_convert_token_and_id...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_empty_target_text`

Occurrences: 1

Context: ...sertEqual((2, 9), batch.input_ids.shape)      def test_empty_target_text(self):         tokenizer = self.siglip_tokenizer ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_eos_in_input`

Occurrences: 1

Context: ...Equal(32, targets["input_ids"].shape[1])      def test_eos_in_input(self):         tokenizer = self.siglip_tokenizer ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_eos_treatment`

Occurrences: 1

Context: ...     self.assertListEqual(ids, rust_ids)      def test_eos_treatment(self):         tokenizer = self.siglip_tokenizer ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...  self.assertEqual(vocab_keys[1], "<s>")      def test_full_tokenizer(self):         tokenizer = SiglipTokenizer(SAMPLE...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_max_length`

Occurrences: 1

Context: ...rtNotIn("decoder_attention_mask", batch)      def test_max_length(self):         tokenizer = self.siglip_tokenizer ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_prepare_batch`

Occurrences: 1

Context: ...], batch_without_eos_added["input_ids"])      def test_prepare_batch(self):         tokenizer = self.siglip_tokenizer ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_remove_extra_whitespaces`

Occurrences: 1

Context: ...izer.sp_model.encode("▁", out_type=str))      def test_remove_extra_whitespaces(self):         # make sure the extra spaces are e...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 2

Context: ...models.t5.test_tokenization_t5.T5TokenizationTest.test_rust_and_python_full_tokenizers with T5->Siglip     def test_rust_and_python_full...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 5

Context: ...16-224"     tokenizer_class = SiglipTokenizer     test_rust_tokenizer = False     test_sentencepiece = True     test_se...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_sentencepiece`

Occurrences: 4

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_sentencepiece_ignore_case`

Occurrences: 3

Context: ...kenizer = False     test_sentencepiece = True     test_sentencepiece_ignore_case = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_sentencepiece_tokenize_and_convert_tokens_to_string`

Occurrences: 1

Context: ...                    ),                 )      def test_sentencepiece_tokenize_and_convert_tokens_to_string(self):         """Test ``_tokenize`` and ``conver...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...elf):         tokenizer_list = []         if self.test_slow_tokenizer:             tokenizer_list.append((self.tokenize...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_some_edge_cases`

Occurrences: 1

Context: ...elf.assertListEqual(input_ids, expected)      def test_some_edge_cases(self):         tokenizer = SiglipTokenizer.from_p...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_special_tokens_initialization`

Occurrences: 2

Context: ...models.t5.test_tokenization_t5.T5TokenizationTest.test_special_tokens_initialization with T5->Siglip     def test_special_tokens_initi...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_special_tokens_initialization_with_non_empty_additional_special_tokens`

Occurrences: 2

Context: ...models.t5.test_tokenization_t5.T5TokenizationTest.test_special_tokens_initialization_with_non_empty_additional_special_tokens with T5->Siglip     def test_special_tokens_initi...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_subword_regularization_tokenizer`

Occurrences: 1

Context: ..."SiglipTokenizer strips the punctuation")     def test_subword_regularization_tokenizer(self):         pass      # Copied from tests.mode...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ..._sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...g, special_tokens_string_rust)      @slow     def test_tokenizer_integration(self):         tokenizer = SiglipTokenizer.from_p...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... BatchEncoding, SiglipTokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tests.models.t5.test_tokenization_t5.T5TokenizationTest.test_convert_token_and_id`

Occurrences: 1

Context: ...ave_pretrained(cls.tmpdirname)      # Copied from tests.models.t5.test_tokenization_t5.T5TokenizationTest.test_convert_token_and_id with T5->Siglip     def test_convert_token_and_id...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tests.models.t5.test_tokenization_t5.T5TokenizationTest.test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...ned(pretrained_name, **kwargs)      # Copied from tests.models.t5.test_tokenization_t5.T5TokenizationTest.test_rust_and_python_full_tokenizers with T5->Siglip     def test_rust_and_python_full...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tests.models.t5.test_tokenization_t5.T5TokenizationTest.test_special_tokens_initialization`

Occurrences: 1

Context: ..._tokenizer(self):         pass      # Copied from tests.models.t5.test_tokenization_t5.T5TokenizationTest.test_special_tokens_initialization with T5->Siglip     def test_special_tokens_initi...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tests.models.t5.test_tokenization_t5.T5TokenizationTest.test_special_tokens_initialization_with_non_empty_additional_special_tokens`

Occurrences: 1

Context: ...special_token_id in cr_output)      # Copied from tests.models.t5.test_tokenization_t5.T5TokenizationTest.test_special_tokens_initialization_with_non_empty_additional_special_tokens with T5->Siglip     def test_special_tokens_initi...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `text_target`

Occurrences: 2

Context: ...mmary."]         targets = tokenizer(             text_target=tgt_text, max_length=32, padding="max_length", tr...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tgt_text`

Occurrences: 4

Context: ...        tokenizer = self.siglip_tokenizer         tgt_text = ["Summary of the text.", "Another summary."]   ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `that`

Occurrences: 5

Context: ...        # the following checks allow us to verify that our test works as expected, i.e. that the tokeniz...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tmp_dir`

Occurrences: 8

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 tokenizer_utils.save_pretrained(...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...t_id_to_token``."""         token = "<s>"         token_id = 1          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tokenizer_class`

Occurrences: 7

Context: ...trained_id = "google/siglip-base-patch16-224"     tokenizer_class = SiglipTokenizer     test_rust_tokenizer = False...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tokenizer_config`

Occurrences: 6

Context: ...                 with open(os.path.join(tmp_dir, "tokenizer_config.json"), encoding="utf-8") as json_file:          ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tokenizer_cr`

Occurrences: 2

Context: ...okens, **kwargs                 )                 tokenizer_cr = self.get_rust_tokenizer(                     pr...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tokenizer_list`

Occurrences: 4

Context: ...on_empty_additional_special_tokens(self):         tokenizer_list = []         if self.test_slow_tokenizer:        ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tokenizer_p`

Occurrences: 2

Context: ... from_slow=True                 )                 tokenizer_p = self.tokenizer_class.from_pretrained(          ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tokenizer_r`

Occurrences: 3

Context: ...Token("<special>", lstrip=True)]                  tokenizer_r = self.get_rust_tokenizer(                     pr...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tokenizer_utils`

Occurrences: 2

Context: ..._rust_tokenizer()))          for tokenizer_class, tokenizer_utils in tokenizer_list:             with tempfile.Temp...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tokenizer_without_change_in_init`

Occurrences: 5

Context: ...# "special_tokens_map.json" files                 tokenizer_without_change_in_init = tokenizer_class.from_pretrained(               ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ttest from functools import cached_property  from transformers import SPIECE_UNDERLINE, AddedToken, BatchEncodin...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..., AddedToken, BatchEncoding, SiglipTokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...se.  import json import os import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_tokenization_siglip.py_docs.md)

### `vocab_keys`

Occurrences: 3

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_siglip.py_docs.md)

