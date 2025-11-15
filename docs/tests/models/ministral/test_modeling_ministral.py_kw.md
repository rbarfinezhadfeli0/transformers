# Keywords: test_modeling_ministral.py

**File**: `tests/models/ministral/test_modeling_ministral.py`
**Keywords extracted**: 88

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 4

Context: ...unittest  import pytest  from transformers import AutoTokenizer, BitsAndBytesConfig, GenerationConfig, is_torch_a...

[View in documentation](test_modeling_ministral.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...t pytest  from transformers import AutoTokenizer, BitsAndBytesConfig, GenerationConfig, is_torch_available from transf...

[View in documentation](test_modeling_ministral.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...ralModel,     )   from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   class MinistralModelTester...

[View in documentation](test_modeling_ministral.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...formers import AutoTokenizer, BitsAndBytesConfig, GenerationConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_ministral.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_ministral.py_docs.md)

### `HybridCache`

Occurrences: 1

Context: ...  },             ),         )          # Export + HybridCache         model.eval()         exportable_module = ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... from datasets import load_dataset         except ImportError:             self.skipTest("datasets not found") ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `MinistralIntegrationTest`

Occurrences: 1

Context: ...ot support right padding")   @require_torch class MinistralIntegrationTest(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `MinistralModel`

Occurrences: 2

Context: ...orCausalLM,         MinistralForCausalLM,         MinistralModel,     )   from ...causal_lm_tester import CausalLM...

[View in documentation](test_modeling_ministral.py_docs.md)

### `MinistralModelTest`

Occurrences: 1

Context: ...del_class = MinistralModel   @require_torch class MinistralModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_ministral.py_docs.md)

### `MinistralModelTester`

Occurrences: 2

