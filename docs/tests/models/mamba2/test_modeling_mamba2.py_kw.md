# Keywords: test_modeling_mamba2.py

**File**: `tests/models/mamba2/test_modeling_mamba2.py`
**Keywords extracted**: 164

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...ense.   import unittest  from transformers import AutoTokenizer, Mamba2Config, is_torch_available from transforme...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...m_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `Mamba2Cache`

Occurrences: 3

Context: ...transformers.models.mamba2.modeling_mamba2 import Mamba2Cache, Mamba2Mixer   class Mamba2ConfigTester(ConfigTes...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `Mamba2ConfigTester`

Occurrences: 2

Context: ...ng_mamba2 import Mamba2Cache, Mamba2Mixer   class Mamba2ConfigTester(ConfigTester):     def _create_config(self, hidde...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `Mamba2IntegrationTest`

Occurrences: 1

Context: ...   @require_torch @slow @require_read_token class Mamba2IntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `Mamba2ModelTest`

Occurrences: 1

Context: ...ow, atol=1e-3, rtol=1e-3))   @require_torch class Mamba2ModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `Mamba2ModelTester`

Occurrences: 2

Context: ...        return super().run_common_tests()   class Mamba2ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Mamba2Model, Mamba2For...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...head_dim=2)         with self.parent.assertRaises(ValueError):             self._create_config(hidden_size=2, ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...common_tests()   class Mamba2ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ...en_size", "num_hidden_layers"]         )      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `_create_config`

Occurrences: 6

Context: ...  class Mamba2ConfigTester(ConfigTester):     def _create_config(self, hidden_size: int, num_heads: int, expand: i...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...hidden_layers=self.num_hidden_layers,             activation_function=self.hidden_act,             n_positions=self.max...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Mamba2Model, Mamba2ForCausalLM) if is_torch_av...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...xer(hidden_states)                  torch.testing.assert_close(out_train, out_eval, rtol=1e-3, atol=1e-3) ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...ze)          # Only left padding is valid         attention_mask = torch.ones(size=(self.batch_size, self.seq_leng...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ...se_cache=True)         batched_output = tokenizer.batch_decode(batched_gen, skip_special_tokens=True)          #...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=14,         num_heads=8,         n_groups=8,     ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `batched_gen`

Occurrences: 4

Context: ..."pt", padding="longest").to(torch_device)         batched_gen = model.generate(**tokenized_prompts, max_new_tok...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `batched_output`

Occurrences: 4

Context: ...ompts, max_new_tokens=30, use_cache=True)         batched_output = tokenizer.batch_decode(batched_gen, skip_specia...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...m_choices         self.scope = scope         self.bos_token_id = vocab_size - 1         self.eos_token_id = voca...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `cache_params`

Occurrences: 2

Context: ...[:, -1:],             use_cache=True,             cache_params=outputs.cache_params,             cache_position=...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `cache_position`

Occurrences: 2

Context: ...[:, :-1],             use_cache=True,             cache_position=torch.arange(0, config.conv_kernel, device=input_...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `check_equivalence`

Occurrences: 5

Context: ...epare_config_and_inputs_for_common()          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `choice_labels`

Occurrences: 4

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `chunk_size`

Occurrences: 5

Context: ...       head_dim=8,         conv_kernel=4,         chunk_size=8,         seq_length=7,         is_training=True...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...      self, config_class=Mamba2Config, n_embd=37, common_properties=["hidden_size", "num_hidden_layers"]         )   ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `config_and_inputs`

Occurrences: 7

Context: ...hape)      def test_mamba2_caching(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...t_dict["head_dim"] = head_dim         return self.config_class(**_input_dict)      def test_hidden_size_compatib...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...del_tester = Mamba2ModelTester(self)         self.config_tester = Mamba2ConfigTester(             self, config_cl...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `conv_kernel`

Occurrences: 9

Context: ...        state_size=2,         head_dim=8,         conv_kernel=4,         chunk_size=8,         seq_length=7,   ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `conv_shape`

Occurrences: 2

Context: ...size = config.expand * config.hidden_size         conv_shape = (             config.num_hidden_layers,        ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `conv_states`

Occurrences: 3

Context: ...e_size)          self.assertEqual(past_key_values.conv_states.shape, conv_shape)         self.assertEqual(past_...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `create_and_check_mamba2_caching`

Occurrences: 2

Context: ..._ids}         return config, inputs_dict      def create_and_check_mamba2_caching(self, config, input_ids, attention_mask, *args): ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `create_and_check_mamba2_slow_vs_fast_forward`

Occurrences: 3

Context: ...t_whole, atol=1e-3, rtol=1e-3)         )      def create_and_check_mamba2_slow_vs_fast_forward(self, config, input_ids, *args, gradient_checkpoi...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `cuda_kernels_forward`

Occurrences: 1

Context: ...ids)         outputs_fast = model.layers[0].mixer.cuda_kernels_forward(token_emb)         outputs_slow = model.layers[0]...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `device_type`

