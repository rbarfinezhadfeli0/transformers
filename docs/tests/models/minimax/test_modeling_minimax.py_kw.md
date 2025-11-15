# Keywords: test_modeling_minimax.py

**File**: `tests/models/minimax/test_modeling_minimax.py`
**Keywords extracted**: 104

---

## Keyword Index

### `CausalLMModelTest`

Occurrences: 2

Context: ...port MiniMaxCache from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   class MiniMaxModelTester(C...

[View in documentation](test_modeling_minimax.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_minimax.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...testing/MiniMax-tiny"         dummy_input = torch.LongTensor([[0, 1, 0], [0, 1, 0]]).to(torch_device)         ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `MiniMax`

Occurrences: 7

Context: ...der the License. """Testing suite for the PyTorch MiniMax model."""  import unittest  from transformers imp...

[View in documentation](test_modeling_minimax.py_docs.md)

### `MiniMaxCache`

Occurrences: 11

Context: ...ansformers.models.minimax.modeling_minimax import MiniMaxCache from ...causal_lm_tester import CausalLMModelTest...

[View in documentation](test_modeling_minimax.py_docs.md)

### `MiniMaxIntegrationTest`

Occurrences: 1

Context: ...uire_torch @require_torch_accelerator @slow class MiniMaxIntegrationTest(unittest.TestCase):     def test_small_model_logi...

[View in documentation](test_modeling_minimax.py_docs.md)

### `MiniMaxModel`

Occurrences: 2

Context: ...mers import (         MiniMaxForCausalLM,         MiniMaxModel,     )     from transformers.models.minimax.model...

[View in documentation](test_modeling_minimax.py_docs.md)

### `MiniMaxModelTest`

Occurrences: 1

Context: ...lf.block_size = block_size   @require_torch class MiniMaxModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_minimax.py_docs.md)

### `MiniMaxModelTester`

Occurrences: 2

Context: ...rt CausalLMModelTest, CausalLMModelTester   class MiniMaxModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_minimax.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch MiniMax model."""  import unittest  from transfor...

[View in documentation](test_modeling_minimax.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...lass MiniMaxModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = MiniMaxModelTester    ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...instance(cache2, MiniMaxCache):             raise ValueError("The wrong cache is being used!")          if not...

[View in documentation](test_modeling_minimax.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...         base_model_class = MiniMaxModel      def __init__(self, parent, layer_types=None, block_size=3):   ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `_check_attentions_for_generate`

Occurrences: 1

Context: ...aux_loss.item(), result.aux_loss.item())      def _check_attentions_for_generate(         self, batch_size, attentions, prompt_len...

[View in documentation](test_modeling_minimax.py_docs.md)

### `_check_caches_are_equal`

Occurrences: 1

Context: ...idx].shape, linear_cache_expected_shape)      def _check_caches_are_equal(self, cache1: MiniMaxCache, cache2: MiniMaxCache)...

[View in documentation](test_modeling_minimax.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ...l(layer_attention.shape, expected_shape)      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_minimax.py_docs.md)

### `assert_close`

Occurrences: 8

Context: ... config.num_local_experts))         torch.testing.assert_close(result.aux_loss.cpu(), torch.tensor(2, dtype=torc...

[View in documentation](test_modeling_minimax.py_docs.md)

### `assert_not_close`

Occurrences: 1

Context: ...k=None)          # This is to mimic torch.testing.assert_not_close         self.assertNotAlmostEqual(include_padding...

[View in documentation](test_modeling_minimax.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...      input_ids = input_dict["input_ids"]         attention_mask = input_ids.ne(1).to(torch_device)         model ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `attention_mask_with_padding`

Occurrences: 1

Context: ...None) == loss(input_ids + padding, attention_mask=attention_mask_with_padding)         pad_length = 1000         # Add padding ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...perts))         torch.testing.assert_close(result.aux_loss.cpu(), torch.tensor(2, dtype=torch.float32), rtol...

[View in documentation](test_modeling_minimax.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = MiniMaxModel      def __init__(self, parent, la...

[View in documentation](test_modeling_minimax.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...def _check_attentions_for_generate(         self, batch_size, attentions, prompt_length, output_length, config...

[View in documentation](test_modeling_minimax.py_docs.md)

### `block_size`

Occurrences: 3

Context: ...     def __init__(self, parent, layer_types=None, block_size=3):         super().__init__(parent)         self...

[View in documentation](test_modeling_minimax.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...imax.modeling_minimax import MiniMaxCache from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   c...

[View in documentation](test_modeling_minimax.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_minimax.py_docs.md)

### `decoder_past_key_values`

Occurrences: 2

Context: ...attentions, prompt_length, output_length, config, decoder_past_key_values     ):         self.assertIsInstance(attentions, ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...s = model.generate(dummy_input, max_new_tokens=5, do_sample=False)          torch.testing.assert_close(output...

[View in documentation](test_modeling_minimax.py_docs.md)

### `dummy_input`

Occurrences: 4

Context: ...l_id = "hf-internal-testing/MiniMax-tiny"         dummy_input = torch.LongTensor([[0, 1, 0], [0, 1, 0]]).to(tor...

[View in documentation](test_modeling_minimax.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...h = prompt_length + generated_length              expected_shape = (                 batch_size,                 c...

[View in documentation](test_modeling_minimax.py_docs.md)

### `expected_slice`

Occurrences: 5

Context: ....5898, -0.0396]],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_minimax.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_minimax.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...torch_device)          model = MiniMaxForCausalLM.from_pretrained(             model_id,             dtype=torch.bf...

[View in documentation](test_modeling_minimax.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...             if config.layer_types[layer_idx] == "full_attention":                     self.assertEqual(layer_atte...

[View in documentation](test_modeling_minimax.py_docs.md)

### `generated_length`

Occurrences: 4

Context: ... decoder_past_key_values is not None          for generated_length, iter_attentions in enumerate(attentions):       ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)          torch.testing.assert...

[View in documentation](test_modeling_minimax.py_docs.md)

### `head_features`

Occurrences: 3

Context: ...iniMaxCache)          # (batch, head, seq_length, head_features)         key_value_cache_expected_shape = (      ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...heads,             seq_length,             config.hidden_size // config.num_attention_heads,         )         ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_minimax.py_docs.md)

### `include_padding_result`

Occurrences: 2

Context: ...=None --> we don't exclude padding tokens         include_padding_result = model(padded_input_ids, attention_mask=None)   ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ... do a backward on it.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_minimax.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ...       config.output_router_logits = True         input_ids = input_dict["input_ids"]         attention_mask ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...-79c2-410d-8f51-e3495156cf9c/jobs/1012146     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_minimax.py_docs.md)

### `iter_attentions`

Occurrences: 4

Context: ...    self.assertListEqual(             [isinstance(iter_attentions, tuple) for iter_attentions in attentions], [True...

[View in documentation](test_modeling_minimax.py_docs.md)

### `key_value_cache_expected_shape`

Occurrences: 3

Context: ... (batch, head, seq_length, head_features)         key_value_cache_expected_shape = (             batch_size,             config.nu...

[View in documentation](test_modeling_minimax.py_docs.md)

### `layer_attention`

Occurrences: 2

Context: ..._length,             )             for layer_idx, layer_attention in enumerate(iter_attentions):                 if...

[View in documentation](test_modeling_minimax.py_docs.md)

### `layer_idx`

Occurrences: 7

Context: ...+ generated_length,             )             for layer_idx, layer_attention in enumerate(iter_attentions):  ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `layer_types`

Occurrences: 5

Context: ...ss = MiniMaxModel      def __init__(self, parent, layer_types=None, block_size=3):         super().__init__(par...

[View in documentation](test_modeling_minimax.py_docs.md)

### `linear_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.linear_cache[layer_idx].shape, linear_cache_expected_shape)   ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `linear_cache_expected_shape`

Occurrences: 2

Context: ...atch, head, head_features, head_features)         linear_cache_expected_shape = (             batch_size,             config.nu...

[View in documentation](test_modeling_minimax.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ... )          outputs = model.generate(dummy_input, max_new_tokens=5, do_sample=False)          torch.testing.assert...

[View in documentation](test_modeling_minimax.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_minimax.py_docs.md)

### `model_id`

Occurrences: 4

Context: ...):     def test_small_model_logits(self):         model_id = "hf-internal-testing/MiniMax-tiny"         dumm...

[View in documentation](test_modeling_minimax.py_docs.md)

### `model_input_length`

Occurrences: 3

Context: ...e_cache and generated_length > 0:                 model_input_length = 1             else:                 model_input...

[View in documentation](test_modeling_minimax.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...it.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for_common()         co...

[View in documentation](test_modeling_minimax.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = MiniMaxModelTester      # TODO (ydshieh): Check...

[View in documentation](test_modeling_minimax.py_docs.md)

### `modeling_minimax`

Occurrences: 1

Context: ...Model,     )     from transformers.models.minimax.modeling_minimax import MiniMaxCache from ...causal_lm_tester impo...

[View in documentation](test_modeling_minimax.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...6,         ).to(torch_device)          with torch.no_grad():             logits = model(dummy_input).logits...

[View in documentation](test_modeling_minimax.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...               batch_size,                 config.num_attention_heads,                 model_input_length,             ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...         )          for layer_idx in range(config.num_hidden_layers):             if config.layer_types[layer_idx] ==...

[View in documentation](test_modeling_minimax.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...pe = (             batch_size,             config.num_key_value_heads,             seq_length,             config.hidde...

[View in documentation](test_modeling_minimax.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.num_labels = 3         config.num_local_experts = 8         ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...do not have the same number of layers.")          num_layers = len(cache1)         for idx in range(num_layers...

[View in documentation](test_modeling_minimax.py_docs.md)

### `num_local_experts`

Occurrences: 2

Context: ...on()         config.num_labels = 3         config.num_local_experts = 8         config.output_router_logits = True   ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `output_length`

Occurrences: 2

Context: ...     self, batch_size, attentions, prompt_length, output_length, config, decoder_past_key_values     ):         s...

[View in documentation](test_modeling_minimax.py_docs.md)

### `output_router_logits`

Occurrences: 1

Context: ...      config.num_local_experts = 8         config.output_router_logits = True         input_ids = input_dict["input_ids"...

[View in documentation](test_modeling_minimax.py_docs.md)

### `pad_length`

Occurrences: 2

Context: ...tention_mask=attention_mask_with_padding)         pad_length = 1000         # Add padding tokens (assume that ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ... = 1000         # Add padding tokens (assume that pad_token_id=1) to input_ids         padding_block = torch.one...

[View in documentation](test_modeling_minimax.py_docs.md)

### `padded_attention_mask`

Occurrences: 2

Context: ...# this is to simulate padding to the left         padded_attention_mask = padded_input_ids.ne(1).to(torch_device)        ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `padded_input_ids`

Occurrences: 4

Context: ...ngth, dtype=torch.int32).to(torch_device)         padded_input_ids = torch.cat((padding_block, input_ids), dim=1)  #...

[View in documentation](test_modeling_minimax.py_docs.md)

### `padded_result`

Occurrences: 2

Context: ... padded_input_ids.ne(1).to(torch_device)          padded_result = model(padded_input_ids, attention_mask=padded_a...

[View in documentation](test_modeling_minimax.py_docs.md)

### `padding_block`

Occurrences: 2

Context: ...(assume that pad_token_id=1) to input_ids         padding_block = torch.ones(input_ids.shape[0], pad_length, dtyp...

[View in documentation](test_modeling_minimax.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...ck_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstan...

[View in documentation](test_modeling_minimax.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_minimax.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...""         config, input_dict = self.model_tester.prepare_config_and_inputs_for_common()         config.num_labels = 3         config.nu...

[View in documentation](test_modeling_minimax.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True      def test_load_ba...

[View in documentation](test_modeling_minimax.py_docs.md)

### `prompt_length`

Occurrences: 4

Context: ...r_generate(         self, batch_size, attentions, prompt_length, output_length, config, decoder_past_key_values  ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...mers.testing_utils import (     Expectations,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_minimax.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...import (     Expectations,     require_torch,     require_torch_accelerator,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_minimax.py_docs.md)

### `router_logits`

Occurrences: 1

Context: ...k=attention_mask)         self.assertEqual(result.router_logits[0].shape, (91, config.num_local_experts))        ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...s_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstance(past_key_...

[View in documentation](test_modeling_minimax.py_docs.md)

### `test_assisted_decoding_matches_greedy_search_0_random`

Occurrences: 1

Context: ...xCache does not support `crop()` method")     def test_assisted_decoding_matches_greedy_search_0_random(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_minimax.py_docs.md)

### `test_assisted_decoding_matches_greedy_search_1_same`

Occurrences: 1

Context: ...xCache does not support `crop()` method")     def test_assisted_decoding_matches_greedy_search_1_same(self):         pass      @unittest.skip("Model ne...

[View in documentation](test_modeling_minimax.py_docs.md)

### `test_assisted_decoding_sample`

Occurrences: 1

Context: ...xCache does not support `crop()` method")     def test_assisted_decoding_sample(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_minimax.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...   @unittest.skip("Model needs refactor")     def test_attention_outputs(self):         pass      @unittest.skip("MiniMax ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...     @unittest.skip("MiniMax is special")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("MiniMax ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...     @unittest.skip("MiniMax is special")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("MiniMax ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs`

Occurrences: 1

Context: ...     @unittest.skip("MiniMax is special")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs(self):         pass      @unittest.skip("MiniMax ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `test_load_balancing_loss`

Occurrences: 1

Context: ...ocessor_name,     ):         return True      def test_load_balancing_loss(self):         r"""         Let's make sure we ca...

[View in documentation](test_modeling_minimax.py_docs.md)

### `test_prompt_lookup_decoding_matches_greedy_search`

Occurrences: 1

Context: ...xCache does not support `crop()` method")     def test_prompt_lookup_decoding_matches_greedy_search(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_minimax.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...     @unittest.skip("MiniMax is special")     def test_sdpa_padding_matches_padding_free_with_position_ids(self):         pass   @require_torch @require_tor...

[View in documentation](test_modeling_minimax.py_docs.md)

### `test_small_model_generation`

Occurrences: 1

Context: ...], expected_slice, atol=1e-3, rtol=1e-3)      def test_small_model_generation(self):         model_id = "hf-internal-testing/Mi...

[View in documentation](test_modeling_minimax.py_docs.md)

### `test_small_model_logits`

Occurrences: 1

Context: ...iniMaxIntegrationTest(unittest.TestCase):     def test_small_model_logits(self):         model_id = "hf-internal-testing/Mi...

[View in documentation](test_modeling_minimax.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     Expectations,     require_torch,    ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_minimax.py_docs.md)

### `torch`

Occurrences: 23

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import (         MiniMaxFo...

[View in documentation](test_modeling_minimax.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... PyTorch MiniMax model."""  import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_minimax.py_docs.md)

### `transformers.models.minimax.modeling_minimax`

Occurrences: 1

Context: ...ForCausalLM,         MiniMaxModel,     )     from transformers.models.minimax.modeling_minimax import MiniMaxCache from ...causal_lm_tester impo...

[View in documentation](test_modeling_minimax.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     Expectations,     require_torch,    ...

[View in documentation](test_modeling_minimax.py_docs.md)

### `unittest`

Occurrences: 12

Context: ...g suite for the PyTorch MiniMax model."""  import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_minimax.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...ntions), (output_length - prompt_length))         use_cache = decoder_past_key_values is not None          fo...

[View in documentation](test_modeling_minimax.py_docs.md)