Context: ...rt CausalLMModelTest, CausalLMModelTester   class MinistralModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_ministral.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Ministral model."""  import gc import logging imp...

[View in documentation](test_modeling_ministral.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ss MinistralModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = MinistralModelTester  ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `TorchExportableModuleForDecoderOnlyLM`

Occurrences: 3

Context: ... from transformers.integrations.executorch import TorchExportableModuleForDecoderOnlyLM          model_id = "Mistralai/Ministral-8B-Instr...

[View in documentation](test_modeling_ministral.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ... 3.0765, -0.6314, 1.8068]])         torch.testing.assert_close(out.mean(-1), EXPECTED_MEAN, rtol=1e-2, atol=1e-2...

[View in documentation](test_modeling_ministral.py_docs.md)

### `assistant_model`

Occurrences: 4

Context: ....tolist())          # Assisted generation         assistant_model = model         assistant_model.generation_config...

[View in documentation](test_modeling_ministral.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...o",             dtype=torch.bfloat16,             attn_implementation="flash_attention_2",         )         input_ids ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `backend_empty_cache`

Occurrences: 4

Context: ...able from transformers.testing_utils import (     backend_empty_cache,     cleanup,     require_bitsandbytes,     requi...

[View in documentation](test_modeling_ministral.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = MinistralModel   @require_torch class Ministral...

[View in documentation](test_modeling_ministral.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...              cache_config={                     "batch_size": 1,                     "max_cache_len": 50,    ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `cache_config`

Occurrences: 1

Context: ...   cache_implementation="static",                 cache_config={                     "batch_size": 1,           ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `cache_implementation`

Occurrences: 2

Context: ...(                 use_cache=True,                 cache_implementation="static",                 cache_config={         ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...ype=torch.long, device=model.device),             cache_position=torch.tensor([0], dtype=torch.long, device=model....

[View in documentation](test_modeling_ministral.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...CausalLM,         MinistralModel,     )   from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   c...

[View in documentation](test_modeling_ministral.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_ministral.py_docs.md)

### `datasets`

Occurrences: 2

Context: ...w_generation(self):         try:             from datasets import load_dataset         except ImportError:  ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `device_map`

Occurrences: 4

Context: ...retrained("mistralai/Ministral-8B-Instruct-2410", device_map="auto")         assert isinstance(model, Ministra...

[View in documentation](test_modeling_ministral.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...okens=max_new_tokens_to_generate,                 do_sample=False,  # Use greedy decoding to match the export...

[View in documentation](test_modeling_ministral.py_docs.md)

### `eager_generated_text`

Occurrences: 3

Context: ...e_implementation="static",             )          eager_generated_text = tokenizer.decode(eager_outputs[0], skip_special...

[View in documentation](test_modeling_ministral.py_docs.md)

### `eager_outputs`

Occurrences: 2

Context: ...s="pt")         with torch.no_grad():             eager_outputs = model.generate(                 **input_text,  ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...ut_ids = torch.tensor([input_ids]).to(model.model.embed_tokens.weight.device)         with torch.no_grad():     ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `export_generated_text`

Occurrences: 3

Context: ...= AutoTokenizer.from_pretrained(model_id)         export_generated_text = TorchExportableModuleForDecoderOnlyLM.generate(...

[View in documentation](test_modeling_ministral.py_docs.md)

### `exportable_module`

Occurrences: 2

Context: ...Export + HybridCache         model.eval()         exportable_module = TorchExportableModuleForDecoderOnlyLM(model)   ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `exported_program`

Occurrences: 3

Context: ...chExportableModuleForDecoderOnlyLM(model)         exported_program = exportable_module.export(             input_ids...

[View in documentation](test_modeling_ministral.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_ministral.py_docs.md)

### `flash_attn_test`

Occurrences: 3

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ..., 2834, 338]         model = AutoModelForCausalLM.from_pretrained("mistralai/Ministral-8B-Instruct-2410", device_ma...

[View in documentation](test_modeling_ministral.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @slow     def test_model_8b_logits(sel...

[View in documentation](test_modeling_ministral.py_docs.md)

### `generated_ids`

Occurrences: 6

Context: ...ice)          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=20, te...

[View in documentation](test_modeling_ministral.py_docs.md)

### `generation_config`

Occurrences: 3

Context: ...  assistant_model = model         assistant_model.generation_config.num_assistant_tokens = 2         assistant_model....

[View in documentation](test_modeling_ministral.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_ministral.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ...@slow     def test_model_8b_logits(self):         input_ids = [1, 306, 4658, 278, 6593, 310, 2834, 338]      ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `input_length`

Occurrences: 2

Context: ...pt, return_tensors="pt").to(model.device)         input_length = inputs.input_ids.shape[1]  # around 33k tokens ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...rated texts: '{export_generated_text}'")          input_text = tokenizer(prompt, return_tensors="pt")         ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...-79c2-410d-8f51-e3495156cf9c/jobs/1012146     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...oTokenizer, BitsAndBytesConfig, GenerationConfig, is_torch_available from transformers.testing_utils import (     back...

[View in documentation](test_modeling_ministral.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 2

Context: ...ng         from transformers.testing_utils import is_torch_greater_or_equal          if not is_torch_greater_or_equal("2.6.0"...

[View in documentation](test_modeling_ministral.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...f):         try:             from datasets import load_dataset         except ImportError:             self.skip...

[View in documentation](test_modeling_ministral.py_docs.md)

### `logging`

Occurrences: 4

Context: ...the PyTorch Ministral model."""  import gc import logging import unittest  import pytest  from transformers...

[View in documentation](test_modeling_ministral.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...            "batch_size": 1,                     "max_cache_len": 50,                 },             ),         )...

[View in documentation](test_modeling_ministral.py_docs.md)

### `max_new_tokens`

Occurrences: 6

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=20, temperature=0)         text = tokenizer.decod...

[View in documentation](test_modeling_ministral.py_docs.md)

### `max_new_tokens_to_generate`

Occurrences: 3

Context: ...    prompt = "My favourite condiment is "         max_new_tokens_to_generate = 20         # Generate text with the exported mo...

