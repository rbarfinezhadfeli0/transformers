# Keywords: test_modeling_mamba.py

**File**: `tests/models/mamba/test_modeling_mamba.py`
**Keywords extracted**: 162

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...ed import parameterized  from transformers import AutoTokenizer, MambaConfig, is_torch_available from transformer...

[View in documentation](test_modeling_mamba.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mamba.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_mamba.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_mamba.py_docs.md)

### `MambaCache`

Occurrences: 4

Context: ...m transformers.models.mamba.modeling_mamba import MambaCache   class MambaModelTester:     def __init__(      ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `MambaConfig`

Occurrences: 3

Context: ...eterized  from transformers import AutoTokenizer, MambaConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_mamba.py_docs.md)

### `MambaIntegrationTests`

Occurrences: 1

Context: ...orward(self):         pass   @require_torch class MambaIntegrationTests(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `MambaModel`

Occurrences: 8

Context: ...ormers import (         MambaForCausalLM,         MambaModel,     )     from transformers.models.mamba.modelin...

[View in documentation](test_modeling_mamba.py_docs.md)

### `MambaModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MambaModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_mamba.py_docs.md)

### `MambaModelTester`

Occurrences: 2

Context: ...ls.mamba.modeling_mamba import MambaCache   class MambaModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_mamba.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MambaModel, MambaForCa...

[View in documentation](test_modeling_mamba.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...ot isinstance(container, list):             raise TypeError("container should be a list or tuple")         el...

[View in documentation](test_modeling_mamba.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...      elif len(container) != 2:             raise ValueError("container should have 2 elements")          expe...

[View in documentation](test_modeling_mamba.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...port MambaCache   class MambaModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_mamba.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ...en_size", "num_hidden_layers"]         )      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_mamba.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...rmediate_size=self.intermediate_size,             activation_function=self.hidden_act,             n_positions=self.max...

[View in documentation](test_modeling_mamba.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MambaModel, MambaForCausalLM) if is_torch_avai...

[View in documentation](test_modeling_mamba.py_docs.md)

### `assertInterval`

Occurrences: 1

Context: ...values.ssm_states[idx].shape, ssm_shape)      def assertInterval(self, member, container, msg=None):         r""" ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...           ])  # fmt: skip          torch.testing.assert_close(logits[0, 0, :40].cpu(), EXPECTED_LOGITS_NO_GRAD,...

[View in documentation](test_modeling_mamba.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ..._size, self.seq_length], self.vocab_size)         attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...f __init__(         self,         parent,         batch_size=14,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_mamba.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...m_choices         self.scope = scope         self.bos_token_id = vocab_size - 1         self.eos_token_id = voca...

[View in documentation](test_modeling_mamba.py_docs.md)

### `cache_params`

Occurrences: 6

Context: ...[:, -1:],             use_cache=True,             cache_params=outputs.cache_params,             cache_position=...

[View in documentation](test_modeling_mamba.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ...[:, :-1],             use_cache=True,             cache_position=torch.arange(0, config.conv_kernel, device=input_...

[View in documentation](test_modeling_mamba.py_docs.md)

### `check_equivalence`

Occurrences: 5

Context: ...epare_config_and_inputs_for_common()          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_mamba.py_docs.md)

### `choice_labels`

Occurrences: 4

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_mamba.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...       self, config_class=MambaConfig, n_embd=37, common_properties=["hidden_size", "num_hidden_layers"]         )   ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ..._tests()      def test_mamba_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=MambaConfig, n_embd=37, common_properties=["hidde...

[View in documentation](test_modeling_mamba.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...odel_tester = MambaModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Ma...

[View in documentation](test_modeling_mamba.py_docs.md)

### `conv_kernel`

Occurrences: 6

Context: ...            cache_position=torch.arange(0, config.conv_kernel, device=input_ids.device),         )         outp...

[View in documentation](test_modeling_mamba.py_docs.md)

### `conv_shape`

Occurrences: 2

Context: ...tIsInstance(past_key_values, MambaCache)          conv_shape = (batch_size, config.intermediate_size, config.c...

[View in documentation](test_modeling_mamba.py_docs.md)

### `conv_states`

Occurrences: 5

Context: ...rue(config.num_hidden_layers, len(past_key_values.conv_states))          for idx in range(len(past_key_values.c...

[View in documentation](test_modeling_mamba.py_docs.md)

### `create_and_check_causal_lm`

Occurrences: 2

Context: ...n_states), config.num_hidden_layers + 1)      def create_and_check_causal_lm(self, config, input_ids, *args):         model = ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `create_and_check_mamba_cached_slow_forward_and_backwards`

Occurrences: 2

Context: ...decoding more than 1 token neither do we      def create_and_check_mamba_cached_slow_forward_and_backwards(         self, config, input_ids, *args, gradient...

[View in documentation](test_modeling_mamba.py_docs.md)

### `create_and_check_mamba_lm_head_forward_and_backwards`

Occurrences: 2

Context: ...lf.hidden_size))         loss.backward()      def create_and_check_mamba_lm_head_forward_and_backwards(         self, config, input_ids, *args, gradient...

[View in documentation](test_modeling_mamba.py_docs.md)

### `create_and_check_mamba_model`

Occurrences: 2

Context: ...g.vocab_size = 300         return config      def create_and_check_mamba_model(self, config, input_ids, *args):         config.o...

[View in documentation](test_modeling_mamba.py_docs.md)

### `create_and_check_state_equivalency`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_state_equivalency(self, config, input_ids, *args):         model = ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `dict_inputs`

Occurrences: 10

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_mamba.py_docs.md)

### `dict_iterable_value`

Occurrences: 4

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `dict_object`

Occurrences: 9

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_mamba.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_mamba.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...(device)          out = model.generate(input_ids, do_sample=False, use_cache=True, max_new_tokens=10)        ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...130m-hf")         tokenizer.pad_token = tokenizer.eos_token          model = MambaForCausalLM.from_pretrained...

[View in documentation](test_modeling_mamba.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  self.bos_token_id = vocab_size - 1         self.eos_token_id = vocab_size - 1         self.pad_token_id = voca...

[View in documentation](test_modeling_mamba.py_docs.md)

### `expected_max`

Occurrences: 2

Context: ...r should have 2 elements")          expected_min, expected_max = container          is_inside_interval = (min_va...

[View in documentation](test_modeling_mamba.py_docs.md)

### `expected_min`

Occurrences: 2

Context: ...rror("container should have 2 elements")          expected_min, expected_max = container          is_inside_inte...

[View in documentation](test_modeling_mamba.py_docs.md)

### `expected_output`

Occurrences: 11

Context: ...generate_cuda_kernels_tiny(self, device):         expected_output = "Hello my name is John and I am a newbie to the...

[View in documentation](test_modeling_mamba.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...from_pretrained(self):         model = MambaModel.from_pretrained("hf-internal-testing/mamba-130m")         self.as...

[View in documentation](test_modeling_mamba.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...h_size], self.num_choices)          config = self.get_config(             gradient_checkpointing=gradient_chec...

[View in documentation](test_modeling_mamba.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...ings=self.tie_word_embeddings,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `gradient_checkpointing`

Occurrences: 10

Context: ...     def prepare_config_and_inputs(         self, gradient_checkpointing=False, scale_attn_by_inverse_layer_idx=False, reo...

[View in documentation](test_modeling_mamba.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 2

Context: ...     if gradient_checkpointing:             model.gradient_checkpointing_enable()          # create cache         cache = model(i...

[View in documentation](test_modeling_mamba.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...aForCausalLM) if is_torch_available() else ()     has_attentions = False  # Mamba does not support attentions     ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...n_layers=2,         intermediate_size=32,         hidden_act="silu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...diate_size=32,         hidden_act="silu",         hidden_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         intermed...

[View in documentation](test_modeling_mamba.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...size))         self.parent.assertEqual(len(result.hidden_states), config.num_hidden_layers + 1)      def create_a...

[View in documentation](test_modeling_mamba.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_mamba.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ..._hidden_states": True})      @unittest.skip("The `input_embeds` when fed don't produce the same results.")     d...

[View in documentation](test_modeling_mamba.py_docs.md)

### `input_ids`

Occurrences: 48

Context: ...lse, reorder_and_upcast_attn=False     ):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `inputs_dict`

Occurrences: 11

Context: ...     ) = self.prepare_config_and_inputs()         inputs_dict = {"input_ids": input_ids, "attention_mask": atte...

[View in documentation](test_modeling_mamba.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ...den_size=32,         num_hidden_layers=2,         intermediate_size=32,         hidden_act="silu",         hidden_dro...

[View in documentation](test_modeling_mamba.py_docs.md)

### `is_inside_interval`

Occurrences: 2

Context: ...  expected_min, expected_max = container          is_inside_interval = (min_value >= expected_min) and (max_value <= e...

[View in documentation](test_modeling_mamba.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...m transformers import AutoTokenizer, MambaConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_mamba.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=14,         seq_length=7,         is_training=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_mamba.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_mamba.py_docs.md)

### `max_batch_size`

Occurrences: 1

Context: ...2 dtype         cache_params = MambaCache(config, max_batch_size=input_ids.size(0), dtype=torch.float32, device=to...

[View in documentation](test_modeling_mamba.py_docs.md)

### `max_new_tokens`

Occurrences: 7

Context: ...erate(input_ids, do_sample=False, use_cache=True, max_new_tokens=10)         output_sentence = tokenizer.decode(ou...

[View in documentation](test_modeling_mamba.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...="silu",         hidden_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_mamba.py_docs.md)

### `max_value`

Occurrences: 3

Context: ... if isinstance(member, torch.Tensor):             max_value, min_value = member.max().item(), member.min().it...

[View in documentation](test_modeling_mamba.py_docs.md)

### `min_value`

Occurrences: 3

Context: ...nce(member, torch.Tensor):             max_value, min_value = member.max().item(), member.min().item()       ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...ive_check(tuple_output, dict_output)          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_mamba.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...test.TestCase):     def setUp(self):         self.model_id = "state-spaces/mamba-2.8b-hf"         self.token...

[View in documentation](test_modeling_mamba.py_docs.md)

### `model_tester`

Occurrences: 16

Context: ... else {}     )      def setUp(self):         self.model_tester = MambaModelTester(self)         self.config_test...

[View in documentation](test_modeling_mamba.py_docs.md)

### `modeling_mamba`

Occurrences: 1

Context: ...baModel,     )     from transformers.models.mamba.modeling_mamba import MambaCache   class MambaModelTester:     d...

[View in documentation](test_modeling_mamba.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...ster(             self, config_class=MambaConfig, n_embd=37, common_properties=["hidden_size", "num_hidden...

[View in documentation](test_modeling_mamba.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ... activation_function=self.hidden_act,             n_positions=self.max_position_embeddings,             type_vo...

[View in documentation](test_modeling_mamba.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ts, additional_kwargs={}):             with torch.no_grad():                 tuple_output = model(**tuple_i...

[View in documentation](test_modeling_mamba.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...uence_label_size=2,         num_labels=3,         num_choices=4,         scope=None,         tie_word_embedding...

[View in documentation](test_modeling_mamba.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         intermediate_size=32,         hidden_a...

[View in documentation](test_modeling_mamba.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...e=16,         type_sequence_label_size=2,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...l(self, config, input_ids, *args):         config.output_hidden_states = True         model = MambaModel(config=config) ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `output_one`

Occurrences: 2

Context: ...rnel, device=input_ids.device),         )         output_one = outputs.last_hidden_state          # Using the ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `output_sentence`

Occurrences: 14

Context: ...False, use_cache=True, max_new_tokens=10)         output_sentence = tokenizer.decode(out[0, :])         self.assert...

[View in documentation](test_modeling_mamba.py_docs.md)

### `output_two`

Occurrences: 2

Context: ... + 1, device=input_ids.device),         )         output_two = outputs.last_hidden_state          self.parent....

[View in documentation](test_modeling_mamba.py_docs.md)

### `output_whole`

Occurrences: 2

Context: ...val()          outputs = model(input_ids)         output_whole = outputs.last_hidden_state          outputs = mo...

[View in documentation](test_modeling_mamba.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...d("state-spaces/mamba-130m-hf")         tokenizer.pad_token = tokenizer.eos_token          model = MambaForCa...

[View in documentation](test_modeling_mamba.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...  self.eos_token_id = vocab_size - 1         self.pad_token_id = vocab_size - 1         self.tie_word_embeddings...

[View in documentation](test_modeling_mamba.py_docs.md)

### `parameterized`

Occurrences: 7

Context: ...nittest.util import safe_repr  import pytest from parameterized import parameterized  from transformers import Au...

[View in documentation](test_modeling_mamba.py_docs.md)

### `past_key_values`

Occurrences: 6

Context: ...ck_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstan...

[View in documentation](test_modeling_mamba.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ort attentions     test_missing_keys = False      pipeline_model_mapping = (         {"feature-extraction": MambaModel, "t...

[View in documentation](test_modeling_mamba.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 8

Context: ...ie_word_embeddings = tie_word_embeddings      def prepare_config_and_inputs(         self, gradient_checkpointing=False, scal...

[View in documentation](test_modeling_mamba.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ab_size))         result.loss.backward()      def prepare_config_and_inputs_for_common(self):         (             config,             ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...ttest from unittest.util import safe_repr  import pytest from parameterized import parameterized  from tra...

[View in documentation](test_modeling_mamba.py_docs.md)

### `recursive_check`

Occurrences: 6

Context: ...dditional_kwargs).to_tuple()                  def recursive_check(tuple_object, dict_object):                     i...

[View in documentation](test_modeling_mamba.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 4

Context: ...ing=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):         input_ids = ids_tensor([self...

[View in documentation](test_modeling_mamba.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_mamba.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...             tuple_output = model(**tuple_inputs, return_dict=False, **additional_kwargs)                 dict_...

[View in documentation](test_modeling_mamba.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             dict_inputs = self._prepare_for...

[View in documentation](test_modeling_mamba.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...  input_ids = tokenizer("Hey how are you doing?", return_tensors="pt")["input_ids"].to(device)          out = mode...

[View in documentation](test_modeling_mamba.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_mamba_model(self):         config...

[View in documentation](test_modeling_mamba.py_docs.md)

### `safe_repr`

Occurrences: 3

Context: ...ense.   import unittest from unittest.util import safe_repr  import pytest from parameterized import paramete...

[View in documentation](test_modeling_mamba.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 4

Context: ...puts(         self, gradient_checkpointing=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):      ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...f,         parent,         batch_size=14,         seq_length=7,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_mamba.py_docs.md)

### `sequence_labels`

Occurrences: 4

Context: ...r([self.batch_size, self.seq_length], 1)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_mamba.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...M} if is_torch_available() else {}     )      def setUp(self):         self.model_tester = MambaModelTest...

[View in documentation](test_modeling_mamba.py_docs.md)

### `slow_forward`

Occurrences: 1

Context: ...nput_ids)         outputs = model.layers[0].mixer.slow_forward(             token_emb, cache, cache_position=tor...

[View in documentation](test_modeling_mamba.py_docs.md)

### `ssm_shape`

Occurrences: 2

Context: ...ig.intermediate_size, config.conv_kernel)         ssm_shape = (batch_size, config.intermediate_size, config.s...

[View in documentation](test_modeling_mamba.py_docs.md)

### `ssm_states`

Occurrences: 3

Context: ...ape)             self.assertEqual(past_key_values.ssm_states[idx].shape, ssm_shape)      def assertInterval(se...

[View in documentation](test_modeling_mamba.py_docs.md)

### `state_size`

Occurrences: 1

Context: ...e = (batch_size, config.intermediate_size, config.state_size)          self.assertTrue(config.num_hidden_layer...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_beam_sample_generate`

Occurrences: 1

Context: ...hen fed don't produce the same results.")     def test_beam_sample_generate(self):         pass      def test_dtype_mismatch_...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_compile_mamba_cache`

Occurrences: 1

Context: ...@slow     @pytest.mark.torch_compile_test     def test_compile_mamba_cache(self):         expected_output = "Hello my name i...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...l(self._formatMessage(msg, standardMsg))      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_dtype_mismatch_handled_in_cache`

Occurrences: 1

Context: ...beam_sample_generate(self):         pass      def test_dtype_mismatch_handled_in_cache(self):         config, input_ids, *args = self.mo...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_mamba_cached_slow_forward_and_backwards`

Occurrences: 1

Context: ...ck_state_equivalency(*config_and_inputs)      def test_mamba_cached_slow_forward_and_backwards(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_mamba_lm_head_forward_and_backwards`

Occurrences: 1

Context: ...orward_and_backwards(*config_and_inputs)      def test_mamba_lm_head_forward_and_backwards(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_mamba_lm_head_model`

Occurrences: 1

Context: ...nd_check_mamba_model(*config_and_inputs)      def test_mamba_lm_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_mamba_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_mamba_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ... = False  # Mamba does not support attentions     test_missing_keys = False      pipeline_model_mapping = (         {...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ..._backwards(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model = MambaModel.from_pretrained...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...0m")         self.assertIsNotNone(model)      def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ....skip("Mamba models do not support DDP.")     def test_multi_gpu_data_parallel_forward(self):         pass   @require_torch class MambaI...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_simple_generate`

Occurrences: 1

Context: ...rized.expand([(torch_device,), ("cpu",)])     def test_simple_generate(self, device):         tokenizer = AutoTokenizer....

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_simple_generate_cuda_kernels_big`

Occurrences: 1

Context: ...nd([(torch_device,), ("cpu",)])     @slow     def test_simple_generate_cuda_kernels_big(self, device):         expected_output = "Hello m...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_simple_generate_cuda_kernels_mid`

Occurrences: 1

Context: ...nd([(torch_device,), ("cpu",)])     @slow     def test_simple_generate_cuda_kernels_mid(self, device):         expected_output = "Hello m...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_simple_generate_cuda_kernels_small`

Occurrences: 1

Context: ...nd([(torch_device,), ("cpu",)])     @slow     def test_simple_generate_cuda_kernels_small(self, device):         expected_output = "Hello m...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_simple_generate_cuda_kernels_tiny`

Occurrences: 1

Context: ...rized.expand([(torch_device,), ("cpu",)])     def test_simple_generate_cuda_kernels_tiny(self, device):         expected_output = "Hello m...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_state_equivalency`

Occurrences: 1

Context: ..._and_check_causal_lm(*config_and_inputs)      def test_state_equivalency(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mamba.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_mamba.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...MambaConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_mamba.py_docs.md)

### `tie_word_embeddings`

Occurrences: 5

Context: ...       num_choices=4,         scope=None,         tie_word_embeddings=True,     ):         self.parent = parent        ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ct_inputs, return_dict=True, **additional_kwargs).to_tuple()                  def recursive_check(tuple_obje...

[View in documentation](test_modeling_mamba.py_docs.md)

### `token_emb`

Occurrences: 2

Context: ...       cache.reset()          # use cache         token_emb = model.embeddings(input_ids)         outputs = m...

[View in documentation](test_modeling_mamba.py_docs.md)

### `token_labels`

Occurrences: 4

Context: ...ngth], 1)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_mamba.py_docs.md)

### `torch`

Occurrences: 30

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MambaForC...

[View in documentation](test_modeling_mamba.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...nce, expected_output)      @slow     @pytest.mark.torch_compile_test     def test_compile_mamba_cache(self):         e...

[View in documentation](test_modeling_mamba.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_mamba.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...est from parameterized import parameterized  from transformers import AutoTokenizer, MambaConfig, is_torch_avail...

[View in documentation](test_modeling_mamba.py_docs.md)

### `transformers.models.mamba.modeling_mamba`

Occurrences: 1

Context: ...baForCausalLM,         MambaModel,     )     from transformers.models.mamba.modeling_mamba import MambaCache   class MambaModelTester:     d...

[View in documentation](test_modeling_mamba.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...toTokenizer, MambaConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_mamba.py_docs.md)

### `tuple_inputs`

Occurrences: 10

Context: ...or_common()          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `tuple_iterable_value`

Occurrences: 4

Context: ...  # MODIFIED PART END                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_mamba.py_docs.md)

### `tuple_object`

Occurrences: 13

Context: ...).to_tuple()                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_mamba.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_mamba.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         num_labels=3,         num_choices=4,  ...

[View in documentation](test_modeling_mamba.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         n...

[View in documentation](test_modeling_mamba.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...ons and # limitations under the License.   import unittest from unittest.util import safe_repr  import pytes...

[View in documentation](test_modeling_mamba.py_docs.md)

### `unittest.util`

Occurrences: 1

Context: ...tations under the License.   import unittest from unittest.util import safe_repr  import pytest from parameterize...

[View in documentation](test_modeling_mamba.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...type_vocab_size=self.type_vocab_size,             use_cache=True,             bos_token_id=self.bos_token_id,...

[View in documentation](test_modeling_mamba.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_mamba.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...s_training=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_mamba.py_docs.md)

