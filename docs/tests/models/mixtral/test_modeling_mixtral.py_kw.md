# Keywords: test_modeling_mixtral.py

**File**: `tests/models/mixtral/test_modeling_mixtral.py`
**Keywords extracted**: 66

---

## Keyword Index

### `CausalLMModelTest`

Occurrences: 2

Context: ...tralModel,     )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   class MixtralModelTester(C...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...testing/Mixtral-tiny"         dummy_input = torch.LongTensor([[0, 1, 0], [0, 1, 0]]).to(torch_device)         ...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `MixtralIntegrationTest`

Occurrences: 1

Context: ...), result.aux_loss.item())   @require_torch class MixtralIntegrationTest(unittest.TestCase):     @slow     @require_torch_...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `MixtralModel`

Occurrences: 2

Context: ...mers import (         MixtralForCausalLM,         MixtralModel,     )  from ...causal_lm_tester import CausalLMM...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `MixtralModelTest`

Occurrences: 1

Context: ...model_class = MixtralModel   @require_torch class MixtralModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `MixtralModelTester`

Occurrences: 2

Context: ...rt CausalLMModelTest, CausalLMModelTester   class MixtralModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Mixtral model."""  import unittest  import pytest...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...lass MixtralModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = MixtralModelTester    ...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ... config.num_local_experts))         torch.testing.assert_close(result.aux_loss.cpu(), torch.tensor(2, dtype=torc...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `assert_not_close`

Occurrences: 1

Context: ...k=None)          # This is to mimic torch.testing.assert_not_close         self.assertNotAlmostEqual(include_padding...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...      input_ids = input_dict["input_ids"]         attention_mask = input_ids.ne(1).to(torch_device)         model ...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `attention_mask_with_padding`

Occurrences: 1

Context: ...None) == loss(input_ids + padding, attention_mask=attention_mask_with_padding)         pad_length = 1000         # Add padding ...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...perts))         torch.testing.assert_close(result.aux_loss.cpu(), torch.tensor(2, dtype=torch.float32), rtol...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = MixtralModel   @require_torch class MixtralMode...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...ForCausalLM,         MixtralModel,     )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   c...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `dummy_input`

Occurrences: 5

Context: ...l_id = "hf-internal-testing/Mixtral-tiny"         dummy_input = torch.LongTensor([[0, 1, 0], [0, 1, 0]]).to(tor...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `expected_left_unpadded`

Occurrences: 2

Context: ...0.7109, 0.2451]],             }         )         expected_left_unpadded = torch.tensor(EXPECTED_LOGITS_LEFT_UNPADDED.get_...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `expected_logit`

Occurrences: 3

Context: ...            }         )         # fmt: on         expected_logit = EXPECTED_LOGITS.get_expectation()          with...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `expected_right_unpadded`

Occurrences: 2

Context: ...0.7930, 0.8008]],             }         )         expected_right_unpadded = torch.tensor(EXPECTED_LOGITS_RIGHT_UNPADDED.get...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equ...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...torch_device)          model = MixtralForCausalLM.from_pretrained(             model_id,             dtype=torch.bf...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `get_expectation`

Occurrences: 3

Context: ... fmt: on         expected_logit = EXPECTED_LOGITS.get_expectation()          with torch.no_grad():             logi...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `include_padding_result`

Occurrences: 2

Context: ...=None --> we don't exclude padding tokens         include_padding_result = model(padded_input_ids, attention_mask=None)   ...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ... do a backward on it.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ...       config.output_router_logits = True         input_ids = input_dict["input_ids"]         attention_mask ...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...-79c2-410d-8f51-e3495156cf9c/jobs/1012146     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...unittest  import pytest  from transformers import is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `model_id`

Occurrences: 4

Context: ...or     def test_small_model_logits(self):         model_id = "hf-internal-testing/Mixtral-tiny"         dumm...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...it.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for_common()         co...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = MixtralModelTester      # TODO (ydshieh): Check...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...CTED_LOGITS.get_expectation()          with torch.no_grad():             logits = model(dummy_input).logits...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.num_labels = 3         config.num_local_experts = 8         ...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `num_local_experts`

Occurrences: 2

Context: ...on()         config.num_labels = 3         config.num_local_experts = 8         config.output_router_logits = True   ...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `output_router_logits`

Occurrences: 1

Context: ...      config.num_local_experts = 8         config.output_router_logits = True         input_ids = input_dict["input_ids"...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `pad_length`

Occurrences: 2

Context: ...tention_mask=attention_mask_with_padding)         pad_length = 1000         # Add padding tokens (assume that ...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ... = 1000         # Add padding tokens (assume that pad_token_id=1) to input_ids         padding_block = torch.one...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `padded_attention_mask`

Occurrences: 2

Context: ...# this is to simulate padding to the left         padded_attention_mask = padded_input_ids.ne(1).to(torch_device)        ...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `padded_input_ids`

Occurrences: 4

Context: ...ngth, dtype=torch.int32).to(torch_device)         padded_input_ids = torch.cat((padding_block, input_ids), dim=1)  #...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `padded_result`

Occurrences: 2

Context: ... padded_input_ids.ne(1).to(torch_device)          padded_result = model(padded_input_ids, attention_mask=padded_a...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `padding_block`

Occurrences: 2

Context: ...(assume that pad_token_id=1) to input_ids         padding_block = torch.ones(input_ids.shape[0], pad_length, dtyp...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...""         config, input_dict = self.model_tester.prepare_config_and_inputs_for_common()         config.num_labels = 3         config.nu...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True      @require_flash_a...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...yTorch Mixtral model."""  import unittest  import pytest  from transformers import is_torch_available from...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     require_flash_attn,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...t (     Expectations,     require_flash_attn,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...s,     require_flash_attn,     require_torch,     require_torch_accelerator,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_torch_gpu,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `router_logits`

Occurrences: 1

Context: ...k=attention_mask)         self.assertEqual(result.router_logits[0].shape, (91, config.num_local_experts))        ...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equivalence_right_padding(self):         self.skipTest(reason="Mixtral flas...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `test_load_balancing_loss`

Occurrences: 1

Context: ...upport right padding")      # Ignore copy     def test_load_balancing_loss(self):         r"""         Let's make sure we ca...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `test_small_model_logits`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_small_model_logits(self):         model_id = "hf-internal-testing/Mi...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `test_small_model_logits_batched`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_small_model_logits_batched(self):         model_id = "hf-internal-testing/Mi...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     Expectations,     require_flash_attn...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `torch`

Occurrences: 25

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import (         MixtralFo...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `torch_device`

Occurrences: 14

Context: ...accelerator,     require_torch_gpu,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...l model."""  import unittest  import pytest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     Expectations,     require_flash_attn...

[View in documentation](test_modeling_mixtral.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...g suite for the PyTorch Mixtral model."""  import unittest  import pytest  from transformers import is_torch...

[View in documentation](test_modeling_mixtral.py_docs.md)

