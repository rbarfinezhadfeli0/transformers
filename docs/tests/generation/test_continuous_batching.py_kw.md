# Keywords: test_continuous_batching.py

**File**: `tests/generation/test_continuous_batching.py`
**Keywords extracted**: 99

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...ed import parameterized  from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, LogitsProce...

[View in documentation](test_continuous_batching.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...sformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, LogitsProcessorList from transformers.generation...

[View in documentation](test_continuous_batching.py_docs.md)

### `ContinuousBatchingTest`

Occurrences: 1

Context: ...asure deviation between CB and non-CB gen   class ContinuousBatchingTest(unittest.TestCase):     @parameterized.expand(   ...

[View in documentation](test_continuous_batching.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team Inc. # # Licensed under the Apache License, ...

[View in documentation](test_continuous_batching.py_docs.md)

### `LogitsProcessorList`

Occurrences: 4

Context: ... AutoConfig, AutoModelForCausalLM, AutoTokenizer, LogitsProcessorList from transformers.generation.continuous_batching....

[View in documentation](test_continuous_batching.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...on-CB gen   class ContinuousBatchingTest(unittest.TestCase):     @parameterized.expand(         [           ...

[View in documentation](test_continuous_batching.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ntation = "eager"         else:             raise ValueError(f"Invalid attention implementation: {attn_impleme...

[View in documentation](test_continuous_batching.py_docs.md)

### `_continuous_batching_parity`

Occurrences: 12

Context: ..."Actual mask:\n{str_mask}"             )      def _continuous_batching_parity(         self, model_id: str, attn_implementation...

[View in documentation](test_continuous_batching.py_docs.md)

### `actual_mask`

Occurrences: 4

Context: ...r c in line])         # Build actual mask         actual_mask = torch.full_like(expected_mask, minus_inf)  # fu...

[View in documentation](test_continuous_batching.py_docs.md)

### `add_generation_prompt`

Occurrences: 3

Context: ...plate(             messages, return_tensors="pt", add_generation_prompt=True, return_dict=False         ).to(model.device...

[View in documentation](test_continuous_batching.py_docs.md)

### `add_request`

Occurrences: 4

Context: ...to(model.device)[0]          request_id = manager.add_request(inputs, max_new_tokens=max_new_tokens, streaming=...

[View in documentation](test_continuous_batching.py_docs.md)

### `apply_chat_template`

Occurrences: 3

Context: ...r?", "role": "user"}]          inputs = tokenizer.apply_chat_template(             messages, return_tensors="pt", add_g...

[View in documentation](test_continuous_batching.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...request.prompt_ids]).to(torch_device)             attention_mask = torch.ones_like(input_ids)             outputs ...

[View in documentation](test_continuous_batching.py_docs.md)

### `attn_implementation`

Occurrences: 9

Context: ...ous_batching_parity(         self, model_id: str, attn_implementation: str, expected_outputs: dict[str, str]     ) -> N...

[View in documentation](test_continuous_batching.py_docs.md)

### `batched_inputs`

Occurrences: 2

Context: ...? The answer is:",         ]  # fmt: skip         batched_inputs = [tokenizer.encode(prompt) for prompt in prompts...

[View in documentation](test_continuous_batching.py_docs.md)

### `build_attention_mask`

Occurrences: 2

Context: ...eration.continuous_batching.continuous_api import build_attention_mask from transformers.testing_utils import (     Expe...

[View in documentation](test_continuous_batching.py_docs.md)

### `cb_decoded_output`

Occurrences: 5

Context: ...ated output with and without CB match             cb_decoded_output = tokenizer.decode(request.generated_tokens, skip...

[View in documentation](test_continuous_batching.py_docs.md)

### `cb_outputs`

Occurrences: 2

Context: ...generation_config.use_cuda_graph = False          cb_outputs = model.generate_batch(inputs=batched_inputs, gen...

[View in documentation](test_continuous_batching.py_docs.md)

### `continuous_api`

Occurrences: 1

Context: ... from transformers.generation.continuous_batching.continuous_api import build_attention_mask from transformers.tes...

[View in documentation](test_continuous_batching.py_docs.md)

### `continuous_batching`

Occurrences: 2

Context: ... LogitsProcessorList from transformers.generation.continuous_batching.cache import group_layers_by_attn_type from trans...

[View in documentation](test_continuous_batching.py_docs.md)

### `cumulative_seqlens_k`

Occurrences: 4

Context: ...         cumulative_seqlens_q: list[int],         cumulative_seqlens_k: list[int],         sliding_window: int,  # the s...

[View in documentation](test_continuous_batching.py_docs.md)

### `cumulative_seqlens_q`

Occurrences: 4

Context: ...   def test_attention_mask(         self,         cumulative_seqlens_q: list[int],         cumulative_seqlens_k: list[in...

[View in documentation](test_continuous_batching.py_docs.md)

### `device_map`

Occurrences: 3

Context: ... = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")          manager = model.init_continuous_...

[View in documentation](test_continuous_batching.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...x_new_tokens = 40         model.generation_config.do_sample = False         model.generation_config.use_cuda_...

[View in documentation](test_continuous_batching.py_docs.md)

### `expected_group_type`

Occurrences: 2

Context: ...r(config, "sliding_window", None)                 expected_group_type = "sliding_attention" if sliding_window is not No...

[View in documentation](test_continuous_batching.py_docs.md)

### `expected_groups`

Occurrences: 3

Context: ...None,         sliding_window: int | None,         expected_groups: str,     ) -> None:         # Take a config and ...

[View in documentation](test_continuous_batching.py_docs.md)

### `expected_layer_groups`

Occurrences: 3

Context: ...group] = expected_lg.get(group, []) + [i]         expected_layer_groups = [expected_lg[i] for i in sorted(expected_lg.key...

[View in documentation](test_continuous_batching.py_docs.md)

### `expected_lg`

Occurrences: 5

Context: ...  config.sliding_window = sliding_window          expected_lg = {}         for i, group in enumerate(expected_g...

[View in documentation](test_continuous_batching.py_docs.md)

### `expected_mask`

Occurrences: 4

Context: ...inus_inf = torch.finfo(torch.float32).min         expected_mask = torch.empty((cumulative_seqlens_q[-1], cumulati...

[View in documentation](test_continuous_batching.py_docs.md)

### `expected_output`

Occurrences: 4

Context: ...            if not outputs_match:                 expected_output = expected_outputs.get(request_id) if ALLOW_EXPEC...

[View in documentation](test_continuous_batching.py_docs.md)

### `expected_outputs`

Occurrences: 26

Context: ...   self, model_id: str, attn_implementation: str, expected_outputs: dict[str, str]     ) -> None:         # Prepare ...

[View in documentation](test_continuous_batching.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...te to the mix we want         config = AutoConfig.from_pretrained("HuggingFaceTB/SmolLM-1.7B")          if layer_ty...

[View in documentation](test_continuous_batching.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...tr is not None:             layer_types = [{"f": "full_attention", "s": "sliding_window"}[char] for char in layer_...

[View in documentation](test_continuous_batching.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...  # Build actual mask         actual_mask = torch.full_like(expected_mask, minus_inf)  # function modifies in...

[View in documentation](test_continuous_batching.py_docs.md)

### `generate_batch`

Occurrences: 1

Context: ...se_cuda_graph = False          cb_outputs = model.generate_batch(inputs=batched_inputs, generation_config=model.ge...

[View in documentation](test_continuous_batching.py_docs.md)

### `generated_tokens`

Occurrences: 11

Context: ...model.generation_config             )             generated_tokens = outputs[0][input_ids.shape[1] :]             no...

[View in documentation](test_continuous_batching.py_docs.md)

### `generation_config`

Occurrences: 10

Context: ...del = model.to(torch_device).eval()         model.generation_config.max_new_tokens = 40         model.generation_conf...

[View in documentation](test_continuous_batching.py_docs.md)

### `get_expectation`

Occurrences: 7

Context: ...cause the value of the"             },         }).get_expectation()  # fmt: skip         self._continuous_batching_...

[View in documentation](test_continuous_batching.py_docs.md)

### `group_layers_by_attn_type`

Occurrences: 2

Context: ...rmers.generation.continuous_batching.cache import group_layers_by_attn_type from transformers.generation.continuous_batching....

[View in documentation](test_continuous_batching.py_docs.md)

### `group_type`

Occurrences: 4

Context: ...r_types is not None:             for layer_group, group_type in zip(layer_groups, group_types):               ...

[View in documentation](test_continuous_batching.py_docs.md)

### `group_types`

Occurrences: 5

Context: ...Test layer groups formation         layer_groups, group_types = group_layers_by_attn_type(config)         self....

[View in documentation](test_continuous_batching.py_docs.md)

### `init_continuous_batching`

Occurrences: 5

Context: ...M.from_pretrained("gpt2")         manager = model.init_continuous_batching()         assert "paged|sdpa" == manager.model.co...

[View in documentation](test_continuous_batching.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ... Generate without continuous batching             input_ids = torch.tensor([request.prompt_ids]).to(torch_dev...

[View in documentation](test_continuous_batching.py_docs.md)

### `layer_group`

Occurrences: 2

Context: ...      if layer_types is not None:             for layer_group, group_type in zip(layer_groups, group_types):   ...

[View in documentation](test_continuous_batching.py_docs.md)

### `layer_groups`

Occurrences: 4

Context: ...)]          # Test layer groups formation         layer_groups, group_types = group_layers_by_attn_type(config) ...

[View in documentation](test_continuous_batching.py_docs.md)

### `layer_types`

Occurrences: 12

Context: ...) -> None:         # Take a config and change the layer_types attribute to the mix we want         config = Aut...

[View in documentation](test_continuous_batching.py_docs.md)

### `layer_types_str`

Occurrences: 5

Context: ...     def test_group_layers(         self,         layer_types_str: str | None,         sliding_window: int | None, ...

[View in documentation](test_continuous_batching.py_docs.md)

### `logit_processor`

Occurrences: 3

Context: ... model.init_continuous_batching()         manager.logit_processor = LogitsProcessorList()         manager.start()  ...

[View in documentation](test_continuous_batching.py_docs.md)

### `max_new_tokens`

Occurrences: 15

Context: ...ch_device).eval()         model.generation_config.max_new_tokens = 40         model.generation_config.do_sample = ...

[View in documentation](test_continuous_batching.py_docs.md)

### `minus_inf`

Occurrences: 3

Context: ... ) -> None:         # Build expected mask         minus_inf = torch.finfo(torch.float32).min         expected...

[View in documentation](test_continuous_batching.py_docs.md)

### `model_id`

Occurrences: 13

Context: ...   def _continuous_batching_parity(         self, model_id: str, attn_implementation: str, expected_outputs:...

[View in documentation](test_continuous_batching.py_docs.md)

### `non_cb_attn_implementation`

Occurrences: 4

Context: ... attn_implementation == "paged|sdpa":             non_cb_attn_implementation = "sdpa"         elif attn_implementation == "pag...

[View in documentation](test_continuous_batching.py_docs.md)

### `non_cb_decoded_output`

Occurrences: 3

Context: ...ns = outputs[0][input_ids.shape[1] :]             non_cb_decoded_output = tokenizer.decode(generated_tokens, skip_special...

[View in documentation](test_continuous_batching.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...            layer_types = None             config.num_hidden_layers = len(expected_groups)          config.layer_type...

[View in documentation](test_continuous_batching.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...(torch_device)             attention_mask = torch.ones_like(input_ids)             outputs = model.generate( ...

[View in documentation](test_continuous_batching.py_docs.md)

### `outputs_match`

Occurrences: 2

Context: ...ted_tokens, skip_special_tokens=True)             outputs_match = non_cb_decoded_output == cb_decoded_output     ...

[View in documentation](test_continuous_batching.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...kenizer = AutoTokenizer.from_pretrained(model_id, padding_side="left")         prompts = [             "Janet's ...

[View in documentation](test_continuous_batching.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ... the License.  import unittest  import torch from parameterized import parameterized  from transformers import Au...

[View in documentation](test_continuous_batching.py_docs.md)

### `prompt_ids`

Occurrences: 1

Context: ...ing             input_ids = torch.tensor([request.prompt_ids]).to(torch_device)             attention_mask = t...

[View in documentation](test_continuous_batching.py_docs.md)

### `request_id`

Occurrences: 16

Context: ...ration_config.use_cuda_graph = False          for request_id, request in cb_outputs.items():             # Gen...

[View in documentation](test_continuous_batching.py_docs.md)

### `request_id_iter`

Occurrences: 8

Context: ... on each iteration         chunk_1 = next(manager.request_id_iter(request_id))         self.assertEqual(len(chunk_1...

[View in documentation](test_continuous_batching.py_docs.md)

### `require_kernels`

Occurrences: 5

Context: ...mers.testing_utils import (     Expectations,     require_kernels,     require_read_token,     require_torch_accele...

[View in documentation](test_continuous_batching.py_docs.md)

### `require_read_token`

Occurrences: 3

Context: ...port (     Expectations,     require_kernels,     require_read_token,     require_torch_accelerator,     require_torch...

[View in documentation](test_continuous_batching.py_docs.md)

### `require_torch_accelerator`

Occurrences: 11

Context: ...     require_kernels,     require_read_token,     require_torch_accelerator,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_continuous_batching.py_docs.md)

### `require_torch_gpu`

Occurrences: 5

Context: ...re_read_token,     require_torch_accelerator,     require_torch_gpu,     slow,     torch_device, )   ALLOW_EXPECTED_O...

[View in documentation](test_continuous_batching.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ... return_tensors="pt", add_generation_prompt=True, return_dict=False         ).to(model.device)[0]          requ...

[View in documentation](test_continuous_batching.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...enizer.apply_chat_template(             messages, return_tensors="pt", add_generation_prompt=True, return_dict=Fal...

[View in documentation](test_continuous_batching.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...coded_output = tokenizer.decode(generated_tokens, skip_special_tokens=True)             input_ids = input_ids.tolist()[...

[View in documentation](test_continuous_batching.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...ow", None)                 expected_group_type = "sliding_attention" if sliding_window is not None else "full_attenti...

[View in documentation](test_continuous_batching.py_docs.md)

### `sliding_window`

Occurrences: 12

Context: ...elf,         layer_types_str: str | None,         sliding_window: int | None,         expected_groups: str,     ) ...

[View in documentation](test_continuous_batching.py_docs.md)

### `str_expected_mask`

Occurrences: 5

Context: ...ng window size, 1 means no sliding window         str_expected_mask: list[str],  # the attention mask, broken down by...

[View in documentation](test_continuous_batching.py_docs.md)

### `str_mask`

Occurrences: 4

Context: ...fail the test         if not matches:             str_mask = [                 "".join("1" if x == 0 else "0...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_attention_mask`

Occurrences: 1

Context: ...0", "000110", "000011"]),         ]     )     def test_attention_mask(         self,         cumulative_seqlens_q: list...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_attn_implementation`

Occurrences: 1

Context: ...ed|flash_attention_2", expected_outputs)      def test_attn_implementation(self) -> None:         model = AutoModelForCausal...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_continuous_batching_parity_gemma_eager`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_continuous_batching_parity_gemma_eager(self) -> None:         expected_outputs = Expecta...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_continuous_batching_parity_gemma_flash`

Occurrences: 1

Context: ..._torch_gpu     @require_kernels     @slow     def test_continuous_batching_parity_gemma_flash(self) -> None:         expected_outputs = Expecta...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_continuous_batching_parity_gemma_sdpa`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_continuous_batching_parity_gemma_sdpa(self) -> None:         expected_outputs = Expecta...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_continuous_batching_parity_gpt_oss_eager`

Occurrences: 1

Context: ... @require_torch_accelerator     # @slow     # def test_continuous_batching_parity_gpt_oss_eager(self) -> None:     #     expected_outputs = Expec...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_continuous_batching_parity_gpt_oss_flash`

Occurrences: 1

Context: ..._torch_gpu     @require_kernels     @slow     def test_continuous_batching_parity_gpt_oss_flash(self) -> None:         expected_outputs = {}     ...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_continuous_batching_parity_llama_eager`

Occurrences: 1

Context: ...lerator     @require_read_token     @slow     def test_continuous_batching_parity_llama_eager(self) -> None:         expected_outputs = Expecta...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_continuous_batching_parity_llama_flash`

Occurrences: 1

Context: ..._torch_gpu     @require_kernels     @slow     def test_continuous_batching_parity_llama_flash(self) -> None:         expected_outputs = Expecta...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_continuous_batching_parity_llama_sdpa`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_continuous_batching_parity_llama_sdpa(self) -> None:         expected_outputs = Expecta...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_continuous_batching_parity_qwen_eager`

Occurrences: 1

Context: ... @require_torch_accelerator     # @slow     # def test_continuous_batching_parity_qwen_eager(self) -> None:     #     expected_outputs = {}   ...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_continuous_batching_parity_qwen_flash`

Occurrences: 1

Context: ..._torch_gpu     @require_kernels     @slow     def test_continuous_batching_parity_qwen_flash(self) -> None:         expected_outputs = {}     ...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_continuous_batching_parity_qwen_sdpa`

Occurrences: 1

Context: ... @require_torch_accelerator     # @slow     # def test_continuous_batching_parity_qwen_sdpa(self) -> None:     #     expected_outputs = {}   ...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_group_layers`

Occurrences: 1

Context: ...fsffs", 4096, "0123456"),         ]     )     def test_group_layers(         self,         layer_types_str: str | Non...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_non_streaming_request`

Occurrences: 1

Context: ...ock=True)      @require_torch_accelerator     def test_non_streaming_request(self) -> None:         model_id = "Qwen/Qwen2.5-0...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_streaming_and_non_streaming_requests_can_alternate`

Occurrences: 1

Context: ...ock=True)      @require_torch_accelerator     def test_streaming_and_non_streaming_requests_can_alternate(self) -> None:         model_id = "Qwen/Qwen2.5-0...

[View in documentation](test_continuous_batching.py_docs.md)

### `test_streaming_request`

Occurrences: 1

Context: ...mentation      @require_torch_accelerator     def test_streaming_request(self) -> None:         model_id = "Qwen/Qwen2.5-0...

[View in documentation](test_continuous_batching.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...api import build_attention_mask from transformers.testing_utils import (     Expectations,     require_kernels,  ...

[View in documentation](test_continuous_batching.py_docs.md)

### `token_attn_vector`

Occurrences: 2

Context: ...          "".join("1" if x == 0 else "0" for x in token_attn_vector) for token_attn_vector in actual_mask            ...

[View in documentation](test_continuous_batching.py_docs.md)

### `torch`

Occurrences: 11

Context: ...tions under the License.  import unittest  import torch from parameterized import parameterized  from tra...

[View in documentation](test_continuous_batching.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...accelerator,     require_torch_gpu,     slow,     torch_device, )   ALLOW_EXPECTED_OUTPUTS = True  # this is a d...

[View in documentation](test_continuous_batching.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...rch from parameterized import parameterized  from transformers import AutoConfig, AutoModelForCausalLM, AutoToke...

[View in documentation](test_continuous_batching.py_docs.md)

### `transformers.generation.continuous_batching.cache`

Occurrences: 1

Context: ...CausalLM, AutoTokenizer, LogitsProcessorList from transformers.generation.continuous_batching.cache import group_layers_by_attn_type from transformer...

[View in documentation](test_continuous_batching.py_docs.md)

### `transformers.generation.continuous_batching.continuous_api`

Occurrences: 1

Context: ...ching.cache import group_layers_by_attn_type from transformers.generation.continuous_batching.continuous_api import build_attention_mask from transformers.tes...

[View in documentation](test_continuous_batching.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...g.continuous_api import build_attention_mask from transformers.testing_utils import (     Expectations,     require_kernels,  ...

[View in documentation](test_continuous_batching.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import torch from parameterized import parameter...

[View in documentation](test_continuous_batching.py_docs.md)

### `use_cuda_graph`

Occurrences: 2

Context: ...do_sample = False         model.generation_config.use_cuda_graph = False          cb_outputs = model.generate_batc...

[View in documentation](test_continuous_batching.py_docs.md)