Occurrences: 1

Context: ...torch.manual_seed(42)         with torch.autocast(device_type=torch_device, dtype=dtype):             with torc...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `dict_inputs`

Occurrences: 10

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `dict_iterable_value`

Occurrences: 4

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `dict_object`

Occurrences: 9

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...       )          out = model.generate(input_ids, do_sample=False, use_cache=True, max_new_tokens=30)        ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...  self.bos_token_id = vocab_size - 1         self.eos_token_id = vocab_size - 1         self.pad_token_id = voca...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...l-7B-v0.1"         self.tokenizer = AutoTokenizer.from_pretrained(self.model_id, from_slow=True, legacy=False)     ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...er = AutoTokenizer.from_pretrained(self.model_id, from_slow=True, legacy=False)         self.prompt = ("[INST...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `generation`

Occurrences: 14

Context: ...nv1d_available, is_mamba_2_ssm_available  from ...generation.test_utils import GenerationTesterMixin from ...t...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config(             gradient_checkpointing=gradient_chec...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...   ground_truth_sentence = ground_truth_sentences.get_expectation()         self.assertEqual(output_sentence, groun...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 8

Context: ...     def prepare_config_and_inputs(         self, gradient_checkpointing=False, scale_attn_by_inverse_layer_idx=False, reo...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...     if gradient_checkpointing:             model.gradient_checkpointing_enable()          token_emb = model.embeddings(input_ids...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `ground_truth_sentence`

Occurrences: 2

Context: ...""",             }         )  # fmt: skip         ground_truth_sentence = ground_truth_sentences.get_expectation()       ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `ground_truth_sentences`

Occurrences: 2

Context: ...utput_sentence = tokenizer.decode(out[0])         ground_truth_sentences = Expectations(             {                 ("x...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...2ForCausalLM) if is_torch_available() else ()     has_attentions = False  # Mamba does not support attentions     ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `head_dim`

Occurrences: 15

Context: ...f, hidden_size: int, num_heads: int, expand: int, head_dim: int):         _input_dict = self.inputs_dict.cop...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...den_size=32,         num_hidden_layers=2,         hidden_act="silu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...dden_layers=2,         hidden_act="silu",         hidden_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ...ester(ConfigTester):     def _create_config(self, hidden_size: int, num_heads: int, expand: int, head_dim: int)...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ...ig, layer_idx=0).to(torch_device)                 hidden_states = torch.rand(size=(B, T, D), dtype=dtype, device=...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `ids_tensor`

Occurrences: 5

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...slow,     torch_device, ) from transformers.utils.import_utils import is_causal_conv1d_available, is_mamba_2_ssm...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `index_gen`

Occurrences: 4

Context: ...ue)          # individual generation          for index_gen, individual_prompt in enumerate(prompt):         ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `individual_gen`

Occurrences: 4

Context: ..., padding="longest").to(torch_device)             individual_gen = model.generate(**inputs, max_new_tokens=30, use...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `individual_output`

Occurrences: 4

Context: ...s, max_new_tokens=30, use_cache=True)             individual_output = tokenizer.batch_decode(individual_gen, skip_spe...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `individual_prompt`

Occurrences: 4

Context: ...  # individual generation          for index_gen, individual_prompt in enumerate(prompt):             inputs = tokeni...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `input_ids`

Occurrences: 17

Context: ...lse, reorder_and_upcast_attn=False     ):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `inputs_dict`

Occurrences: 12

Context: ...: int, head_dim: int):         _input_dict = self.inputs_dict.copy()         _input_dict["hidden_size"] = hidde...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...IsInstance(past_key_values, Mamba2Cache)          intermediate_size = config.expand * config.hidden_size         conv...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `is_causal_conv1d_available`

Occurrences: 2

Context: ...ce, ) from transformers.utils.import_utils import is_causal_conv1d_available, is_mamba_2_ssm_available  from ...generation.tes...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ... transformers import AutoTokenizer, Mamba2Config, is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...      chunk_size=8,         seq_length=7,         is_training=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...= model(input_ids, attention_mask=attention_mask).last_hidden_state          outputs = model(             input_ids[:...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `layer_idx`

Occurrences: 1

Context: ...ad():                 mixer = Mamba2Mixer(config, layer_idx=0).to(torch_device)                 hidden_states...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...en_size=768, expand=2, n_groups=1)          torch.manual_seed(42)         with torch.autocast(device_type=torch...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `max_new_tokens`

Occurrences: 5

Context: ...erate(input_ids, do_sample=False, use_cache=True, max_new_tokens=30)         output_sentence = tokenizer.decode(ou...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...="silu",         hidden_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...ive_check(tuple_output, dict_output)          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `model_id`

Occurrences: 5

Context: ...test.TestCase):     def setUp(self):         self.model_id = "mistralai/Mamba-Codestral-7B-v0.1"         sel...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `model_tester`

Occurrences: 8

Context: ... else {}     )      def setUp(self):         self.model_tester = Mamba2ModelTester(self)         self.config_tes...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...ter(             self, config_class=Mamba2Config, n_embd=37, common_properties=["hidden_size", "num_hidden...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `n_groups`

Occurrences: 9

Context: ...      batch_size=14,         num_heads=8,         n_groups=8,         state_size=2,         head_dim=8,     ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ... activation_function=self.hidden_act,             n_positions=self.max_position_embeddings,             type_vo...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ts, additional_kwargs={}):             with torch.no_grad():                 tuple_output = model(**tuple_i...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...uence_label_size=2,         num_labels=3,         num_choices=4,         scope=None,         tie_word_embedding...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `num_heads`

Occurrences: 15

Context: ...):     def _create_config(self, hidden_size: int, num_heads: int, expand: int, head_dim: int):         _input...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         hidden_act="silu",         hidden_drop...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...e=16,         type_sequence_label_size=2,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `out_eval`

Occurrences: 2

Context: ...es)                  mixer.eval()                 out_eval = mixer(hidden_states)                  torch.tes...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `out_train`

Occurrences: 2

Context: ...e)                  mixer.train()                 out_train = mixer(hidden_states)                  mixer.eva...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...k_equivalence(model, tuple_inputs, dict_inputs, {"output_hidden_states": True})              tuple_inputs = self._prepar...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `output_one`

Occurrences: 2

Context: ...rnel, device=input_ids.device),         )         output_one = outputs.last_hidden_state          # Using the ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `output_sentence`

Occurrences: 2

Context: ...False, use_cache=True, max_new_tokens=30)         output_sentence = tokenizer.decode(out[0])         ground_truth_s...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `output_two`

Occurrences: 2

Context: ... + 1, device=input_ids.device),         )         output_two = outputs.last_hidden_state          self.parent....

[View in documentation](test_modeling_mamba2.py_docs.md)

### `output_whole`

Occurrences: 2

Context: ...el.to(torch_device)         model.eval()          output_whole = model(input_ids, attention_mask=attention_mask)...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `outputs_fast`

Occurrences: 2

Context: ...  token_emb = model.embeddings(input_ids)         outputs_fast = model.layers[0].mixer.cuda_kernels_forward(toke...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `outputs_slow`

Occurrences: 2

Context: ...[0].mixer.cuda_kernels_forward(token_emb)         outputs_slow = model.layers[0].mixer.torch_forward(token_emb) ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...  self.eos_token_id = vocab_size - 1         self.pad_token_id = vocab_size - 1         self.tie_word_embeddings...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...ck_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstan...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ort attentions     test_missing_keys = False      pipeline_model_mapping = (         {"feature-extraction": Mamba2Model, "...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...ie_word_embeddings = tie_word_embeddings      def prepare_config_and_inputs(         self, gradient_checkpointing=False, scal...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ings=self.tie_word_embeddings,         )      def prepare_config_and_inputs_for_common(self):         (             config,             ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `recursive_check`

Occurrences: 6

Context: ...dditional_kwargs).to_tuple()                  def recursive_check(tuple_object, dict_object):                     i...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 1

Context: ...ing=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):         input_ids = ids_tensor([self...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `require_read_token`

Occurrences: 5

Context: ...mers.testing_utils import (     Expectations,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...t (     Expectations,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ...s,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_mamba2.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...             tuple_output = model(**tuple_inputs, return_dict=False, **additional_kwargs)                 dict_...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             dict_inputs = self._prepare_for...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...INST]Write a hello world program in C++.[/INST]", return_tensors="pt")["input_ids"].to(             torch_device  ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...ze=4, num_heads=2, expand=4, head_dim=2)      def run_common_tests(self):         self.test_hidden_size_compatibilit...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 1

Context: ...puts(         self, gradient_checkpointing=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):      ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...     conv_kernel=4,         chunk_size=8,         seq_length=7,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `sequence_labels`

Occurrences: 4

Context: ....long)         attention_mask[0, :1] = 0          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...M} if is_torch_available() else {}     )      def setUp(self):         self.model_tester = Mamba2ModelTes...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...ched_output = tokenizer.batch_decode(batched_gen, skip_special_tokens=True)          # individual generation          f...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `ssm_shape`

Occurrences: 2

Context: ...            config.conv_kernel,         )         ssm_shape = (config.num_hidden_layers, batch_size, config.n...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `ssm_states`

Occurrences: 3

Context: ...v_shape)         self.assertEqual(past_key_values.ssm_states.shape, ssm_shape)      def test_mamba2_caching(se...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `state_size`

Occurrences: 7

Context: ...         num_heads=8,         n_groups=8,         state_size=2,         head_dim=8,         conv_kernel=4,    ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_batched_equivalence_with_cache`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_batched_equivalence_with_cache(self):         """         Verifies that batched ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_batched_equivalence_without_cache`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_batched_equivalence_without_cache(self):         """         Verifies that batched ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_hidden_size_compatibility`

Occurrences: 2

Context: ... return self.config_class(**_input_dict)      def test_hidden_size_compatibility(self):         self._create_config(hidden_size=2,...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_mamba2_caching`

Occurrences: 1

Context: ..._key_values.ssm_states.shape, ssm_shape)      def test_mamba2_caching(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_mamba2_mixer_train_vs_eval_equivalence`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_mamba2_mixer_train_vs_eval_equivalence(self):         # Based on https://github.com/sust...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_mamba2_slow_vs_fast_forward`

Occurrences: 1

Context: ...check_mamba2_caching(*config_and_inputs)      def test_mamba2_slow_vs_fast_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_mamba2_slow_vs_fast_forward_grouped`

Occurrences: 1

Context: ....com/huggingface/transformers/pull/37533/     def test_mamba2_slow_vs_fast_forward_grouped(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ... = False  # Mamba does not support attentions     test_missing_keys = False      pipeline_model_mapping = (         {...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...ata_parallel_forward(self):         pass      def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...ould be necessary (and costly) for that")     def test_multi_gpu_data_parallel_forward(self):         pass      def test_model_outputs_e...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_simple_generate`

Occurrences: 1

Context: ...e_read_token     @slow     @require_torch     def test_simple_generate(self):         """         Simple generate test t...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ble, is_mamba_2_ssm_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...amba2Config, is_torch_available from transformers.testing_utils import (     Expectations,     require_read_token...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 5

Context: ...       num_choices=4,         scope=None,         tie_word_embeddings=False,     ):         self.parent = parent       ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ct_inputs, return_dict=True, **additional_kwargs).to_tuple()                  def recursive_check(tuple_obje...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `token_emb`

Occurrences: 3

Context: ...   model.gradient_checkpointing_enable()          token_emb = model.embeddings(input_ids)         outputs_fas...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `token_labels`

Occurrences: 4

Context: ..., :1] = 0          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `tokenized_prompts`

Occurrences: 4

Context: ...eos_token_id         # batched generation         tokenized_prompts = tokenizer(prompt, return_tensors="pt", padding=...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `torch`

Occurrences: 26

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         Mamba2For...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, ) from transformers.utils.import_utils import is...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `torch_forward`

Occurrences: 1

Context: ...emb)         outputs_slow = model.layers[0].mixer.torch_forward(token_emb)          self.parent.assertTrue(torch....

[View in documentation](test_modeling_mamba2.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ations under the License.   import unittest  from transformers import AutoTokenizer, Mamba2Config, is_torch_avai...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `transformers.models.mamba2.modeling_mamba2`

Occurrences: 1

Context: ...2ForCausalLM,         Mamba2Model,     )     from transformers.models.mamba2.modeling_mamba2 import Mamba2Cache, Mamba2Mixer   class Mamba2Con...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...oTokenizer, Mamba2Config, is_torch_available from transformers.testing_utils import (     Expectations,     require_read_token...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...h_accelerator,     slow,     torch_device, ) from transformers.utils.import_utils import is_causal_conv1d_available, is_mamba_2_ssm...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `tuple_inputs`

Occurrences: 10

Context: ...or_common()          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `tuple_iterable_value`

Occurrences: 4

Context: ...  # MODIFIED PART END                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `tuple_object`

Occurrences: 13

Context: ...).to_tuple()                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         num_labels=3,         num_choices=4,  ...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         n...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ons and # limitations under the License.   import unittest  from transformers import AutoTokenizer, Mamba2Co...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `use_cache`

Occurrences: 8

Context: ...type_vocab_size=self.type_vocab_size,             use_cache=True,             bos_token_id=self.bos_token_id,...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_mamba2.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...s_training=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_mamba2.py_docs.md)