[View in documentation](test_modeling_ministral.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_ministral.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...rt TorchExportableModuleForDecoderOnlyLM          model_id = "Mistralai/Ministral-8B-Instruct-2410"         ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = MinistralModelTester      # TODO (ydshieh): Che...

[View in documentation](test_modeling_ministral.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...el.embed_tokens.weight.device)         with torch.no_grad():             out = model(input_ids).logits.floa...

[View in documentation](test_modeling_ministral.py_docs.md)

### `num_assistant_tokens`

Occurrences: 1

Context: ...= model         assistant_model.generation_config.num_assistant_tokens = 2         assistant_model.generation_config.num...

[View in documentation](test_modeling_ministral.py_docs.md)

### `num_assistant_tokens_schedule`

Occurrences: 1

Context: ...ens = 2         assistant_model.generation_config.num_assistant_tokens_schedule = "constant"         generated_ids = model.genera...

[View in documentation](test_modeling_ministral.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...uts, max_new_tokens=100, do_sample=False)         output_text = tokenizer.decode(outputs[0][input_length:], ski...

[View in documentation](test_modeling_ministral.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_ministral.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True      @require_flash_a...

[View in documentation](test_modeling_ministral.py_docs.md)

### `pytest`

Occurrences: 5

Context: ... import gc import logging import unittest  import pytest  from transformers import AutoTokenizer, BitsAndB...

[View in documentation](test_modeling_ministral.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...2410",             device_map="auto",             quantization_config=BitsAndBytesConfig(load_in_4bit=True),         ) ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `real_corpus`

Occurrences: 2

Context: ....select(range(550)) if x["text"].strip()]         real_corpus = "\n".join(chunks)         prompt = f"<s>[INST]{...

[View in documentation](test_modeling_ministral.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...mport (     backend_empty_cache,     cleanup,     require_bitsandbytes,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_ministral.py_docs.md)

### `require_flash_attn`

Occurrences: 4

Context: ...cache,     cleanup,     require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_gpu,     sl...

[View in documentation](test_modeling_ministral.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_ministral.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...s,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_ministral.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...to")         input_ids = tokenizer.encode(prompt, return_tensors="pt").to(model.model.embed_tokens.weight.device) ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_ministral.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...istralIntegrationTest(unittest.TestCase):     def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_ministral.py_docs.md)

### `test_export_text_with_hybrid_cache`

Occurrences: 1

Context: ...tral")     @pytest.mark.torch_export_test     def test_export_text_with_hybrid_cache(self):         # TODO: Exportability is not worki...

[View in documentation](test_modeling_ministral.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equivalence_right_padding(self):         self.skipTest(reason="Ministral fl...

[View in documentation](test_modeling_ministral.py_docs.md)

### `test_model_8b_generation`

Occurrences: 1

Context: ...h_device)         gc.collect()      @slow     def test_model_8b_generation(self):         EXPECTED_TEXT_COMPLETION = "My fav...

[View in documentation](test_modeling_ministral.py_docs.md)

### `test_model_8b_logits`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_model_8b_logits(self):         input_ids = [1, 306, 4658, 278, 65...

[View in documentation](test_modeling_ministral.py_docs.md)

### `test_model_8b_long_prompt`

Occurrences: 1

Context: ...ash_attn     @pytest.mark.flash_attn_test     def test_model_8b_long_prompt(self):         EXPECTED_OUTPUT_TOKEN_IDS = [36850...

[View in documentation](test_modeling_ministral.py_docs.md)

### `test_past_sliding_window_generation`

Occurrences: 1

Context: ...tn_test     @require_flash_attn     @slow     def test_past_sliding_window_generation(self):         try:             from datasets imp...

[View in documentation](test_modeling_ministral.py_docs.md)

### `testing_utils`

Occurrences: 2

Context: ...ationConfig, is_torch_available from transformers.testing_utils import (     backend_empty_cache,     cleanup,   ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_ministral.py_docs.md)

### `torch`

Occurrences: 15

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import (         AutoModel...

[View in documentation](test_modeling_ministral.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...quire_torch,     require_torch_gpu,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...ip("not working with Ministral")     @pytest.mark.torch_export_test     def test_export_text_with_hybrid_cache(self):...

[View in documentation](test_modeling_ministral.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...port logging import unittest  import pytest  from transformers import AutoTokenizer, BitsAndBytesConfig, Generat...

[View in documentation](test_modeling_ministral.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 1

Context: ...est requires torch >= 2.6 to run.")          from transformers.integrations.executorch import TorchExportableModuleForDecoderOnlyLM     ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `transformers.testing_utils`

Occurrences: 2

Context: ...Config, GenerationConfig, is_torch_available from transformers.testing_utils import (     backend_empty_cache,     cleanup,   ...

[View in documentation](test_modeling_ministral.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...istral model."""  import gc import logging import unittest  import pytest  from transformers import AutoToke...

[View in documentation](test_modeling_ministral.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...neration_config=GenerationConfig(                 use_cache=True,                 cache_implementation="stati...

[View in documentation](test_modeling_ministral.py_docs.md)

