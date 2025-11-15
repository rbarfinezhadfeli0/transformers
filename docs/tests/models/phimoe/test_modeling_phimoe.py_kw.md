# Keywords: test_modeling_phimoe.py

**File**: `tests/models/phimoe/test_modeling_phimoe.py`
**Keywords extracted**: 69

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...ort torch      from transformers import (         AutoTokenizer,         PhimoeForCausalLM,         PhimoeModel, ...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ..._ids: torch.LongTensor = None,         ) -> torch.FloatTensor:             return self.model.forward(          ...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...d(             self,             input_ids: torch.LongTensor = None,         ) -> torch.FloatTensor:          ...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `PhimoeIntegrationTest`

Occurrences: 1

Context: ..._type):         pass   @slow @require_torch class PhimoeIntegrationTest(unittest.TestCase):     model = None      @classm...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `PhimoeMiniWithStaticCache`

Occurrences: 3

Context: ...,     )      end_of_text_token = 32000      class PhimoeMiniWithStaticCache(torch.nn.Module):         def __init__(self, mode...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `PhimoeModel`

Occurrences: 2

Context: ...AutoTokenizer,         PhimoeForCausalLM,         PhimoeModel,     )      end_of_text_token = 32000      class ...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `PhimoeModelTest`

Occurrences: 1

Context: ..._model_class = PhimoeModel   @require_torch class PhimoeModelTest(CausalLMModelTest, unittest.TestCase):     test_a...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `PhimoeModelTester`

Occurrences: 2

Context: ...oken)              return response_tokens   class PhimoeModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ions under the License.  """Testing suite for the PyTorch PhiMoE model."""  import unittest  from parameter...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `StaticCache`

Occurrences: 2

