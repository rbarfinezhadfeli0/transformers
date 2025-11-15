# Keywords: test_modeling_olmo3.py

**File**: `tests/models/olmo3/test_modeling_olmo3.py`
**Keywords extracted**: 131

---

## Keyword Index

### `AssertionError`

Occurrences: 6

Context: ...riginal_sin_short)         with self.assertRaises(AssertionError):             torch.testing.assert_close(ntk_cos_...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...transformers.models.auto.tokenization_auto import AutoTokenizer from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester from ...test_modeling_common...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ransformers.generation.configuration_utils import GenerationConfig from transformers.models.auto.tokenization_auto i...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `Olmo3IntegrationTest`

Occurrences: 1

Context: ...n_long, original_sin_long)   @require_torch class Olmo3IntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `Olmo3ModelTest`

Occurrences: 1

Context: ...e_model_class = Olmo3Model   @require_torch class Olmo3ModelTest(CausalLMModelTest, unittest.TestCase):     test_a...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `Olmo3ModelTester`

Occurrences: 2

Context: ...odeling_olmo3 import Olmo3RotaryEmbedding   class Olmo3ModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `Olmo3RotaryEmbedding`

Occurrences: 2

Context: ...m transformers.models.olmo3.modeling_olmo3 import Olmo3RotaryEmbedding   class Olmo3ModelTester(CausalLMModelTester):   ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Olmo3 model."""  import unittest  import pytest f...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... class Olmo3ModelTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     m...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `TorchExportableModuleWithStaticCache`

Occurrences: 2

Context: ...mers.integrations.executorch import (             TorchExportableModuleWithStaticCache,             convert_and_export_with_cache,      ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `assert_close`

Occurrences: 19

Context: ...ling_type == "dynamic":             torch.testing.assert_close(original_short_output, scaled_short_output, rtol=...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...6         cache_implementation = "static"         attn_implementation = "sdpa"         batch_size = 1         generatio...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `base_model_class`

Occurrences: 3

Context: ...odelTester):     if is_torch_available():         base_model_class = Olmo3Model   @require_torch class Olmo3ModelTes...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...       )         eager_generated_text = tokenizer.batch_decode(eager_generated_ids, skip_special_tokens=True)   ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...tic"         attn_implementation = "sdpa"         batch_size = 1         generation_config = GenerationConfig(...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `cache_config`

Occurrences: 1

Context: ...    max_length=max_generation_length,             cache_config={                 "batch_size": batch_size,      ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `cache_implementation`

Occurrences: 5

Context: ...es GPU OOM         dtype = torch.bfloat16         cache_implementation = "static"         attn_implementation = "sdpa"  ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester fro...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..._available, set_seed from transformers.generation.configuration_utils import GenerationConfig from transformers.models....

[View in documentation](test_modeling_olmo3.py_docs.md)

### `convert_and_export_with_cache`

Occurrences: 2

Context: ...TorchExportableModuleWithStaticCache,             convert_and_export_with_cache,         )          olmo3_model = "shanearora/202...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...nizer.from_pretrained("allenai/dolma2-tokenizer", device_map="auto")         model = Olmo3ForCausalLM.from_pre...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...ds, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)         text = tokenizer.decode(generated_...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `eager_generated_ids`

Occurrences: 2

Context: ...shape[-1]          # Static Cache + eager         eager_generated_ids = model.generate(             **prompt_tokens, ma...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `eager_generated_text`

Occurrences: 2

Context: ...ementation=cache_implementation         )         eager_generated_text = tokenizer.batch_decode(eager_generated_ids, ski...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `ep_generated_ids`

Occurrences: 2

Context: ...am = convert_and_export_with_cache(model)         ep_generated_ids = TorchExportableModuleWithStaticCache.generate( ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `ep_generated_text`

Occurrences: 2

Context: ..., max_new_tokens=max_new_tokens         )         ep_generated_text = tokenizer.batch_decode(ep_generated_ids, skip_s...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `exported_program`

Occurrences: 3

Context: ...ed_text)          # Static Cache + export         exported_program = convert_and_export_with_cache(model)         ep...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...310, 2834, 338]]         model = Olmo3ForCausalLM.from_pretrained("shanearora/2025-sep-a-base-model").to(          ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...rs full attention.         config.layer_types = ["full_attention"] * len(config.layer_types)          short_input ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...ice)          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=64, to...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `generation_config`

Occurrences: 3

Context: ...mentation = "sdpa"         batch_size = 1         generation_config = GenerationConfig(             use_cache=True,  ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...        EXPECTED_MEAN = torch.tensor(expectations.get_expectation(), device=torch_device)         torch.testing.ass...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...LMModelTester from ...test_modeling_common import ids_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...@slow     def test_model_7b_logits(self):         input_ids = [[1, 306, 4658, 278, 6593, 310, 2834, 338]]    ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `inv_freq`

Occurrences: 3

Context: ... increase         # with scaling_factor (or that `inv_freq` decreases)         config.rope_parameters = {"ro...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ed import parameterized  from transformers import is_torch_available, set_seed from transformers.generation.configurat...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...iginal_short_output = original_model(short_input).last_hidden_state         original_long_output = original_model(lon...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `layer_types`

Occurrences: 2

Context: ...so make all layers full attention.         config.layer_types = ["full_attention"] * len(config.layer_types)   ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `linear_cos_long`

Occurrences: 3

Context: ...inear_scaling_rope(x, position_ids_short)         linear_cos_long, linear_sin_long = linear_scaling_rope(x, positio...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `linear_cos_short`

Occurrences: 2

Context: ...ope_class(config=config).to(torch_device)         linear_cos_short, linear_sin_short = linear_scaling_rope(x, positi...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `linear_scaling_rope`

Occurrences: 3

Context: ...: scaling_factor, "rope_theta": 10_000.0}         linear_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `linear_sin_long`

Occurrences: 3

Context: ...e(x, position_ids_short)         linear_cos_long, linear_sin_long = linear_scaling_rope(x, position_ids_long)      ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `linear_sin_short`

Occurrences: 2

Context: ...onfig).to(torch_device)         linear_cos_short, linear_sin_short = linear_scaling_rope(x, position_ids_short)     ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `long_input`

Occurrences: 3

Context: ... = ids_tensor([1, 10], config.vocab_size)         long_input = ids_tensor([1, int(config.max_position_embeddin...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `long_input_length`

Occurrences: 3

Context: ...ctor = 10         short_input_length = 10         long_input_length = int(config.max_position_embeddings * 1.5)      ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...       "batch_size": batch_size,                 "max_cache_len": max_generation_length,             },         )...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `max_generation_length`

Occurrences: 4

Context: ...same for all observers, and 2",         ]         max_generation_length = tokenizer(EXPECTED_TEXT_COMPLETION, return_tens...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `max_length`

Occurrences: 1

Context: ..._implementation=cache_implementation,             max_length=max_generation_length,             cache_config={...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `max_new_tokens`

Occurrences: 6

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)  ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...e)         long_input = ids_tensor([1, int(config.max_position_embeddings * 1.5)], config.vocab_size)          set_seed(42)...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_comp...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...fig(self, scaling_type):         config, _ = self.model_tester.prepare_config_and_inputs_for_common()          #...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `model_tester_class`

Occurrences: 3

Context: ...e):     test_all_params_have_gradient = False     model_tester_class = Olmo3ModelTester      # Need to use `0.8` inste...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `new_position`

Occurrences: 4

Context: ..._sin_long[:, :short_input_length, :])         for new_position in range(0, long_input_length, scaling_factor):  ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `ntk_cos_long`

Occurrences: 2

Context: ...= ntk_scaling_rope(x, position_ids_short)         ntk_cos_long, ntk_sin_long = ntk_scaling_rope(x, position_ids_...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `ntk_cos_short`

Occurrences: 2

Context: ...ope_class(config=config).to(torch_device)         ntk_cos_short, ntk_sin_short = ntk_scaling_rope(x, position_ids...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `ntk_scaling_rope`

Occurrences: 4

Context: ...: scaling_factor, "rope_theta": 10_000.0}         ntk_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `ntk_sin_long`

Occurrences: 2

Context: ...rope(x, position_ids_short)         ntk_cos_long, ntk_sin_long = ntk_scaling_rope(x, position_ids_long)         ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `ntk_sin_short`

Occurrences: 2

Context: ...g=config).to(torch_device)         ntk_cos_short, ntk_sin_short = ntk_scaling_rope(x, position_ids_short)        ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `original_cos_long`

Occurrences: 5

Context: ...rt = original_rope(x, position_ids_short)         original_cos_long, original_sin_long = original_rope(x, position_id...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `original_cos_short`

Occurrences: 4

Context: ...ope_class(config=config).to(torch_device)         original_cos_short, original_sin_short = original_rope(x, position_i...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `original_long_output`

Occurrences: 2

Context: ...inal_model(short_input).last_hidden_state         original_long_output = original_model(long_input).last_hidden_state   ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `original_model`

Occurrences: 5

Context: ...he two models get the same random weights         original_model = self.model_tester_class.base_model_class(config...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `original_position`

Occurrences: 3

Context: ..., long_input_length, scaling_factor):             original_position = int(new_position // scaling_factor)            ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `original_rope`

Occurrences: 4

Context: ...type": "default", "rope_theta": 10_000.0}         original_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `original_short_output`

Occurrences: 3

Context: ...rch_device)         original_model.eval()         original_short_output = original_model(short_input).last_hidden_state  ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `original_sin_long`

Occurrences: 5

Context: ...x, position_ids_short)         original_cos_long, original_sin_long = original_rope(x, position_ids_long)         tor...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `original_sin_short`

Occurrences: 4

Context: ...fig).to(torch_device)         original_cos_short, original_sin_short = original_rope(x, position_ids_short)         or...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...o3 model."""  import unittest  import pytest from packaging import version from parameterized import paramete...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...izer = AutoTokenizer.from_pretrained(olmo3_model, pad_token="</s>", padding_side="right")         EXPECTED_TE...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...er.from_pretrained(olmo3_model, pad_token="</s>", padding_side="right")         EXPECTED_TEXT_COMPLETION = [    ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ... import pytest from packaging import version from parameterized import parameterized  from transformers import is...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `position_ids_long`

Occurrences: 7

Context: ...s_short = position_ids_short.unsqueeze(0)         position_ids_long = torch.arange(long_input_length, dtype=torch.lon...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `position_ids_short`

Occurrences: 7

Context: ...clusively to get the dtype and the device         position_ids_short = torch.arange(short_input_length, dtype=torch.lo...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ling_type):         config, _ = self.model_tester.prepare_config_and_inputs_for_common()          # Rope only gets applied to full atten...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `prompt_token_ids`

Occurrences: 4

Context: ...sors="pt", padding=True).to(model.device)         prompt_token_ids = prompt_tokens["input_ids"]         max_new_toke...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `prompt_tokens`

Occurrences: 3

Context: ..., the theory of relativity states that "]         prompt_tokens = tokenizer(prompts, return_tensors="pt", padding...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `pytest`

Occurrences: 2

Context: ... PyTorch Olmo3 model."""  import unittest  import pytest from packaging import version from parameterized ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...utils import (     Expectations,     cleanup,     require_torch,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...to")         input_ids = tokenizer.encode(prompt, return_tensors="pt").to(model.device)          # greedy generati...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `rope_class`

Occurrences: 5

Context: ...3 rope fails, so we pass here explicitly.         rope_class = Olmo3RotaryEmbedding          scaling_factor = ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...models get the same random weights         config.rope_parameters = {"rope_type": scaling_type, "factor": 10.0, "ro...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...rs = {"rope_type": scaling_type, "factor": 10.0, "rope_theta": 10_000.0}         scaled_model = self.model_tes...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `rope_type`

Occurrences: 5

Context: ...random weights         config.rope_parameters = {"rope_type": scaling_type, "factor": 10.0, "rope_theta": 10_...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `scaled_long_output`

Occurrences: 2

Context: ...aled_model(short_input).last_hidden_state         scaled_long_output = scaled_model(long_input).last_hidden_state     ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `scaled_model`

Occurrences: 5

Context: ..., "factor": 10.0, "rope_theta": 10_000.0}         scaled_model = self.model_tester_class.base_model_class(config...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `scaled_short_output`

Occurrences: 3

Context: ...torch_device)         scaled_model.eval()         scaled_short_output = scaled_model(short_input).last_hidden_state    ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `scaling_factor`

Occurrences: 8

Context: ...       rope_class = Olmo3RotaryEmbedding          scaling_factor = 10         short_input_length = 10         long...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `scaling_type`

Occurrences: 3

Context: ...    def test_model_rope_scaling_from_config(self, scaling_type):         config, _ = self.model_tester.prepare_c...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `setUp`

Occurrences: 1

Context: ... Olmo3IntegrationTest(unittest.TestCase):     def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `set_seed`

Occurrences: 3

Context: ...zed  from transformers import is_torch_available, set_seed from transformers.generation.configuration_utils ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `short_input`

Occurrences: 3

Context: ...ll_attention"] * len(config.layer_types)          short_input = ids_tensor([1, 10], config.vocab_size)         ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `short_input_length`

Occurrences: 8

Context: ...aryEmbedding          scaling_factor = 10         short_input_length = 10         long_input_length = int(config.max_p...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `test_all_params_have_gradient`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     model_tester_class = Olmo3ModelTester...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...er      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `test_export_static_cache`

Occurrences: 1

Context: ... @pytest.mark.torch_export_test     @slow     def test_export_static_cache(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `test_model_7b_greedy_generation`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-2, atol=1e-2)      @slow     def test_model_7b_greedy_generation(self):         EXPECTED_TEXT_COMPLETION = """Simp...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `test_model_7b_logits`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_model_7b_logits(self):         input_ids = [[1, 306, 4658, 278, 6...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `test_model_rope_scaling_frequencies`

Occurrences: 1

Context: ..._output, scaled_long_output, atol=1e-5))      def test_model_rope_scaling_frequencies(self):         """Tests the frequency properties ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `test_model_rope_scaling_from_config`

Occurrences: 1

Context: ...d([("linear",), ("dynamic",), ("yarn",)])     def test_model_rope_scaling_from_config(self, scaling_type):         config, _ = self.mod...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...rt CausalLMModelTest, CausalLMModelTester from ...test_modeling_common import ids_tensor   if is_torch_available():     ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ..._split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_compile_for_training`     _torch_compile_train_cls = Olmo3ForCausalLM ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ation_auto import AutoTokenizer from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `tokenization_auto`

Occurrences: 1

Context: ...rt GenerationConfig from transformers.models.auto.tokenization_auto import AutoTokenizer from transformers.testing_ut...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...ds = model.generate(input_ids, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)         tex...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `torch`

Occurrences: 35

Context: ... ids_tensor   if is_torch_available():     import torch      from transformers import (         Olmo3ForC...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `torch_device`

Occurrences: 17

Context: ...ns,     cleanup,     require_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...EXPECTED_TEXT_COMPLETION, text)      @pytest.mark.torch_export_test     @slow     def test_export_static_cache(self):...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...ion from parameterized import parameterized  from transformers import is_torch_available, set_seed from transfor...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `transformers.generation.configuration_utils`

Occurrences: 1

Context: ...sformers import is_torch_available, set_seed from transformers.generation.configuration_utils import GenerationConfig from transformers.models....

[View in documentation](test_modeling_olmo3.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 1

Context: ...est requires torch >= 2.4 to run.")          from transformers.integrations.executorch import (             TorchExportableModuleWithSta...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `transformers.models.auto.tokenization_auto`

Occurrences: 1

Context: ....configuration_utils import GenerationConfig from transformers.models.auto.tokenization_auto import AutoTokenizer from transformers.testing_ut...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `transformers.models.olmo3.modeling_olmo3`

Occurrences: 1

Context: ...o3ForCausalLM,         Olmo3Model,     )     from transformers.models.olmo3.modeling_olmo3 import Olmo3RotaryEmbedding   class Olmo3ModelTes...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....auto.tokenization_auto import AutoTokenizer from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ing suite for the PyTorch Olmo3 model."""  import unittest  import pytest from packaging import version from...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...generation_config = GenerationConfig(             use_cache=True,             cache_implementation=cache_impl...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `version`

Occurrences: 3

Context: ...ort unittest  import pytest from packaging import version from parameterized import parameterized  from tra...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...         short_input = ids_tensor([1, 10], config.vocab_size)         long_input = ids_tensor([1, int(config.m...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `yarn_cos_long`

Occurrences: 3

Context: ... yarn_scaling_rope(x, position_ids_short)         yarn_cos_long, yarn_sin_long = yarn_scaling_rope(x, position_id...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `yarn_cos_short`

Occurrences: 3

Context: ...ope_class(config=config).to(torch_device)         yarn_cos_short, yarn_sin_short = yarn_scaling_rope(x, position_i...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `yarn_scaling_rope`

Occurrences: 3

Context: ...: scaling_factor, "rope_theta": 10_000.0}         yarn_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `yarn_sin_long`

Occurrences: 3

Context: ...ope(x, position_ids_short)         yarn_cos_long, yarn_sin_long = yarn_scaling_rope(x, position_ids_long)        ...

[View in documentation](test_modeling_olmo3.py_docs.md)

### `yarn_sin_short`

Occurrences: 3

Context: ...=config).to(torch_device)         yarn_cos_short, yarn_sin_short = yarn_scaling_rope(x, position_ids_short)       ...

[View in documentation](test_modeling_olmo3.py_docs.md)

