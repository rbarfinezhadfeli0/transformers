# Keywords: test_modeling_phi3.py

**File**: `tests/models/phi3/test_modeling_phi3.py`
**Keywords extracted**: 92

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...ransformers.models.auto.configuration_auto import AutoConfig from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_phi3.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 2

Context: ...= 2.4 to run.")          from transformers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig         from tra...

[View in documentation](test_modeling_phi3.py_docs.md)

### `AutoTokenizer`

Occurrences: 8

Context: ...ort torch      from transformers import (         AutoTokenizer,         Phi3ForCausalLM,         Phi3Model,     ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ..._ids: torch.LongTensor = None,         ) -> torch.FloatTensor:             return self.model.forward(          ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig         from transformers.integrations.executorch...

[View in documentation](test_modeling_phi3.py_docs.md)

### `Gothic`

Occurrences: 3

Context: ...characterized by its diverse styles, ranging from Gothic and Romanesque to Art Nouveau and Art Deco. The c...

[View in documentation](test_modeling_phi3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_phi3.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...d(             self,             input_ids: torch.LongTensor = None,         ) -> torch.FloatTensor:          ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `Phi3IntegrationTest`

Occurrences: 1

Context: ...ss = Phi3ModelTester   @slow @require_torch class Phi3IntegrationTest(unittest.TestCase):     def test_model_phi3_mini_...

[View in documentation](test_modeling_phi3.py_docs.md)

### `Phi3MiniWithStaticCache`

Occurrences: 4

Context: ...,     )      end_of_text_token = 32000      class Phi3MiniWithStaticCache(torch.nn.Module):         def __init__(self, mode...

[View in documentation](test_modeling_phi3.py_docs.md)

### `Phi3ModelTest`

Occurrences: 1

Context: ...se_model_class = Phi3Model   @require_torch class Phi3ModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_phi3.py_docs.md)

### `Phi3ModelTester`

Occurrences: 2

Context: ...oken)              return response_tokens   class Phi3ModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_phi3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ions under the License.  """Testing suite for the PyTorch Phi-3 model."""  import unittest  import pytest  ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `StaticCache`

Occurrences: 2

Context: ...unittest  import pytest  from transformers import StaticCache, is_torch_available from transformers.models.auto...

