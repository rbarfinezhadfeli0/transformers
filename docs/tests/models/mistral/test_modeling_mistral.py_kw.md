# Keywords: test_modeling_mistral.py

**File**: `tests/models/mistral/test_modeling_mistral.py`
**Keywords extracted**: 132

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 8

Context: ...ed import parameterized  from transformers import AutoTokenizer, BitsAndBytesConfig, DynamicCache, is_torch_avail...

[View in documentation](test_modeling_mistral.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 3

Context: ...eterized  from transformers import AutoTokenizer, BitsAndBytesConfig, DynamicCache, is_torch_available, set_seed from ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...stralModel,     ) from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   class MistralModelTester(C...

[View in documentation](test_modeling_mistral.py_docs.md)

### `DeviceProperties`

Occurrences: 2

Context: ...ayer from transformers.testing_utils import (     DeviceProperties,     Expectations,     backend_empty_cache,     c...

[View in documentation](test_modeling_mistral.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...formers import AutoTokenizer, BitsAndBytesConfig, DynamicCache, is_torch_available, set_seed from transformers.c...

[View in documentation](test_modeling_mistral.py_docs.md)

### `DynamicSlidingWindowLayer`

Occurrences: 2

Context: ...le, set_seed from transformers.cache_utils import DynamicSlidingWindowLayer from transformers.testing_utils import (     Devi...

[View in documentation](test_modeling_mistral.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 Mistral AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_mistral.py_docs.md)

### `InductorError`

Occurrences: 1

Context: ...ason="`flex_attention` gives `torch._inductor.exc.InductorError: RuntimeError: No valid triton configs. OutOfMemo...

[View in documentation](test_modeling_mistral.py_docs.md)

### `Mask4DTestHard`

Occurrences: 1

Context: ...dow - 1)   @slow @require_torch_accelerator class Mask4DTestHard(unittest.TestCase):     model_name = "mistralai/M...

[View in documentation](test_modeling_mistral.py_docs.md)

### `MistralIntegrationTest`

Occurrences: 1

Context: ...quire_torch_accelerator @require_read_token class MistralIntegrationTest(unittest.TestCase):     # This variable is used t...

[View in documentation](test_modeling_mistral.py_docs.md)

### `MistralModel`

Occurrences: 2

Context: ...mers import (         MistralForCausalLM,         MistralModel,     ) from ...causal_lm_tester import CausalLMMo...

[View in documentation](test_modeling_mistral.py_docs.md)

### `MistralModelTest`

Occurrences: 1

Context: ...model_class = MistralModel   @require_torch class MistralModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_mistral.py_docs.md)

### `MistralModelTester`

Occurrences: 2

Context: ...rt CausalLMModelTest, CausalLMModelTester   class MistralModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_mistral.py_docs.md)

### `OutOfMemoryError`

Occurrences: 1

Context: ...ctorError: RuntimeError: No valid triton configs. OutOfMemoryError: out of resource: triton_tem_fused_0 Required: 14...

[View in documentation](test_modeling_mistral.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Mistral model."""  import gc import unittest  imp...

[View in documentation](test_modeling_mistral.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...ention` gives `torch._inductor.exc.InductorError: RuntimeError: No valid triton configs. OutOfMemoryError: out o...

[View in documentation](test_modeling_mistral.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...lass MistralModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = MistralModelTester    ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...2.8118, -2.9325, -2.7694]])         torch.testing.assert_close(out.mean(-1), EXPECTED_MEAN, rtol=1e-2, atol=1e-2...

[View in documentation](test_modeling_mistral.py_docs.md)

### `assistant_model`

Occurrences: 8

Context: ....tolist())          # Assisted generation         assistant_model = model         assistant_model.generation_config...

[View in documentation](test_modeling_mistral.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...del.forward(             input_ids_shared_prefix, attention_mask=mask_shared_prefix, position_ids=position_ids_sha...

[View in documentation](test_modeling_mistral.py_docs.md)

### `attn_implementation`

Occurrences: 7

Context: ...itsAndBytesConfig(load_in_4bit=True),             attn_implementation="flash_attention_2",         )         input_ids ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `backend_empty_cache`

Occurrences: 3

Context: ...ort (     DeviceProperties,     Expectations,     backend_empty_cache,     cleanup,     get_device_properties,     requ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = MistralModel   @require_torch class MistralMode...

[View in documentation](test_modeling_mistral.py_docs.md)

### `batch_decode`

Occurrences: 6

Context: ...do_sample=False)         dynamic_text = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `batch_separate`

Occurrences: 2

Context: ...")  # same number of tokens in each item          batch_separate = [template.format(x) for x in items]  # 3 separa...

[View in documentation](test_modeling_mistral.py_docs.md)

### `batch_shared_prefix`

Occurrences: 2

Context: ...at(x) for x in items]  # 3 separate lines         batch_shared_prefix = template.format(" ".join(items))  # 1 line with...

[View in documentation](test_modeling_mistral.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...ure prefill is larger than sliding window         batch_size, input_size = inputs.input_ids.shape         self...

[View in documentation](test_modeling_mistral.py_docs.md)

### `cache_implementation`

Occurrences: 5

Context: ...w_tokens=NUM_TOKENS_TO_GENERATE, do_sample=False, cache_implementation="static"         )         static_text = tokenize...

[View in documentation](test_modeling_mistral.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...e, is_torch_available, set_seed from transformers.cache_utils import DynamicSlidingWindowLayer from transformer...

[View in documentation](test_modeling_mistral.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...lForCausalLM,         MistralModel,     ) from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   c...

[View in documentation](test_modeling_mistral.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_mistral.py_docs.md)

### `custom_generate`

Occurrences: 1

Context: ...,             trust_remote_code=True,             custom_generate="transformers-community/dola",         )         ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `decoded_shared_prefix`

Occurrences: 2

Context: ...x())[1], :         ]  # last three tokens         decoded_shared_prefix = [self.tokenizer.decode(t) for t in logits_share...

[View in documentation](test_modeling_mistral.py_docs.md)

### `device_map`

Occurrences: 8

Context: ...alLM.from_pretrained("mistralai/Mistral-7B-v0.1", device_map="auto", dtype=torch.float16)         input_ids = ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `device_properties`

Occurrences: 4

Context: ...ardware we get different logits / generations     device_properties: DeviceProperties = (None, None, None)      @clas...

[View in documentation](test_modeling_mistral.py_docs.md)

### `do_sample`

Occurrences: 6

Context: ...nerate(             input_ids, max_new_tokens=20, do_sample=True, temperature=0.3, assistant_model=model     ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `dola_layers`

Occurrences: 2

Context: ...self):         # ground truth text generated with dola_layers="low", repetition_penalty=1.2         EXPECTED_TE...

[View in documentation](test_modeling_mistral.py_docs.md)

### `dynamic_cache`

Occurrences: 3

Context: ...that the dynamic cache has hybrid layers!         dynamic_cache = out.past_key_values         self.assertTrue(isi...

[View in documentation](test_modeling_mistral.py_docs.md)

### `dynamic_text`

Occurrences: 2

Context: ...=NUM_TOKENS_TO_GENERATE, do_sample=False)         dynamic_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_mistral.py_docs.md)

### `embed_tokens`

Occurrences: 7

Context: ...ut_ids = torch.tensor([input_ids]).to(model.model.embed_tokens.weight.device)         with torch.no_grad():     ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...st=False)         tokenizer.pad_token = tokenizer.eos_token         model = MistralForCausalLM.from_pretraine...

[View in documentation](test_modeling_mistral.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...left")         tokenizer.pad_token_id = tokenizer.eos_token_id         inputs = tokenizer(input_text, padding=Tr...

[View in documentation](test_modeling_mistral.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...            }         )         # fmt: on         expected_slice = EXPECTED_SLICES.get_expectation()          torc...

[View in documentation](test_modeling_mistral.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_mistral.py_docs.md)

### `flash_attn_test`

Occurrences: 2

Context: ... @require_bitsandbytes     @slow     @pytest.mark.flash_attn_test     def test_model_7b_long_prompt(self):         ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...ized.expand([("flash_attention_2",), ("sdpa",), ("flex_attention",), ("eager",)])     @require_flash_attn     @slo...

[View in documentation](test_modeling_mistral.py_docs.md)

### `forward_function`

Occurrences: 3

Context: ...c_text)          # Static Cache + compile         forward_function = model.__call__         model.__call__ = torch.c...

[View in documentation](test_modeling_mistral.py_docs.md)

### `from_pretrained`

Occurrences: 16

Context: ...10, 2834, 338]         model = MistralForCausalLM.from_pretrained("mistralai/Mistral-7B-v0.1", device_map="auto", d...

[View in documentation](test_modeling_mistral.py_docs.md)

### `full_len`

Occurrences: 1

Context: ... the current sequence length (i.e. [..., seq_len, full_len])         input_1b = input_ids_shared_prefix[:, p...

[View in documentation](test_modeling_mistral.py_docs.md)

### `gc_collect`

Occurrences: 6

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_mistral.py_docs.md)

### `generated_ids`

Occurrences: 26

Context: ...ice)          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=20, te...

[View in documentation](test_modeling_mistral.py_docs.md)

### `generation_config`

Occurrences: 4

Context: ...  assistant_model = model         assistant_model.generation_config.num_assistant_tokens = 2         assistant_model....

[View in documentation](test_modeling_mistral.py_docs.md)

### `get_device_properties`

Occurrences: 2

Context: ...ations,     backend_empty_cache,     cleanup,     get_device_properties,     require_bitsandbytes,     require_flash_attn...

[View in documentation](test_modeling_mistral.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ... fmt: on         expected_slice = EXPECTED_SLICES.get_expectation()          torch.testing.assert_close(out[0, 0, :...

[View in documentation](test_modeling_mistral.py_docs.md)

### `get_test_data`

Occurrences: 3

Context: ...  cleanup(torch_device, gc_collect=True)      def get_test_data(self):         template = "my favorite {}"       ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_mistral.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ...@slow     def test_model_7b_logits(self):         input_ids = [1, 306, 4658, 278, 6593, 310, 2834, 338]      ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `input_ids_shared_prefix`

Occurrences: 7

Context: ..._tensors="pt").input_ids.to(torch_device)         input_ids_shared_prefix = self.tokenizer(batch_shared_prefix, return_tens...

[View in documentation](test_modeling_mistral.py_docs.md)

### `input_size`

Occurrences: 3

Context: ...is larger than sliding window         batch_size, input_size = inputs.input_ids.shape         self.assertTrue(...

[View in documentation](test_modeling_mistral.py_docs.md)

### `input_text`

Occurrences: 4

Context: ..., black, white, gray, silver",         ]          input_text = [             "This is a nice place. " * 682 + ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...-79c2-410d-8f51-e3495156cf9c/jobs/1012146     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ... AutoTokenizer, BitsAndBytesConfig, DynamicCache, is_torch_available, set_seed from transformers.cache_utils import Dy...

[View in documentation](test_modeling_mistral.py_docs.md)

### `logits_last`

Occurrences: 4

Context: ...ut_ids, position_ids=position_ids).logits         logits_last = logits[:, -1, :]  # last tokens in each batch l...

[View in documentation](test_modeling_mistral.py_docs.md)

### `logits_shared_prefix`

Occurrences: 2

Context: ... # single forward run with 4D custom mask         logits_shared_prefix = self.model.forward(             input_ids_share...

[View in documentation](test_modeling_mistral.py_docs.md)

### `logits_shared_prefix_last`

Occurrences: 2

Context: ...sition_ids_shared_prefix         ).logits         logits_shared_prefix_last = logits_shared_prefix[             0, torch.wher...

[View in documentation](test_modeling_mistral.py_docs.md)

### `mask_shared_prefix`

Occurrences: 10

Context: ...tensors="pt").input_ids.to(torch_device)          mask_shared_prefix = torch.tensor(             [                 [  ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `max_new_tokens`

Occurrences: 14

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=20, temperature=0)         text = tokenizer.decod...

[View in documentation](test_modeling_mistral.py_docs.md)

### `min_dtype`

Occurrences: 2

Context: ....to(device)          # inverting the mask         min_dtype = torch.finfo(self.model_dtype).min         mask_...

[View in documentation](test_modeling_mistral.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_mistral.py_docs.md)

### `model_dtype`

Occurrences: 7

Context: ... "mistralai/Mistral-7B-v0.1"     model = None     model_dtype = None      @classmethod     def setUpClass(cls):...

[View in documentation](test_modeling_mistral.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...r `num_stages` may help.`"             )          model_id = "mistralai/Mistral-7B-v0.1"         EXPECTED_CO...

[View in documentation](test_modeling_mistral.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...ator class Mask4DTestHard(unittest.TestCase):     model_name = "mistralai/Mistral-7B-v0.1"     model = None   ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = MistralModelTester      # TODO (ydshieh): Check...

[View in documentation](test_modeling_mistral.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...el.embed_tokens.weight.device)         with torch.no_grad():             out = model(input_ids).logits.floa...

[View in documentation](test_modeling_mistral.py_docs.md)

### `num_assistant_tokens`

Occurrences: 2

Context: ...= model         assistant_model.generation_config.num_assistant_tokens = 2         assistant_model.generation_config.num...

[View in documentation](test_modeling_mistral.py_docs.md)

### `num_assistant_tokens_schedule`

Occurrences: 2

Context: ...ens = 2         assistant_model.generation_config.num_assistant_tokens_schedule = "constant"         generated_ids = model.genera...

[View in documentation](test_modeling_mistral.py_docs.md)

### `num_stages`

Occurrences: 1

Context: ...56 Hardware limit:101376 Reducing block sizes or `num_stages` may help.`"             )          model_id = "m...

[View in documentation](test_modeling_mistral.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...="dynamic", return_dict_in_generate=True)         output_text = tokenizer.batch_decode(out.sequences[:batch_siz...

[View in documentation](test_modeling_mistral.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...""  import gc import unittest  import pytest from packaging import version from parameterized import paramete...

[View in documentation](test_modeling_mistral.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...stral-7B-v0.1", use_fast=False)         tokenizer.pad_token = tokenizer.eos_token         model = MistralForC...

[View in documentation](test_modeling_mistral.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ained(model_id, padding="left")         tokenizer.pad_token_id = tokenizer.eos_token_id         inputs = tokeniz...

[View in documentation](test_modeling_mistral.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ... import pytest from packaging import version from parameterized import parameterized  from transformers import Au...

[View in documentation](test_modeling_mistral.py_docs.md)

### `part_a`

Occurrences: 9

Context: ...    # 2 forward runs with custom 4D masks         part_a = 3  # split point          input_1a = input_ids_...

[View in documentation](test_modeling_mistral.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...he has hybrid layers!         dynamic_cache = out.past_key_values         self.assertTrue(isinstance(dynamic_cache,...

[View in documentation](test_modeling_mistral.py_docs.md)

### `past_key_values_a`

Occurrences: 2

Context: ...sk=mask_1a, position_ids=position_ids_1a)         past_key_values_a = outs_1a["past_key_values"]          # Case 1: w...

[View in documentation](test_modeling_mistral.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_mistral.py_docs.md)

### `position_ids`

Occurrences: 11

Context: ...          device=torch_device,         )          position_ids = torch.arange(input_ids.shape[1]).tile(input_ids...

[View in documentation](test_modeling_mistral.py_docs.md)

### `position_ids_shared_prefix`

Occurrences: 12

Context: ...custom positions ids based on custom mask         position_ids_shared_prefix = (mask_shared_prefix.sum(dim=-1) - 1).reshape(1,...

[View in documentation](test_modeling_mistral.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True   @require_torch_acce...

[View in documentation](test_modeling_mistral.py_docs.md)

### `pytest`

Occurrences: 4

Context: ...tral model."""  import gc import unittest  import pytest from packaging import version from parameterized ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `quantization_config`

Occurrences: 2

Context: ...       device_map={"": torch_device},             quantization_config=BitsAndBytesConfig(load_in_4bit=True),         ) ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `repetition_penalty`

Occurrences: 2

Context: ...ound truth text generated with dola_layers="low", repetition_penalty=1.2         EXPECTED_TEXT_COMPLETION = (         ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `require_bitsandbytes`

Occurrences: 3

Context: ...ache,     cleanup,     get_device_properties,     require_bitsandbytes,     require_flash_attn,     require_read_token, ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `require_flash_attn`

Occurrences: 3

Context: ..._device_properties,     require_bitsandbytes,     require_flash_attn,     require_read_token,     require_torch,     r...

[View in documentation](test_modeling_mistral.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...require_bitsandbytes,     require_flash_attn,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_mistral.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...  require_flash_attn,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_mistral.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...n,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_mistral.py_docs.md)

### `return_dict_in_generate`

Occurrences: 1

Context: ...ax_new_tokens=20, cache_implementation="dynamic", return_dict_in_generate=True)         output_text = tokenizer.batch_decod...

[View in documentation](test_modeling_mistral.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...   )         input_ids = tokenizer.encode(prompt, return_tensors="pt").to(model.model.embed_tokens.weight.device) ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...regarding the current sequence length (i.e. [..., seq_len, full_len])         input_1b = input_ids_shared_p...

[View in documentation](test_modeling_mistral.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...ice_properties = get_device_properties()      def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_mistral.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...es = (None, None, None)      @classmethod     def setUpClass(cls):         cls.device_properties = get_device_...

[View in documentation](test_modeling_mistral.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...AndBytesConfig, DynamicCache, is_torch_available, set_seed from transformers.cache_utils import DynamicSlidi...

[View in documentation](test_modeling_mistral.py_docs.md)

### `skip_special_tokens`

Occurrences: 9

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_mistral.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ..._GENERATE, do_sample=False, cache_implementation="sliding_window"         )         static_text = tokenizer.batch_...

[View in documentation](test_modeling_mistral.py_docs.md)

### `static_compiled_text`

Occurrences: 4

Context: ..., cache_implementation="static"         )         static_compiled_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_mistral.py_docs.md)

