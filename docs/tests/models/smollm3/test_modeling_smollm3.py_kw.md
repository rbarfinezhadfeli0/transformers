# Keywords: test_modeling_smollm3.py

**File**: `tests/models/smollm3/test_modeling_smollm3.py`
**Keywords extracted**: 86

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...ed import parameterized  from transformers import AutoTokenizer, BitsAndBytesConfig, SmolLM3Config, is_torch_avai...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...eterized  from transformers import AutoTokenizer, BitsAndBytesConfig, SmolLM3Config, is_torch_available from transform...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...LM3Model,     )   from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester from ...test_modeling_common...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ransformers.generation.configuration_utils import GenerationConfig from transformers.testing_utils import (     back...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...AGER_MATCHES_SDPA_INFERENCE_PARAMETERIZATION,     ModelTesterMixin, )   class SmolLM3ModelTester(CausalLMModelTester...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch SmolLM3 model."""  import gc import unittest  imp...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `SmolLM3IntegrationTest`

Occurrences: 1

Context: ...elf._testMethodName)(self)   @require_torch class SmolLM3IntegrationTest(unittest.TestCase):     model_id = "HuggingFaceTB...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `SmolLM3ModelTest`

Occurrences: 1

Context: ...lLM3ForTokenClassification   @require_torch class SmolLM3ModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `SmolLM3ModelTester`

Occurrences: 2

Context: ...PARAMETERIZATION,     ModelTesterMixin, )   class SmolLM3ModelTester(CausalLMModelTester):     config_class = SmolLM3C...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...lass SmolLM3ModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = SmolLM3ModelTester    ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `TorchExportableModuleWithStaticCache`

Occurrences: 2

Context: ...mers.integrations.executorch import (             TorchExportableModuleWithStaticCache,             convert_and_export_with_cache,      ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ..., 7.5343, 7.1195, 8.0956]])         torch.testing.assert_close(out.mean(-1), EXPECTED_MEAN, rtol=1e-2, atol=1e-2...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `assistant_model`

Occurrences: 4

Context: ....tolist())          # Assisted generation         assistant_model = model         assistant_model.generation_config...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `attn_implementation`

Occurrences: 4

Context: ...itsAndBytesConfig(load_in_4bit=True),             attn_implementation="flash_attention_2",         )         input_ids ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `backend_empty_cache`

Occurrences: 4

Context: ...nfig from transformers.testing_utils import (     backend_empty_cache,     is_flaky,     require_bitsandbytes,     requ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...molLM3Config     if is_torch_available():         base_model_class = SmolLM3Model         causal_lm_class = SmolLM3F...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s         )         ep_generated_text = tokenizer.batch_decode(ep_generated_ids, skip_special_tokens=True)      ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...tic"         attn_implementation = "sdpa"         batch_size = 1         model = SmolLM3ForCausalLM.from_pretr...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `cache_config`

Occurrences: 1

Context: ...max_length=max_generation_length,                 cache_config={                     "batch_size": batch_size,  ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `cache_implementation`

Occurrences: 3

Context: ...es GPU OOM         dtype = torch.bfloat16         cache_implementation = "static"         attn_implementation = "sdpa"  ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `causal_lm_class`

Occurrences: 1

Context: ...:         base_model_class = SmolLM3Model         causal_lm_class = SmolLM3ForCausalLM         question_answering_c...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...sification,         SmolLM3Model,     )   from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester fro...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...lass SmolLM3ModelTester(CausalLMModelTester):     config_class = SmolLM3Config     if is_torch_available():     ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..., is_torch_available from transformers.generation.configuration_utils import GenerationConfig from transformers.testing...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `convert_and_export_with_cache`

Occurrences: 2

Context: ...TorchExportableModuleWithStaticCache,             convert_and_export_with_cache,         )          tokenizer = AutoTokenizer.fro...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `device_map`

Occurrences: 4

Context: ...SmolLM3ForCausalLM.from_pretrained(self.model_id, device_map="auto")         input_ids = torch.tensor([input_i...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...ut_ids = torch.tensor([input_ids]).to(model.model.embed_tokens.weight.device)         with torch.no_grad():     ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `ep_generated_ids`

Occurrences: 2

Context: ...d_export_with_cache(model, strict=strict)         ep_generated_ids = TorchExportableModuleWithStaticCache.generate( ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `ep_generated_text`

Occurrences: 2

Context: ..., max_new_tokens=max_new_tokens         )         ep_generated_text = tokenizer.batch_decode(ep_generated_ids, skip_s...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `exported_program`

Occurrences: 3

Context: .../github.com/pytorch/pytorch/issues/150994         exported_program = convert_and_export_with_cache(model, strict=str...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `finetune_right_pad_id`

Occurrences: 1

Context: ...etrained(             self.model_id, pad_token="<|finetune_right_pad_id|>", padding_side="right"         )         EXPECT...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...   @slow     @require_flash_attn     @pytest.mark.flash_attn_test     def test_model_3b_long_prompt(self):         ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...10, 2834, 338]         model = SmolLM3ForCausalLM.from_pretrained(self.model_id, device_map="auto")         input_i...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `generated_ids`

Occurrences: 6

Context: ...ice)          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=20, te...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `generation_config`

Occurrences: 3

Context: ...  assistant_model = model         assistant_model.generation_config.num_assistant_tokens = 2         assistant_model....

[View in documentation](test_modeling_smollm3.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...slow,     torch_device, ) from transformers.utils.import_utils import is_torch_greater_or_equal   if is_torch_av...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ...@slow     def test_model_3b_logits(self):         input_ids = [1, 306, 4658, 278, 6593, 310, 2834, 338]      ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...sting_utils import (     backend_empty_cache,     is_flaky,     require_bitsandbytes,     require_flash_attn...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...AutoTokenizer, BitsAndBytesConfig, SmolLM3Config, is_torch_available from transformers.generation.configuration_utils ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 2

Context: ...ce, ) from transformers.utils.import_utils import is_torch_greater_or_equal   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...   "batch_size": batch_size,                     "max_cache_len": max_generation_length,                 },      ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `max_generation_length`

Occurrences: 4

Context: ...t is a force that is always present, and"         max_generation_length = tokenizer(EXPECTED_TEXT_COMPLETION, return_tens...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...lementation=cache_implementation,                 max_length=max_generation_length,                 cache_conf...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `max_new_tokens`

Occurrences: 6

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=20, temperature=0)         text = tokenizer.decod...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `model_id`

Occurrences: 7

Context: ...ss SmolLM3IntegrationTest(unittest.TestCase):     model_id = "HuggingFaceTB/SmolLM3-3B"      @slow     def t...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = SmolLM3ModelTester      @parameterized.expand(T...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...el.embed_tokens.weight.device)         with torch.no_grad():             out = model(input_ids).logits.floa...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `num_assistant_tokens`

Occurrences: 1

Context: ...= model         assistant_model.generation_config.num_assistant_tokens = 2         assistant_model.generation_config.num...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `num_assistant_tokens_schedule`

Occurrences: 1

Context: ...ens = 2         assistant_model.generation_config.num_assistant_tokens_schedule = "constant"         generated_ids = model.genera...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...""  import gc import unittest  import pytest from packaging import version from parameterized import paramete...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...nizer.from_pretrained(             self.model_id, pad_token="<|finetune_right_pad_id|>", padding_side="right"...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ....model_id, pad_token="<|finetune_right_pad_id|>", padding_side="right"         )         EXPECTED_TEXT_COMPLETIO...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ... import pytest from packaging import version from parameterized import parameterized  from transformers import Au...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `prompt_token_ids`

Occurrences: 4

Context: ...sors="pt", padding=True).to(model.device)         prompt_token_ids = prompt_tokens["input_ids"]         max_new_toke...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `prompt_tokens`

Occurrences: 2

Context: ...        prompt = ["Gravity is the force"]         prompt_tokens = tokenizer(prompt, return_tensors="pt", padding=...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...lLM3 model."""  import gc import unittest  import pytest from packaging import version from parameterized ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...el_id,             device_map="auto",             quantization_config=BitsAndBytesConfig(load_in_4bit=True),           ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `question_answering_class`

Occurrences: 1

Context: ...     causal_lm_class = SmolLM3ForCausalLM         question_answering_class = SmolLM3ForQuestionAnswering         sequence_cl...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...port (     backend_empty_cache,     is_flaky,     require_bitsandbytes,     require_flash_attn,     require_torch,     s...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...ache,     is_flaky,     require_bitsandbytes,     require_flash_attn,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...require_bitsandbytes,     require_flash_attn,     require_torch,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_smollm3.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...to")         input_ids = tokenizer.encode(prompt, return_tensors="pt").to(model.model.embed_tokens.weight.device) ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `sequence_classification_class`

Occurrences: 1

Context: ...ering_class = SmolLM3ForQuestionAnswering         sequence_classification_class = SmolLM3ForSequenceClassification         token_...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 1

Context: ...FERENCE_PARAMETERIZATION)     @is_flaky()     def test_eager_matches_sdpa_inference(self, *args):         # flaky test_eager_matches_...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `test_export_static_cache`

Occurrences: 1

Context: ... @pytest.mark.torch_export_test     @slow     def test_export_static_cache(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `test_model_3b_generation`

Occurrences: 1

Context: ...h_device)         gc.collect()      @slow     def test_model_3b_generation(self):         EXPECTED_TEXT_COMPLETION = """Grav...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `test_model_3b_logits`

Occurrences: 1

Context: ...d = "HuggingFaceTB/SmolLM3-3B"      @slow     def test_model_3b_logits(self):         input_ids = [1, 306, 4658, 278, 65...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `test_model_3b_long_prompt`

Occurrences: 1

Context: ...ash_attn     @pytest.mark.flash_attn_test     def test_model_3b_long_prompt(self):         EXPECTED_OUTPUT_TOKEN_IDS = [306, ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...rt CausalLMModelTest, CausalLMModelTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_utils import GenerationConfig from transformers.testing_utils import (     backend_empty_cache,     is_flaky,  ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `token_classification_class`

Occurrences: 1

Context: ..._class = SmolLM3ForSequenceClassification         token_classification_class = SmolLM3ForTokenClassification   @require_torch ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `torch`

Occurrences: 11

Context: ...er_or_equal   if is_torch_available():     import torch      from transformers import (         SmolLM3Fo...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...uire_flash_attn,     require_torch,     slow,     torch_device, ) from transformers.utils.import_utils import is...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...ch_device)         gc.collect()      @pytest.mark.torch_export_test     @slow     def test_export_static_cache(self):...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ion from parameterized import parameterized  from transformers import AutoTokenizer, BitsAndBytesConfig, SmolLM3...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `transformers.generation.configuration_utils`

Occurrences: 1

Context: ...tesConfig, SmolLM3Config, is_torch_available from transformers.generation.configuration_utils import GenerationConfig from transformers.testing...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 1

Context: ...est requires torch >= 2.4 to run.")          from transformers.integrations.executorch import (             TorchExportableModuleWithSta...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....configuration_utils import GenerationConfig from transformers.testing_utils import (     backend_empty_cache,     is_flaky,  ...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...require_torch,     slow,     torch_device, ) from transformers.utils.import_utils import is_torch_greater_or_equal   if is_torch_av...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...r the PyTorch SmolLM3 model."""  import gc import unittest  import pytest from packaging import version from...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...neration_config=GenerationConfig(                 use_cache=True,                 cache_implementation=cache_...

[View in documentation](test_modeling_smollm3.py_docs.md)

### `version`

Occurrences: 3

Context: ...ort unittest  import pytest from packaging import version from parameterized import parameterized  from tra...

[View in documentation](test_modeling_smollm3.py_docs.md)

