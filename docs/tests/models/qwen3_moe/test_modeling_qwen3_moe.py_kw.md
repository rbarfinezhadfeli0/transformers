# Keywords: test_modeling_qwen3_moe.py

**File**: `tests/models/qwen3_moe/test_modeling_qwen3_moe.py`
**Keywords extracted**: 82

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 4

Context: ...unittest  import pytest  from transformers import AutoTokenizer, BitsAndBytesConfig, is_torch_available, set_seed...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 3

Context: ...t pytest  from transformers import AutoTokenizer, BitsAndBytesConfig, is_torch_available, set_seed from transformers.t...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...n3MoeModel,     ) from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   class Qwen3MoeModelTester(...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2024 The Qwen team, Alibaba Group and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Qwen3MoE model."""  import unittest  import pytes...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `Qwen3MoeIntegrationTest`

Occurrences: 1

Context: ...uire_torch_large_accelerator @require_torch class Qwen3MoeIntegrationTest(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `Qwen3MoeModelTest`

Occurrences: 1

Context: ...odel_class = Qwen3MoeModel   @require_torch class Qwen3MoeModelTest(CausalLMModelTest, unittest.TestCase):     test_a...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `Qwen3MoeModelTester`

Occurrences: 2

Context: ...rt CausalLMModelTest, CausalLMModelTester   class Qwen3MoeModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ass Qwen3MoeModelTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     m...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ..., (91, config.num_experts))         torch.testing.assert_close(result.aux_loss.cpu(), torch.tensor(2, dtype=torc...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `assert_not_close`

Occurrences: 1

Context: ...k=None)          # This is to mimic torch.testing.assert_not_close         self.assertNotAlmostEqual(include_padding...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `assistant_model`

Occurrences: 3

Context: ...t=False)         model = self.get_model()         assistant_model = model         input_ids = tokenizer.encode(prom...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...      input_ids = input_dict["input_ids"]         attention_mask = input_ids.ne(1).to(torch_device)         model ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `attention_mask_with_padding`

Occurrences: 1

Context: ...None) == loss(input_ids + padding, attention_mask=attention_mask_with_padding)         pad_length = 1000         # Add padding ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...itsAndBytesConfig(load_in_4bit=True),             attn_implementation="flash_attention_2",         )         input_ids ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...perts))         torch.testing.assert_close(result.aux_loss.cpu(), torch.tensor(2, dtype=torch.float32), rtol...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = Qwen3MoeModel   @require_torch class Qwen3MoeMo...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...ForCausalLM,         Qwen3MoeModel,     ) from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   c...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...ained(                 "Qwen/Qwen3-30B-A3B-Base", device_map="auto", quantization_config=BitsAndBytesConfig(lo...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...nerate(             input_ids, max_new_tokens=20, do_sample=True, temperature=0.3, assistant_model=assistant_...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `embed_tokens`

Occurrences: 6

Context: ...ut_ids = torch.tensor([input_ids]).to(model.model.embed_tokens.weight.device)         with torch.no_grad():     ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `expert_interval`

Occurrences: 1

Context: ...= 3         config.num_experts = 8         config.expert_interval = 2         config.output_router_logits = True   ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...   @slow     @require_flash_attn     @pytest.mark.flash_attn_test     def test_model_15b_a2b_long_prompt(self):    ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...None:             cls.model = Qwen3MoeForCausalLM.from_pretrained(                 "Qwen/Qwen3-30B-A3B-Base", devic...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...      del cls.model         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `generated_ids`

Occurrences: 10

Context: ...ice)          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=20, te...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `get_model`

Occurrences: 5

Context: ...evice, gc_collect=True)      @classmethod     def get_model(cls):         if cls.model is None:             c...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `include_padding_result`

Occurrences: 2

Context: ...=None --> we don't exclude padding tokens         include_padding_result = model(padded_input_ids, attention_mask=None)   ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ... do a backward on it.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `input_ids`

Occurrences: 27

Context: ...       config.output_router_logits = True         input_ids = input_dict["input_ids"]         attention_mask ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...-79c2-410d-8f51-e3495156cf9c/jobs/1012146     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...formers import AutoTokenizer, BitsAndBytesConfig, is_torch_available, set_seed from transformers.testing_utils import ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `max_new_tokens`

Occurrences: 5

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=20, temperature=0)         text = tokenizer.decod...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...it.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for_common()         co...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...e):     test_all_params_have_gradient = False     model_tester_class = Qwen3MoeModelTester      # TODO (ydshieh): Chec...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...el.embed_tokens.weight.device)         with torch.no_grad():             out = model(input_ids).logits.floa...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `num_experts`

Occurrences: 2

Context: ...on()         config.num_labels = 3         config.num_experts = 8         config.expert_interval = 2         co...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.num_labels = 3         config.num_experts = 8         config...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `output_router_logits`

Occurrences: 1

Context: ...        config.expert_interval = 2         config.output_router_logits = True         input_ids = input_dict["input_ids"...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `pad_length`

Occurrences: 2

Context: ...tention_mask=attention_mask_with_padding)         pad_length = 1000         # Add padding tokens (assume that ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ... = 1000         # Add padding tokens (assume that pad_token_id=1) to input_ids         padding_block = torch.one...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `padded_attention_mask`

Occurrences: 2

Context: ...# this is to simulate padding to the left         padded_attention_mask = padded_input_ids.ne(1).to(torch_device)        ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `padded_input_ids`

Occurrences: 4

Context: ...ngth, dtype=torch.int32).to(torch_device)         padded_input_ids = torch.cat((padding_block, input_ids), dim=1)  #...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `padded_result`

Occurrences: 2

Context: ... padded_input_ids.ne(1).to(torch_device)          padded_result = model(padded_input_ids, attention_mask=padded_a...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `padding_block`

Occurrences: 2

Context: ...(assume that pad_token_id=1) to input_ids         padding_block = torch.ones(input_ids.shape[0], pad_length, dtyp...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...""         config, input_dict = self.model_tester.prepare_config_and_inputs_for_common()         config.num_labels = 3         config.nu...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True      # Ignore copy   ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...Torch Qwen3MoE model."""  import unittest  import pytest  from transformers import AutoTokenizer, BitsAndB...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `quantization_config`

Occurrences: 2

Context: ...    "Qwen/Qwen3-30B-A3B-Base", device_map="auto", quantization_config=BitsAndBytesConfig(load_in_4bit=True)            ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     require_bitsandbytes,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...port (     cleanup,     require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_large_accel...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_large_accelerator,     require...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 2

Context: ...s,     require_flash_attn,     require_torch,     require_torch_large_accelerator,     require_torch_multi_accelerator,     slow,  ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...e_torch,     require_torch_large_accelerator,     require_torch_multi_accelerator,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...el()         input_ids = tokenizer.encode(prompt, return_tensors="pt").to(model.model.embed_tokens.weight.device) ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `router_logits`

Occurrences: 1

Context: ...k=attention_mask)         self.assertEqual(result.router_logits[0].shape, (91, config.num_experts))         torch...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...Test(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls.model = None      @classmethod ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...okenizer, BitsAndBytesConfig, is_torch_available, set_seed from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...       cls.model = None      @classmethod     def tearDownClass(cls):         del cls.model         cleanup(torch...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `test_all_params_have_gradient`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     model_tester_class = Qwen3MoeModelTes...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `test_load_balancing_loss`

Occurrences: 1

Context: ...):         return True      # Ignore copy     def test_load_balancing_loss(self):         r"""         Let's make sure we ca...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `test_model_15b_a2b_generation`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-4, atol=1e-4)      @slow     def test_model_15b_a2b_generation(self):         EXPECTED_TEXT_COMPLETION = "To be ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `test_model_15b_a2b_logits`

Occurrences: 1

Context: ...   )          return cls.model      @slow     def test_model_15b_a2b_logits(self):         input_ids = [1, 306, 4658, 278, 65...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `test_model_15b_a2b_long_prompt`

Occurrences: 1

Context: ...ash_attn     @pytest.mark.flash_attn_test     def test_model_15b_a2b_long_prompt(self):         EXPECTED_OUTPUT_TOKEN_IDS = [306, ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `test_model_15b_a2b_long_prompt_sdpa`

Occurrences: 1

Context: ...enerated_ids[0][-2:].tolist())      @slow     def test_model_15b_a2b_long_prompt_sdpa(self):         EXPECTED_OUTPUT_TOKEN_IDS = [306, ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `test_speculative_generation`

Occurrences: 1

Context: ...XPECTED_TEXT_COMPLETION, text)      @slow     def test_speculative_generation(self):         EXPECTED_TEXT_COMPLETION = (      ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...g, is_torch_available, set_seed from transformers.testing_utils import (     cleanup,     require_bitsandbytes,  ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `torch`

Occurrences: 17

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import (         Qwen3MoeF...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...   require_torch_multi_accelerator,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...E model."""  import unittest  import pytest  from transformers import AutoTokenizer, BitsAndBytesConfig, is_torc...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...AndBytesConfig, is_torch_available, set_seed from transformers.testing_utils import (     cleanup,     require_bitsandbytes,  ...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... suite for the PyTorch Qwen3MoE model."""  import unittest  import pytest  from transformers import AutoToke...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

### `use_fast`

Occurrences: 3

Context: ...enizer.from_pretrained("Qwen/Qwen3-30B-A3B-Base", use_fast=False)         model = self.get_model()         i...

[View in documentation](test_modeling_qwen3_moe.py_docs.md)

