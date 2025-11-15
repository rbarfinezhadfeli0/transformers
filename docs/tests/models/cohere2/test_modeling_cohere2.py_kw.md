# Keywords: test_modeling_cohere2.py

**File**: `tests/models/cohere2/test_modeling_cohere2.py`
**Keywords extracted**: 91

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 7

Context: ...from pytest import mark  from transformers import AutoModelForCausalLM, AutoTokenizer, Cohere2Config, is_torch_available...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `AutoTokenizer`

Occurrences: 7

Context: ...k  from transformers import AutoModelForCausalLM, AutoTokenizer, Cohere2Config, is_torch_available, pipeline from...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `Cohere2IntegrationTest`

Occurrences: 1

Context: ...read_token @require_torch_large_accelerator class Cohere2IntegrationTest(unittest.TestCase):     input_text = ["Hello I am...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `Cohere2ModelTest`

Occurrences: 1

Context: ...class = Cohere2ForCausalLM   @require_torch class Cohere2ModelTest(CohereModelTest, unittest.TestCase):     all_mode...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `Cohere2ModelTester`

Occurrences: 2

Context: ...2ForCausalLM,         Cohere2Model,     )   class Cohere2ModelTester(CohereModelTester):     config_class = Cohere2Con...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `CohereModelTest`

Occurrences: 3

Context: ...from ...models.cohere.test_modeling_cohere import CohereModelTest, CohereModelTester from ...test_configuration_com...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `CohereModelTester`

Occurrences: 3

Context: ...here.test_modeling_cohere import CohereModelTest, CohereModelTester from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...elTester from ...test_configuration_common import ConfigTester   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ransformers.generation.configuration_utils import GenerationConfig from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `InductorError`

Occurrences: 1

Context: ...ason="`flex_attention` gives `torch._inductor.exc.InductorError: RuntimeError: No valid triton configs. OutOfMemo...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `OutOfMemoryError`

Occurrences: 1

