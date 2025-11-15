# Keywords: test_tokenization_code_llama.py

**File**: `tests/models/code_llama/test_tokenization_code_llama.py`
**Keywords extracted**: 136

---

## Keyword Index

### `AbstractManagerFactory`

Occurrences: 1

Context: ...""",             """class InterfaceManagerFactory(AbstractManagerFactory):     def __init__(<FILL_ME> def main():     fact...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `AddedToken`

Occurrences: 3

Context: ...m transformers import (     SPIECE_UNDERLINE,     AddedToken,     CodeLlamaTokenizer,     CodeLlamaTokenizerFa...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `CodeLlama`

Occurrences: 8

Context: ...}),             (self.tokenizer_class, "codellama/CodeLlama-34b-Instruct-hf", {}),             (self.rust_tok...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `CodeLlamaTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class CodeLlamaTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `CodeLlamaTokenizer`

Occurrences: 11

Context: ...mport (     SPIECE_UNDERLINE,     AddedToken,     CodeLlamaTokenizer,     CodeLlamaTokenizerFast, ) from transformers....

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `CodeLlamaTokenizerFast`

Occurrences: 7

Context: ...LINE,     AddedToken,     CodeLlamaTokenizer,     CodeLlamaTokenizerFast, ) from transformers.convert_slow_tokenizer impor...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `InterfaceManagerFactory`

Occurrences: 2

Context: ...as a local pip package. """,             """class InterfaceManagerFactory(AbstractManagerFactory):     def __init__(<FILL_M...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `LlamaIntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class LlamaIntegrationTest(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `NamedTemporaryFile`

Occurrences: 1

Context: ...w_tokenizer(self.tokenizer)         with tempfile.NamedTemporaryFile() as f:             new_tokenizer.save(f.name)   ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...pt",                     )                 except NotImplementedError:                     self.skipTest(reason="Encoun...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `SentencePiece`

Occurrences: 2

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = CodeLlama...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...er.save_pretrained("./out")         with tempfile.TemporaryDirectory() as dirname:             self.rust_tokenizer.sav...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...maTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "hf-internal-testing/l...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ... slow, )  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...keep_accents=True)         with self.assertRaises(ValueError):             tokenizer.tokenize("This is <FILL_M...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ceManagerFactory(AbstractManagerFactory):     def __init__(<FILL_ME> def main():     factory = InterfaceMana...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `add_bos_token`

Occurrences: 2

Context: ...nal-testing/llama-tokenizer", add_eos_token=True, add_bos_token=False         )         fast = fast_tokenizer.enc...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `add_eos_token`

Occurrences: 7

Context: ...w == [1, 319, 4559, 1243]          fast_tokenizer.add_eos_token = False         fast = fast_tokenizer.encode("A s...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `add_special_tokens`

Occurrences: 17

Context: ...pecial_token_id = tokenizer_r.encode("<special>", add_special_tokens=False)[0]                  self.assertTrue(specia...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...CodeLlama-7b-hf", legacy=False)         tokenizer.add_tokens([AddedToken("<REPR_END>", rstrip=True, lstrip=Tru...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `added_tokens`

Occurrences: 4

Context: ....__name__} ({pretrained_name})"):                 added_tokens = [AddedToken("<special>", lstrip=True)]         ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `additional_special_tokens`

Occurrences: 3

Context: ...t_tokenizer(                     pretrained_name, additional_special_tokens=added_tokens, **kwargs                 )         ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `all_languages`

Occurrences: 1

Context: ...         dataset = load_dataset("facebook/xnli", "all_languages")          for item in tqdm.tqdm(dataset["train"]...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...              self.assertEqual(batch_encoder_only.attention_mask.shape[1], 3)                 self.assertNotIn("de...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ... 12, 66, 46, 72, 80, 6, 0, 4],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `batch_encoder_only`

Occurrences: 4

Context: ...ual(batch.input_ids.shape[1], 3)                  batch_encoder_only = tokenizer(text=text, max_length=3, return_tenso...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `checkpoint_name`

Occurrences: 3

Context: ...    @classmethod     def setUpClass(cls):         checkpoint_name = "hf-internal-testing/llama-code-tokenizer"     ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `code_x_glue_ct_code_to_text`

Occurrences: 1

Context: ...tokenizer          dataset = load_dataset("google/code_x_glue_ct_code_to_text", "go")         for item in tqdm.tqdm(dataset["va...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `connected_iff_etalisation`

Occurrences: 1

Context: ... all its etalisations are 1-connected. -/ theorem connected_iff_etalisation [C D : precategoroid] (P : quasi_prefunctoid C D)...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...0, 4],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 3

Context: ...,     CodeLlamaTokenizerFast, ) from transformers.convert_slow_tokenizer import convert_slow_tokenizer from transformers.t...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [285, 46, 10, 170, 382],    ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `cr_output`

Occurrences: 3

Context: ... this is a <special> token")                      cr_output = tokenizer_cr.encode("Hey this is a <special> to...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...port shutil import tempfile import unittest  from datasets import load_dataset  from transformers import (  ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `decoded_tokens`

Occurrences: 4

Context: ...(tokens, ["<s>", "▁Hello", "<s>", "how"])         decoded_tokens = tokenizer.decode(input_ids)         self.assert...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...sk.shape[1], 3)                 self.assertNotIn("decoder_input_ids", batch_encoder_only)      @unittest.skip(reason=...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `encode_plus`

Occurrences: 3

Context: ...ne, middle_token=None         )         tokenizer.encode_plus("Hey how are you").input_ids         tokenizer.fi...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...nts=True)         tokenizer.pad_token = tokenizer.eos_token         tokenizer.save_pretrained(cls.tmpdirname)...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[1, 4103, 689, 414, 313, 24784, ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `fast_tokenizer`

Occurrences: 7

Context: ...:         slow_tokenizer = self.tokenizer         fast_tokenizer = self.rust_tokenizer         slow = slow_tokeniz...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `fill_token`

Occurrences: 2

Context: ...trained(             "codellama/CodeLlama-7b-hf", fill_token=None, prefix_token=None, suffix_token=None, middl...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `formatted_prompt`

Occurrences: 4

Context: ...ed("codellama/CodeLlama-7b-Instruct-hf")          formatted_prompt = tokenizer.tokenize(PROMPTS[0])         self.ass...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `from_pretrained`

Occurrences: 17

Context: ...me way                 tokenizer_rp = tokenizer_r.from_pretrained(tmpdirname2)                 tokenizer_pp = token...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "hf-internal-testing/llama-code-tokenizer"     ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...kenizer = False     test_sentencepiece = True     from_pretrained_kwargs = {}      @classmethod     def setUpClass(cls):  ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...ed_tokens,                         **kwargs,  # , from_slow=True <- unfortunately too slow to convert        ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 3

Context: ...ined_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwargs)                 tokeni...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...izer from transformers.testing_utils import (     get_tests_dir,     nested_simplify,     require_sentencepiece, ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...ame, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)                  tmpdi...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `get_tokenizers`

Occurrences: 3

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def get_tokenizers(cls, **kwargs):         kwargs.update({"pad_token...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ...okenizer")                 self.assertEqual(batch.input_ids.shape[1], 3)                 # max_target_length ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ..., "<s>", "[", "/", "INST", "]"]         )         inputs_ids = tokenizer.encode("[INST] How are you doing?<s>[...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `integration_tests`

Occurrences: 1

Context: ...e)         return cls      @require_torch     def integration_tests(self):         inputs = self.tokenizer(          ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `keep_accents`

Occurrences: 3

Context: ...     tokenizer = CodeLlamaTokenizer(SAMPLE_VOCAB, keep_accents=True)         tokenizer.pad_token = tokenizer.eos...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `legacy_format`

Occurrences: 4

Context: ...dirname2)                  # Save tokenizer rust, legacy_format=True                 tmpdirname2 = tempfile.mkdte...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...rt tempfile import unittest  from datasets import load_dataset  from transformers import (     SPIECE_UNDERLINE,...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...               text=text,                         max_length=3,                         return_tensors="pt",  ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `max_target_length`

Occurrences: 1

Context: ...al(batch.input_ids.shape[1], 3)                 # max_target_length will default to max_length if not specified      ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `middle_token`

Occurrences: 1

Context: ...token=None, prefix_token=None, suffix_token=None, middle_token=None         )         tokenizer.encode_plus("Hey...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="hf-internal-testing/llama-code-tokenizer",      ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `nested_simplify`

Occurrences: 2

Context: ...ers.testing_utils import (     get_tests_dir,     nested_simplify,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `new_serialized`

Occurrences: 3

Context: ...  # Re-opening since `f` is in bytes.             new_serialized = open(f.name).read()             with open("out_...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `new_tokenizer`

Occurrences: 2

Context: ...               old_serialized = f.read()          new_tokenizer = convert_slow_tokenizer(self.tokenizer)         ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `old_serialized`

Occurrences: 2

Context: ...dirname, "tokenizer.json")) as f:                 old_serialized = f.read()          new_tokenizer = convert_slow_...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `out_tokenizer`

Occurrences: 1

Context: ...ized = open(f.name).read()             with open("out_tokenizer.json", "w") as g:                 g.write(new_ser...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `p_output`

Occurrences: 3

Context: ...kwargs                     )                      p_output = tokenizer_p.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...AMPLE_VOCAB, keep_accents=True)         tokenizer.pad_token = tokenizer.eos_token         tokenizer.save_pret...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `prefix_token`

Occurrences: 2

Context: ...     tokenizer = CodeLlamaTokenizer(SAMPLE_VOCAB, prefix_token=None, keep_accents=True)         with self.assert...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `pretrained_name`

Occurrences: 9

Context: ...struct-hf", {}),         ]         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `pyth_tokenizer`

Occurrences: 30

Context: ...     def test_simple_encode_decode(self):         pyth_tokenizer = self.tokenizer         rust_tokenizer = self.ru...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `quasi_adjoint`

Occurrences: 1

Context: ...    simp [h],     refl }, { intro h,     have := @quasi_adjoint C D P,     simp [←pi_1_etalisation, this, h],    ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `quasi_prefunctoid`

Occurrences: 1

Context: ...nected_iff_etalisation [C D : precategoroid] (P : quasi_prefunctoid C D) : π₁ P = 0 ↔ <FILL_ME> = 0 := begin split, {...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `r_output`

Occurrences: 4

Context: ...okens, **kwargs                 )                 r_output = tokenizer_r.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `remove_non_ascii`

Occurrences: 1

Context: ...ion(self):         PROMPTS = [             '''def remove_non_ascii(s: str) -> str:     """ <FILL_ME>     return resu...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `require_sentencepiece`

Occurrences: 3

Context: ...ort (     get_tests_dir,     nested_simplify,     require_sentencepiece,     require_tokenizers,     require_torch,     s...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...  nested_simplify,     require_sentencepiece,     require_tokenizers,     require_torch,     slow, )  from ...test_tok...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     slow, )  from ...test_tokenization_common im...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...            max_length=3,                         return_tensors="pt",                     )                 excep...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `rust_tokenizer`

Occurrences: 40

Context: ...izer.from_pretrained(checkpoint_name)         cls.rust_tokenizer = CodeLlamaTokenizerFast.from_pretrained(checkpoi...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 3

Context: ...zer"     tokenizer_class = CodeLlamaTokenizer     rust_tokenizer_class = CodeLlamaTokenizerFast     test_rust_tokenizer ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `save_pretrained`

Occurrences: 9

Context: ...pad_token = tokenizer.eos_token         tokenizer.save_pretrained(cls.tmpdirname)      def get_tokenizers(cls, **kw...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `setUpClass`

Occurrences: 3

Context: ..._pretrained_kwargs = {}      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `shutil`

Occurrences: 4

Context: ... limitations under the License.  import os import shutil import tempfile import unittest  from datasets im...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `skip_special_tokens`

Occurrences: 12

Context: ...l(pyth_tokenizer.decode([1, 910, 338, 263, 1243], skip_special_tokens=True), "This is a test")         self.assertEqual...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `slow_tokenizer`

Occurrences: 6

Context: ...      def test_fast_special_tokens(self):         slow_tokenizer = self.tokenizer         fast_tokenizer = self.ru...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 3

Context: ...de("<REPR_END>inform", add_special_tokens=False), spaces_between_special_tokens=False         )         self.assertEqual(out1, "<...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `special_token_id`

Occurrences: 4

Context: ..."Hey this is a <special> token")                  special_token_id = tokenizer_r.encode("<special>", add_special_tok...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...edToken("<REPR_END>", rstrip=True, lstrip=True)], special_tokens=False)         out1 = tokenizer.decode(          ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `special_tokens_map`

Occurrences: 3

Context: ...nd Python                 for key in tokenizer_pp.special_tokens_map:                     self.assertTrue(hasattr(toke...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `suffix_first`

Occurrences: 8

Context: ....encode(prefix, suffix=suffix))          # Adding suffix_first check for infilling tasks         suffix_first_fo...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `suffix_first_formatted_prompt`

Occurrences: 4

Context: ...ng suffix_first check for infilling tasks         suffix_first_formatted_prompt = tokenizer.tokenize(PROMPTS[0], suffix_first=Tru...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `suffix_first_input_ids`

Occurrences: 3

Context: ...x, suffix = PROMPTS[0].split("<FILL_ME>")         suffix_first_input_ids = tokenizer.encode(PROMPTS[0], suffix_first=True)...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `suffix_token`

Occurrences: 1

Context: ...Llama-7b-hf", fill_token=None, prefix_token=None, suffix_token=None, middle_token=None         )         tokeniz...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `tempfile`

Occurrences: 6

Context: ...nder the License.  import os import shutil import tempfile import unittest  from datasets import load_datase...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_batch_tokenization`

Occurrences: 1

Context: ...l.rmtree(tmpdirname2)      @require_torch     def test_batch_tokenization(self):         if not self.test_seq2seq:         ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_conversion`

Occurrences: 1

Context: ...okenizer.add_eos_token = False      @slow     def test_conversion(self):         # This is excruciatingly slow sinc...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_fast_special_tokens`

Occurrences: 1

Context: ..., 1, 1, 1, 1]],             },         )      def test_fast_special_tokens(self):         slow_tokenizer = self.tokenizer   ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_fill_token`

Occurrences: 1

Context: ...ual(decoded_tokens, " <s> Hello<s> how")      def test_fill_token(self):         tokenizer = CodeLlamaTokenizerFast...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...zer.tokenize("This is <FILL_ME> prefix")      def test_full_tokenizer(self):         tokenizer = CodeLlamaTokenizer(SAM...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_infilling_tokenization`

Occurrences: 1

Context: ...1, 29961, 29914, 25580, 29962]         )      def test_infilling_tokenization(self):         PROMPTS = [             '''def rem...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_integration_test_xnli`

Occurrences: 1

Context: ...o run tokenizer integration tests",     )     def test_integration_test_xnli(self):         import tqdm          pyth_tokenize...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_no_differences_decode`

Occurrences: 1

Context: ...al(rust_tokenizer.encode("<s>"), [1, 1])      def test_no_differences_decode(self):         pyth_tokenizer = self.tokenizer   ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_no_differences_showcase`

Occurrences: 1

Context: ...zer.encode(" Hello"), [1, 29871, 15043])      def test_no_differences_showcase(self):         pyth_tokenizer = self.tokenizer   ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_no_differences_special_tokens`

Occurrences: 1

Context: ...t_tokenizer.decode([30112, 869]), "ا .")      def test_no_differences_special_tokens(self):         pyth_tokenizer = self.tokenizer   ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_no_infilling_init`

Occurrences: 1

Context: ... return super().get_tokenizers(**kwargs)      def test_no_infilling_init(self):         tokenizer = CodeLlamaTokenizer(SAM...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...rust_tokenizer_class = CodeLlamaTokenizerFast     test_rust_tokenizer = False     test_sentencepiece = True     from_pr...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...           ".",             ],         )      def test_save_pretrained(self):         self.tokenizers_list = [          ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_save_slow_from_fast_and_reload_fast`

Occurrences: 1

Context: ...slow to build a BPE with SentencePiece.")     def test_save_slow_from_fast_and_reload_fast(self):         pass      def test_special_tokens_...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_simple_encode_decode`

Occurrences: 1

Context: ...ertEqual(old_serialized, new_serialized)      def test_simple_encode_decode(self):         pyth_tokenizer = self.tokenizer   ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...al_token_id in r_output)                  if self.test_slow_tokenizer:                     tokenizer_cr = self.get_rust...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_special_token_special_word`

Occurrences: 1

Context: ...    self.assertEqual(decoded1, decoded2)      def test_special_token_special_word(self):         # the word inform should be split ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_special_tokens_initialization`

Occurrences: 1

Context: ...fast_and_reload_fast(self):         pass      def test_special_tokens_initialization(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_spm_edge_cases`

Occurrences: 1

Context: ...r.tokenize("Hey how are you", "mne too")      def test_spm_edge_cases(self):         # the word inform should be split ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_subword_regularization_tokenizer`

Occurrences: 1

Context: ...r 'gw4' crashed on CI, passing locally.")     def test_subword_regularization_tokenizer(self):         pass   @require_torch @require_sen...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...kenizers,     require_torch,     slow, )  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...special_token_id in cr_output)      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...r import convert_slow_tokenizer from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `tokenizer_class`

Occurrences: 4

Context: ... = "hf-internal-testing/llama-code-tokenizer"     tokenizer_class = CodeLlamaTokenizer     rust_tokenizer_class = C...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `tokenizer_cr`

Occurrences: 2

Context: ... if self.test_slow_tokenizer:                     tokenizer_cr = self.get_rust_tokenizer(                       ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `tokenizer_fast`

Occurrences: 8

Context: ...ned("codellama/CodeLlama-7b-Instruct-hf")         tokenizer_fast = CodeLlamaTokenizerFast.from_pretrained("codella...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...1, 1, 1, 1, 1, 1, 1]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `tokenizer_p`

Occurrences: 9

Context: ...enizer(pretrained_name, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)  ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `tokenizer_p_files`

Occurrences: 5

Context: ...er_r.save_pretrained(tmpdirname2)                 tokenizer_p_files = tokenizer_p.save_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `tokenizer_pp`

Occurrences: 6

Context: ...er_r.from_pretrained(tmpdirname2)                 tokenizer_pp = tokenizer_p.from_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `tokenizer_r`

Occurrences: 10

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `tokenizer_r_files`

Occurrences: 9

Context: ...tmpdirname2 = tempfile.mkdtemp()                  tokenizer_r_files = tokenizer_r.save_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `tokenizer_rp`

Occurrences: 6

Context: ...g loads correctly in the same way                 tokenizer_rp = tokenizer_r.from_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `tokenizers_list`

Occurrences: 3

Context: ...     def test_save_pretrained(self):         self.tokenizers_list = [             (self.rust_tokenizer_class, "hf-i...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `tqdm`

Occurrences: 5

Context: ... test_integration_test_xnli(self):         import tqdm          pyth_tokenizer = self.tokenizer         ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...unittest  from datasets import load_dataset  from transformers import (     SPIECE_UNDERLINE,     AddedToken,   ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...lamaTokenizer,     CodeLlamaTokenizerFast, ) from transformers.convert_slow_tokenizer import convert_slow_tokenizer from transformers.t...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...slow_tokenizer import convert_slow_tokenizer from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_code_llama.py_docs.md)

### `unittest`

Occurrences: 6

Context: ....  import os import shutil import tempfile import unittest  from datasets import load_dataset  from transfor...

[View in documentation](test_tokenization_code_llama.py_docs.md)

