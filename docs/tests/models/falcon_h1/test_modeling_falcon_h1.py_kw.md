# Keywords: test_modeling_falcon_h1.py

**File**: `tests/models/falcon_h1/test_modeling_falcon_h1.py`
**Keywords extracted**: 150

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...):     import torch      from transformers import AutoTokenizer, FalconH1ForCausalLM, FalconH1Model     from tran...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `FalconH1Config`

Occurrences: 3

Context: ...unittest  import pytest  from transformers import FalconH1Config, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `FalconH1ModelIntegrationTest`

Occurrences: 1

Context: ...w @require_torch @require_torch_accelerator class FalconH1ModelIntegrationTest(unittest.TestCase):     @slow     def test_falcon...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `FalconH1ModelTest`

Occurrences: 1

Context: ...no_past_slice, atol=1e-3))   @require_torch class FalconH1ModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `FalconH1ModelTester`

Occurrences: 2

Context: ...onHybridMambaAttentionDynamicCache,     )   class FalconH1ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `FalconHybridMambaAttentionDynamicCache`

Occurrences: 5

Context: ...els.falcon_h1.modeling_falcon_h1 import (         FalconHybridMambaAttentionDynamicCache,     )   class FalconH1ModelTester:     def __ini...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch FalconH1 model."""  import unittest  import pytes...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (FalconH1Model, FalconH...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...            if len(d) == 0:                 raise ValueError("num_hidden_layers is prime, cannot automatically...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...Cache,     )   class FalconH1ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `_check_caches_are_equal`

Occurrences: 1

Context: ...(past_key_values.value_cache),         )      def _check_caches_are_equal(self, cache1, cache2):         if not isinstance(...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ...M} if is_torch_available() else {}     )      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...      # config.is_decoder = True         # config.add_cross_attention = True         model = FalconH1ForCausalLM(config...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...for_class(inputs_dict, model_class))              added_hidden_states = 1             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (FalconH1Model, FalconH1ForCausalLM) if is_torc...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...nch revolution."}]         input_text = tokenizer.apply_chat_template(messages, tokenize=False)         inputs = tokeni...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...x in range(num_layers):             torch.testing.assert_close(cache1.key_cache[idx], cache2.key_cache[idx])    ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...diate_size=64,         hidden_act="silu",         attention_dropout=0.0,         attn_layer_indices=None,         att...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...s         inputs_dict = {"input_ids": input_ids, "attention_mask": input_mask}         return config, inputs_dict ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `attn_layer_indices`

Occurrences: 8

Context: ...ct="silu",         attention_dropout=0.0,         attn_layer_indices=None,         attn_rotary_emb=8,         max_posi...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `attn_rotary_emb`

Occurrences: 5

Context: ...out=0.0,         attn_layer_indices=None,         attn_rotary_emb=8,         max_position_embeddings=512,         t...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...           output_hidden_states=True,             cache_position=torch.arange(                 input_ids.shape[1],...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=FalconH1Config, hidden_size=64)      def test_con...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = FalconH1ModelTester(self)         self.config_tester = ConfigTester(self, config_class=FalconH1Config,...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `conv_states`

Occurrences: 2

Context: ...x])             torch.testing.assert_close(cache1.conv_states[idx], cache2.conv_states[idx])             torch....

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `create_and_check_for_causal_lm`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_causal_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...nk_size=self.mamba_chunk_size,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...M.from_pretrained(model_id, dtype=torch.bfloat16, device_map="auto")         messages = [{"role": "user", "con...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `device_properties`

Occurrences: 3

Context: ...ECTED_TEXT.strip().replace(" " * 12, "")          device_properties = get_device_properties()         # For A10, ther...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...puts = model.generate(inputs, max_new_tokens=512, do_sample=False)          generated_text = tokenizer.decode...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `encoder_key_length`

Occurrences: 3

Context: ...el_tester, "encoder_seq_length", seq_len)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `encoder_seq_length`

Occurrences: 5

Context: ...tr(self.model_tester, "seq_length", None)         encoder_seq_length = getattr(self.model_tester, "encoder_seq_length"...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `expected_num_attentions`

Occurrences: 4

Context: ...ester, "key_length", encoder_seq_length)          expected_num_attentions = self.model_tester.num_hidden_layers          fo...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `expected_shape`

Occurrences: 3

Context: ...idden_size // config.num_attention_heads)         expected_shape = (batch_size, num_heads, seq_length, head_dim)  ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `expected_texts`

Occurrences: 2

Context: ...f Terror.              3. **         """          expected_texts = Expectations(             {                 (No...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...-Deep-Instruct"         tokenizer = AutoTokenizer.from_pretrained(model_id)         model = FalconH1ForCausalLM.fro...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...ts, max_new_tokens=512, do_sample=False)          generated_text = tokenizer.decode(outputs[0], skip_special_token...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.num_labels)          config = self.get_config()          return config, input_ids, input_mask, ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `get_device_properties`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     get_device_properties,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...         )         EXPECTED_TEXT = expected_texts.get_expectation()         # Remove the first char (`\n`) and the ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...icCache)          # (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_val...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ue_heads=2,         intermediate_size=64,         hidden_act="silu",         attention_dropout=0.0,         at...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...            output_hidden_states=True,         )["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...beddings=512,         type_vocab_size=16,         initializer_range=0.02,         num_labels=3,         pad_token_id=...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `input_mask`

Occurrences: 13

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... "Tell me about the french revolution."}]         input_text = tokenizer.apply_chat_template(messages, tokeniz...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `inputs_dict`

Occurrences: 11

Context: ...ken_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...n_heads=4,         num_key_value_heads=2,         intermediate_size=64,         hidden_act="silu",         attention_...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...sk,         token_labels,     ):         # config.is_decoder = True         # config.add_cross_attention = Tru...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ... pytest  from transformers import FalconH1Config, is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `key_cache`

Occurrences: 4

Context: ...ey_tensor.shape for key_tensor in past_key_values.key_cache],             [expected_shape] * len(past_key_val...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)          expected_num_atten...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `key_tensor`

