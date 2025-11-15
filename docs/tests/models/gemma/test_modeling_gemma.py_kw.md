# Keywords: test_modeling_gemma.py

**File**: `tests/models/gemma/test_modeling_gemma.py`
**Keywords extracted**: 111

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 12

Context: ...ackaging import version  from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, is_torch_avai...

[View in documentation](test_modeling_gemma.py_docs.md)

### `AutoTokenizer`

Occurrences: 14

Context: ...n  from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, is_torch_available from tran...

[View in documentation](test_modeling_gemma.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 3

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, is_torch_available from transformers.generation....

[View in documentation](test_modeling_gemma.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `DeviceProperties`

Occurrences: 2

Context: ...nfig from transformers.testing_utils import (     DeviceProperties,     Expectations,     cleanup,     get_device_pr...

[View in documentation](test_modeling_gemma.py_docs.md)

### `GemmaIntegrationTest`

Occurrences: 1

Context: ...urn True   @slow @require_torch_accelerator class GemmaIntegrationTest(unittest.TestCase):     input_text = ["Hello I am...

[View in documentation](test_modeling_gemma.py_docs.md)

### `GemmaModel`

Occurrences: 2

Context: ...ormers import (         GemmaForCausalLM,         GemmaModel,     )   @require_torch class GemmaModelTester(Ca...

[View in documentation](test_modeling_gemma.py_docs.md)

### `GemmaModelTest`

Occurrences: 1

Context: ...e_model_class = GemmaModel   @require_torch class GemmaModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_gemma.py_docs.md)

### `GemmaModelTester`

Occurrences: 2

Context: ...         GemmaModel,     )   @require_torch class GemmaModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_gemma.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ransformers.generation.configuration_utils import GenerationConfig from transformers.testing_utils import (     Devi...

[View in documentation](test_modeling_gemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_gemma.py_docs.md)

### `LlamaIntegrationTest`

Occurrences: 2

Context: ...lect=True)      def tearDown(self):         # See LlamaIntegrationTest.tearDown(). Can be removed once LlamaIntegrationT...

[View in documentation](test_modeling_gemma.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Gemma model."""  import unittest  import pytest f...

[View in documentation](test_modeling_gemma.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... class GemmaModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = GemmaModelTester      ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `TorchExportableModuleForDecoderOnlyLM`

Occurrences: 2

Context: ... from transformers.integrations.executorch import TorchExportableModuleForDecoderOnlyLM          exportable_module = TorchExportableModul...

[View in documentation](test_modeling_gemma.py_docs.md)

### `TorchExportableModuleWithStaticCache`

Occurrences: 2

Context: ...mers.integrations.executorch import (             TorchExportableModuleWithStaticCache,         )          tokenizer = AutoTokenizer.fro...

[View in documentation](test_modeling_gemma.py_docs.md)

### `attn_implementation`

Occurrences: 5

Context: ...LM.from_pretrained(model_id, dtype=torch.float16, attn_implementation="eager")         model.to(torch_device)          ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = GemmaModel   @require_torch class GemmaModelTes...

[View in documentation](test_modeling_gemma.py_docs.md)

### `batch_decode`

Occurrences: 16

Context: ... do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tokens=True)          self.a...

[View in documentation](test_modeling_gemma.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...tic"         attn_implementation = "sdpa"         batch_size = 1         model = GemmaForCausalLM.from_pretrai...

[View in documentation](test_modeling_gemma.py_docs.md)

### `cache_config`

Occurrences: 1

Context: ...max_length=max_generation_length,                 cache_config={                     "batch_size": batch_size,  ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `cache_implementation`

Occurrences: 9

Context: ...to(torch_device)          model.generation_config.cache_implementation = "static"          tokenizer = AutoTokenizer.fro...

[View in documentation](test_modeling_gemma.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...ype=torch.long, device=model.device),             cache_position=torch.tensor([0], dtype=torch.long, device=model....

[View in documentation](test_modeling_gemma.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...celerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_gemma.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_gemma.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..., is_torch_available from transformers.generation.configuration_utils import GenerationConfig from transformers.testing...

[View in documentation](test_modeling_gemma.py_docs.md)

### `custom_generate`

Occurrences: 1

Context: ...,             trust_remote_code=True,             custom_generate="transformers-community/dola",         )         ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...mmaForCausalLM.from_pretrained("google/gemma-2b", device_map=torch_device, dtype=torch.float16)         inputs...

[View in documentation](test_modeling_gemma.py_docs.md)

### `device_properties`

Occurrences: 8

Context: ...ardware we get different logits / generations     device_properties: DeviceProperties = (None, None, None)      @clas...

[View in documentation](test_modeling_gemma.py_docs.md)

### `do_sample`

Occurrences: 15

Context: ...put = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_deco...

[View in documentation](test_modeling_gemma.py_docs.md)

### `dola_layers`

Occurrences: 2

Context: ...ma-2b"         # ground truth text generated with dola_layers="low", repetition_penalty=1.2         expectation...

[View in documentation](test_modeling_gemma.py_docs.md)

### `dynamic_text`

Occurrences: 2

Context: ...=NUM_TOKENS_TO_GENERATE, do_sample=False)         dynamic_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_gemma.py_docs.md)

### `eager_generated_ids`

Occurrences: 2

Context: ...shape[-1]          # Static Cache + eager         eager_generated_ids = model.generate(             **prompt_tokens, ma...

[View in documentation](test_modeling_gemma.py_docs.md)

### `eager_generated_text`

Occurrences: 2

Context: ...ementation=cache_implementation         )         eager_generated_text = tokenizer.batch_decode(eager_generated_ids, ski...

[View in documentation](test_modeling_gemma.py_docs.md)

### `ep_generated_ids`

Occurrences: 2

Context: ...rch.long, device=model.device),         )         ep_generated_ids = TorchExportableModuleWithStaticCache.generate( ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `ep_generated_text`

Occurrences: 2

Context: ..., max_new_tokens=max_new_tokens         )         ep_generated_text = tokenizer.batch_decode(ep_generated_ids, skip_s...

[View in documentation](test_modeling_gemma.py_docs.md)

### `expected_text`

Occurrences: 2

Context: ...            }         )         # fmt: on         expected_text = EXPECTED_TEXTS.get_expectation()          model...

[View in documentation](test_modeling_gemma.py_docs.md)

### `exportable_module`

Occurrences: 2

Context: ...rt TorchExportableModuleForDecoderOnlyLM          exportable_module = TorchExportableModuleForDecoderOnlyLM(model)   ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `exported_program`

Occurrences: 3

Context: ...chExportableModuleForDecoderOnlyLM(model)         exported_program = exportable_module.export(             input_ids...

[View in documentation](test_modeling_gemma.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_gemma.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...ash_attn     @require_read_token     @pytest.mark.flash_attn_test     def test_model_2b_flash_attn(self):         m...

[View in documentation](test_modeling_gemma.py_docs.md)

### `from_pretrained`

Occurrences: 26

Context: ...,         ]          model = AutoModelForCausalLM.from_pretrained(model_id, dtype=torch.float16).to(torch_device)  ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         # See Llam...

[View in documentation](test_modeling_gemma.py_docs.md)

### `generated_ids`

Occurrences: 6

Context: ...to(model.device)          # Dynamic Cache         generated_ids = model.generate(**inputs, max_new_tokens=NUM_TOK...

[View in documentation](test_modeling_gemma.py_docs.md)

### `generation_config`

Occurrences: 3

Context: ...pe=torch.float16).to(torch_device)          model.generation_config.cache_implementation = "static"          tokenize...

[View in documentation](test_modeling_gemma.py_docs.md)

### `get_device_properties`

Occurrences: 2

Context: ...iceProperties,     Expectations,     cleanup,     get_device_properties,     require_bitsandbytes,     require_flash_attn...

[View in documentation](test_modeling_gemma.py_docs.md)

### `get_expectation`

Occurrences: 6

Context: ... # fmt: on         expected_text = EXPECTED_TEXTS.get_expectation()          model = AutoModelForCausalLM.from_pret...

[View in documentation](test_modeling_gemma.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_gemma.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ... return_tensors="pt", padding=True)[             "input_ids"         ].shape[-1]          # Load model       ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `input_text`

Occurrences: 12

Context: ...lass GemmaIntegrationTest(unittest.TestCase):     input_text = ["Hello I am doing", "Hi today"]     # This var...

[View in documentation](test_modeling_gemma.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...-79c2-410d-8f51-e3495156cf9c/jobs/1012146     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...elForCausalLM, AutoTokenizer, BitsAndBytesConfig, is_torch_available from transformers.generation.configuration_utils ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...   "batch_size": batch_size,                     "max_cache_len": max_generation_length,                 },      ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `max_generation_length`

Occurrences: 4

Context: ...PLETION = expectations.get_expectation()          max_generation_length = tokenizer(EXPECTED_TEXT_COMPLETION, return_tens...

[View in documentation](test_modeling_gemma.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...lementation=cache_implementation,                 max_length=max_generation_length,                 cache_conf...

[View in documentation](test_modeling_gemma.py_docs.md)

### `max_new_tokens`

Occurrences: 19

Context: ...evice)          output = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokeni...

[View in documentation](test_modeling_gemma.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_gemma.py_docs.md)

### `model_id`

Occurrences: 33

Context: ...d_token     def test_model_2b_fp16(self):         model_id = "google/gemma-2b"         EXPECTED_TEXTS = [   ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = GemmaModelTester      # used in `test_torch_com...

[View in documentation](test_modeling_gemma.py_docs.md)

### `output_text`

Occurrences: 22

Context: ...puts, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tok...

[View in documentation](test_modeling_gemma.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...ma model."""  import unittest  import pytest from packaging import version  from transformers import AutoMode...

[View in documentation](test_modeling_gemma.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ... AutoTokenizer.from_pretrained("google/gemma-2b", pad_token="</s>", padding_side="right")         model = Gem...

[View in documentation](test_modeling_gemma.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...m_pretrained("google/gemma-2b", pad_token="</s>", padding_side="right")         model = GemmaForCausalLM.from_pr...

[View in documentation](test_modeling_gemma.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_gemma.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True   @slow @require_torc...

[View in documentation](test_modeling_gemma.py_docs.md)

### `prompt_token_ids`

Occurrences: 4

Context: ...sors="pt", padding=True).to(model.device)         prompt_token_ids = prompt_tokens["input_ids"]         max_new_toke...

[View in documentation](test_modeling_gemma.py_docs.md)

### `prompt_tokens`

Occurrences: 3

Context: ...)          prompts = ["Hello I am doing"]         prompt_tokens = tokenizer(prompts, return_tensors="pt", padding...

[View in documentation](test_modeling_gemma.py_docs.md)

### `pytest`

Occurrences: 4

Context: ... PyTorch Gemma model."""  import unittest  import pytest from packaging import version  from transformers ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `quantization_config`

Occurrences: 2

Context: ...orCausalLM.from_pretrained(             model_id, quantization_config=BitsAndBytesConfig(load_in_4bit=True)         )  ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `repetition_penalty`

Occurrences: 2

Context: ...ound truth text generated with dola_layers="low", repetition_penalty=1.2         expectations = Expectations(         ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `require_bitsandbytes`

Occurrences: 3

Context: ...ions,     cleanup,     get_device_properties,     require_bitsandbytes,     require_flash_attn,     require_read_token, ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ..._device_properties,     require_bitsandbytes,     require_flash_attn,     require_read_token,     require_torch,     r...

[View in documentation](test_modeling_gemma.py_docs.md)

### `require_read_token`

Occurrences: 13

Context: ...require_bitsandbytes,     require_flash_attn,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_gemma.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...  require_flash_attn,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_gemma.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...n,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_gemma.py_docs.md)

### `return_tensors`

Occurrences: 14

Context: ...l_id)         inputs = tokenizer(self.input_text, return_tensors="pt", padding=True).to(torch_device)          out...

[View in documentation](test_modeling_gemma.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ice_properties = get_device_properties()      def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_gemma.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...es = (None, None, None)      @classmethod     def setUpClass(cls):         cls.device_properties = get_device_...

[View in documentation](test_modeling_gemma.py_docs.md)

### `skip_special_tokens`

Occurrences: 16

Context: ...     output_text = tokenizer.batch_decode(output, skip_special_tokens=True)          self.assertEqual(output_text, EXPE...

[View in documentation](test_modeling_gemma.py_docs.md)

### `static_compiled_text`

Occurrences: 2

Context: ..., cache_implementation="static"         )         static_compiled_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_gemma.py_docs.md)

### `static_text`

Occurrences: 2

Context: ..., cache_implementation="static"         )         static_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_gemma.py_docs.md)

### `tearDown`

Occurrences: 3

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         # See LlamaIntegrationTest.tearDow...

[View in documentation](test_modeling_gemma.py_docs.md)

### `test_compile_static_cache`

Occurrences: 1

Context: ...orch_compile_test     @require_read_token     def test_compile_static_cache(self):         # `torch==2.2` will throw an error...

[View in documentation](test_modeling_gemma.py_docs.md)

### `test_export_static_cache`

Occurrences: 1

Context: ...rt_test     @slow     @require_read_token     def test_export_static_cache(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_gemma.py_docs.md)

### `test_model_2b_4bit`

Occurrences: 1

Context: ...uire_bitsandbytes     @require_read_token     def test_model_2b_4bit(self):         model_id = "google/gemma-2b"      ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `test_model_2b_bf16`

Occurrences: 1

Context: ... EXPECTED_TEXTS)      @require_read_token     def test_model_2b_bf16(self):         model_id = "google/gemma-2b"      ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `test_model_2b_bf16_dola`

Occurrences: 1

Context: ...TODO joao, manuel: remove this in v4.62.0     def test_model_2b_bf16_dola(self):         model_id = "google/gemma-2b"      ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `test_model_2b_eager`

Occurrences: 1

Context: ... EXPECTED_TEXTS)      @require_read_token     def test_model_2b_eager(self):         model_id = "google/gemma-2b"      ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `test_model_2b_flash_attn`

Occurrences: 1

Context: ...ad_token     @pytest.mark.flash_attn_test     def test_model_2b_flash_attn(self):         model_id = "google/gemma-2b"      ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `test_model_2b_fp16`

Occurrences: 1

Context: ...gc_collect=True)      @require_read_token     def test_model_2b_fp16(self):         model_id = "google/gemma-2b"      ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `test_model_7b_4bit`

Occurrences: 1

Context: ...uire_bitsandbytes     @require_read_token     def test_model_7b_4bit(self):         model_id = "google/gemma-7b"      ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `test_model_7b_bf16`

Occurrences: 1

Context: ... EXPECTED_TEXTS)      @require_read_token     def test_model_7b_bf16(self):         if self.device_properties[0] == "c...

[View in documentation](test_modeling_gemma.py_docs.md)

### `test_model_7b_fp16`

Occurrences: 1

Context: ... EXPECTED_TEXTS)      @require_read_token     def test_model_7b_fp16(self):         if self.device_properties[0] == "c...

[View in documentation](test_modeling_gemma.py_docs.md)

### `test_model_7b_fp16_static_cache`

Occurrences: 1

Context: ..., expected_text)      @require_read_token     def test_model_7b_fp16_static_cache(self):         if self.device_properties[0] == "c...

[View in documentation](test_modeling_gemma.py_docs.md)

### `test_model_7b_fp32`

Occurrences: 1

Context: ... our CI runners")     @require_read_token     def test_model_7b_fp32(self):         model_id = "google/gemma-7b"      ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ...l_tester_class = GemmaModelTester      # used in `test_torch_compile_for_training`     _torch_compile_train_cls = GemmaForCausalLM ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_utils import GenerationConfig from transformers.testing_utils import (     DeviceProperties,     Expectations, ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_gemma.py_docs.md)

### `torch`

Occurrences: 26

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         GemmaForC...

[View in documentation](test_modeling_gemma.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...w     @require_torch_accelerator     @pytest.mark.torch_compile_test     @require_read_token     def test_compile_stat...

[View in documentation](test_modeling_gemma.py_docs.md)

### `torch_device`

Occurrences: 25

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_gemma.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...MPLETION, static_compiled_text)      @pytest.mark.torch_export_test     @slow     @require_read_token     def test_ex...

[View in documentation](test_modeling_gemma.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...import pytest from packaging import version  from transformers import AutoModelForCausalLM, AutoTokenizer, BitsA...

[View in documentation](test_modeling_gemma.py_docs.md)

### `transformers.generation.configuration_utils`

Occurrences: 1

Context: ...izer, BitsAndBytesConfig, is_torch_available from transformers.generation.configuration_utils import GenerationConfig from transformers.testing...

[View in documentation](test_modeling_gemma.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 2

Context: ...est requires torch >= 2.3 to run.")          from transformers.integrations.executorch import (             TorchExportableModuleWithSta...

[View in documentation](test_modeling_gemma.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....configuration_utils import GenerationConfig from transformers.testing_utils import (     DeviceProperties,     Expectations, ...

[View in documentation](test_modeling_gemma.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...,             repetition_penalty=1.2,             trust_remote_code=True,             custom_generate="transformers-c...

[View in documentation](test_modeling_gemma.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ing suite for the PyTorch Gemma model."""  import unittest  import pytest from packaging import version  fro...

[View in documentation](test_modeling_gemma.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...neration_config=GenerationConfig(                 use_cache=True,                 cache_implementation=cache_...

[View in documentation](test_modeling_gemma.py_docs.md)

### `version`

Occurrences: 5

Context: ...ort unittest  import pytest from packaging import version  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_modeling_gemma.py_docs.md)

