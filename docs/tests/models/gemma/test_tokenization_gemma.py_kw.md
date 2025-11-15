# Keywords: test_tokenization_gemma.py

**File**: `tests/models/gemma/test_tokenization_gemma.py`
**Keywords extracted**: 119

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ...port load_dataset  from transformers import (     AddedToken,     GemmaTokenizer,     GemmaTokenizerFast, ) fr...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `CommonSpmIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class CommonSpmIntegrationTests(unittest.TestCase):     """     A class that regr...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `GemmaIntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class GemmaIntegrationTest(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `GemmaTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class GemmaTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `GemmaTokenizer`

Occurrences: 9

Context: ...t  from transformers import (     AddedToken,     GemmaTokenizer,     GemmaTokenizerFast, ) from transformers.conv...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `GemmaTokenizerFast`

Occurrences: 4

Context: ... import (     AddedToken,     GemmaTokenizer,     GemmaTokenizerFast, ) from transformers.convert_slow_tokenizer impor...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `NamedTemporaryFile`

Occurrences: 1

Context: ...w_tokenizer(self.tokenizer)         with tempfile.NamedTemporaryFile() as f:             new_tokenizer.save(f.name)   ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...pt",                     )                 except NotImplementedError:                     self.skipTest(reason="Encoun...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `SentencePiece`

Occurrences: 2

Context: ...         super().setUpClass()         # We have a SentencePiece fixture for testing         tokenizer = GemmaToke...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...er.save_pretrained("./out")         with tempfile.TemporaryDirectory() as dirname:             self.rust_tokenizer.sav...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...maTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/gemma-7b"     ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ... slow, )  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `add_eos_token`

Occurrences: 9

Context: ...= [2, 235280, 6453, 2121]          fast_tokenizer.add_eos_token = False         fast = fast_tokenizer.encode("A s...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `add_special_tokens`

Occurrences: 17

Context: ...pecial_token_id = tokenizer_r.encode("<special>", add_special_tokens=False)[0]                  self.assertTrue(specia...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...-internal-testing/dummy-gemma")         tokenizer.add_tokens([AddedToken("<REPR_END>", rstrip=True, lstrip=Tru...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `added_tokens`

Occurrences: 4

Context: ....__name__} ({pretrained_name})"):                 added_tokens = [AddedToken("<special>", lstrip=True)]         ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `additional_special_tokens`

Occurrences: 3

Context: ...t_tokenizer(                     pretrained_name, additional_special_tokens=added_tokens, **kwargs                 )         ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `all_languages`

Occurrences: 1

Context: ...         dataset = load_dataset("facebook/xnli", "all_languages")          for item in tqdm.tqdm(dataset["train"]...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...              self.assertEqual(batch_encoder_only.attention_mask.shape[1], 3)                 self.assertNotIn("de...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `batch_encoder_only`

Occurrences: 4

Context: ...ual(batch.input_ids.shape[1], 3)                  batch_encoder_only = tokenizer(text=text, max_length=3, return_tenso...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `checkpoint_name`

Occurrences: 3

Context: ...    @classmethod     def setUpClass(cls):         checkpoint_name = "hf-internal-testing/dummy-gemma"         cls.t...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `code_x_glue_ct_code_to_text`

Occurrences: 1

Context: ...tokenizer          dataset = load_dataset("google/code_x_glue_ct_code_to_text", "go")         for item in tqdm.tqdm(dataset["va...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ... = "<mask>"          slow_tokens = slow_tokenizer.convert_ids_to_tokens(slow_tokenizer.encode(user_added_token))         ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 3

Context: ...izer,     GemmaTokenizerFast, ) from transformers.convert_slow_tokenizer import convert_slow_tokenizer from transformers.t...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `cr_output`

Occurrences: 3

Context: ... this is a <special> token")                      cr_output = tokenizer_cr.encode("Hey this is a <special> to...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...  import os import tempfile import unittest  from datasets import load_dataset  from transformers import (  ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `decoded_tokens`

Occurrences: 4

Context: ...(tokens, ["<s>", "▁Hello", "<s>", "how"])         decoded_tokens = tokenizer.decode(input_ids)         self.assert...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...sk.shape[1], 3)                 self.assertNotIn("decoder_input_ids", batch_encoder_only)      @unittest.skip(reason=...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `eos_token`

Occurrences: 3

Context: ...nts=True)         tokenizer.pad_token = tokenizer.eos_token         tokenizer.save_pretrained(cls.tmpdirname)...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding =  {'input_ids': [[2, 158434, 591, 84193, 3836, 6...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `fast_tokenizer`

Occurrences: 16

Context: ...r         slow_tokenizer = self.tokenizer         fast_tokenizer = self.rust_tokenizer          user_added_token =...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `fast_tokens`

Occurrences: 3

Context: ...(slow_tokenizer.encode(user_added_token))         fast_tokens = slow_tokenizer.convert_ids_to_tokens(fast_token...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...               tokenizer_p = self.tokenizer_class.from_pretrained(                         pretrained_name, additio...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/gemma-7b"     tokenizer_class = GemmaTo...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...kenizer = False     test_sentencepiece = True     from_pretrained_kwargs = {}      @classmethod     def setUpClass(cls):  ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `from_slow`

Occurrences: 2

Context: ...ed_tokens,                         **kwargs,  # , from_slow=True <- unfortunately too slow to convert        ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...lstrip=True)]                  tokenizer_r = self.get_rust_tokenizer(                     pretrained_name, additional_...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...izer from transformers.testing_utils import (     get_tests_dir,     nested_simplify,     require_read_token,    ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `get_tokenizers`

Occurrences: 1

Context: ...2seq is set to False")          tokenizers = self.get_tokenizers()         for tokenizer in tokenizers:           ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ...okenizer")                 self.assertEqual(batch.input_ids.shape[1], 3)                 # max_target_length ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `input_text`

Occurrences: 10

Context: ...rained("hf-internal-testing/dummy-gemma")         input_text = "Hey<eos>. \t\t \n\nyou  é  @#😈  🤗!       , 123...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `integration_tests`

Occurrences: 1

Context: ...en         return cls      @require_torch     def integration_tests(self):         inputs = self.tokenizer(          ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `keep_accents`

Occurrences: 1

Context: ...         tokenizer = GemmaTokenizer(SAMPLE_VOCAB, keep_accents=True)         tokenizer.pad_token = tokenizer.eos...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...rt tempfile import unittest  from datasets import load_dataset  from transformers import (     AddedToken,     G...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...               text=text,                         max_length=3,                         return_tensors="pt",  ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `max_target_length`

Occurrences: 1

Context: ...al(batch.input_ids.shape[1], 3)                 # max_target_length will default to max_length if not specified      ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="google/gemma-2b",             padding=False,    ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `nested_simplify`

Occurrences: 2

Context: ...ers.testing_utils import (     get_tests_dir,     nested_simplify,     require_read_token,     require_sentencepiec...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `new_serialized`

Occurrences: 3

Context: ...  # Re-opening since `f` is in bytes.             new_serialized = open(f.name).read()             with open("out_...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `new_tokenizer`

Occurrences: 2

Context: ...               old_serialized = f.read()          new_tokenizer = convert_slow_tokenizer(self.tokenizer)         ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `old_serialized`

Occurrences: 2

Context: ...dirname, "tokenizer.json")) as f:                 old_serialized = f.read()          new_tokenizer = convert_slow_...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `out_tokenizer`

Occurrences: 1

Context: ...ized = open(f.name).read()             with open("out_tokenizer.json", "w") as g:                 g.write(new_ser...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `out_type`

Occurrences: 5

Context: ...    sp_tokens = tokenizer.sp_model.encode("<s>>", out_type=str)         self.assertEqual(sp_tokens, ["<s>", ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `p_output`

Occurrences: 3

Context: ...kwargs                     )                      p_output = tokenizer_p.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...AMPLE_VOCAB, keep_accents=True)         tokenizer.pad_token = tokenizer.eos_token         tokenizer.save_pret...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `pretrained_name`

Occurrences: 5

Context: ...kens_initialization(self):         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `pyth_tokenizer`

Occurrences: 26

Context: ...     def test_simple_encode_decode(self):         pyth_tokenizer = self.tokenizer         rust_tokenizer = self.ru...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `r_output`

Occurrences: 4

Context: ...okens, **kwargs                 )                 r_output = tokenizer_r.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...ort (     get_tests_dir,     nested_simplify,     require_read_token,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `require_sentencepiece`

Occurrences: 4

Context: ...     nested_simplify,     require_read_token,     require_sentencepiece,     require_tokenizers,     require_torch,     s...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `require_tokenizers`

Occurrences: 4

Context: ...equire_read_token,     require_sentencepiece,     require_tokenizers,     require_torch,     slow, )  from ...test_tok...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     slow, )  from ...test_tokenization_common im...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...            max_length=3,                         return_tensors="pt",                     )                 excep...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `rust_tokenizer`

Occurrences: 40

Context: ...ken="<s>"         )  # add this token         cls.rust_tokenizer = GemmaTokenizerFast.from_pretrained(            ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...emma-7b"     tokenizer_class = GemmaTokenizer     rust_tokenizer_class = GemmaTokenizerFast      test_rust_tokenizer = F...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...pad_token = tokenizer.eos_token         tokenizer.save_pretrained(cls.tmpdirname)      @require_torch     def test_...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `setUpClass`

Occurrences: 3

Context: ..._pretrained_kwargs = {}      @classmethod     def setUpClass(cls):         super().setUpClass()         # We h...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `skip_special_tokens`

Occurrences: 14

Context: ...(pyth_tokenizer.decode([2, 1596, 603, 476, 2121], skip_special_tokens=True), "This is a test")         self.assertEqual...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `slow_decoded`

Occurrences: 2

Context: ...e)         assert slow == target_encoded          slow_decoded = slow_tokenizer.decode(slow, skip_special_tokens...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `slow_from_fast`

Occurrences: 2

Context: ... GemmaTokenizer.from_pretrained(dirname)          slow_from_fast = slow_tokenizer_from_fast.encode(text, add_speci...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `slow_from_fast_decoded`

Occurrences: 2

Context: ... assert slow_from_fast == target_encoded          slow_from_fast_decoded = slow_tokenizer_from_fast.decode(slow, skip_spec...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `slow_tokenizer`

Occurrences: 20

Context: ...okens are not split in the fast tokenizer         slow_tokenizer = self.tokenizer         fast_tokenizer = self.ru...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `slow_tokenizer_from_fast`

Occurrences: 3

Context: ...h fast files present in the directory             slow_tokenizer_from_fast = GemmaTokenizer.from_pretrained(dirname)        ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `slow_tokens`

Occurrences: 2

Context: ...zer          user_added_token = "<mask>"          slow_tokens = slow_tokenizer.convert_ids_to_tokens(slow_token...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `sp_model`

Occurrences: 8

Context: ...ting/dummy-gemma")          sp_tokens = tokenizer.sp_model.encode("<s>>", out_type=str)         self.assertE...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `sp_tokens`

Occurrences: 3

Context: ...ained("hf-internal-testing/dummy-gemma")          sp_tokens = tokenizer.sp_model.encode("<s>>", out_type=str)...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 3

Context: ...de("<REPR_END>inform", add_special_tokens=False), spaces_between_special_tokens=False         )         self.assertEqual(out1, "<...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `special_token_id`

Occurrences: 4

Context: ..."Hey this is a <special> token")                  special_token_id = tokenizer_r.encode("<special>", add_special_tok...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...edToken("<REPR_END>", rstrip=True, lstrip=True)], special_tokens=False)         out1 = tokenizer.decode(          ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `target_encoded`

Occurrences: 3

Context: ...zer = self.tokenizer         text = "a  "         target_encoded = [2, 235250, 139]         slow = slow_tokenizer....

[View in documentation](test_tokenization_gemma.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ... limitations under the License.  import os import tempfile import unittest  from datasets import load_datase...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_batch_tokenization`

Occurrences: 1

Context: ...ained(cls.tmpdirname)      @require_torch     def test_batch_tokenization(self):         if not self.test_seq2seq:         ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_conversion`

Occurrences: 1

Context: ...always failing. Let's skip it")     @slow     def test_conversion(self):         # This is excruciatingly slow sinc...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_edge_case_tabulation`

Occurrences: 1

Context: ...perly handle the special tokens.     """      def test_edge_case_tabulation(self):         fast_tokenizer = GemmaTokenizerFas...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_fast_merge_priority`

Occurrences: 1

Context: ...elf.rust_tokenizer.add_eos_token = False      def test_fast_merge_priority(self):         slow_tokenizer = self.tokenizer   ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_fast_special_tokens`

Occurrences: 1

Context: ...lf.assertEqual(slow_tokens, fast_tokens)      def test_fast_special_tokens(self):         slow_tokenizer = self.tokenizer   ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_integration_test_xnli`

Occurrences: 1

Context: ...o run tokenizer integration tests",     )     def test_integration_test_xnli(self):         import tqdm          pyth_tokenize...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_no_differences_decode`

Occurrences: 1

Context: ..._tokenizer.encode(" Hello"), [2, 25957])      def test_no_differences_decode(self):         self.tokenizer.add_eos_token = Fal...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_no_differences_special_tokens`

Occurrences: 1

Context: ....decode([30112, 869]), " expenditureog")      def test_no_differences_special_tokens(self):         pyth_tokenizer = self.tokenizer   ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...   rust_tokenizer_class = GemmaTokenizerFast      test_rust_tokenizer = False     test_sentencepiece = True     from_pr...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_save_fast_load_slow`

Occurrences: 1

Context: ...zer.sp_model.encode("▁▁", out_type=str))      def test_save_fast_load_slow(self):         # Ensure that we can save a fast t...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_save_slow_from_fast_and_reload_fast`

Occurrences: 1

Context: ...slow to build a BPE with SentencePiece.")     def test_save_slow_from_fast_and_reload_fast(self):         pass      def test_special_tokens_...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_simple_encode_decode`

Occurrences: 1

Context: ...ertEqual(old_serialized, new_serialized)      def test_simple_encode_decode(self):         pyth_tokenizer = self.tokenizer   ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...al_token_id in r_output)                  if self.test_slow_tokenizer:                     tokenizer_cr = self.get_rust...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_some_edge_cases`

Occurrences: 1

Context: ...ual(decoded_tokens, " <s> Hello<s> how")      def test_some_edge_cases(self):         tokenizer = GemmaTokenizer.from_pr...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_special_token_special_word`

Occurrences: 1

Context: ...    self.assertEqual(decoded1, decoded2)      def test_special_token_special_word(self):         # the word inform should be split ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_special_tokens_initialization`

Occurrences: 1

Context: ...fast_and_reload_fast(self):         pass      def test_special_tokens_initialization(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_subword_regularization_tokenizer`

Occurrences: 1

Context: ...r 'gw4' crashed on CI, passing locally.")     def test_subword_regularization_tokenizer(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...kenizers,     require_torch,     slow, )  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...utput)      @slow     @require_read_token     def test_tokenizer_integration(self):         expected_encoding =  {'input_ids':...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_torch_encode_plus_sent_to_model`

Occurrences: 1

Context: ...ss      @unittest.skip(reason="Skipping")     def test_torch_encode_plus_sent_to_model(self):         pass   @require_torch @require_sen...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `test_user_added_tokens`

Occurrences: 1

Context: ..., 1, 1, 1, 1]],             },         )      def test_user_added_tokens(self):         # Ensure that user added tokens ar...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...r import convert_slow_tokenizer from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `that`

Occurrences: 7

Context: ...lass__.__name__}"):                 # Longer text that will definitely require truncation.              ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...):     from_pretrained_id = "google/gemma-7b"     tokenizer_class = GemmaTokenizer     rust_tokenizer_class = Gemma...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `tokenizer_cr`

Occurrences: 2

Context: ... if self.test_slow_tokenizer:                     tokenizer_cr = self.get_rust_tokenizer(                       ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ... 1, 1, 1, 1, 1, 1, 1]]}  # fmt: skip         self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `tokenizer_p`

Occurrences: 2

Context: ...convert                     )                     tokenizer_p = self.tokenizer_class.from_pretrained(          ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `tokenizer_r`

Occurrences: 3

Context: ...Token("<special>", lstrip=True)]                  tokenizer_r = self.get_rust_tokenizer(                     pr...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `tqdm`

Occurrences: 5

Context: ... test_integration_test_xnli(self):         import tqdm          pyth_tokenizer = self.tokenizer         ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...unittest  from datasets import load_dataset  from transformers import (     AddedToken,     GemmaTokenizer,     ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...   GemmaTokenizer,     GemmaTokenizerFast, ) from transformers.convert_slow_tokenizer import convert_slow_tokenizer from transformers.t...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...slow_tokenizer import convert_slow_tokenizer from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...er the License.  import os import tempfile import unittest  from datasets import load_dataset  from transfor...

[View in documentation](test_tokenization_gemma.py_docs.md)

### `user_added_token`

Occurrences: 4

Context: ...    fast_tokenizer = self.rust_tokenizer          user_added_token = "<mask>"          slow_tokens = slow_tokenizer....

[View in documentation](test_tokenization_gemma.py_docs.md)

