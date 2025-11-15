# Keywords: test_modeling_qwen2_moe.py

**File**: `tests/models/qwen2_moe/test_modeling_qwen2_moe.py`
**Keywords extracted**: 83

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 4

Context: ...unittest  import pytest  from transformers import AutoTokenizer, is_torch_available, set_seed from transformers.t...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...MoeModel,     )   from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   class Qwen2MoeModelTester(...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2024 The Qwen team, Alibaba Group and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Qwen2MoE model."""  import unittest  import pytes...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeIntegrationTest`

Occurrences: 1

Context: ...), result.aux_loss.item())   @require_torch class Qwen2MoeIntegrationTest(unittest.TestCase):     model = None      @classm...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeModelTest`

Occurrences: 1

Context: ...odel_class = Qwen2MoeModel   @require_torch class Qwen2MoeModelTest(CausalLMModelTest, unittest.TestCase):     test_a...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `Qwen2MoeModelTester`

Occurrences: 2

Context: ...rt CausalLMModelTest, CausalLMModelTester   class Qwen2MoeModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ass Qwen2MoeModelTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     m...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ..., (91, config.num_experts))         torch.testing.assert_close(result.aux_loss.cpu(), torch.tensor(2, dtype=torc...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `assert_not_close`

Occurrences: 1

Context: ...k=None)          # This is to mimic torch.testing.assert_not_close         self.assertNotAlmostEqual(include_padding...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `assistant_model`

Occurrences: 10

Context: ....tolist())          # Assisted generation         assistant_model = model         assistant_model.generation_config...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...      input_ids = input_dict["input_ids"]         attention_mask = input_ids.ne(1).to(torch_device)         model ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `attention_mask_with_padding`

Occurrences: 1

Context: ...None) == loss(input_ids + padding, attention_mask=attention_mask_with_padding)         pad_length = 1000         # Add padding ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...to",             dtype=torch.float16,             attn_implementation="flash_attention_2",         )         input_ids ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...perts))         torch.testing.assert_close(result.aux_loss.cpu(), torch.tensor(2, dtype=torch.float32), rtol...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = Qwen2MoeModel   @require_torch class Qwen2MoeMo...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...rCausalLM,         Qwen2MoeModel,     )   from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   c...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `device_map`

Occurrences: 4

Context: ...rained(                 "Qwen/Qwen1.5-MoE-A2.7B", device_map="auto", dtype=torch.float16             )        ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...nerate(             input_ids, max_new_tokens=20, do_sample=True, temperature=0.3, assistant_model=assistant_...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `embed_tokens`

Occurrences: 6

Context: ...ut_ids = torch.tensor([input_ids]).to(model.model.embed_tokens.weight.device)         with torch.no_grad():     ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `expert_interval`

Occurrences: 1

Context: ...= 3         config.num_experts = 8         config.expert_interval = 2         config.output_router_logits = True   ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `flash_attn_test`

Occurrences: 2

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...None:             cls.model = Qwen2MoeForCausalLM.from_pretrained(                 "Qwen/Qwen1.5-MoE-A2.7B", device...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `gc_collect`

Occurrences: 3

Context: ...      del cls.model         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `generated_ids`

Occurrences: 14

Context: ...ice)          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=20, te...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `generation_config`

Occurrences: 4

Context: ...  assistant_model = model         assistant_model.generation_config.num_assistant_tokens = 2         assistant_model....

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `get_model`

Occurrences: 4

Context: ...Case):     model = None      @classmethod     def get_model(cls):         if cls.model is None:             c...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `include_padding_result`

Occurrences: 2

Context: ...=None --> we don't exclude padding tokens         include_padding_result = model(padded_input_ids, attention_mask=None)   ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ... do a backward on it.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `input_ids`

Occurrences: 29

Context: ...       config.output_router_logits = True         input_ids = input_dict["input_ids"]         attention_mask ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...-79c2-410d-8f51-e3495156cf9c/jobs/1012146     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...t pytest  from transformers import AutoTokenizer, is_torch_available, set_seed from transformers.testing_utils import ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `max_new_tokens`

Occurrences: 7

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=20, temperature=0)         text = tokenizer.decod...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...it.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for_common()         co...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...e):     test_all_params_have_gradient = False     model_tester_class = Qwen2MoeModelTester      # TODO (ydshieh): Chec...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...el.embed_tokens.weight.device)         with torch.no_grad():             out = model(input_ids).logits.floa...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `num_assistant_tokens`

Occurrences: 2

Context: ...= model         assistant_model.generation_config.num_assistant_tokens = 2         assistant_model.generation_config.num...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `num_assistant_tokens_schedule`

Occurrences: 2

Context: ...ens = 2         assistant_model.generation_config.num_assistant_tokens_schedule = "constant"         generated_ids = model.genera...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `num_experts`

Occurrences: 2

Context: ...on()         config.num_labels = 3         config.num_experts = 8         config.expert_interval = 2         co...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.num_labels = 3         config.num_experts = 8         config...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `output_router_logits`

Occurrences: 1

Context: ...        config.expert_interval = 2         config.output_router_logits = True         input_ids = input_dict["input_ids"...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `pad_length`

Occurrences: 2

Context: ...tention_mask=attention_mask_with_padding)         pad_length = 1000         # Add padding tokens (assume that ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ... = 1000         # Add padding tokens (assume that pad_token_id=1) to input_ids         padding_block = torch.one...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `padded_attention_mask`

Occurrences: 2

Context: ...# this is to simulate padding to the left         padded_attention_mask = padded_input_ids.ne(1).to(torch_device)        ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `padded_input_ids`

Occurrences: 4

Context: ...ngth, dtype=torch.int32).to(torch_device)         padded_input_ids = torch.cat((padding_block, input_ids), dim=1)  #...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `padded_result`

Occurrences: 2

Context: ... padded_input_ids.ne(1).to(torch_device)          padded_result = model(padded_input_ids, attention_mask=padded_a...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `padding_block`

Occurrences: 2

Context: ...(assume that pad_token_id=1) to input_ids         padding_block = torch.ones(input_ids.shape[0], pad_length, dtyp...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...""         config, input_dict = self.model_tester.prepare_config_and_inputs_for_common()         config.num_labels = 3         config.nu...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True      @require_flash_a...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...Torch Qwen2MoE model."""  import unittest  import pytest  from transformers import AutoTokenizer, is_torch...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `require_flash_attn`

Occurrences: 3

Context: ...nsformers.testing_utils import (     cleanup,     require_flash_attn,     require_torch,     require_torch_gpu,     ru...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...import (     cleanup,     require_flash_attn,     require_torch,     require_torch_gpu,     run_first,     run_te...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...p,     require_flash_attn,     require_torch,     require_torch_gpu,     run_first,     run_test_using_subprocess,   ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...el()         input_ids = tokenizer.encode(prompt, return_tensors="pt").to(model.model.embed_tokens.weight.device) ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `router_logits`

Occurrences: 1

Context: ...k=attention_mask)         self.assertEqual(result.router_logits[0].shape, (91, config.num_experts))         torch...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `run_first`

Occurrences: 2

Context: ...tn,     require_torch,     require_torch_gpu,     run_first,     run_test_using_subprocess,     slow,     tor...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `run_test_using_subprocess`

Occurrences: 2

Context: ..._torch,     require_torch_gpu,     run_first,     run_test_using_subprocess,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...formers import AutoTokenizer, is_torch_available, set_seed from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...       return cls.model      @classmethod     def tearDownClass(cls):         if cls.model is not None:          ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `test_all_params_have_gradient`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     model_tester_class = Qwen2MoeModelTes...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equivalence_right_padding(self):         self.skipTest(reason="Qwen2Moe fla...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `test_load_balancing_loss`

Occurrences: 1

Context: ...upport right padding")      # Ignore copy     def test_load_balancing_loss(self):         r"""         Let's make sure we ca...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `test_model_a2_7b_generation`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-4, atol=1e-4)      @slow     def test_model_a2_7b_generation(self):         EXPECTED_TEXT_COMPLETION = """To b...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `test_model_a2_7b_logits`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_model_a2_7b_logits(self):         input_ids = [1, 306, 4658, 278, 65...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `test_model_a2_7b_long_prompt_flash_attn`

Occurrences: 1

Context: ...ash_attn     @pytest.mark.flash_attn_test     def test_model_a2_7b_long_prompt_flash_attn(self):         EXPECTED_OUTPUT_TOKEN_IDS = [306, ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `test_model_a2_7b_long_prompt_sdpa`

Occurrences: 1

Context: ...enerated_ids[0][-2:].tolist())      @slow     def test_model_a2_7b_long_prompt_sdpa(self):         EXPECTED_OUTPUT_TOKEN_IDS = [306, ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `test_speculative_generation`

Occurrences: 1

Context: ...XPECTED_TEXT_COMPLETION, text)      @slow     def test_speculative_generation(self):         EXPECTED_TEXT_COMPLETION = (      ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...r, is_torch_available, set_seed from transformers.testing_utils import (     cleanup,     require_flash_attn,    ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `torch`

Occurrences: 20

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import (         Qwen2MoeF...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...rst,     run_test_using_subprocess,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...E model."""  import unittest  import pytest  from transformers import AutoTokenizer, is_torch_available, set_see...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... AutoTokenizer, is_torch_available, set_seed from transformers.testing_utils import (     cleanup,     require_flash_attn,    ...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... suite for the PyTorch Qwen2MoE model."""  import unittest  import pytest  from transformers import AutoToke...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

### `use_fast`

Occurrences: 3

Context: ...kenizer.from_pretrained("Qwen/Qwen1.5-MoE-A2.7B", use_fast=False)         model = self.get_model()         i...

[View in documentation](test_modeling_qwen2_moe.py_docs.md)

