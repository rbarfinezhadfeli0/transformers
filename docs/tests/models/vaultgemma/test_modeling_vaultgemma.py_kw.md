# Keywords: test_modeling_vaultgemma.py

**File**: `tests/models/vaultgemma/test_modeling_vaultgemma.py`
**Keywords extracted**: 93

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 6

Context: ...ansformers import (     AutoModelForCausalLM,     AutoTokenizer,     DynamicCache,     is_torch_available,     pi...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...     AutoModelForCausalLM,     AutoTokenizer,     DynamicCache,     is_torch_available,     pipeline, ) from tra...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `DynamicLayer`

Occurrences: 2

Context: ... pipeline, ) from transformers.cache_utils import DynamicLayer, DynamicSlidingWindowLayer from transformers.gene...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `DynamicSlidingWindowLayer`

Occurrences: 2

Context: ...rom transformers.cache_utils import DynamicLayer, DynamicSlidingWindowLayer from transformers.generation.configuration_utils ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ransformers.generation.configuration_utils import GenerationConfig from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `InductorError`

Occurrences: 2

Context: ...ason="`flex_attention` gives `torch._inductor.exc.InductorError: RuntimeError: No valid triton configs. OutOfMemo...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `OutOfMemoryError`

Occurrences: 2

Context: ...ctorError: RuntimeError: No valid triton configs. OutOfMemoryError: out of resource: triton_tem_fused_0 Required: 14...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch VaultGemma model."""  import unittest  import pyt...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...ention` gives `torch._inductor.exc.InductorError: RuntimeError: No valid triton configs. OutOfMemoryError: out o...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...s VaultGemmaModelTest(CausalLMModelTest, unittest.TestCase):     _is_stateful = True     model_split_percent...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `TorchExportableModuleForDecoderOnlyLM`

Occurrences: 2

Context: ... from transformers.integrations.executorch import TorchExportableModuleForDecoderOnlyLM          exportable_module = TorchExportableModul...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `TorchExportableModuleWithStaticCache`

Occurrences: 2

Context: ...mers.integrations.executorch import (             TorchExportableModuleWithStaticCache,         )          model_id = "google/vaultgemma...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `VaultGemma`

Occurrences: 1

Context: ...der the License. """Testing suite for the PyTorch VaultGemma model."""  import unittest  import pytest from pa...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `VaultGemmaIntegrationTest`

Occurrences: 1

Context: ...elTester   @slow @require_torch_accelerator class VaultGemmaIntegrationTest(unittest.TestCase):     input_text = ["Hello I am...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `VaultGemmaModel`

Occurrences: 2

Context: ...ort torch      from transformers import (         VaultGemmaModel,     )   class VaultGemmaModelTester(CausalLMMode...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `VaultGemmaModelTest`

Occurrences: 1

Context: ...el_class = VaultGemmaModel   @require_torch class VaultGemmaModelTest(CausalLMModelTest, unittest.TestCase):     _is_st...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `VaultGemmaModelTester`

Occurrences: 2

Context: ...s import (         VaultGemmaModel,     )   class VaultGemmaModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `attn_implementation`

Occurrences: 16

Context: ...M.from_pretrained(model_id, dtype=torch.bfloat16, attn_implementation="eager").to(             torch_device         )  ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = VaultGemmaModel   @require_torch class VaultGem...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ... do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tokens=False)          self....

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...tic"         attn_implementation = "sdpa"         batch_size = 1         model = AutoModelForCausalLM.from_pre...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `cache_config`

Occurrences: 1

Context: ...max_length=max_generation_length,                 cache_config={                     "batch_size": batch_size,  ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `cache_implementation`

Occurrences: 5

Context: ...es GPU OOM         dtype = torch.bfloat16         cache_implementation = "static"         attn_implementation = "sdpa"  ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...ype=torch.long, device=model.device),             cache_position=torch.tensor([0], dtype=torch.long, device=model....

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...orch_available,     pipeline, ) from transformers.cache_utils import DynamicLayer, DynamicSlidingWindowLayer fr...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...celerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...icSlidingWindowLayer from transformers.generation.configuration_utils import GenerationConfig from transformers.testing...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...rom_pretrained(             model_id,             device_map=device,             dtype=dtype,             attn...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...put = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_deco...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `dynamic_cache`

Occurrences: 3

Context: ...that the dynamic cache has hybrid layers!         dynamic_cache = out.past_key_values         self.assertTrue(isi...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `ep_generated_ids`

Occurrences: 2

Context: ...rch.long, device=model.device),         )         ep_generated_ids = TorchExportableModuleWithStaticCache.generate( ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `ep_generated_text`

Occurrences: 2

Context: ..., max_new_tokens=max_new_tokens         )         ep_generated_text = tokenizer.batch_decode(ep_generated_ids, skip_s...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `exportable_module`

Occurrences: 2

Context: ...rt TorchExportableModuleForDecoderOnlyLM          exportable_module = TorchExportableModuleForDecoderOnlyLM(model)   ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `exported_program`

Occurrences: 3

Context: ...chExportableModuleForDecoderOnlyLM(model)         exported_program = exportable_module.export(             input_ids...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `flex_attention`

Occurrences: 6

Context: ...ized.expand([("flash_attention_2",), ("sdpa",), ("flex_attention",), ("eager",)])     @require_read_token     def ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...,         ]          model = AutoModelForCausalLM.from_pretrained(model_id, dtype=torch.bfloat16, attn_implementati...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...ing=True)          self.assertEqual(output[0][0]["generated_text"], EXPECTED_TEXTS[0])         self.assertEqual(ou...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...n_implementation=attn_implementation,             generation_config=GenerationConfig(                 use_cache=True,...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...ECTED_TEXT_COMPLETION = EXPECTED_TEXT_COMPLETIONS.get_expectation()         max_generation_length = tokenizer(EXPEC...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ... return_tensors="pt", padding=True)[             "input_ids"         ].shape[-1]          # Load model       ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `input_size`

Occurrences: 7

Context: ...ure prefill is larger than sliding window         input_size = inputs.input_ids.shape[-1]         self.assertT...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `input_text`

Occurrences: 7

Context: ...VaultGemmaIntegrationTest(unittest.TestCase):     input_text = ["Hello I am doing", "Hi today"]      def setUp...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ausalLM,     AutoTokenizer,     DynamicCache,     is_torch_available,     pipeline, ) from transformers.cache_utils im...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...(dynamic_cache, DynamicCache))         for layer, layer_type in zip(dynamic_cache.layers, model.config.layer_t...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `layer_types`

Occurrences: 1

Context: ...er_type in zip(dynamic_cache.layers, model.config.layer_types):             if layer_type == "sliding_attention...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...   "batch_size": batch_size,                     "max_cache_len": max_generation_length,                 },      ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `max_generation_length`

Occurrences: 4

Context: ...PECTED_TEXT_COMPLETIONS.get_expectation()         max_generation_length = tokenizer(EXPECTED_TEXT_COMPLETION, return_tens...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...lementation=cache_implementation,                 max_length=max_generation_length,                 cache_conf...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `max_new_tokens`

Occurrences: 8

Context: ...evice)          output = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokeni...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `model_id`

Occurrences: 15

Context: ...read_token     def test_model_bf16(self):         model_id = "google/vaultgemma-1b"         EXPECTED_TEXTS =...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ..., unittest.TestCase):     _is_stateful = True     model_split_percents = [0.5, 0.6]     model_tester_class = VaultGemmaM...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ... = True     model_split_percents = [0.5, 0.6]     model_tester_class = VaultGemmaModelTester   @slow @require_torch_ac...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `num_stages`

Occurrences: 2

Context: ...56 Hardware limit:101376 Reducing block sizes or `num_stages` may help.`"             )          if attn_imple...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `output_text`

Occurrences: 6

Context: ...puts, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tok...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...ma model."""  import unittest  import pytest from packaging import version from parameterized import paramete...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...kenizer = AutoTokenizer.from_pretrained(model_id, pad_token="</s>", padding_side="right")         EXPECTED_TE...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...nizer.from_pretrained(model_id, pad_token="</s>", padding_side="right")         EXPECTED_TEXT_COMPLETIONS = Expe...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ... import pytest from packaging import version from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...he has hybrid layers!         dynamic_cache = out.past_key_values         self.assertTrue(isinstance(dynamic_cache,...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `prompt_token_ids`

Occurrences: 4

Context: ...sors="pt", padding=True).to(model.device)         prompt_token_ids = prompt_tokens["input_ids"]         max_new_toke...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `prompt_tokens`

Occurrences: 2

Context: ...)          prompts = ["Hello I am doing"]         prompt_tokens = tokenizer(prompts, return_tensors="pt", padding...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rch VaultGemma model."""  import unittest  import pytest from packaging import version from parameterized ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `require_read_token`

Occurrences: 6

Context: ...,     cleanup,     is_flash_attn_2_available,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ash_attn_2_available,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...e,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `return_dict_in_generate`

Occurrences: 1

Context: ...ax_new_tokens=20, cache_implementation="dynamic", return_dict_in_generate=True)         output_text = tokenizer.batch_decod...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...l_id)         inputs = tokenizer(self.input_text, return_tensors="pt", padding=True).to(torch_device)          out...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._text = ["Hello I am doing", "Hi today"]      def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...     output_text = tokenizer.batch_decode(output, skip_special_tokens=False)          self.assertEqual(output_text, EXP...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...onfig.layer_types):             if layer_type == "sliding_attention":                 self.assertTrue(isinstance(laye...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `sliding_window`

Occurrences: 3

Context: ...        self.assertTrue(input_size > model.config.sliding_window)          # It should by Hybrid by default from h...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `test_export_static_cache`

Occurrences: 1

Context: ...rt_test     @slow     @require_read_token     def test_export_static_cache(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `test_generation_beyond_sliding_window`

Occurrences: 1

Context: ...",), ("eager",)])     @require_read_token     def test_generation_beyond_sliding_window(self, attn_implementation: str):         """Test ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `test_generation_beyond_sliding_window_dynamic`

Occurrences: 1

Context: ...",), ("eager",)])     @require_read_token     def test_generation_beyond_sliding_window_dynamic(self, attn_implementation: str):         """     ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `test_model_bf16`

Occurrences: 1

Context: ...gc_collect=True)      @require_read_token     def test_model_bf16(self):         model_id = "google/vaultgemma-1b" ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `test_model_pipeline_bf16`

