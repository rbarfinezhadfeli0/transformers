# Keywords: test_modeling_llama.py

**File**: `tests/models/llama/test_modeling_llama.py`
**Keywords extracted**: 130

---

## Keyword Index

### `1789`

Occurrences: 4

Context: ...and political upheaval in France that lasted from 1789 until 1799. It was a time of great change and uph...

[View in documentation](test_modeling_llama.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...ackaging import version  from transformers import AutoTokenizer, StaticCache, is_torch_available from transformer...

[View in documentation](test_modeling_llama.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_llama.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ransformers.generation.configuration_utils import GenerationConfig from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_llama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_llama.py_docs.md)

### `LlamaIntegrationTest`

Occurrences: 1

Context: ...quire_torch_accelerator @require_read_token class LlamaIntegrationTest(unittest.TestCase):     def setup(self):         ...

[View in documentation](test_modeling_llama.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...ormers import (         LlamaForCausalLM,         LlamaModel,         LlamaTokenizer,     )   class LlamaModel...

[View in documentation](test_modeling_llama.py_docs.md)

### `LlamaModelTest`

Occurrences: 1

Context: ...e_model_class = LlamaModel   @require_torch class LlamaModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_llama.py_docs.md)

### `LlamaModelTester`

Occurrences: 2

Context: ...LlamaModel,         LlamaTokenizer,     )   class LlamaModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_llama.py_docs.md)

### `LlamaTokenizer`

Occurrences: 4