Context: ...ctorError: RuntimeError: No valid triton configs. OutOfMemoryError: out of resource: triton_tem_fused_0 Required: 14...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Cohere2 model."""  import unittest  import pytest...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...ention` gives `torch._inductor.exc.InductorError: RuntimeError: No valid triton configs. OutOfMemoryError: out o...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... class Cohere2ModelTest(CohereModelTest, unittest.TestCase):     all_model_classes = (Cohere2Model, Cohere2F...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `TorchExportableModuleWithStaticCache`

Occurrences: 2

Context: ...mers.integrations.executorch import (             TorchExportableModuleWithStaticCache,             convert_and_export_with_cache,      ...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...odelTest(CohereModelTest, unittest.TestCase):     all_model_classes = (Cohere2Model, Cohere2ForCausalLM) if is_torch_...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `attn_implementation`

Occurrences: 13

Context: ...M.from_pretrained(model_id, dtype=torch.bfloat16, attn_implementation="eager").to(             torch_device         )  ...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `batch_decode`

Occurrences: 5

Context: ... do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tokens=False)          self....

[View in documentation](test_modeling_cohere2.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...tic"         attn_implementation = "sdpa"         batch_size = 1         model = AutoModelForCausalLM.from_pre...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `cache_config`

Occurrences: 1

Context: ...n,                 max_length=30,                 cache_config={                     "batch_size": batch_size,  ...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `cache_implementation`

Occurrences: 3

Context: ...es GPU OOM         dtype = torch.bfloat16         cache_implementation = "static"         attn_implementation = "sdpa"  ...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `config_class`

Occurrences: 2

Context: ... class Cohere2ModelTester(CohereModelTester):     config_class = Cohere2Config     if is_torch_available():     ...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...el_tester = Cohere2ModelTester(self)         self.config_tester = ConfigTester(self, config_class=Cohere2Config, ...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..._available, pipeline from transformers.generation.configuration_utils import GenerationConfig from transformers.testing...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `convert_and_export_with_cache`

Occurrences: 2

Context: ...TorchExportableModuleWithStaticCache,             convert_and_export_with_cache,         )          model_id = "CohereForAI/c4ai-...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ohereForAI/c4ai-command-r7b-12-2024",             device_map=device,             dtype=dtype,             attn...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...put = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_deco...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `ep_generated_ids`

Occurrences: 2

Context: ...am = convert_and_export_with_cache(model)         ep_generated_ids = TorchExportableModuleWithStaticCache.generate( ...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `ep_generated_text`

Occurrences: 2

Context: ..., max_new_tokens=max_new_tokens         )         ep_generated_text = tokenizer.batch_decode(ep_generated_ids, skip_s...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `exported_program`

Occurrences: 3

Context: ...hape[-1]          # Static Cache + export         exported_program = convert_and_export_with_cache(model)         ep...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...CTED_TEXTS[1])      @require_flash_attn     @mark.flash_attn_test     def test_model_flash_attn(self):         # Se...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `flex_attention`

Occurrences: 4

Context: ...el_id, dtype=torch.bfloat16, attn_implementation="flex_attention"         ).to(torch_device)         tokenizer = A...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `for_causal_lm_class`

Occurrences: 1

Context: ...ble():         model_class = Cohere2Model         for_causal_lm_class = Cohere2ForCausalLM   @require_torch class Coher...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...,         ]          model = AutoModelForCausalLM.from_pretrained(model_id, dtype=torch.bfloat16, attn_implementati...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      def test_model_bf16(self):         mod...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...ing=True)          self.assertEqual(output[0][0]["generated_text"], EXPECTED_TEXTS[0])         self.assertEqual(ou...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...n_implementation=attn_implementation,             generation_config=GenerationConfig(                 use_cache=True,...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...         )         EXPECTED_TEXT = EXPECTED_TEXTS.get_expectation()         # fmt: on          model = AutoModelFor...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ... = ConfigTester(self, config_class=Cohere2Config, hidden_size=37)   @slow @require_read_token @require_torch_la...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...device)         prompt_token_ids = prompt_tokens["input_ids"]         max_new_tokens = 30 - prompt_token_ids....

[View in documentation](test_modeling_cohere2.py_docs.md)

### `input_size`

Occurrences: 3

Context: ...ure prefill is larger than sliding window         input_size = inputs.input_ids.shape[-1]         self.assertT...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `input_text`

Occurrences: 7

Context: ...ss Cohere2IntegrationTest(unittest.TestCase):     input_text = ["Hello I am doing", "Hi today"]      def tearD...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...toModelForCausalLM, AutoTokenizer, Cohere2Config, is_torch_available, pipeline from transformers.generation.configurat...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `mark`

Occurrences: 3

Context: ...meterized import parameterized from pytest import mark  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...   "batch_size": batch_size,                     "max_cache_len": 30,                 },             ),         )...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...lementation=cache_implementation,                 max_length=30,                 cache_config={               ...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `max_new_tokens`

Occurrences: 8

Context: ...evice)          output = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokeni...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `model_class`

Occurrences: 1

Context: ...ohere2Config     if is_torch_available():         model_class = Cohere2Model         for_causal_lm_class = Cohe...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `model_id`

Occurrences: 17

Context: ...ect=True)      def test_model_bf16(self):         model_id = "CohereForAI/c4ai-command-r7b-12-2024"         ...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...tateful = True      def setUp(self):         self.model_tester = Cohere2ModelTester(self)         self.config_te...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `num_stages`

Occurrences: 1

Context: ...56 Hardware limit:101376 Reducing block sizes or `num_stages` may help.`"             )          if attn_imple...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `output_text`

Occurrences: 8

Context: ...puts, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tok...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...e2 model."""  import unittest  import pytest from packaging import version from parameterized import paramete...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...kenizer = AutoTokenizer.from_pretrained(model_id, pad_token="<PAD>", padding_side="right")         # Load mod...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...izer.from_pretrained(model_id, pad_token="<PAD>", padding_side="right")         # Load model         device = "c...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ... import pytest from packaging import version from parameterized import parameterized from pytest import mark  fro...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...2ForCausalLM) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": C...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `prompt_token_ids`

Occurrences: 4

Context: ...sors="pt", padding=True).to(model.device)         prompt_token_ids = prompt_tokens["input_ids"]         max_new_toke...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `prompt_tokens`

Occurrences: 2