Occurrences: 1

Context: ... EXPECTED_TEXTS)      @require_read_token     def test_model_pipeline_bf16(self):         model_id = "google/vaultgemma-1b" ...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_utils import GenerationConfig from transformers.testing_utils import (     Expectations,     cleanup,     is_fl...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `torch`

Occurrences: 14

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         VaultGemm...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...ated_text"], EXPECTED_TEXTS[1])      @pytest.mark.torch_export_test     @slow     @require_read_token     def test_ex...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...ion from parameterized import parameterized  from transformers import (     AutoModelForCausalLM,     AutoTokeni...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `transformers.cache_utils`

Occurrences: 1

Context: ...che,     is_torch_available,     pipeline, ) from transformers.cache_utils import DynamicLayer, DynamicSlidingWindowLayer fr...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `transformers.generation.configuration_utils`

Occurrences: 1

Context: ...port DynamicLayer, DynamicSlidingWindowLayer from transformers.generation.configuration_utils import GenerationConfig from transformers.testing...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 2

Context: ...est requires torch >= 2.5 to run.")          from transformers.integrations.executorch import (             TorchExportableModuleWithSta...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....configuration_utils import GenerationConfig from transformers.testing_utils import (     Expectations,     cleanup,     is_fl...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...uite for the PyTorch VaultGemma model."""  import unittest  import pytest from packaging import version from...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...neration_config=GenerationConfig(                 use_cache=True,                 cache_implementation=cache_...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

### `version`

Occurrences: 3

Context: ...ort unittest  import pytest from packaging import version from parameterized import parameterized  from tra...

[View in documentation](test_modeling_vaultgemma.py_docs.md)

