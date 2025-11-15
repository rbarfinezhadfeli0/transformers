# Keywords: test_modeling_qwen3.py

**File**: `tests/models/qwen3/test_modeling_qwen3.py`
**Keywords extracted**: 112

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 6

Context: ...ackaging import version  from transformers import AutoTokenizer, BitsAndBytesConfig, is_torch_available, set_seed...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ... version  from transformers import AutoTokenizer, BitsAndBytesConfig, is_torch_available, set_seed from transformers.g...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...wen3Model,     )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   class Qwen3ModelTester(Cau...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ransformers.generation.configuration_utils import GenerationConfig from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2024 The Qwen team, Alibaba Group and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `InductorError`

Occurrences: 1

Context: ...    # `flex_attention` gives `torch._inductor.exc.InductorError: RuntimeError: No valid triton configs. OutOfMemo...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `OutOfMemoryError`

Occurrences: 1

Context: ...ctorError: RuntimeError: No valid triton configs. OutOfMemoryError: out of resource: triton_tem_fused_0 Required: 14...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Qwen3 model."""  import unittest  import pytest f...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `Qwen3IntegrationTest`

Occurrences: 1

Context: ...    ):         return True   @require_torch class Qwen3IntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `Qwen3ModelTest`

Occurrences: 1

Context: ...e_model_class = Qwen3Model   @require_torch class Qwen3ModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `Qwen3ModelTester`

Occurrences: 2

Context: ...rt CausalLMModelTest, CausalLMModelTester   class Qwen3ModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...ention` gives `torch._inductor.exc.InductorError: RuntimeError: No valid triton configs. OutOfMemoryError: out o...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... class Qwen3ModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Qwen3ModelTester      ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `TorchExportableModuleForDecoderOnlyLM`

Occurrences: 2

Context: ... from transformers.integrations.executorch import TorchExportableModuleForDecoderOnlyLM          exportable_module = TorchExportableModul...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `TorchExportableModuleWithStaticCache`

Occurrences: 2

Context: ...mers.integrations.executorch import (             TorchExportableModuleWithStaticCache,         )          qwen_model = "Qwen/Qwen3-0.6B...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `aristocratic`

Occurrences: 1

Context: ...y. This change was associated with the shift from aristocratic to bureaucratic government. Second, it led to a m...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ..., 1.8357, 2.1290, 2.1814]])         torch.testing.assert_close(out.mean(-1), EXPECTED_MEAN, rtol=1e-4, atol=1e-4...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `assistant_model`

Occurrences: 11

Context: ....tolist())          # Assisted generation         assistant_model = model         assistant_model.generation_config...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `attn_implementation`

Occurrences: 5

Context: ...itsAndBytesConfig(load_in_4bit=True),             attn_implementation="flash_attention_2",         )         input_ids ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = Qwen3Model   @require_torch class Qwen3ModelTes...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s         )         ep_generated_text = tokenizer.batch_decode(ep_generated_ids, skip_special_tokens=True)      ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...tic"         attn_implementation = "sdpa"         batch_size = 1          # Load model         model = Qwen3Fo...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `cache_config`

Occurrences: 1

Context: ...max_length=max_generation_length,                 cache_config={                     "batch_size": batch_size,  ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `cache_implementation`

Occurrences: 3

Context: ...es GPU OOM         dtype = torch.bfloat16         cache_implementation = "static"         attn_implementation = "sdpa"  ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...ype=torch.long, device=model.device),             cache_position=torch.tensor([0], dtype=torch.long, device=model....

[View in documentation](test_modeling_qwen3.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...n3ForCausalLM,         Qwen3Model,     )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   c...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `chariots`

Occurrences: 5

Context: ...f the Warring States period there is a shift from chariots to massed infantry, possibly associated with the ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..._available, set_seed from transformers.generation.configuration_utils import GenerationConfig from transformers.testing...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `cuda_expectation`

Occurrences: 3

Context: ...hub.com/pytorch/pytorch/issues/150994             cuda_expectation = ["My favourite condiment is 100% plain, unflavo...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `device_map`

Occurrences: 7

Context: ...rCausalLM.from_pretrained("Qwen/Qwen3-0.6B-Base", device_map="auto")         input_ids = torch.tensor([input_i...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...nerate(             input_ids, max_new_tokens=20, do_sample=True, temperature=0.3, assistant_model=assistant_...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `embed_tokens`

Occurrences: 6

Context: ...ut_ids = torch.tensor([input_ids]).to(model.model.embed_tokens.weight.device)         with torch.no_grad():     ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `ep_generated_ids`

Occurrences: 2

Context: ...ce),             strict=strict,         )         ep_generated_ids = TorchExportableModuleWithStaticCache.generate( ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `ep_generated_text`

Occurrences: 2

Context: ..., max_new_tokens=max_new_tokens         )         ep_generated_text = tokenizer.batch_decode(ep_generated_ids, skip_s...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `expected_text_completions`

Occurrences: 2

Context: ... unflavoured, and unadulterated. It is"]          expected_text_completions = Expectations(             {                 ("x...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `exportable_module`

Occurrences: 2

Context: ...rt TorchExportableModuleForDecoderOnlyLM          exportable_module = TorchExportableModuleForDecoderOnlyLM(model)   ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `exported_program`

Occurrences: 3

Context: ...chExportableModuleForDecoderOnlyLM(model)         exported_program = exportable_module.export(             input_ids...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `flash_attn_test`

Occurrences: 2

Context: ...   @slow     @require_flash_attn     @pytest.mark.flash_attn_test     def test_model_600m_long_prompt(self):       ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `flex_attention`

Occurrences: 2

Context: ..._generated_ids, rtol=1e-4, atol=1e-4)          # `flex_attention` gives `torch._inductor.exc.InductorError: Runtim...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `from_pretrained`

Occurrences: 13

Context: ... 310, 2834, 338]         model = Qwen3ForCausalLM.from_pretrained("Qwen/Qwen3-0.6B-Base", device_map="auto")       ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `gc_collect`

Occurrences: 3

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `generated_ids`

Occurrences: 20

Context: ...ice)          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=20, te...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `generation_config`

Occurrences: 5

Context: ...  assistant_model = model         assistant_model.generation_config.num_assistant_tokens = 2         assistant_model....

[View in documentation](test_modeling_qwen3.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...ECTED_TEXT_COMPLETION = EXPECTED_TEXT_COMPLETIONS.get_expectation()          prompt = "My favourite condiment is " ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `hundreds`

Occurrences: 2

Context: ...ch state's ruler wanted independence. This caused hundreds of wars between 535 and 286 BC. The victorious st...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ...low     def test_model_600m_logits(self):         input_ids = [1, 306, 4658, 278, 6593, 310, 2834, 338]      ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...-79c2-410d-8f51-e3495156cf9c/jobs/1012146     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...formers import AutoTokenizer, BitsAndBytesConfig, is_torch_available, set_seed from transformers.generation.configurat...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `many`

Occurrences: 7

Context: ...d to a few states gaining power at the expense of many others, the latter no longer able to depend on ce...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...   "batch_size": batch_size,                     "max_cache_len": max_generation_length,                 },      ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `max_generation_length`

Occurrences: 4

Context: ...ected_text_completions.get_expectation()          max_generation_length = tokenizer(EXPECTED_TEXT_COMPLETION, return_tens...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...lementation=cache_implementation,                 max_length=max_generation_length,                 cache_conf...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `max_new_tokens`

Occurrences: 14

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=20, temperature=0)         text = tokenizer.decod...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `max_window_layers`

Occurrences: 1

Context: ...d(             model_id, use_sliding_window=True, max_window_layers=28, sliding_window=2048, dtype=torch.float16     ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `model_id`

Occurrences: 3

Context: ..._test     def test_600m_generation(self):         model_id = "Qwen/Qwen3-0.6B-Base"         tokenizer = Auto...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Qwen3ModelTester      # TODO (ydshieh): Check t...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `new_generated_ids`

Occurrences: 6

Context: ...del.config._attn_implementation = "eager"         new_generated_ids = model.generate(input_ids, max_new_tokens=50)[:,...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...el.embed_tokens.weight.device)         with torch.no_grad():             out = model(input_ids).logits.floa...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `num_assistant_tokens`

Occurrences: 2

Context: ...= model         assistant_model.generation_config.num_assistant_tokens = 2         assistant_model.generation_config.num...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `num_assistant_tokens_schedule`

Occurrences: 2

Context: ...ens = 2         assistant_model.generation_config.num_assistant_tokens_schedule = "constant"         generated_ids = model.genera...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `num_stages`

Occurrences: 1

Context: ...56 Hardware limit:101376 Reducing block sizes or `num_stages` may help.`         # Impossible to test it with ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `other`

Occurrences: 27

Context: ...quest that saw the state of Qin annex each of the other contender states by 221 BC and found the Qin dyna...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...n3 model."""  import unittest  import pytest from packaging import version  from transformers import AutoToke...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...nizer = AutoTokenizer.from_pretrained(qwen_model, pad_token="</s>", padding_side="right")         if version....

[View in documentation](test_modeling_qwen3.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...zer.from_pretrained(qwen_model, pad_token="</s>", padding_side="right")         if version.parse(torch.__version...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True   @require_torch clas...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `prompt_token_ids`

Occurrences: 4

Context: ...sors="pt", padding=True).to(model.device)         prompt_token_ids = prompt_tokens["input_ids"]         max_new_toke...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `prompt_tokens`

Occurrences: 2

Context: ...  prompt = ["My favourite condiment is "]         prompt_tokens = tokenizer(prompt, return_tensors="pt", padding=...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `pytest`

Occurrences: 4

Context: ... PyTorch Qwen3 model."""  import unittest  import pytest from packaging import version  from transformers ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...Base",             device_map="auto",             quantization_config=BitsAndBytesConfig(load_in_4bit=True),           ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `qwen_model`

Occurrences: 3

Context: ...portableModuleWithStaticCache,         )          qwen_model = "Qwen/Qwen3-0.6B-Base"          tokenizer = Aut...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     require_bitsandbytes,     require_flash_attn,     require_torch,     s...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `require_flash_attn`

Occurrences: 3

Context: ...tions,     cleanup,     require_bitsandbytes,     require_flash_attn,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...require_bitsandbytes,     require_flash_attn,     require_torch,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...to")         input_ids = tokenizer.encode(prompt, return_tensors="pt").to(model.model.embed_tokens.weight.device) ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `setUp`

Occurrences: 1

Context: ... Qwen3IntegrationTest(unittest.TestCase):     def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...okenizer, BitsAndBytesConfig, is_torch_available, set_seed from transformers.generation.configuration_utils ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `similar`

Occurrences: 1

Context: ... inadequate, they are much larger than those from similar societies, soldiers were paid by the number of en...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...d, use_sliding_window=True, max_window_layers=28, sliding_window=2048, dtype=torch.float16         ).to(torch_devi...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `tens`

Occurrences: 1

Context: ... large forces. The size of the armies ranged from tens of thousands to several hundred thousand men. Iro...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `test_600m_generation`

Occurrences: 1

Context: ...   @slow     @pytest.mark.flash_attn_test     def test_600m_generation(self):         model_id = "Qwen/Qwen3-0.6B-Base" ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `test_export_static_cache`

Occurrences: 1

Context: ... @pytest.mark.torch_export_test     @slow     def test_export_static_cache(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `test_model_600m_generation`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-4, atol=1e-4)      @slow     def test_model_600m_generation(self):         EXPECTED_TEXT_COMPLETION = """My f...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `test_model_600m_logits`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_model_600m_logits(self):         input_ids = [1, 306, 4658, 278, 65...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `test_model_600m_long_prompt`

Occurrences: 1

Context: ...ash_attn     @pytest.mark.flash_attn_test     def test_model_600m_long_prompt(self):         EXPECTED_OUTPUT_TOKEN_IDS = [198, ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `test_model_600m_long_prompt_sdpa`

Occurrences: 1

Context: ...enerated_ids[0][-2:].tolist())      @slow     def test_model_600m_long_prompt_sdpa(self):         EXPECTED_OUTPUT_TOKEN_IDS = [198, ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `test_speculative_generation`

Occurrences: 1

Context: ...XPECTED_TEXT_COMPLETION, text)      @slow     def test_speculative_generation(self):         EXPECTED_TEXT_COMPLETIONS = Expect...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...n_utils import GenerationConfig from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `this`

Occurrences: 23

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `torch`

Occurrences: 27

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import (         Qwen3ForC...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...uire_flash_attn,     require_torch,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...EXPECTED_TEXT_COMPLETION, text)      @pytest.mark.torch_export_test     @slow     def test_export_static_cache(self):...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...import pytest from packaging import version  from transformers import AutoTokenizer, BitsAndBytesConfig, is_torc...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `transformers.generation.configuration_utils`

Occurrences: 1

Context: ...AndBytesConfig, is_torch_available, set_seed from transformers.generation.configuration_utils import GenerationConfig from transformers.testing...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 2

Context: ...est requires torch >= 2.4 to run.")          from transformers.integrations.executorch import (             TorchExportableModuleWithSta...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....configuration_utils import GenerationConfig from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ing suite for the PyTorch Qwen3 model."""  import unittest  import pytest from packaging import version  fro...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...neration_config=GenerationConfig(                 use_cache=True,                 cache_implementation=cache_...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `use_fast`

Occurrences: 3

Context: ...Tokenizer.from_pretrained("Qwen/Qwen3-0.6B-Base", use_fast=False)         model = Qwen3ForCausalLM.from_pret...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `use_sliding_window`

Occurrences: 1

Context: ...orCausalLM.from_pretrained(             model_id, use_sliding_window=True, max_window_layers=28, sliding_window=2048, ...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `version`

Occurrences: 5

Context: ...ort unittest  import pytest from packaging import version  from transformers import AutoTokenizer, BitsAndB...

[View in documentation](test_modeling_qwen3.py_docs.md)

### `what`

Occurrences: 5

Context: ...ders of Zhao and Han fell into disagreement about what to do with Wei, and both armies abruptly retreate...

[View in documentation](test_modeling_qwen3.py_docs.md)

