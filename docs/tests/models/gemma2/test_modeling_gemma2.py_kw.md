# Keywords: test_modeling_gemma2.py

**File**: `tests/models/gemma2/test_modeling_gemma2.py`
**Keywords extracted**: 112

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 11

Context: ...from pytest import mark  from transformers import AutoModelForCausalLM, AutoTokenizer, DynamicCache, is_torch_available,...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `AutoTokenizer`

Occurrences: 11

Context: ...k  from transformers import AutoModelForCausalLM, AutoTokenizer, DynamicCache, is_torch_available, pipeline from ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, DynamicCache, is_torch_available, pipeline from transformers.c...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `DynamicLayer`

Occurrences: 2

Context: ...le, pipeline from transformers.cache_utils import DynamicLayer, DynamicSlidingWindowLayer from transformers.gene...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `DynamicSlidingWindowLayer`

Occurrences: 2

Context: ...rom transformers.cache_utils import DynamicLayer, DynamicSlidingWindowLayer from transformers.generation.configuration_utils ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `Gemma2IntegrationTest`

Occurrences: 1

Context: ...elTester   @slow @require_torch_accelerator class Gemma2IntegrationTest(unittest.TestCase):     input_text = ["Hello I am...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `Gemma2ModelTest`

Occurrences: 1

Context: ..._model_class = Gemma2Model   @require_torch class Gemma2ModelTest(CausalLMModelTest, unittest.TestCase):     _is_st...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `Gemma2ModelTester`

Occurrences: 2

Context: ...rmers import (         Gemma2Model,     )   class Gemma2ModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ransformers.generation.configuration_utils import GenerationConfig from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `InductorError`

Occurrences: 2

Context: ...ason="`flex_attention` gives `torch._inductor.exc.InductorError: RuntimeError: No valid triton configs. OutOfMemo...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `OutOfMemoryError`

Occurrences: 2

Context: ...ctorError: RuntimeError: No valid triton configs. OutOfMemoryError: out of resource: triton_tem_fused_0 Required: 14...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Gemma2 model."""  import unittest  import pytest ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...ention` gives `torch._inductor.exc.InductorError: RuntimeError: No valid triton configs. OutOfMemoryError: out o...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...class Gemma2ModelTest(CausalLMModelTest, unittest.TestCase):     _is_stateful = True     model_split_percent...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `TorchExportableModuleForDecoderOnlyLM`

Occurrences: 5

Context: ... from transformers.integrations.executorch import TorchExportableModuleForDecoderOnlyLM          exportable_module = TorchExportableModul...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `TorchExportableModuleWithStaticCache`

Occurrences: 2

Context: ...mers.integrations.executorch import (             TorchExportableModuleWithStaticCache,         )          tokenizer = AutoTokenizer.fro...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `attn_implementation`

Occurrences: 21

Context: ...M.from_pretrained(model_id, dtype=torch.bfloat16, attn_implementation="eager").to(             torch_device         )  ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = Gemma2Model   @require_torch class Gemma2ModelT...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `batch_decode`

Occurrences: 7

Context: ... do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tokens=False)          self....

[View in documentation](test_modeling_gemma2.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...tic"         attn_implementation = "sdpa"         batch_size = 1         model = AutoModelForCausalLM.from_pre...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `cache_config`

Occurrences: 1

Context: ...max_length=max_generation_length,                 cache_config={                     "batch_size": batch_size,  ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `cache_implementation`

Occurrences: 6

Context: ...es GPU OOM         dtype = torch.bfloat16         cache_implementation = "static"         attn_implementation = "sdpa"  ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `cache_position`

Occurrences: 2

Context: ...ype=torch.long, device=model.device),             cache_position=torch.tensor([0], dtype=torch.long, device=model....

[View in documentation](test_modeling_gemma2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...e, is_torch_available, pipeline from transformers.cache_utils import DynamicLayer, DynamicSlidingWindowLayer fr...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...ubprocess,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...icSlidingWindowLayer from transformers.generation.configuration_utils import GenerationConfig from transformers.testing...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ned(             "google/gemma-2-2b",             device_map=device,             dtype=dtype,             attn...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `do_sample`

Occurrences: 7

Context: ...put = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_deco...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `dynamic_cache`

Occurrences: 3

Context: ...that the dynamic cache has hybrid layers!         dynamic_cache = out.past_key_values         self.assertTrue(isi...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `eager_generated_text`

Occurrences: 2

Context: ...o match the exported model             )          eager_generated_text = tokenizer.decode(eager_outputs[0], skip_special...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `eager_outputs`

Occurrences: 2

Context: ...s="pt")         with torch.no_grad():             eager_outputs = model.generate(                 **input_text,  ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `ep_generated_ids`

Occurrences: 2

Context: ...rch.long, device=model.device),         )         ep_generated_ids = TorchExportableModuleWithStaticCache.generate( ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `ep_generated_text`

Occurrences: 2

Context: ..., max_new_tokens=max_new_tokens         )         ep_generated_text = tokenizer.batch_decode(ep_generated_ids, skip_s...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `export_generated_text`

Occurrences: 2

Context: ...= AutoTokenizer.from_pretrained(model_id)         export_generated_text = TorchExportableModuleForDecoderOnlyLM.generate(...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `exportable_module`

Occurrences: 4

Context: ...rt TorchExportableModuleForDecoderOnlyLM          exportable_module = TorchExportableModuleForDecoderOnlyLM(model)   ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `exported_program`

Occurrences: 5

Context: ...chExportableModuleForDecoderOnlyLM(model)         exported_program = exportable_module.export(             input_ids...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...flash_attn     @require_torch_large_gpu     @mark.flash_attn_test     @slow     def test_model_9b_flash_attn(self):...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `flex_attention`

Occurrences: 10

Context: ...el_id, dtype=torch.bfloat16, attn_implementation="flex_attention"         ).to(torch_device)         tokenizer = A...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `from_pretrained`

Occurrences: 20

Context: ...,         ]          model = AutoModelForCausalLM.from_pretrained(model_id, dtype=torch.bfloat16, attn_implementati...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `generated_text`

Occurrences: 4

Context: ...ing=True)          self.assertEqual(output[0][0]["generated_text"], EXPECTED_TEXTS[0])         self.assertEqual(ou...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...n_implementation=attn_implementation,             generation_config=GenerationConfig(                 use_cache=True,...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...       EXPECTED_BATCH_TEXT = EXPECTED_BATCH_TEXTS.get_expectation()          model = AutoModelForCausalLM.from_pret...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ... return_tensors="pt", padding=True)[             "input_ids"         ].shape[-1]          # Load model       ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `input_size`

Occurrences: 7

Context: ...ure prefill is larger than sliding window         input_size = inputs.input_ids.shape[-1]         self.assertT...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `input_text`

Occurrences: 13

Context: ...ass Gemma2IntegrationTest(unittest.TestCase):     input_text = ["Hello I am doing", "Hi today"]      def setUp...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...utoModelForCausalLM, AutoTokenizer, DynamicCache, is_torch_available, pipeline from transformers.cache_utils import Dy...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 2

Context: ...LM         from transformers.pytorch_utils import is_torch_greater_or_equal          if not is_torch_greater_or_equal("2.6.0"...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...(dynamic_cache, DynamicCache))         for layer, layer_type in zip(dynamic_cache.layers, model.config.layer_t...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `layer_types`

Occurrences: 1

Context: ...er_type in zip(dynamic_cache.layers, model.config.layer_types):             if layer_type == "sliding_attention...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `mark`

Occurrences: 4

Context: ...meterized import parameterized from pytest import mark  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `max_cache_len`

Occurrences: 2

Context: ...   "batch_size": batch_size,                     "max_cache_len": max_generation_length,                 },      ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `max_generation_length`

Occurrences: 4

Context: ...PECTED_TEXT_COMPLETIONS.get_expectation()         max_generation_length = tokenizer(EXPECTED_TEXT_COMPLETION, return_tens...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...lementation=cache_implementation,                 max_length=max_generation_length,                 cache_conf...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `max_new_tokens`

Occurrences: 14

Context: ...evice)          output = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokeni...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `max_new_tokens_to_generate`

Occurrences: 3

Context: ...prompt = "What is the capital of France?"         max_new_tokens_to_generate = 20         # Generate text with the exported mo...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `model_id`

Occurrences: 27

Context: ...d_token     def test_model_9b_bf16(self):         model_id = "google/gemma-2-9b"         EXPECTED_TEXTS = [ ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ..., unittest.TestCase):     _is_stateful = True     model_split_percents = [0.5, 0.6]     model_tester_class = Gemma2Model...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ... = True     model_split_percents = [0.5, 0.6]     model_tester_class = Gemma2ModelTester   @slow @require_torch_accele...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...r(prompt, return_tensors="pt")         with torch.no_grad():             eager_outputs = model.generate(   ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `num_stages`

Occurrences: 2

Context: ...56 Hardware limit:101376 Reducing block sizes or `num_stages` may help.`"             )          if attn_imple...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `output_text`

Occurrences: 12

Context: ...puts, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tok...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...a2 model."""  import unittest  import pytest from packaging import version from parameterized import paramete...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...utoTokenizer.from_pretrained("google/gemma-2-2b", pad_token="</s>", padding_side="right")         EXPECTED_TE...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...pretrained("google/gemma-2-2b", pad_token="</s>", padding_side="right")         EXPECTED_TEXT_COMPLETIONS = Expe...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ... import pytest from packaging import version from parameterized import parameterized from pytest import mark  fro...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...he has hybrid layers!         dynamic_cache = out.past_key_values         self.assertTrue(isinstance(dynamic_cache,...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `prompt_token_ids`

Occurrences: 4

Context: ...sors="pt", padding=True).to(model.device)         prompt_token_ids = prompt_tokens["input_ids"]         max_new_toke...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `prompt_tokens`

Occurrences: 2

Context: ...)          prompts = ["Hello I am doing"]         prompt_tokens = tokenizer(prompts, return_tensors="pt", padding...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `pytest`

Occurrences: 4

Context: ...PyTorch Gemma2 model."""  import unittest  import pytest from packaging import version from parameterized ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...eModuleForDecoderOnlyLM         from transformers.pytorch_utils import is_torch_greater_or_equal          if not ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...,     cleanup,     is_flash_attn_2_available,     require_flash_attn,     require_large_cpu_ram,     require_read_toke...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `require_large_cpu_ram`

Occurrences: 2

Context: ...ash_attn_2_available,     require_flash_attn,     require_large_cpu_ram,     require_read_token,     require_torch,     r...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `require_read_token`

Occurrences: 11

Context: ...equire_flash_attn,     require_large_cpu_ram,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...equire_large_cpu_ram,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...m,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch_large_accelerator,     require...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 5

Context: ...require_torch,     require_torch_accelerator,     require_torch_large_accelerator,     require_torch_large_gpu,     run_test_using_...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `require_torch_large_gpu`

Occurrences: 2

Context: ...lerator,     require_torch_large_accelerator,     require_torch_large_gpu,     run_test_using_subprocess,     slow,     tor...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `return_dict_in_generate`

Occurrences: 1

Context: ...ax_new_tokens=20, cache_implementation="dynamic", return_dict_in_generate=True)         output_text = tokenizer.batch_decod...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...l_id)         inputs = tokenizer(self.input_text, return_tensors="pt", padding=True).to(torch_device)          out...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `run_test_using_subprocess`

Occurrences: 3

Context: ...rge_accelerator,     require_torch_large_gpu,     run_test_using_subprocess,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._text = ["Hello I am doing", "Hi today"]      def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ...     output_text = tokenizer.batch_decode(output, skip_special_tokens=False)          self.assertEqual(output_text, EXP...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...onfig.layer_types):             if layer_type == "sliding_attention":                 self.assertTrue(isinstance(laye...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `sliding_window`

Occurrences: 3

Context: ...        self.assertTrue(input_size > model.config.sliding_window)          # It should by Hybrid by default from h...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `test_export_hybrid_cache`

Occurrences: 1

Context: ...pu_ram     @pytest.mark.torch_export_test     def test_export_hybrid_cache(self):         from transformers.integrations.exe...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `test_export_static_cache`

Occurrences: 1

Context: ...rt_test     @slow     @require_read_token     def test_export_static_cache(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `test_generation_beyond_sliding_window`

Occurrences: 1

Context: ...",), ("eager",)])     @require_read_token     def test_generation_beyond_sliding_window(self, attn_implementation: str):         """Test ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `test_generation_beyond_sliding_window_dynamic`

Occurrences: 1

Context: ...",), ("eager",)])     @require_read_token     def test_generation_beyond_sliding_window_dynamic(self, attn_implementation: str):         """     ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `test_model_2b_pipeline_bf16_flex_attention`

Occurrences: 1

Context: ..._using_subprocess     @require_read_token     def test_model_2b_pipeline_bf16_flex_attention(self):         # See https://github.com/huggingfa...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `test_model_9b_bf16`

Occurrences: 1

Context: ...large_accelerator     @require_read_token     def test_model_9b_bf16(self):         model_id = "google/gemma-2-9b"    ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `test_model_9b_bf16_flex_attention`

Occurrences: 1

Context: ...large_accelerator     @require_read_token     def test_model_9b_bf16_flex_attention(self):         model_id = "google/gemma-2-9b"    ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `test_model_9b_flash_attn`

Occurrences: 1

Context: ...e_gpu     @mark.flash_attn_test     @slow     def test_model_9b_flash_attn(self):         # See https://github.com/huggingfa...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `test_model_9b_fp16`

Occurrences: 1

Context: ...large_accelerator     @require_read_token     def test_model_9b_fp16(self):         model_id = "google/gemma-2-9b"    ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `test_model_9b_pipeline_bf16`

Occurrences: 1

Context: ...oken     @require_torch_large_accelerator     def test_model_9b_pipeline_bf16(self):         # See https://github.com/huggingfa...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_utils import GenerationConfig from transformers.testing_utils import (     Expectations,     cleanup,     is_fl...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `torch`

Occurrences: 25

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         Gemma2Mod...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `torch_device`

Occurrences: 20

Context: ...gpu,     run_test_using_subprocess,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `torch_export_test`

Occurrences: 2

Context: ...al(output_text, EXPECTED_TEXTS)      @pytest.mark.torch_export_test     @slow     @require_read_token     def test_ex...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...mport parameterized from pytest import mark  from transformers import AutoModelForCausalLM, AutoTokenizer, Dynam...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `transformers.cache_utils`

Occurrences: 1

Context: ..., DynamicCache, is_torch_available, pipeline from transformers.cache_utils import DynamicLayer, DynamicSlidingWindowLayer fr...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `transformers.generation.configuration_utils`

Occurrences: 1

Context: ...port DynamicLayer, DynamicSlidingWindowLayer from transformers.generation.configuration_utils import GenerationConfig from transformers.testing...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 3

Context: ...est requires torch >= 2.5 to run.")          from transformers.integrations.executorch import (             TorchExportableModuleWithSta...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `transformers.pytorch_utils`

Occurrences: 1

Context: ...orchExportableModuleForDecoderOnlyLM         from transformers.pytorch_utils import is_torch_greater_or_equal          if not ...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....configuration_utils import GenerationConfig from transformers.testing_utils import (     Expectations,     cleanup,     is_fl...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ng suite for the PyTorch Gemma2 model."""  import unittest  import pytest from packaging import version from...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...neration_config=GenerationConfig(                 use_cache=True,                 cache_implementation=cache_...

[View in documentation](test_modeling_gemma2.py_docs.md)

### `version`

Occurrences: 3

Context: ...ort unittest  import pytest from packaging import version from parameterized import parameterized from pyte...

[View in documentation](test_modeling_gemma2.py_docs.md)

