# Keywords: test_tokenization_llama.py

**File**: `tests/models/llama/test_tokenization_llama.py`
**Keywords extracted**: 166

---

## Keyword Index

### `AddedToken`

Occurrences: 5

Context: ...m transformers import (     SPIECE_UNDERLINE,     AddedToken,     AutoTokenizer,     LlamaTokenizer,     Llama...

[View in documentation](test_tokenization_llama.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...mport (     SPIECE_UNDERLINE,     AddedToken,     AutoTokenizer,     LlamaTokenizer,     LlamaTokenizerFast,     ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `CommonSpmIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class CommonSpmIntegrationTests(unittest.TestCase):     """     A class that regr...

[View in documentation](test_tokenization_llama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_llama.py_docs.md)

### `LlamaIntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class LlamaIntegrationTest(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_tokenization_llama.py_docs.md)

### `LlamaTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class LlamaTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_llama.py_docs.md)

### `LlamaTokenizer`

Occurrences: 9

Context: ...UNDERLINE,     AddedToken,     AutoTokenizer,     LlamaTokenizer,     LlamaTokenizerFast,     PreTrainedTokenizerF...

[View in documentation](test_tokenization_llama.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 10

Context: ...Token,     AutoTokenizer,     LlamaTokenizer,     LlamaTokenizerFast,     PreTrainedTokenizerFast, ) from transformers...

[View in documentation](test_tokenization_llama.py_docs.md)

### `NamedTemporaryFile`

Occurrences: 1

Context: ...w_tokenizer(self.tokenizer)         with tempfile.NamedTemporaryFile() as f:             new_tokenizer.save(f.name)   ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `NormalizerSpec`

Occurrences: 2

Context: ...outputs match sp_model's         # `sentencepiece.NormalizerSpec.add_dummy_prefix` attribute         input_ids = s...

[View in documentation](test_tokenization_llama.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...pt",                     )                 except NotImplementedError:                     self.skipTest(reason="Encoun...

[View in documentation](test_tokenization_llama.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 4

Context: ...,     LlamaTokenizer,     LlamaTokenizerFast,     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer impor...

[View in documentation](test_tokenization_llama.py_docs.md)

### `SentencePiece`

Occurrences: 2

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = LlamaToke...

[View in documentation](test_tokenization_llama.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...with_model_file_only(self):         with tempfile.TemporaryDirectory() as tmp_dir:             hf_hub_download(repo_id...

[View in documentation](test_tokenization_llama.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...maTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = ["hf-internal-testing/...

[View in documentation](test_tokenization_llama.py_docs.md)

### `TikTokenIntegrationTests`

Occurrences: 1

Context: ...rip   @require_tiktoken @require_read_token class TikTokenIntegrationTests(unittest.TestCase):     """     A class that regr...

[View in documentation](test_tokenization_llama.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ... slow, )  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_llama.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...r.encode(" Hey ")          with self.assertRaises(ValueError):             tokenizer = LlamaTokenizerFast(    ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `add_bos_token`

Occurrences: 8

Context: ...nal-testing/llama-tokenizer", add_eos_token=True, add_bos_token=False         )         fast = fast_tokenizer.enc...

[View in documentation](test_tokenization_llama.py_docs.md)

### `add_dummy_prefix`

Occurrences: 1

Context: ...p_model's         # `sentencepiece.NormalizerSpec.add_dummy_prefix` attribute         input_ids = self.tokenizer.enc...

[View in documentation](test_tokenization_llama.py_docs.md)

### `add_eos_token`

Occurrences: 13

Context: ...w == [1, 319, 4559, 1243]          fast_tokenizer.add_eos_token = False         fast = fast_tokenizer.encode("A s...

[View in documentation](test_tokenization_llama.py_docs.md)

### `add_prefix_space`

Occurrences: 6

Context: ...      slow_ = self.get_tokenizer(pretrained_name, add_prefix_space=False, legacy=False)         fast_ = self.get_rus...

[View in documentation](test_tokenization_llama.py_docs.md)

### `add_special_tokens`

Occurrences: 31

Context: ...pecial_token_id = tokenizer_r.encode("<special>", add_special_tokens=False)[0]                  self.assertTrue(specia...

[View in documentation](test_tokenization_llama.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ..., legacy=False, from_slow=True)         tokenizer.add_tokens([AddedToken("<REPR_END>", rstrip=True, lstrip=Tru...

[View in documentation](test_tokenization_llama.py_docs.md)

### `added_tokens`

Occurrences: 4

Context: ....__name__} ({pretrained_name})"):                 added_tokens = [AddedToken("<special>", lstrip=True)]         ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `additional_special_tokens`

Occurrences: 7

Context: ...t_tokenizer(                     pretrained_name, additional_special_tokens=added_tokens, **kwargs                 )         ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `all_languages`

Occurrences: 1

Context: ...         dataset = load_dataset("facebook/xnli", "all_languages")          for item in tqdm.tqdm(dataset["train"]...

[View in documentation](test_tokenization_llama.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...              self.assertEqual(batch_encoder_only.attention_mask.shape[1], 3)                 self.assertNotIn("de...

[View in documentation](test_tokenization_llama.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ... 12, 66, 46, 72, 80, 6, 0, 4],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_llama.py_docs.md)

### `batch_encoder_only`

Occurrences: 4

Context: ...ual(batch.input_ids.shape[1], 3)                  batch_encoder_only = tokenizer(text=text, max_length=3, return_tenso...

[View in documentation](test_tokenization_llama.py_docs.md)

### `begin_of_text`

Occurrences: 6

Context: ...s = 256         special_tokens = [             "<|begin_of_text|>",             "<|end_of_text|>",             "<...

[View in documentation](test_tokenization_llama.py_docs.md)

### `bos_token`

Occurrences: 5

Context: ...erFast(             SAMPLE_VOCAB, eos_token=None, bos_token=None, add_bos_token=False, add_eos_token=False   ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `checkpoint_name`

Occurrences: 3

Context: ...    @classmethod     def setUpClass(cls):         checkpoint_name = "hf-internal-testing/llama-tokenizer-non-normal...

[View in documentation](test_tokenization_llama.py_docs.md)

### `code_x_glue_ct_code_to_text`

Occurrences: 1

Context: ...tokenizer          dataset = load_dataset("google/code_x_glue_ct_code_to_text", "go")         for item in tqdm.tqdm(dataset["va...

[View in documentation](test_tokenization_llama.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...0, 4],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_llama.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 3

Context: ...     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer import convert_slow_tokenizer from transformers.t...

[View in documentation](test_tokenization_llama.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [285, 46, 10, 170, 382],    ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `cr_output`

Occurrences: 3

Context: ... this is a <special> token")                      cr_output = tokenizer_cr.encode("Hey this is a <special> to...

[View in documentation](test_tokenization_llama.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...port shutil import tempfile import unittest  from datasets import load_dataset from huggingface_hub import h...

[View in documentation](test_tokenization_llama.py_docs.md)

### `decoded_tokens`

Occurrences: 16

Context: ...(tokens, ["<s>", "▁Hello", "<s>", "how"])         decoded_tokens = tokenizer.decode(input_ids)         self.assert...

[View in documentation](test_tokenization_llama.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...sk.shape[1], 3)                 self.assertNotIn("decoder_input_ids", batch_encoder_only)      @unittest.skip(reason=...

[View in documentation](test_tokenization_llama.py_docs.md)

### `end_header_id`

Occurrences: 1

Context: ...            "<|start_header_id|>",             "<|end_header_id|>",             "<|reserved_special_token_4|>",  ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `end_of_text`

Occurrences: 4

Context: ...[             "<|begin_of_text|>",             "<|end_of_text|>",             "<|reserved_special_token_0|>",  ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `eos_token`

Occurrences: 7

Context: ...nts=True)         tokenizer.pad_token = tokenizer.eos_token         tokenizer.save_pretrained(cls.tmpdirname)...

[View in documentation](test_tokenization_llama.py_docs.md)

### `eot_id`

Occurrences: 1

Context: ...   "<|reserved_special_token_4|>",             "<|eot_id|>",             "<|python_tag|>",  # end of turn ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `example_inputs`

Occurrences: 8

Context: ...ue, lstrip=True)], special_tokens=False)          example_inputs = tokenizer.tokenize("<REPR_END>inform<s>. Hey.  ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[1, 4103, 689, 414, 313, 24784, ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `extra_id`

Occurrences: 1

Context: ...ut after the extra id is the same as if         # extra_id was not there         input_ids = self.tokenizer....

[View in documentation](test_tokenization_llama.py_docs.md)

### `extra_ids`

Occurrences: 1

Context: ...         tokenizer = LlamaTokenizer(SAMPLE_VOCAB, extra_ids=0, add_bos_token=False, legacy=False)         tok...

[View in documentation](test_tokenization_llama.py_docs.md)

### `fast_tokenizer`

Occurrences: 8

Context: ...:         slow_tokenizer = self.tokenizer         fast_tokenizer = self.rust_tokenizer         slow = slow_tokeniz...

[View in documentation](test_tokenization_llama.py_docs.md)

### `from_pretrained`

Occurrences: 21

Context: ...me way                 tokenizer_rp = tokenizer_r.from_pretrained(tmpdirname2)                 tokenizer_pp = token...

[View in documentation](test_tokenization_llama.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = ["hf-internal-testing/llama-tokenizer", "meta-l...

[View in documentation](test_tokenization_llama.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...kenizer = False     test_sentencepiece = True     from_pretrained_kwargs = {}      @classmethod     def setUpClass(cls):  ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `from_slow`

Occurrences: 4

Context: ...ed_tokens,                         **kwargs,  # , from_slow=True <- unfortunately too slow to convert        ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 5

Context: ...ined_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwargs)                 tokeni...

[View in documentation](test_tokenization_llama.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...izer from transformers.testing_utils import (     get_tests_dir,     nested_simplify,     require_read_token,    ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `get_tokenizer`

Occurrences: 3

Context: ...ame, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)                  tmpdi...

[View in documentation](test_tokenization_llama.py_docs.md)

### `get_tokenizers`

Occurrences: 3

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def get_tokenizers(self, **kwargs):         kwargs.update({"pad_toke...

[View in documentation](test_tokenization_llama.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...s import load_dataset from huggingface_hub import hf_hub_download  from transformers import (     SPIECE_UNDERLINE,...

[View in documentation](test_tokenization_llama.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ... unittest  from datasets import load_dataset from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `input_ids`

Occurrences: 55

Context: ...okenizer")                 self.assertEqual(batch.input_ids.shape[1], 3)                 # max_target_length ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `integration_tests`

Occurrences: 1

Context: ...e)         return cls      @require_torch     def integration_tests(self):         inputs = self.tokenizer(          ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `keep_accents`

Occurrences: 2

Context: ...         tokenizer = LlamaTokenizer(SAMPLE_VOCAB, keep_accents=True)         tokenizer.pad_token = tokenizer.eos...

[View in documentation](test_tokenization_llama.py_docs.md)

### `legacy_format`

Occurrences: 4

Context: ...dirname2)                  # Save tokenizer rust, legacy_format=True                 tmpdirname2 = tempfile.mkdte...

[View in documentation](test_tokenization_llama.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...rt tempfile import unittest  from datasets import load_dataset from huggingface_hub import hf_hub_download  from...

[View in documentation](test_tokenization_llama.py_docs.md)

### `local_dir`

Occurrences: 1

Context: ...huggyllama/llama-7b", filename="tokenizer.model", local_dir=tmp_dir)             tokenizer_fast = self.rust_t...

[View in documentation](test_tokenization_llama.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...               text=text,                         max_length=3,                         return_tensors="pt",  ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `max_target_length`

Occurrences: 1

Context: ...al(batch.input_ids.shape[1], 3)                 # max_target_length will default to max_length if not specified      ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="hf-internal-testing/llama-tokenizer",           ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `model_path`

Occurrences: 4

Context: ...  """      def test_tiktoken_llama(self):         model_path = "hf-internal-testing/llama-3-8b-internal"      ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `nested_simplify`

Occurrences: 2

Context: ...ers.testing_utils import (     get_tests_dir,     nested_simplify,     require_read_token,     require_sentencepiec...

[View in documentation](test_tokenization_llama.py_docs.md)

### `new_serialized`

Occurrences: 3

Context: ...  # Re-opening since `f` is in bytes.             new_serialized = open(f.name).read()             with open("out_...

[View in documentation](test_tokenization_llama.py_docs.md)

### `new_tokenizer`

Occurrences: 2

Context: ...               old_serialized = f.read()          new_tokenizer = convert_slow_tokenizer(self.tokenizer)         ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `no_prefix_space_tokens`

Occurrences: 2

Context: ...yllama/llama-7b", add_prefix_space=False)         no_prefix_space_tokens = tokenizer_no_prefix_space.tokenize("Hey")      ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `num_reserved_special_tokens`

Occurrences: 2

Context: ... 2028, 374, 264, 1296, 11914, 13, 128001]         num_reserved_special_tokens = 256         special_tokens = [             "<|b...

[View in documentation](test_tokenization_llama.py_docs.md)

### `old_serialized`

Occurrences: 2

Context: ...dirname, "tokenizer.json")) as f:                 old_serialized = f.read()          new_tokenizer = convert_slow_...

[View in documentation](test_tokenization_llama.py_docs.md)

### `out_tokenizer`

Occurrences: 1

Context: ...ized = open(f.name).read()             with open("out_tokenizer.json", "w") as g:                 g.write(new_ser...

[View in documentation](test_tokenization_llama.py_docs.md)

### `out_type`

Occurrences: 8

Context: ...    sp_tokens = tokenizer.sp_model.encode("<s>>", out_type=str)         self.assertEqual(sp_tokens, ["<", "s...

[View in documentation](test_tokenization_llama.py_docs.md)

### `p_output`

Occurrences: 3

Context: ...kwargs                     )                      p_output = tokenizer_p.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_llama.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...AMPLE_VOCAB, keep_accents=True)         tokenizer.pad_token = tokenizer.eos_token         tokenizer.save_pret...

[View in documentation](test_tokenization_llama.py_docs.md)

### `piece_to_id`

Occurrences: 3

Context: ...sp_encode = [             self.tokenizer.sp_model.piece_to_id("▁He"),             self.tokenizer.sp_model.piece...

[View in documentation](test_tokenization_llama.py_docs.md)

### `pretrained_name`

Occurrences: 14

Context: ...ting/llama-tokenizer", {})         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_llama.py_docs.md)

### `pyth_tokenizer`

Occurrences: 30

Context: ...     def test_simple_encode_decode(self):         pyth_tokenizer = self.tokenizer         rust_tokenizer = self.ru...

[View in documentation](test_tokenization_llama.py_docs.md)

### `python_tag`

Occurrences: 1

Context: ...en_4|>",             "<|eot_id|>",             "<|python_tag|>",  # end of turn         ] + [f"<|reserved_spec...

[View in documentation](test_tokenization_llama.py_docs.md)

### `r_output`

Occurrences: 4

Context: ...okens, **kwargs                 )                 r_output = tokenizer_r.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_llama.py_docs.md)

### `remove_extra_whitespaces`

Occurrences: 1

Context: ...         # `______`. sentencepiece.NormalizerSpec.remove_extra_whitespaces attribute is set to False          input_ids = se...

[View in documentation](test_tokenization_llama.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...rectory() as tmp_dir:             hf_hub_download(repo_id="huggyllama/llama-7b", filename="tokenizer.model"...

[View in documentation](test_tokenization_llama.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...ort (     get_tests_dir,     nested_simplify,     require_read_token,     require_sentencepiece,     require_tiktoken,...

[View in documentation](test_tokenization_llama.py_docs.md)

### `require_sentencepiece`

Occurrences: 4

Context: ...     nested_simplify,     require_read_token,     require_sentencepiece,     require_tiktoken,     require_tokenizers,   ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `require_tiktoken`

Occurrences: 2

Context: ...equire_read_token,     require_sentencepiece,     require_tiktoken,     require_tokenizers,     require_torch,     s...

[View in documentation](test_tokenization_llama.py_docs.md)

### `require_tokenizers`

Occurrences: 4

Context: ... require_sentencepiece,     require_tiktoken,     require_tokenizers,     require_torch,     slow, )  from ...test_tok...

[View in documentation](test_tokenization_llama.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...    require_tiktoken,     require_tokenizers,     require_torch,     slow, )  from ...test_tokenization_common im...

[View in documentation](test_tokenization_llama.py_docs.md)

### `reserved_special_token_`

Occurrences: 1

Context: ..."<|python_tag|>",  # end of turn         ] + [f"<|reserved_special_token_{i}|>" for i in range(5, num_reserved_special_toke...

[View in documentation](test_tokenization_llama.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...            max_length=3,                         return_tensors="pt",                     )                 excep...

[View in documentation](test_tokenization_llama.py_docs.md)

### `rust_tokenizer`

Occurrences: 40

Context: ...izer.from_pretrained(checkpoint_name)         cls.rust_tokenizer = LlamaTokenizerFast.from_pretrained(checkpoint_n...

[View in documentation](test_tokenization_llama.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 3

Context: ...-7b-hf"]     tokenizer_class = LlamaTokenizer     rust_tokenizer_class = LlamaTokenizerFast      test_rust_tokenizer = F...

[View in documentation](test_tokenization_llama.py_docs.md)

### `save_pretrained`

Occurrences: 10

Context: ...pad_token = tokenizer.eos_token         tokenizer.save_pretrained(cls.tmpdirname)      def get_tokenizers(self, **k...

[View in documentation](test_tokenization_llama.py_docs.md)

### `setUpClass`

Occurrences: 4

Context: ..._pretrained_kwargs = {}      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `shutil`

Occurrences: 5

Context: ... limitations under the License.  import os import shutil import tempfile import unittest  from datasets im...

[View in documentation](test_tokenization_llama.py_docs.md)

### `skip_special_tokens`

Occurrences: 18

Context: ... self.assertEqual(slow_.decode(EXPECTED_WO_SPACE, skip_special_tokens=True), inputs)         self.assertEqual(         ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `slow_tokenizer`

Occurrences: 6

Context: ...      def test_fast_special_tokens(self):         slow_tokenizer = self.tokenizer         fast_tokenizer = self.ru...

[View in documentation](test_tokenization_llama.py_docs.md)

### `sp_encode`

Occurrences: 8

Context: ...sertEqual(input_ids, [7, 4, 156, 86, 20])         sp_encode = self.tokenizer.sp_model.encode(". Hello")      ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `sp_model`

Occurrences: 19

Context: ...7b", legacy=False)          sp_tokens = tokenizer.sp_model.encode("<s>>", out_type=str)         self.assertE...

[View in documentation](test_tokenization_llama.py_docs.md)

### `sp_tokens`

Occurrences: 3

Context: ...ned("huggyllama/llama-7b", legacy=False)          sp_tokens = tokenizer.sp_model.encode("<s>>", out_type=str)...

[View in documentation](test_tokenization_llama.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 6

Context: ...de("<REPR_END>inform", add_special_tokens=False), spaces_between_special_tokens=False         )         self.assertEqual(out1, "<...

[View in documentation](test_tokenization_llama.py_docs.md)

### `special_token_id`

Occurrences: 4

Context: ..."Hey this is a <special> token")                  special_token_id = tokenizer_r.encode("<special>", add_special_tok...

[View in documentation](test_tokenization_llama.py_docs.md)

### `special_tokens`

Occurrences: 6

Context: ...edToken("<REPR_END>", rstrip=True, lstrip=True)], special_tokens=False)          example_inputs = tokenizer.tokeni...

[View in documentation](test_tokenization_llama.py_docs.md)

### `special_tokens_map`

Occurrences: 3

Context: ...nd Python                 for key in tokenizer_pp.special_tokens_map:                     self.assertTrue(hasattr(toke...

[View in documentation](test_tokenization_llama.py_docs.md)

### `start_header_id`

Occurrences: 1

Context: ...   "<|reserved_special_token_3|>",             "<|start_header_id|>",             "<|end_header_id|>",             ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tempfile`

Occurrences: 8

Context: ...nder the License.  import os import shutil import tempfile import unittest  from datasets import load_datase...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_add_dummy_prefix`

Occurrences: 1

Context: ...tokenizer = tokenizer         return cls      def test_add_dummy_prefix(self):         # make sure `'▁'` is prepended, an...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_add_prefix_space`

Occurrences: 1

Context: ...larization_tokenizer(self):         pass      def test_add_prefix_space(self):         pretrained_name = "hf-internal-tes...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_batch_tokenization`

Occurrences: 1

Context: ...l.rmtree(tmpdirname2)      @require_torch     def test_batch_tokenization(self):         if not self.test_seq2seq:         ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_character_after_special_token`

Occurrences: 1

Context: ...paces are eaten by spm even if not start      def test_character_after_special_token(self):         # Make sure that `tokenizer.tokeni...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_conversion`

Occurrences: 1

Context: ...test.skip("failing, won't fix")     @slow     def test_conversion(self):         # This is excruciatingly slow sinc...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_fast_post_processor`

Occurrences: 1

Context: ...er.sp_model.encode("▁▁▁", out_type=str))      def test_fast_post_processor(self):         tokenizer = LlamaTokenizerFast(   ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_fast_special_tokens`

Occurrences: 1

Context: ..., 1, 1, 1, 1]],             },         )      def test_fast_special_tokens(self):         slow_tokenizer = self.tokenizer   ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ... return super().get_tokenizers(**kwargs)      def test_full_tokenizer(self):         tokenizer = LlamaTokenizer(SAMPLE_...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_integration_test_xnli`

Occurrences: 1

Context: ...o run tokenizer integration tests",     )     def test_integration_test_xnli(self):         import tqdm          pyth_tokenize...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_load_tokenizer_with_model_file_only`

Occurrences: 1

Context: ...CE, skip_special_tokens=True),         )      def test_load_tokenizer_with_model_file_only(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_no_differences_decode`

Occurrences: 1

Context: ...al(rust_tokenizer.encode("<s>"), [1, 1])      def test_no_differences_decode(self):         pyth_tokenizer = self.tokenizer   ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_no_differences_showcase`

Occurrences: 1

Context: ...zer.encode(" Hello"), [1, 29871, 15043])      def test_no_differences_showcase(self):         pyth_tokenizer = self.tokenizer   ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_no_differences_special_tokens`

Occurrences: 1

Context: ...t_tokenizer.decode([30112, 869]), "ا .")      def test_no_differences_special_tokens(self):         pyth_tokenizer = self.tokenizer   ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_no_prefix_space`

Occurrences: 1

Context: ...elf.assertEqual(decoded_tokens, "hello")      def test_no_prefix_space(self):         tokenizer_no_prefix_space = LlamaT...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_remove_extra_whitespaces`

Occurrences: 1

Context: ...izer.sp_model.encode("▁", out_type=str))      def test_remove_extra_whitespaces(self):         # make sure the extra spaces are e...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...   rust_tokenizer_class = LlamaTokenizerFast      test_rust_tokenizer = False     test_sentencepiece = True     from_pr...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...son="Let's wait for the fast tokenizer!")     def test_save_pretrained(self):         self.tokenizers_list += (self.rust...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_save_slow_from_fast_and_reload_fast`

Occurrences: 1

Context: ...slow to build a BPE with SentencePiece.")     def test_save_slow_from_fast_and_reload_fast(self):         pass      def test_special_tokens_...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_simple_encode_decode`

Occurrences: 1

Context: ...ertEqual(old_serialized, new_serialized)      def test_simple_encode_decode(self):         pyth_tokenizer = self.tokenizer   ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...al_token_id in r_output)                  if self.test_slow_tokenizer:                     tokenizer_cr = self.get_rust...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_some_edge_cases`

Occurrences: 1

Context: ...elf.assertEqual(decoded_tokens, "hello")      def test_some_edge_cases(self):         tokenizer = LlamaTokenizer.from_pr...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_special_token_special_word`

Occurrences: 1

Context: ...    self.assertEqual(decoded1, decoded2)      def test_special_token_special_word(self):         # the word inform should be split ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_special_tokens_initialization`

Occurrences: 1

Context: ...fast_and_reload_fast(self):         pass      def test_special_tokens_initialization(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_special_tokens_strip`

Occurrences: 1

Context: ...ns, ["▁He", "ll", "o", ",", "<s>", ","])      def test_special_tokens_strip(self):         input_ids = self.tokenizer.encode(...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_subword_regularization_tokenizer`

Occurrences: 1

Context: ...r 'gw4' crashed on CI, passing locally.")     def test_subword_regularization_tokenizer(self):         pass      def test_add_prefix_spac...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_text`

Occurrences: 5

Context: ...-internal"         subfolder = "original"         test_text = "This is a test sentence."         test_tokens ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_tiktoken_llama`

Occurrences: 1

Context: ...perly handle the special tokens.     """      def test_tiktoken_llama(self):         model_path = "hf-internal-testing/...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...kenizers,     require_torch,     slow, )  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...special_token_id in cr_output)      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `test_tokens`

Occurrences: 4

Context: ...   test_text = "This is a test sentence."         test_tokens = [128000, 2028, 374, 264, 1296, 11914, 13, 12800...

[View in documentation](test_tokenization_llama.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...r import convert_slow_tokenizer from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `that`

Occurrences: 10

Context: ...lass__.__name__}"):                 # Longer text that will definitely require truncation.              ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `thread_ts`

Occurrences: 1

Context: ....slack.com/archives/C01NE71C4F7/p1750680376085749?thread_ts=1750676268.233309&cid=C01NE71C4F7     @unittest.s...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tiktoken_tokenizer`

Occurrences: 8

Context: ...nge(5, num_reserved_special_tokens - 5)]          tiktoken_tokenizer = PreTrainedTokenizerFast.from_pretrained(       ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tmp_dir`

Occurrences: 4

Context: ...f):         with tempfile.TemporaryDirectory() as tmp_dir:             hf_hub_download(repo_id="huggyllama/...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...llama-tokenizer", "meta-llama/Llama-2-7b-hf"]     tokenizer_class = LlamaTokenizer     rust_tokenizer_class = Llama...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tokenizer_cr`

Occurrences: 2

Context: ... if self.test_slow_tokenizer:                     tokenizer_cr = self.get_rust_tokenizer(                       ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tokenizer_fast`

Occurrences: 2

Context: ..."tokenizer.model", local_dir=tmp_dir)             tokenizer_fast = self.rust_tokenizer_class.from_pretrained(tmp_d...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...1, 1, 1, 1, 1, 1, 1]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tokenizer_no_prefix_space`

Occurrences: 2

Context: ...lo")      def test_no_prefix_space(self):         tokenizer_no_prefix_space = LlamaTokenizerFast.from_pretrained("huggyllama/...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tokenizer_p`

Occurrences: 9

Context: ...enizer(pretrained_name, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)  ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tokenizer_p_files`

Occurrences: 5

Context: ...er_r.save_pretrained(tmpdirname2)                 tokenizer_p_files = tokenizer_p.save_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tokenizer_pp`

Occurrences: 6

Context: ...er_r.from_pretrained(tmpdirname2)                 tokenizer_pp = tokenizer_p.from_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tokenizer_r`

Occurrences: 10

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tokenizer_r_files`

Occurrences: 9

Context: ...tmpdirname2 = tempfile.mkdtemp()                  tokenizer_r_files = tokenizer_r.save_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tokenizer_reload`

Occurrences: 3

Context: ...ken_tokenizer.save_pretrained(tmpdirname)         tokenizer_reload = AutoTokenizer.from_pretrained(tmpdirname)      ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tokenizer_rp`

Occurrences: 6

Context: ...g loads correctly in the same way                 tokenizer_rp = tokenizer_r.from_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tokenizer_slow`

Occurrences: 2

Context: ... a test"), [1, 910, 338, 263, 1243])              tokenizer_slow = self.tokenizer_class.from_pretrained(tmp_dir)  ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tokenizers_list`

Occurrences: 3

Context: ...     def test_save_pretrained(self):         self.tokenizers_list += (self.rust_tokenizer_class, "hf-internal-testi...

[View in documentation](test_tokenization_llama.py_docs.md)

### `tqdm`

Occurrences: 5

Context: ... test_integration_test_xnli(self):         import tqdm          pyth_tokenizer = self.tokenizer         ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...from huggingface_hub import hf_hub_download  from transformers import (     SPIECE_UNDERLINE,     AddedToken,   ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...okenizerFast,     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer import convert_slow_tokenizer from transformers.t...

[View in documentation](test_tokenization_llama.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...slow_tokenizer import convert_slow_tokenizer from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_llama.py_docs.md)

### `unittest`

Occurrences: 10

Context: ....  import os import shutil import tempfile import unittest  from datasets import load_dataset from huggingfa...

[View in documentation](test_tokenization_llama.py_docs.md)