Context: ...    LlamaForCausalLM,         LlamaModel,         LlamaTokenizer,     )   class LlamaModelTester(CausalLMModelTest...

[View in documentation](test_modeling_llama.py_docs.md)

### `Mask4DTestHard`

Occurrences: 1

Context: ...ed_text)   @slow @require_torch_accelerator class Mask4DTestHard(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_llama.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch LLaMA model."""  import unittest  import pytest f...

[View in documentation](test_modeling_llama.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ..., this test causes subsequent tests failing with `RuntimeError: Expected all tensors to be on the same device, b...

[View in documentation](test_modeling_llama.py_docs.md)

### `StaticCache`

Occurrences: 6

Context: ... version  from transformers import AutoTokenizer, StaticCache, is_torch_available from transformers.generation....

[View in documentation](test_modeling_llama.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ... class LlamaModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = LlamaModelTester      ...

[View in documentation](test_modeling_llama.py_docs.md)

### `TinyLlama`

Occurrences: 2

Context: ...ch_device, gc_collect=True)         model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"         self.model_dtyp...

[View in documentation](test_modeling_llama.py_docs.md)

### `TorchExportableModuleForDecoderOnlyLM`

Occurrences: 2

Context: ... from transformers.integrations.executorch import TorchExportableModuleForDecoderOnlyLM              exportable_module = TorchExportableM...

[View in documentation](test_modeling_llama.py_docs.md)

### `TorchExportableModuleWithStaticCache`

Occurrences: 2

Context: ...mers.integrations.executorch import (             TorchExportableModuleWithStaticCache,         )          llama_models = {             ...

[View in documentation](test_modeling_llama.py_docs.md)

### `actual_mean`

Occurrences: 2

Context: ..._means.get_expectation().to(torch_device)         actual_mean = out.logits.float().mean(-1)         self.assert...

[View in documentation](test_modeling_llama.py_docs.md)

### `actual_slice`

Occurrences: 2

Context: ...slices.get_expectation().to(torch_device)         actual_slice = out.logits[0, 0, :15].float()         self.asse...

[View in documentation](test_modeling_llama.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...del.forward(             input_ids_shared_prefix, attention_mask=mask_shared_prefix, position_ids=position_ids_sha...

[View in documentation](test_modeling_llama.py_docs.md)

### `attn_implementation`

Occurrences: 4

Context: ...-7b-hf", device_map="auto", dtype=torch.bfloat16, attn_implementation="eager"         )          with torch.no_grad(): ...

[View in documentation](test_modeling_llama.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = LlamaModel   @require_torch class LlamaModelTes...

[View in documentation](test_modeling_llama.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...do_sample=False)         dynamic_text = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_llama.py_docs.md)

### `batch_separate`

Occurrences: 2

Context: ...")  # same number of tokens in each item          batch_separate = [template.format(x) for x in items]  # 3 separa...

[View in documentation](test_modeling_llama.py_docs.md)

### `batch_shared_prefix`

Occurrences: 2

Context: ...at(x) for x in items]  # 3 separate lines         batch_shared_prefix = template.format(" ".join(items))  # 1 line with...

[View in documentation](test_modeling_llama.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...         attn_implementation = "sdpa"             batch_size = 1             model = LlamaForCausalLM.from_pre...

[View in documentation](test_modeling_llama.py_docs.md)

### `cache_config`

Occurrences: 1

Context: ...length=max_generation_length,                     cache_config={                         "batch_size": batch_siz...

[View in documentation](test_modeling_llama.py_docs.md)

### `cache_implementation`

Occurrences: 5

Context: ...o): automatic compilation, i.e. compilation when `cache_implementation="static"` is used, leaves         # some memory a...

[View in documentation](test_modeling_llama.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ...torch.long, device=model.device),                 cache_position=torch.tensor([0], dtype=torch.long, device=model....

[View in documentation](test_modeling_llama.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...ubprocess,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_llama.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_llama.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..., is_torch_available from transformers.generation.configuration_utils import GenerationConfig from transformers.testing...

[View in documentation](test_modeling_llama.py_docs.md)

### `custom_generate`

Occurrences: 1

Context: ...,             trust_remote_code=True,             custom_generate="transformers-community/dola",         )         ...

[View in documentation](test_modeling_llama.py_docs.md)

### `decoded_shared_prefix`

Occurrences: 4

Context: ...x())[1], :         ]  # last three tokens         decoded_shared_prefix = [self.tokenizer.decode(t) for t in logits_share...

[View in documentation](test_modeling_llama.py_docs.md)

### `device_map`

Occurrences: 6

Context: ...         "meta-llama/Meta-Llama-3.1-8B-Instruct", device_map="auto", dtype=torch.bfloat16         )         in...

[View in documentation](test_modeling_llama.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...odel.generate(**model_inputs, max_new_tokens=128, do_sample=False)         generated_text = tokenizer.decode(...

[View in documentation](test_modeling_llama.py_docs.md)

### `dola_layers`

Occurrences: 2

Context: ...self):         # ground truth text generated with dola_layers="low", repetition_penalty=1.2         EXPECTED_TE...

[View in documentation](test_modeling_llama.py_docs.md)

### `dynamic_text`

Occurrences: 2

Context: ...=NUM_TOKENS_TO_GENERATE, do_sample=False)         dynamic_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_llama.py_docs.md)

### `ep_generated_ids`

Occurrences: 2

Context: ..., device=model.device),             )             ep_generated_ids = TorchExportableModuleWithStaticCache.generate( ...

[View in documentation](test_modeling_llama.py_docs.md)

### `ep_generated_text`

Occurrences: 2

Context: ...w_tokens=max_new_tokens             )             ep_generated_text = tokenizer.batch_decode(ep_generated_ids, skip_s...

[View in documentation](test_modeling_llama.py_docs.md)

### `expected_mean`

Occurrences: 4

Context: ...-2.9443,  1.2830, -3.3539]]),         })          expected_mean = expected_means.get_expectation().to(torch_devic...

[View in documentation](test_modeling_llama.py_docs.md)

### `expected_means`

Occurrences: 4

Context: ...cted mean on dim = -1          # fmt: off         expected_means = Expectations(             {             ("xpu",...

[View in documentation](test_modeling_llama.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ..., -8.5000]])         })         # fmt: on         expected_slice = expected_slices.get_expectation().to(torch_devi...

[View in documentation](test_modeling_llama.py_docs.md)

### `expected_slices`

Occurrences: 4

Context: ...  )          # slicing logits[0, 0, 0:15]         expected_slices = Expectations(             {             ("xpu",...

[View in documentation](test_modeling_llama.py_docs.md)

### `expected_texts`

Occurrences: 2

Context: ...a 3.1.'s RoPE can be detected         """         expected_texts = Expectations(             {                 ("r...

[View in documentation](test_modeling_llama.py_docs.md)

### `exportable_module`

Occurrences: 2

Context: ...orchExportableModuleForDecoderOnlyLM              exportable_module = TorchExportableModuleForDecoderOnlyLM(model)   ...

[View in documentation](test_modeling_llama.py_docs.md)

### `exported_program`

Occurrences: 3

Context: ...portableModuleForDecoderOnlyLM(model)             exported_program = exportable_module.export(                 input...

[View in documentation](test_modeling_llama.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ..._expectation()          tokenizer = AutoTokenizer.from_pretrained("meta-llama/Meta-Llama-3.1-8B-Instruct")         ...

[View in documentation](test_modeling_llama.py_docs.md)

### `full_len`

Occurrences: 1

Context: ... the current sequence length (i.e. [..., seq_len, full_len])         input_1b = input_ids_shared_prefix[:, p...

[View in documentation](test_modeling_llama.py_docs.md)

### `full_static_cache_len`

Occurrences: 1

Context: ...we pass a 4D attention mask shaped [..., seq_len, full_static_cache_len])         (             input_ids,             po...

[View in documentation](test_modeling_llama.py_docs.md)

### `gc_collect`

Occurrences: 4

Context: ...   def setup(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         # TODO (jo...

[View in documentation](test_modeling_llama.py_docs.md)

### `generated_ids`

Occurrences: 8

Context: ...t, return_tensors="pt").to(model.device)          generated_ids = model.generate(**model_inputs, max_new_tokens=1...

[View in documentation](test_modeling_llama.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...uts, max_new_tokens=128, do_sample=False)         generated_text = tokenizer.decode(generated_ids[0], skip_special...

[View in documentation](test_modeling_llama.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...plementation=attn_implementation,                 generation_config=GenerationConfig(                     use_cache=T...

[View in documentation](test_modeling_llama.py_docs.md)

### `get_expectation`

Occurrences: 5

Context: ... fmt: skip         EXPECTED_TEXT = expected_texts.get_expectation()          tokenizer = AutoTokenizer.from_pretrai...

[View in documentation](test_modeling_llama.py_docs.md)

### `get_test_data`

Occurrences: 5

Context: ...dtype=self.model_dtype).to(torch_device)      def get_test_data(self):         template = "my favorite {}"       ...

[View in documentation](test_modeling_llama.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ...     def test_model_7b_logits_bf16(self):         input_ids = [1, 306, 4658, 278, 6593, 310, 2834, 338]      ...

[View in documentation](test_modeling_llama.py_docs.md)

### `input_ids_shared_prefix`

Occurrences: 14

Context: ..._tensors="pt").input_ids.to(torch_device)         input_ids_shared_prefix = self.tokenizer(batch_shared_prefix, return_tens...

[View in documentation](test_modeling_llama.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...ap="auto", dtype=torch.bfloat16         )         input_text = ["Tell me about the french revolution."]       ...

[View in documentation](test_modeling_llama.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...m transformers import AutoTokenizer, StaticCache, is_torch_available from transformers.generation.configuration_utils ...

[View in documentation](test_modeling_llama.py_docs.md)

### `llama`

Occurrences: 11

Context: ...elf):         """         An integration test for llama 3.1. It tests against a long output to ensure the...

[View in documentation](test_modeling_llama.py_docs.md)

### `llama_model_ckp`

Occurrences: 3

Context: ... observers"             ],         }          for llama_model_ckp, EXPECTED_TEXT_COMPLETION in llama_models.items()...

[View in documentation](test_modeling_llama.py_docs.md)

### `llama_models`

Occurrences: 2

Context: ...portableModuleWithStaticCache,         )          llama_models = {             "meta-llama/Llama-3.2-1B": [     ...

[View in documentation](test_modeling_llama.py_docs.md)

### `logits_last`

Occurrences: 8

Context: ...ut_ids, position_ids=position_ids).logits         logits_last = logits[:, -1, :]  # last tokens in each batch l...

[View in documentation](test_modeling_llama.py_docs.md)

### `logits_shared_prefix`

Occurrences: 4

Context: ... # single forward run with 4D custom mask         logits_shared_prefix = self.model.forward(             input_ids_share...

[View in documentation](test_modeling_llama.py_docs.md)

### `logits_shared_prefix_last`

Occurrences: 4

Context: ...sition_ids_shared_prefix         ).logits         logits_shared_prefix_last = logits_shared_prefix[             0, torch.wher...

[View in documentation](test_modeling_llama.py_docs.md)

### `mask_shared_prefix`

Occurrences: 16

Context: ...tensors="pt").input_ids.to(torch_device)          mask_shared_prefix = torch.tensor(             [                 [  ...

[View in documentation](test_modeling_llama.py_docs.md)

### `max_cache_len`

Occurrences: 12

Context: ...batch_size": batch_size,                         "max_cache_len": max_generation_length,                         ...

[View in documentation](test_modeling_llama.py_docs.md)

### `max_generation_length`

Occurrences: 4

Context: ...d_token="</s>", padding_side="right")             max_generation_length = tokenizer(EXPECTED_TEXT_COMPLETION, return_tens...

[View in documentation](test_modeling_llama.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...ntation=cache_implementation,                     max_length=max_generation_length,                     cache_...

[View in documentation](test_modeling_llama.py_docs.md)

### `max_new_tokens`

Occurrences: 7

Context: ...   generated_ids = model.generate(**model_inputs, max_new_tokens=128, do_sample=False)         generated_text = to...

[View in documentation](test_modeling_llama.py_docs.md)

### `min_dtype`

Occurrences: 2

Context: ....to(device)          # inverting the mask         min_dtype = torch.finfo(self.model_dtype).min         mask_...

[View in documentation](test_modeling_llama.py_docs.md)

### `model_dtype`

Occurrences: 6

Context: ..."TinyLlama/TinyLlama-1.1B-Chat-v1.0"         self.model_dtype = torch.float32         self.tokenizer = LlamaTok...

[View in documentation](test_modeling_llama.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ... ["Tell me about the french revolution."]         model_inputs = tokenizer(input_text, return_tensors="pt").to(m...

[View in documentation](test_modeling_llama.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...   cleanup(torch_device, gc_collect=True)         model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"         se...

[View in documentation](test_modeling_llama.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_comp...

[View in documentation](test_modeling_llama.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = LlamaModelTester      # Need to use `0.8` inste...

[View in documentation](test_modeling_llama.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...lementation="eager"         )          with torch.no_grad():             out = model(torch.tensor([input_id...

[View in documentation](test_modeling_llama.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...MA model."""  import unittest  import pytest from packaging import version  from transformers import AutoToke...

[View in documentation](test_modeling_llama.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...nizer.from_pretrained("meta-llama/Llama-2-7b-hf", pad_token="</s>", padding_side="right")         model = Lla...

[View in documentation](test_modeling_llama.py_docs.md)

### `padded_attention_mask`

Occurrences: 2

Context: ...del.config, max_cache_len=max_cache_len)          padded_attention_mask = torch.nn.functional.pad(             input=mask...

[View in documentation](test_modeling_llama.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...ned("meta-llama/Llama-2-7b-hf", pad_token="</s>", padding_side="right")         model = LlamaForCausalLM.from_pr...

[View in documentation](test_modeling_llama.py_docs.md)

### `part_a`

Occurrences: 20

Context: ...    # 2 forward runs with custom 4D masks         part_a = 3  # split point          input_1a = input_ids_...

[View in documentation](test_modeling_llama.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...tion_ids_1a)         past_key_values_a = outs_1a["past_key_values"]          # Case 1: we pass a 4D attention mask ...

[View in documentation](test_modeling_llama.py_docs.md)

### `past_key_values_a`

Occurrences: 2

Context: ...sk=mask_1a, position_ids=position_ids_1a)         past_key_values_a = outs_1a["past_key_values"]          # Case 1: w...

[View in documentation](test_modeling_llama.py_docs.md)

### `position_ids`

Occurrences: 20

Context: ...          device=torch_device,         )          position_ids = torch.arange(input_ids.shape[1]).tile(input_ids...

[View in documentation](test_modeling_llama.py_docs.md)

### `position_ids_shared_prefix`

Occurrences: 21

Context: ...custom positions ids based on custom mask         position_ids_shared_prefix = (mask_shared_prefix.sum(dim=-1) - 1).reshape(1,...

[View in documentation](test_modeling_llama.py_docs.md)

### `prompt_token_ids`

Occurrences: 4

Context: ...="pt", padding=True).to(model.device)             prompt_token_ids = prompt_tokens["input_ids"]             max_new_...

[View in documentation](test_modeling_llama.py_docs.md)

### `prompt_tokens`

Occurrences: 2

Context: ...e theory of relativity states that "]             prompt_tokens = tokenizer(prompts, return_tensors="pt", padding...

[View in documentation](test_modeling_llama.py_docs.md)

### `pytest`

Occurrences: 3

Context: ... PyTorch LLaMA model."""  import unittest  import pytest from packaging import version  from transformers ...

[View in documentation](test_modeling_llama.py_docs.md)

### `repetition_penalty`

Occurrences: 1

Context: ...ound truth text generated with dola_layers="low", repetition_penalty=1.2         EXPECTED_TEXT_COMPLETION = (         ...

[View in documentation](test_modeling_llama.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_llama.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...tations,     cleanup,     require_read_token,     require_torch,     require_torch_accelerator,     run_test_usin...

[View in documentation](test_modeling_llama.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ...p,     require_read_token,     require_torch,     require_torch_accelerator,     run_test_using_subprocess,     slow,     tor...

[View in documentation](test_modeling_llama.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...n."]         model_inputs = tokenizer(input_text, return_tensors="pt").to(model.device)          generated_ids = m...

[View in documentation](test_modeling_llama.py_docs.md)

### `run_test_using_subprocess`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     run_test_using_subprocess,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_llama.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...regarding the current sequence length (i.e. [..., seq_len, full_len])         input_1b = input_ids_shared_p...

[View in documentation](test_modeling_llama.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_llama.py_docs.md)

### `setup`

Occurrences: 1

Context: ... LlamaIntegrationTest(unittest.TestCase):     def setup(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_llama.py_docs.md)

### `skip_special_tokens`

Occurrences: 5

Context: ...nerated_text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(generated_text, EX...

[View in documentation](test_modeling_llama.py_docs.md)

### `static_text`

Occurrences: 2

Context: ..., cache_implementation="static"         )         static_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_llama.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         # TODO (joao): automatic compilati...

[View in documentation](test_modeling_llama.py_docs.md)

### `test_compile_static_cache`

Occurrences: 1

Context: ...rator     @pytest.mark.torch_compile_test     def test_compile_static_cache(self):         # `torch==2.2` will throw an error...

[View in documentation](test_modeling_llama.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...er      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_llama.py_docs.md)

### `test_export_static_cache`

Occurrences: 1

Context: ... @slow     @pytest.mark.torch_export_test     def test_export_static_cache(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_llama.py_docs.md)

### `test_llama_3_1_hard`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_llama_3_1_hard(self):         """         An integration test fo...

[View in documentation](test_modeling_llama.py_docs.md)

### `test_model_7b_dola_generation`

Occurrences: 1

Context: ...     @run_test_using_subprocess     @slow     def test_model_7b_dola_generation(self):         # ground truth text generated with...

[View in documentation](test_modeling_llama.py_docs.md)

### `test_model_7b_logits`

Occurrences: 1

Context: ..._slice, atol=1e-2, rtol=1e-2))      @slow     def test_model_7b_logits(self):         input_ids = [1, 306, 4658, 278, 65...

[View in documentation](test_modeling_llama.py_docs.md)

### `test_model_7b_logits_bf16`

Occurrences: 1

Context: ...generated_text, EXPECTED_TEXT)      @slow     def test_model_7b_logits_bf16(self):         input_ids = [1, 306, 4658, 278, 65...

[View in documentation](test_modeling_llama.py_docs.md)

### `test_partial_stacked_causal_mask`

Occurrences: 1

Context: ...ertEqual(decoded, decoded_shared_prefix)      def test_partial_stacked_causal_mask(self):         # Same as the test above, but the ...

[View in documentation](test_modeling_llama.py_docs.md)

### `test_partial_stacked_causal_mask_static_cache`

Occurrences: 1

Context: ...ertEqual(decoded, decoded_shared_prefix)      def test_partial_stacked_causal_mask_static_cache(self):         # Same as the test above, but the ...

[View in documentation](test_modeling_llama.py_docs.md)

### `test_stacked_causal_mask`

Occurrences: 1

Context: ...hared_prefix, position_ids_shared_prefix      def test_stacked_causal_mask(self):         (             input_ids,          ...

[View in documentation](test_modeling_llama.py_docs.md)

### `test_stacked_causal_mask_static_cache`

Occurrences: 1

Context: ...   self.assertEqual(decoded, decoded_1b)      def test_stacked_causal_mask_static_cache(self):         """same as above but with StaticCa...

[View in documentation](test_modeling_llama.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ..._split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_compile_for_training`     _torch_compile_train_cls = LlamaForCausalLM ...

[View in documentation](test_modeling_llama.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_utils import GenerationConfig from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_llama.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...nputs,             max_new_tokens=64,             top_p=None,             temperature=1,             do_s...

[View in documentation](test_modeling_llama.py_docs.md)

### `torch`

Occurrences: 57

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         LlamaForC...

[View in documentation](test_modeling_llama.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...w     @require_torch_accelerator     @pytest.mark.torch_compile_test     def test_compile_static_cache(self):         ...

[View in documentation](test_modeling_llama.py_docs.md)

### `torch_device`

Occurrences: 21

Context: ...tor,     run_test_using_subprocess,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_llama.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...PLETION, static_text)      @slow     @pytest.mark.torch_export_test     def test_export_static_cache(self):         i...

[View in documentation](test_modeling_llama.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...import pytest from packaging import version  from transformers import AutoTokenizer, StaticCache, is_torch_avail...

[View in documentation](test_modeling_llama.py_docs.md)

### `transformers.generation.configuration_utils`

Occurrences: 1

Context: ...toTokenizer, StaticCache, is_torch_available from transformers.generation.configuration_utils import GenerationConfig from transformers.testing...

[View in documentation](test_modeling_llama.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 2

Context: ...est requires torch >= 2.4 to run.")          from transformers.integrations.executorch import (             TorchExportableModuleWithSta...

[View in documentation](test_modeling_llama.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....configuration_utils import GenerationConfig from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_llama.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...False,             dola_layers="low",             trust_remote_code=True,             custom_generate="transformers-c...

[View in documentation](test_modeling_llama.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ing suite for the PyTorch LLaMA model."""  import unittest  import pytest from packaging import version  fro...

[View in documentation](test_modeling_llama.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...tion_config=GenerationConfig(                     use_cache=True,                     cache_implementation=ca...

[View in documentation](test_modeling_llama.py_docs.md)

### `version`

Occurrences: 5

Context: ...ort unittest  import pytest from packaging import version  from transformers import AutoTokenizer, StaticCa...

[View in documentation](test_modeling_llama.py_docs.md)