### `static_text`

Occurrences: 4

Context: ..., cache_implementation="static"         )         static_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_mistral.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_mistral.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...dtype).to(torch_device)      @classmethod     def tearDownClass(cls):         del cls.model_dtype         del cls...

[View in documentation](test_modeling_mistral.py_docs.md)

### `test_compile_static_cache`

Occurrences: 1

Context: ...@pytest.mark.torch_compile_test     @slow     def test_compile_static_cache(self):         # `torch==2.2` will throw an error...

[View in documentation](test_modeling_mistral.py_docs.md)

### `test_generation_beyond_sliding_window_dynamic`

Occurrences: 1

Context: ...er",)])     @require_flash_attn     @slow     def test_generation_beyond_sliding_window_dynamic(self, attn_implementation: str):         """Test ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `test_model_7b_dola_generation`

Occurrences: 1

Context: ... manuel: remove this in v4.62.0     @slow     def test_model_7b_dola_generation(self):         # ground truth text generated with...

[View in documentation](test_modeling_mistral.py_docs.md)

### `test_model_7b_generation`

Occurrences: 1

Context: ...e-4)      @slow     @require_bitsandbytes     def test_model_7b_generation(self):         EXPECTED_TEXT_COMPLETION = "My fav...

[View in documentation](test_modeling_mistral.py_docs.md)