Context: ...ed import parameterized  from transformers import StaticCache, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...class PhimoeModelTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     m...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...MiniWithStaticCache(torch.nn.Module):         def __init__(self, model: PhimoeForCausalLM, batch_size: int, ...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ... inputs = tokenizer.apply_chat_template(messages, add_generation_prompt=True, return_tensors="pt")          outputs = mod...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ...onfruits?"},         ]         inputs = tokenizer.apply_chat_template(messages, add_generation_prompt=True, return_tens...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...output.dtype)  # fmt: skip          torch.testing.assert_close(output[0, :2, :10], EXPECTED_OUTPUT, rtol=1e-4, a...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = PhimoeModel   @require_torch class PhimoeModelT...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...ax_new_tokens=30)         output_text = tokenizer.batch_decode(outputs)          EXPECTED_OUTPUT = [            ...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...     def __init__(self, model: PhimoeForCausalLM, batch_size: int, max_seq_len: int):             super().__in...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `config_class`

Occurrences: 1

Context: ..._to_skip(         self, pipeline_test_casse_name, config_class, model_architecture, tokenizer_name, processor_na...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `current_token`

Occurrences: 6

Context: ...(prompt_tokens[0][input_pos].item())              current_token = torch.argmax(result[:, -1, :], dim=-1).item()  ...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...  "microsoft/Phi-3.5-MoE-instruct", dtype="auto", device_map="auto"             )         return cls.model    ...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `end_of_text_token`

Occurrences: 2

Context: ...himoeForCausalLM,         PhimoeModel,     )      end_of_text_token = 32000      class PhimoeMiniWithStaticCache(torc...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `forward`

Occurrences: 4

Context: ...l.config, max_cache_len=max_seq_len)          def forward(             self,             input_ids: torch.L...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...s None:             cls.model = PhimoeForCausalLM.from_pretrained(                 "microsoft/Phi-3.5-MoE-instruct"...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `gc_collect`

Occurrences: 3

Context: ...      del cls.model         cleanup(torch_device, gc_collect=True)      def setUp(self):         cleanup(torch...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `generate`

Occurrences: 3

Context: ...torch.no_grad()         @staticmethod         def generate(model: PhimoeForCausalLM, prompt_tokens: torch.Lo...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `get_model`

Occurrences: 4

Context: ...Case):     model = None      @classmethod     def get_model(cls):         if cls.model is None:             c...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...       def forward(             self,             input_ids: torch.LongTensor = None,         ) -> torch.Floa...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `input_pos`

Occurrences: 4

Context: ...            response_tokens = []              for input_pos in range(prompt_tokens.shape[-1]):               ...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...-8953-44a6-8f67-ccd69ca6a476/jobs/1012905     def is_pipeline_test_to_skip(         self, pipeline_test_casse_name, config_c...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ameterized  from transformers import StaticCache, is_torch_available from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...    self.cache = StaticCache(config=model.config, max_cache_len=max_seq_len)          def forward(             se...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...s="pt")          outputs = model.generate(inputs, max_new_tokens=30)         output_text = tokenizer.batch_decode(...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `max_seq_len`

Occurrences: 6

Context: ...(self, model: PhimoeForCausalLM, batch_size: int, max_seq_len: int):             super().__init__()            ...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...    self, pipeline_test_casse_name, config_class, model_architecture, tokenizer_name, processor_name     ):         re...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...e):     test_all_params_have_gradient = False     model_tester_class = PhimoeModelTester      # TODO (ydshieh): Check ...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...=self.cache,             ).logits          @torch.no_grad()         @staticmethod         def generate(mode...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `output_text`

Occurrences: 4

Context: ...model.generate(inputs, max_new_tokens=30)         output_text = tokenizer.batch_decode(outputs)          EXPECT...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...e PyTorch PhiMoE model."""  import unittest  from parameterized import parameterized  from transformers import St...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...                return_dict=True,                 past_key_values=self.cache,             ).logits          @torch....

[View in documentation](test_modeling_phimoe.py_docs.md)

### `pipeline_test_casse_name`

Occurrences: 1

Context: ...5     def is_pipeline_test_to_skip(         self, pipeline_test_casse_name, config_class, model_architecture, tokenizer_name...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...config_class, model_architecture, tokenizer_name, processor_name     ):         return True      @unittest.skip("P...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `prompt_tokens`

Occurrences: 5

Context: ...od         def generate(model: PhimoeForCausalLM, prompt_tokens: torch.LongTensor, max_seq_len: int) -> list[int]...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...nsformers.testing_utils import (     cleanup,     require_torch,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `response_tokens`

Occurrences: 8

Context: ...x_seq_len + prompt_tokens.shape[-1])              response_tokens = []              for input_pos in range(prompt_t...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...,                 use_cache=True,                 return_dict=True,                 past_key_values=self.cache,...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...at_template(messages, add_generation_prompt=True, return_tensors="pt")          outputs = model.generate(inputs, m...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `scaling_type`

Occurrences: 1

Context: ...    def test_model_rope_scaling_from_config(self, scaling_type):         pass   @slow @require_torch class Phimo...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...       return cls.model      @classmethod     def tearDownClass(cls):         del cls.model         cleanup(torch...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `test_all_params_have_gradient`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     model_tester_class = PhimoeModelTeste...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `test_model_phimoe_instruct_logits`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_model_phimoe_instruct_logits(self):         input_ids = {"input_ids": torch.te...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `test_model_rope_scaling_frequencies`

Occurrences: 1

Context: ...iMoE's RoPE has custom parameterization")     def test_model_rope_scaling_frequencies(self):         pass      @parameterized.expand([(...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `test_model_rope_scaling_from_config`

Occurrences: 1

Context: ...iMoE's RoPE has custom parameterization")     def test_model_rope_scaling_from_config(self, scaling_type):         pass   @slow @requir...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `test_phimoe_instruct_generation`

Occurrences: 1

Context: ..., EXPECTED_OUTPUT, rtol=1e-4, atol=1e-4)      def test_phimoe_instruct_generation(self):         model = self.get_model()         t...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `test_phimoe_instruct_with_static_cache`

Occurrences: 1

Context: ...tListEqual(output_text, EXPECTED_OUTPUT)      def test_phimoe_instruct_with_static_cache(self):         model = self.get_model()         t...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...StaticCache, is_torch_available from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...est_casse_name, config_class, model_architecture, tokenizer_name, processor_name     ):         return True      @...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `torch`

Occurrences: 17

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...t (     cleanup,     require_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...st  from parameterized import parameterized  from transformers import StaticCache, is_torch_available from trans...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rmers import StaticCache, is_torch_available from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...ng suite for the PyTorch PhiMoE model."""  import unittest  from parameterized import parameterized  from tr...

[View in documentation](test_modeling_phimoe.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...             input_ids=input_ids,                 use_cache=True,                 return_dict=True,          ...

[View in documentation](test_modeling_phimoe.py_docs.md)