[View in documentation](test_modeling_phi3.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...h class Phi3ModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Phi3ModelTester   @slo...

[View in documentation](test_modeling_phi3.py_docs.md)

### `TorchExportableModuleForDecoderOnlyLM`

Occurrences: 2

Context: ... from transformers.integrations.executorch import TorchExportableModuleForDecoderOnlyLM          exportable_module = TorchExportableModul...

[View in documentation](test_modeling_phi3.py_docs.md)

### `TorchExportableModuleWithStaticCache`

Occurrences: 2

Context: ...mers.integrations.executorch import (             TorchExportableModuleWithStaticCache,         )          model_id = "microsoft/Phi-4-m...

[View in documentation](test_modeling_phi3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...MiniWithStaticCache(torch.nn.Module):         def __init__(self, model: Phi3ForCausalLM, batch_size: int, ma...

[View in documentation](test_modeling_phi3.py_docs.md)

### `add_generation_prompt`

Occurrences: 4

Context: ... inputs = tokenizer.apply_chat_template(messages, add_generation_prompt=True, return_tensors="pt")          outputs = mod...

[View in documentation](test_modeling_phi3.py_docs.md)

### `ancient`

Occurrences: 3

Context: ... hazy effect.              2. Venus de Milo: This ancient Greek statue, believed to have been created aroun...

[View in documentation](test_modeling_phi3.py_docs.md)

### `apply_chat_template`

Occurrences: 4

Context: ...onfruits?"},         ]         inputs = tokenizer.apply_chat_template(messages, add_generation_prompt=True, return_tens...

[View in documentation](test_modeling_phi3.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...torch_device)  # fmt: skip          torch.testing.assert_close(EXPECTED_OUTPUT, output[0, :2, :30], rtol=1e-4, a...

[View in documentation](test_modeling_phi3.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...6         cache_implementation = "static"         attn_implementation = "sdpa"         batch_size = 1         model = A...

[View in documentation](test_modeling_phi3.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = Phi3Model   @require_torch class Phi3ModelTest(...

[View in documentation](test_modeling_phi3.py_docs.md)

### `batch_decode`

Occurrences: 6

Context: ...ax_new_tokens=32)         output_text = tokenizer.batch_decode(outputs)          EXPECTED_OUTPUT = [            ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...       def __init__(self, model: Phi3ForCausalLM, batch_size: int, max_seq_len: int):             super().__in...

[View in documentation](test_modeling_phi3.py_docs.md)

### `cache_config`

Occurrences: 1

Context: ...max_length=max_generation_length,                 cache_config={                     "batch_size": batch_size,  ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `cache_implementation`

Occurrences: 3

Context: ...es GPU OOM         dtype = torch.bfloat16         cache_implementation = "static"         attn_implementation = "sdpa"  ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...ype=torch.long, device=model.device),             cache_position=torch.tensor([0], dtype=torch.long, device=model....

[View in documentation](test_modeling_phi3.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_phi3.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ... is_torch_available from transformers.models.auto.configuration_auto import AutoConfig from transformers.testing_utils...

[View in documentation](test_modeling_phi3.py_docs.md)

### `current_token`

Occurrences: 6

Context: ...(prompt_tokens[0][input_pos].item())              current_token = torch.argmax(result[:, -1, :], dim=-1).item()  ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...(             "microsoft/Phi-3-mini-4k-instruct", device_map=torch_device, dtype=torch.bfloat16         )     ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `end_of_text_token`

Occurrences: 2

Context: ...   Phi3ForCausalLM,         Phi3Model,     )      end_of_text_token = 32000      class Phi3MiniWithStaticCache(torch....

[View in documentation](test_modeling_phi3.py_docs.md)

### `ep_generated_ids`

Occurrences: 2

Context: ...rch.long, device=model.device),         )         ep_generated_ids = TorchExportableModuleWithStaticCache.generate( ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `ep_generated_text`

Occurrences: 2

Context: ..., max_new_tokens=max_new_tokens         )         ep_generated_text = tokenizer.batch_decode(ep_generated_ids, skip_s...

[View in documentation](test_modeling_phi3.py_docs.md)

### `expected_text_completions`

Occurrences: 2

Context: ... pad_token="</s>", padding_side="right")          expected_text_completions = Expectations(             {                 ("x...

[View in documentation](test_modeling_phi3.py_docs.md)

### `exportable_module`

Occurrences: 2

Context: ...rt TorchExportableModuleForDecoderOnlyLM          exportable_module = TorchExportableModuleForDecoderOnlyLM(model)   ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `exported_program`

Occurrences: 3

Context: ...chExportableModuleForDecoderOnlyLM(model)         exported_program = exportable_module.export(             input_ids...

[View in documentation](test_modeling_phi3.py_docs.md)

### `forward`

Occurrences: 4

Context: ...l.config, max_cache_len=max_seq_len)          def forward(             self,             input_ids: torch.L...

[View in documentation](test_modeling_phi3.py_docs.md)

### `from_pretrained`

Occurrences: 15

Context: ...     )         }          model = Phi3ForCausalLM.from_pretrained("microsoft/phi-3-mini-4k-instruct").to(torch_devi...

[View in documentation](test_modeling_phi3.py_docs.md)

### `generate`

Occurrences: 7

Context: ...      ).logits          @staticmethod         def generate(model: Phi3ForCausalLM, prompt_tokens: torch.Long...

[View in documentation](test_modeling_phi3.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...n_implementation=attn_implementation,             generation_config=GenerationConfig(                 use_cache=True,...

[View in documentation](test_modeling_phi3.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...ECTED_TEXT_COMPLETION = expected_text_completions.get_expectation()         max_generation_length = tokenizer(EXPEC...

[View in documentation](test_modeling_phi3.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...       def forward(             self,             input_ids: torch.LongTensor = None,         ) -> torch.Floa...

[View in documentation](test_modeling_phi3.py_docs.md)

### `input_pos`

Occurrences: 4

Context: ...            response_tokens = []              for input_pos in range(prompt_tokens.shape[-1]):               ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...ined("microsoft/Phi-3-mini-4k-instruct")          input_text = """             <|user|>             Tell me ab...

[View in documentation](test_modeling_phi3.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ort pytest  from transformers import StaticCache, is_torch_available from transformers.models.auto.configuration_auto ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `is_torch_greater_or_equal_than_2_4`

Occurrences: 2

Context: ...):         from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4          if not is_torch_greater_or_equal_than_2_...

[View in documentation](test_modeling_phi3.py_docs.md)

### `max_cache_len`

Occurrences: 2

Context: ...    self.cache = StaticCache(config=model.config, max_cache_len=max_seq_len)          def forward(             se...

[View in documentation](test_modeling_phi3.py_docs.md)

### `max_generation_length`

Occurrences: 4

Context: ...pected_text_completions.get_expectation()         max_generation_length = tokenizer(EXPECTED_TEXT_COMPLETION, return_tens...

[View in documentation](test_modeling_phi3.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...lementation=cache_implementation,                 max_length=max_generation_length,                 cache_conf...

[View in documentation](test_modeling_phi3.py_docs.md)

### `max_new_tokens`

Occurrences: 7

Context: ...s="pt")          outputs = model.generate(inputs, max_new_tokens=32)         output_text = tokenizer.batch_decode(...

[View in documentation](test_modeling_phi3.py_docs.md)

### `max_seq_len`

Occurrences: 5

Context: ...__(self, model: Phi3ForCausalLM, batch_size: int, max_seq_len: int):             super().__init__()            ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `model_id`

Occurrences: 4

Context: ...portableModuleWithStaticCache,         )          model_id = "microsoft/Phi-4-mini-instruct"          tokeni...

[View in documentation](test_modeling_phi3.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Phi3ModelTester   @slow @require_torch class Ph...

[View in documentation](test_modeling_phi3.py_docs.md)

### `output_text`

Occurrences: 10

Context: ...model.generate(inputs, max_new_tokens=32)         output_text = tokenizer.batch_decode(outputs)          EXPECT...

[View in documentation](test_modeling_phi3.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...kenizer = AutoTokenizer.from_pretrained(model_id, pad_token="</s>", padding_side="right")          expected_t...

[View in documentation](test_modeling_phi3.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...nizer.from_pretrained(model_id, pad_token="</s>", padding_side="right")          expected_text_completions = Exp...

[View in documentation](test_modeling_phi3.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...                return_dict=True,                 past_key_values=self.cache,             ).logits          @static...

[View in documentation](test_modeling_phi3.py_docs.md)

### `prompt_token_ids`

Occurrences: 4

Context: ...sors="pt", padding=True).to(model.device)         prompt_token_ids = prompt_tokens["input_ids"]         max_new_toke...

[View in documentation](test_modeling_phi3.py_docs.md)

### `prompt_tokens`

Occurrences: 7

Context: ...thod         def generate(model: Phi3ForCausalLM, prompt_tokens: torch.LongTensor, max_seq_len: int) -> list[int]...

[View in documentation](test_modeling_phi3.py_docs.md)

### `pytest`

Occurrences: 2

Context: ... PyTorch Phi-3 model."""  import unittest  import pytest  from transformers import StaticCache, is_torch_a...

[View in documentation](test_modeling_phi3.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...ort_static_cache(self):         from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4        ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...mers.testing_utils import (     Expectations,     require_torch,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_phi3.py_docs.md)

### `response_tokens`

Occurrences: 10

Context: ...x_seq_len + prompt_tokens.shape[-1])              response_tokens = []              for input_pos in range(prompt_t...

[View in documentation](test_modeling_phi3.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...,                 use_cache=True,                 return_dict=True,                 past_key_values=self.cache,...

[View in documentation](test_modeling_phi3.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...at_template(messages, add_generation_prompt=True, return_tensors="pt")          outputs = model.generate(inputs, m...

[View in documentation](test_modeling_phi3.py_docs.md)

### `rope_parameters`

Occurrences: 3

Context: ...pendent control flow.         if hasattr(config, "rope_parameters") and config.rope_parameters is not None:        ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...h_decode(outputs[:, inputs.input_ids.shape[1] :], skip_special_tokens=True)         EXPECTED_OUTPUT = [             '1....

[View in documentation](test_modeling_phi3.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...t is tailored so that (context + max_new_tokens > sliding_window).         See #33586 for more         """        ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `test_export_static_cache`

Occurrences: 1

Context: ... @pytest.mark.torch_export_test     @slow     def test_export_static_cache(self):         from transformers.pytorch_utils im...

[View in documentation](test_modeling_phi3.py_docs.md)

### `test_model_phi3_mini_128k_instruct_logits`

Occurrences: 1

Context: ...tListEqual(output_text, EXPECTED_OUTPUT)      def test_model_phi3_mini_128k_instruct_logits(self):         input_ids = {             "input_i...

[View in documentation](test_modeling_phi3.py_docs.md)

### `test_model_phi3_mini_4k_instruct_logits`

Occurrences: 1

Context: ...s Phi3IntegrationTest(unittest.TestCase):     def test_model_phi3_mini_4k_instruct_logits(self):         input_ids = {             "input_i...

[View in documentation](test_modeling_phi3.py_docs.md)

### `test_phi3_mini_128k_instruct_generation`

Occurrences: 1

Context: ...utput[0, :2, :30], rtol=1e-4, atol=1e-4)      def test_phi3_mini_128k_instruct_generation(self):         model = Phi3ForCausalLM.from_pretr...

[View in documentation](test_modeling_phi3.py_docs.md)

### `test_phi3_mini_128k_instruct_with_static_cache`

Occurrences: 1

Context: ...tListEqual(output_text, EXPECTED_OUTPUT)      def test_phi3_mini_128k_instruct_with_static_cache(self):         model = Phi3ForCausalLM.from_pretr...

[View in documentation](test_modeling_phi3.py_docs.md)

### `test_phi3_mini_4k_instruct_generation`

Occurrences: 1

Context: ...utput[0, :2, :30], rtol=1e-4, atol=1e-4)      def test_phi3_mini_4k_instruct_generation(self):         model = Phi3ForCausalLM.from_pretr...

[View in documentation](test_modeling_phi3.py_docs.md)

### `test_phi3_mini_4k_instruct_with_static_cache`

Occurrences: 1

Context: ...tListEqual(output_text, EXPECTED_OUTPUT)      def test_phi3_mini_4k_instruct_with_static_cache(self):         model = Phi3ForCausalLM.from_pretr...

[View in documentation](test_modeling_phi3.py_docs.md)

### `test_phi3_mini_4k_sliding_window`

Occurrences: 1

Context: ...tListEqual(output_text, EXPECTED_OUTPUT)      def test_phi3_mini_4k_sliding_window(self):         """         This tests that Phi3 d...

[View in documentation](test_modeling_phi3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...guration_auto import AutoConfig from transformers.testing_utils import (     Expectations,     require_torch,    ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `torch`

Occurrences: 28

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_phi3.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...   Expectations,     require_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_phi3.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...l(output_text, EXPECTED_OUTPUT)      @pytest.mark.torch_export_test     @slow     def test_export_static_cache(self):...

[View in documentation](test_modeling_phi3.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...3 model."""  import unittest  import pytest  from transformers import StaticCache, is_torch_available from trans...

[View in documentation](test_modeling_phi3.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 2

Context: ...lLM, AutoTokenizer, GenerationConfig         from transformers.integrations.executorch import (             TorchExportableModuleWithSta...

[View in documentation](test_modeling_phi3.py_docs.md)

### `transformers.models.auto.configuration_auto`

Occurrences: 1

Context: ...rmers import StaticCache, is_torch_available from transformers.models.auto.configuration_auto import AutoConfig from transformers.testing_utils...

[View in documentation](test_modeling_phi3.py_docs.md)

### `transformers.pytorch_utils`

Occurrences: 1

Context: ... def test_export_static_cache(self):         from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4        ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ls.auto.configuration_auto import AutoConfig from transformers.testing_utils import (     Expectations,     require_torch,    ...

[View in documentation](test_modeling_phi3.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ing suite for the PyTorch Phi-3 model."""  import unittest  import pytest  from transformers import StaticCa...

[View in documentation](test_modeling_phi3.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...             input_ids=input_ids,                 use_cache=True,                 return_dict=True,          ...

[View in documentation](test_modeling_phi3.py_docs.md)