Occurrences: 2

Context: ..._dim)          self.assertListEqual(             [key_tensor.shape for key_tensor in past_key_values.key_cache...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `mamba_chunk_size`

Occurrences: 5

Context: ...  mamba_d_conv=4,         mamba_expand=2,         mamba_chunk_size=16,         scope=None,     ):         self.paren...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `mamba_d_conv`

Occurrences: 5

Context: ...mba_n_heads=16,         mamba_d_state=16,         mamba_d_conv=4,         mamba_expand=2,         mamba_chunk_si...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `mamba_d_state`

Occurrences: 5

Context: ...mba_n_groups=1,         mamba_n_heads=16,         mamba_d_state=16,         mamba_d_conv=4,         mamba_expand=...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `mamba_expand`

Occurrences: 5

Context: ...mamba_d_state=16,         mamba_d_conv=4,         mamba_expand=2,         mamba_chunk_size=16,         scope=Non...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `mamba_n_groups`

Occurrences: 5

Context: ...    num_labels=3,         pad_token_id=0,         mamba_n_groups=1,         mamba_n_heads=16,         mamba_d_stat...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `mamba_n_heads`

Occurrences: 5

Context: ...pad_token_id=0,         mamba_n_groups=1,         mamba_n_heads=16,         mamba_d_state=16,         mamba_d_con...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...d():             outputs = model.generate(inputs, max_new_tokens=512, do_sample=False)          generated_text = t...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ..._indices=None,         attn_rotary_emb=8,         max_position_embeddings=512,         type_vocab_size=16,         initiali...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `model_class`

Occurrences: 7

Context: ... self.model_tester.num_hidden_layers          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...     EXPECTED_TEXT = EXPECTED_TEXT + " "          model_id = "tiiuae/Falcon-H1-1.5B-Deep-Instruct"         t...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      pipeline_model_mapping = (...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `model_tester`

Occurrences: 17

Context: ...m_states[idx])      def setUp(self):         self.model_tester = FalconH1ModelTester(self)         self.config_t...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `next_tokens`

Occurrences: 5

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         num_key_value_heads=2,         interme...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...# (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.n...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `num_hidden_layers`

Occurrences: 13

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         num_key...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ..._layers=2,         num_attention_heads=4,         num_key_value_heads=2,         intermediate_size=64,         hidden_a...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ..._size=16,         initializer_range=0.02,         num_labels=3,         pad_token_id=0,         mamba_n_groups...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...do not have the same number of layers.")          num_layers = len(cache1)         for idx in range(num_layers...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...t_mask:             input_mask = torch.tril(torch.ones_like(input_ids).to(torch_device))          token_label...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...h, encoder_key_length],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(             next_input_ids,             ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...tates=True,         )["hidden_states"][0]         output_from_past = model(             next_tokens,             att...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ...  attention_mask=next_attention_mask,             output_hidden_states=True,         )["hidden_states"][0]         outpu...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...ializer_range=0.02,         num_labels=3,         pad_token_id=0,         mamba_n_groups=1,         mamba_n_head...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `past_key_values`

Occurrences: 13

Context: ...ache to be initialized to return a cache!         past_key_values = FalconHybridMambaAttentionDynamicCache(        ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...r     model_split_percents = [0.5, 0.7, 0.8]      pipeline_model_mapping = (         {"feature-extraction": FalconH1Model,...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...self.mamba_chunk_size = mamba_chunk_size      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...fig, input_ids, input_mask, token_labels      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...Torch FalconH1 model."""  import unittest  import pytest  from transformers import FalconH1Config, is_torc...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...     Expectations,     get_device_properties,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...    get_device_properties,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_len = getattr(self.model_test...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...se)         inputs = tokenizer.encode(input_text, return_tensors="pt").to(torch_device)          with torch.no_gra...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...mmon()         config.return_dict = True          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ssm_states[idx], cache2.ssm_states[idx])      def setUp(self):         self.model_tester = FalconH1ModelT...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...    generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)          self.assertEqual(generated_text, E...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `ssm_states`

Occurrences: 2

Context: ...x])             torch.testing.assert_close(cache1.ssm_states[idx], cache2.ssm_states[idx])      def setUp(self...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `system`

Occurrences: 4

Context: ...        2. **Social Inequality**: The rigid class system (the Ancien Régime) divided society into the priv...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ...el_past_large_inputs(*config_and_inputs)      def test_attention_outputs(self):         r"""         Overriding the test_a...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...ngth, encoder_key_length],             )      def test_batching_equivalence(self):         # need to disable the tril input m...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ig_class=FalconH1Config, hidden_size=64)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...()      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ..._check_for_causal_lm(*config_and_inputs)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `test_falcon_h1_hard`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_falcon_h1_hard(self):         """         An integration test fo...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `test_for_causal_lm`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_causal_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `test_left_padding_compatibility`

Occurrences: 2

Context: ...ut_mask = orig      @pytest.mark.generate     def test_left_padding_compatibility(self):         # TODO: document why a random atte...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...conH1Config, is_torch_available from transformers.testing_utils import (     Expectations,     get_device_propert...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `token_labels`

Occurrences: 9

Context: ...h.ones_like(input_ids).to(torch_device))          token_labels = None         if self.use_labels:             to...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `torch`

Occurrences: 16

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import AutoTokenizer, Falc...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `torch_device`

Occurrences: 9

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...1 model."""  import unittest  import pytest  from transformers import FalconH1Config, is_torch_available from tr...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `transformers.models.falcon_h1.modeling_falcon_h1`

Occurrences: 1

Context: ...izer, FalconH1ForCausalLM, FalconH1Model     from transformers.models.falcon_h1.modeling_falcon_h1 import (         FalconHybridMambaAttentionDynami...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rs import FalconH1Config, is_torch_available from transformers.testing_utils import (     Expectations,     get_device_propert...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `type_vocab_size`

Occurrences: 3

Context: ...b=8,         max_position_embeddings=512,         type_vocab_size=16,         initializer_range=0.02,         num_l...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... suite for the PyTorch FalconH1 model."""  import unittest  import pytest  from transformers import FalconH1...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `unpadded_custom_inputs`

Occurrences: 3

Context: ...his test to fail, but a full mask doesn't         unpadded_custom_inputs = {"attention_mask": None}         super().test_l...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...     past_key_values=past_key_values,             use_cache=True,         )         past_key_values = outputs...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `use_input_mask`

Occurrences: 7

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `value_cache`

Occurrences: 6

Context: ...     )         self.assertListEqual(             [value_cache.shape for value_cache in past_key_values.value_ca...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_falcon_h1.py_docs.md)