Context: ...)          prompts = ["Hello I am doing"]         prompt_tokens = tokenizer(prompts, return_tensors="pt", padding...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...yTorch Cohere2 model."""  import unittest  import pytest from packaging import version from parameterized ...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...,     cleanup,     is_flash_attn_2_available,     require_flash_attn,     require_read_token,     require_torch,     r...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `require_read_token`

Occurrences: 3

Context: ...ash_attn_2_available,     require_flash_attn,     require_read_token,     require_torch,     require_torch_large_accel...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...  require_flash_attn,     require_read_token,     require_torch,     require_torch_large_accelerator,     slow,  ...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 2

Context: ...n,     require_read_token,     require_torch,     require_torch_large_accelerator,     slow,     torch_device, )  from ...models.co...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...l_id)         inputs = tokenizer(self.input_text, return_tensors="pt", padding=True).to(torch_device)          out...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...   else {}     )     _is_stateful = True      def setUp(self):         self.model_tester = Cohere2ModelTe...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...     output_text = tokenizer.batch_decode(output, skip_special_tokens=False)          self.assertEqual(output_text, EXP...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `sliding_window`

Occurrences: 3

Context: ...tensors="pt").to(torch_device)          # We use `sliding_window=1024` instead of the origin value `4096` in the c...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ..._text = ["Hello I am doing", "Hi today"]      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import CohereModelTest, CohereModelTester from ...test_configuration_common import ConfigTester   if is_torch_available():   ...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `test_export_static_cache`

Occurrences: 1

Context: ...EXTS)      @pytest.mark.torch_export_test     def test_export_static_cache(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `test_generation_beyond_sliding_window`

Occurrences: 1

Context: ...",), ("eager",)])     @require_read_token     def test_generation_beyond_sliding_window(self, attn_implementation: str):         """Test ...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `test_model_bf16`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_model_bf16(self):         model_id = "CohereForAI/c4ai-comma...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `test_model_flash_attn`

Occurrences: 1

Context: ...uire_flash_attn     @mark.flash_attn_test     def test_model_flash_attn(self):         # See https://github.com/huggingfa...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `test_model_fp16`

Occurrences: 1

Context: ...assertEqual(output_text, EXPECTED_TEXTS)      def test_model_fp16(self):         model_id = "CohereForAI/c4ai-comma...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `test_model_pipeline_bf16`

Occurrences: 1

Context: ....assertEqual(output_text, EXPECTED_TEXT)      def test_model_pipeline_bf16(self):         # See https://github.com/huggingfa...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `test_modeling_cohere`

Occurrences: 1

Context: ... slow,     torch_device, )  from ...models.cohere.test_modeling_cohere import CohereModelTest, CohereModelTester from .....

[View in documentation](test_modeling_cohere2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_utils import GenerationConfig from transformers.testing_utils import (     Expectations,     cleanup,     is_fl...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `torch`

Occurrences: 9

Context: ...onfigTester   if is_torch_available():     import torch      from transformers import (         Cohere2Fo...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...   require_torch_large_accelerator,     slow,     torch_device, )  from ...models.cohere.test_modeling_cohere im...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...al(output_text, EXPECTED_TEXTS)      @pytest.mark.torch_export_test     def test_export_static_cache(self):         i...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...mport parameterized from pytest import mark  from transformers import AutoModelForCausalLM, AutoTokenizer, Coher...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `transformers.generation.configuration_utils`

Occurrences: 1

Context: ... Cohere2Config, is_torch_available, pipeline from transformers.generation.configuration_utils import GenerationConfig from transformers.testing...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 1

Context: ...est requires torch >= 2.5 to run.")          from transformers.integrations.executorch import (             TorchExportableModuleWithSta...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....configuration_utils import GenerationConfig from transformers.testing_utils import (     Expectations,     cleanup,     is_fl...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...g suite for the PyTorch Cohere2 model."""  import unittest  import pytest from packaging import version from...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...neration_config=GenerationConfig(                 use_cache=True,                 cache_implementation=cache_...

[View in documentation](test_modeling_cohere2.py_docs.md)

### `version`

Occurrences: 3

Context: ...ort unittest  import pytest from packaging import version from parameterized import parameterized from pyte...

[View in documentation](test_modeling_cohere2.py_docs.md)