### `test_model_7b_logits`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_model_7b_logits(self):         input_ids = [1, 306, 4658, 278, 65...

[View in documentation](test_modeling_mistral.py_docs.md)

### `test_model_7b_long_prompt`

Occurrences: 1

Context: ...   @slow     @pytest.mark.flash_attn_test     def test_model_7b_long_prompt(self):         EXPECTED_OUTPUT_TOKEN_IDS = [306, ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `test_model_7b_long_prompt_sdpa`

Occurrences: 1

Context: ...enerated_ids[0][-2:].tolist())      @slow     def test_model_7b_long_prompt_sdpa(self):         EXPECTED_OUTPUT_TOKEN_IDS = [306, ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `test_partial_stacked_causal_mask`

Occurrences: 1

Context: ...ertEqual(decoded, decoded_shared_prefix)      def test_partial_stacked_causal_mask(self):         # Same as the test above, but the ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `test_speculative_generation`

Occurrences: 1

Context: ...XPECTED_TEXT_COMPLETION, text)      @slow     def test_speculative_generation(self):         EXPECTED_TEXT_COMPLETION = "My fav...

[View in documentation](test_modeling_mistral.py_docs.md)

### `test_stacked_causal_mask`

Occurrences: 1

Context: ...hared_prefix, position_ids_shared_prefix      def test_stacked_causal_mask(self):         (             input_ids,          ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...mport DynamicSlidingWindowLayer from transformers.testing_utils import (     DeviceProperties,     Expectations, ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_mistral.py_docs.md)

### `torch`

Occurrences: 34

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import (         MistralFo...

[View in documentation](test_modeling_mistral.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...EXPECTED_TEXT_COMPLETION, text)      @pytest.mark.torch_compile_test     @slow     def test_compile_static_cache(self)...

[View in documentation](test_modeling_mistral.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ion from parameterized import parameterized  from transformers import AutoTokenizer, BitsAndBytesConfig, Dynamic...

[View in documentation](test_modeling_mistral.py_docs.md)

### `transformers.cache_utils`

Occurrences: 1

Context: ..., DynamicCache, is_torch_available, set_seed from transformers.cache_utils import DynamicSlidingWindowLayer from transformer...

[View in documentation](test_modeling_mistral.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...cache_utils import DynamicSlidingWindowLayer from transformers.testing_utils import (     DeviceProperties,     Expectations, ...

[View in documentation](test_modeling_mistral.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...,             repetition_penalty=1.2,             trust_remote_code=True,             custom_generate="transformers-c...

[View in documentation](test_modeling_mistral.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...r the PyTorch Mistral model."""  import gc import unittest  import pytest from packaging import version from...

[View in documentation](test_modeling_mistral.py_docs.md)

### `use_fast`

Occurrences: 6

Context: ...izer.from_pretrained("mistralai/Mistral-7B-v0.1", use_fast=False)         model = MistralForCausalLM.from_pr...

[View in documentation](test_modeling_mistral.py_docs.md)

### `version`

Occurrences: 3

Context: ...ort unittest  import pytest from packaging import version from parameterized import parameterized  from tra...

[View in documentation](test_modeling_mistral.py_docs.md)

