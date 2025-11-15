# Keywords: test_modeling_rwkv.py

**File**: `tests/models/rwkv/test_modeling_rwkv.py`
**Keywords extracted**: 135

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...t.util import safe_repr  from transformers import AutoTokenizer, RwkvConfig, is_torch_available from transformers...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `RWKVIntegrationTests`

Occurrences: 1

Context: ...g_compatibility(self):         pass   @slow class RWKVIntegrationTests(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `RwkvConfig`

Occurrences: 3

Context: ...afe_repr  from transformers import AutoTokenizer, RwkvConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `RwkvModel`

Occurrences: 6

Context: ...formers import (         RwkvForCausalLM,         RwkvModel,     )   class RwkvModelTester:     def __init__(...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `RwkvModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class RwkvModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `RwkvModelTester`

Occurrences: 2

Context: ...RwkvForCausalLM,         RwkvModel,     )   class RwkvModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (RwkvModel, RwkvForCaus...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...ot isinstance(container, list):             raise TypeError("container should be a list or tuple")         el...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...      elif len(container) != 2:             raise ValueError("container should have 2 elements")          expe...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...RwkvModel,     )   class RwkvModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...rmediate_size=self.intermediate_size,             activation_function=self.hidden_act,             resid_pdrop=self.hid...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...           outputs = model(**inputs)              added_hidden_states = 1             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (RwkvModel, RwkvForCausalLM) if is_torch_availa...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `assertInterval`

Occurrences: 1

Context: ...en_size", "num_hidden_layers"]         )      def assertInterval(self, member, container, msg=None):         r""" ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `attn_pdrop`

Occurrences: 1

Context: ...resid_pdrop=self.hidden_dropout_prob,             attn_pdrop=self.attention_probs_dropout_prob,             n_...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...f __init__(         self,         parent,         batch_size=14,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...m_choices         self.scope = scope         self.bos_token_id = vocab_size - 1         self.eos_token_id = voca...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `choice_labels`

Occurrences: 4

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...        self, config_class=RwkvConfig, n_embd=37, common_properties=["hidden_size", "num_hidden_layers"]         )   ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()          (    ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=RwkvConfig, n_embd=37, common_properties=["hidden...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = RwkvModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Rw...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `create_and_check_causl_lm`

Occurrences: 2

Context: ...n_states), config.num_hidden_layers + 1)      def create_and_check_causl_lm(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `create_and_check_rwkv_model`

Occurrences: 2

Context: ...g.vocab_size = 300         return config      def create_and_check_rwkv_model(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `create_and_check_state_equivalency`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_state_equivalency(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  self.bos_token_id = vocab_size - 1         self.eos_token_id = vocab_size - 1         self.pad_token_id = voca...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `expected_max`

Occurrences: 2

Context: ...r should have 2 elements")          expected_min, expected_max = container          is_inside_interval = (min_va...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `expected_min`

Occurrences: 2

Context: ...rror("container should have 2 elements")          expected_min, expected_max = container          is_inside_inte...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `expected_output`

Occurrences: 4

Context: ..._id)      def test_simple_generate(self):         expected_output = "Hello my name is Jasmine and I am a newbie to ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ..."RWKV/rwkv-4-169m-pile"         model = RwkvModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...h_size], self.num_choices)          config = self.get_config(             gradient_checkpointing=gradient_chec...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ..._attn=reorder_and_upcast_attn,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `gradient_checkpointing`

Occurrences: 6

Context: ...     def prepare_config_and_inputs(         self, gradient_checkpointing=False, scale_attn_by_inverse_layer_idx=False, reo...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `has_attentions`

Occurrences: 12

Context: ...ip those checks         old_has_attentions = self.has_attentions         self.has_attentions = False         super...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...n_layers=2,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...mc_token_ids=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         intermed...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...size))         self.parent.assertEqual(len(result.hidden_states), config.num_hidden_layers + 1)      def create_a...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ...lse, reorder_and_upcast_attn=False     ):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `input_mask`

Occurrences: 7

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `inputs_dict`

Occurrences: 11

Context: ...ce_labels,         ) = config_and_inputs          inputs_dict = {"input_ids": input_ids}          return config...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `is_inside_interval`

Occurrences: 2

Context: ...  expected_min, expected_max = container          is_inside_interval = (min_value >= expected_min) and (max_value <= e...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...om transformers import AutoTokenizer, RwkvConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=14,         seq_length=7,         is_training=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...evice)         output = model.generate(input_ids, max_new_tokens=10)         output_sentence = self.tokenizer.deco...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `max_value`

Occurrences: 3

Context: ... if isinstance(member, torch.Tensor):             max_value, min_value = member.max().item(), member.min().it...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `mc_token_ids`

Occurrences: 4

Context: ... self.seq_length], self.type_vocab_size)          mc_token_ids = None         if self.use_mc_token_ids:         ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `min_value`

Occurrences: 3

Context: ...nce(member, torch.Tensor):             max_value, min_value = member.max().item(), member.min().item()       ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `model_class`

Occurrences: 7

Context: ...lf.model_tester, "seq_length", None)          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `model_id`

Occurrences: 4

Context: ...test.TestCase):     def setUp(self):         self.model_id = "RWKV/rwkv-4-169m-pile"         self.tokenizer ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "RWKV/rwkv-4-169m-pile"         model = RwkvMod...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `model_tester`

Occurrences: 12

Context: ...g_keys = False      def setUp(self):         self.model_tester = RwkvModelTester(self)         self.config_teste...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...ester(             self, config_class=RwkvConfig, n_embd=37, common_properties=["hidden_size", "num_hidden...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...op=self.attention_probs_dropout_prob,             n_positions=self.max_position_embeddings,             type_vo...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...puts["input_ids"].shape[0]             with torch.no_grad():                 outputs = model(**inputs)     ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `num_choices`

Occurrences: 5

Context: ...uence_label_size=2,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...e=16,         type_sequence_label_size=2,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `old_has_attentions`

Occurrences: 8

Context: ...AND config flags, let's skip those checks         old_has_attentions = self.has_attentions         self.has_attentions...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `other`

Occurrences: 1

Context: ... the attention outputs of Rwkv are different from other models         it has a shape `batch_size, seq_le...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...n, config.hidden_size],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...nput_mask, token_type_ids, *args):         config.output_hidden_states = True         model = RwkvModel(config=config)  ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `output_one`

Occurrences: 2

Context: ...        outputs = model(input_ids[:, :2])         output_one = outputs.last_hidden_state          # Using the ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `output_sentence`

Occurrences: 4

Context: ...el.generate(input_ids, max_new_tokens=10)         output_sentence = self.tokenizer.decode(output[0].tolist())      ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `output_two`

Occurrences: 2

Context: ...el(input_ids[:, 2:], state=outputs.state)         output_two = outputs.last_hidden_state          self.parent....

[View in documentation](test_modeling_rwkv.py_docs.md)

### `output_whole`

Occurrences: 2

Context: ...val()          outputs = model(input_ids)         output_whole = outputs.last_hidden_state          outputs = mo...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...  self.eos_token_id = vocab_size - 1         self.pad_token_id = vocab_size - 1      def prepare_config_and_inpu...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...vForCausalLM) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": RwkvModel, "te...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...      self.pad_token_id = vocab_size - 1      def prepare_config_and_inputs(         self, gradient_checkpointing=False, scal...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ..._two], dim=1), output_whole, atol=1e-5))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 6

Context: ...ing=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):         input_ids = ids_tensor([self...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `resid_pdrop`

Occurrences: 1

Context: ... activation_function=self.hidden_act,             resid_pdrop=self.hidden_dropout_prob,             attn_pdrop=...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_len = getattr(self.model_test...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...   input_ids = self.tokenizer("Hello my name is", return_tensors="pt").input_ids.to(torch_device)         output =...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_rwkv_model(self):         config_...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `safe_repr`

Occurrences: 3

Context: ...ense.   import unittest from unittest.util import safe_repr  from transformers import AutoTokenizer, RwkvConf...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 6

Context: ...puts(         self, gradient_checkpointing=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):      ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ... other models         it has a shape `batch_size, seq_len, hidden_size`.         """         config, inputs...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...f,         parent,         batch_size=14,         seq_length=7,         is_training=True,         use_token_ty...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `sequence_labels`

Occurrences: 4

Context: ...ize, self.num_choices], self.seq_length)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...e {}     )     test_missing_keys = False      def setUp(self):         self.model_tester = RwkvModelTeste...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ...ck_state_equivalency(*config_and_inputs)      def test_attention_outputs(self):         r"""         Overriding the test_a...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_beam_sample_generate_dict_output`

Occurrences: 2

Context: ...ame)         self.assertIsNotNone(model)      def test_beam_sample_generate_dict_output(self):         # This model has a custom attentio...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_beam_search_generate_dict_output`

Occurrences: 2

Context: ...self.has_attentions = old_has_attentions      def test_beam_search_generate_dict_output(self):         # This model has a custom attentio...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...l(self._formatMessage(msg, standardMsg))      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_greedy_generate_dict_outputs`

Occurrences: 2

Context: ...self.has_attentions = old_has_attentions      def test_greedy_generate_dict_outputs(self):         # This model has a custom attentio...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_left_padding_compatibility`

Occurrences: 1

Context: ...kip("This model doesn't support padding")     def test_left_padding_compatibility(self):         pass   @slow class RWKVIntegration...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...usalLM} if is_torch_available() else {}     )     test_missing_keys = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ig.hidden_size],             )      @slow     def test_model_from_pretrained(self):         model_name = "RWKV/rwkv-4-169m-pil...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_rwkv_lm_head_model`

Occurrences: 1

Context: ...and_check_rwkv_model(*config_and_inputs)      def test_rwkv_lm_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_rwkv_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_rwkv_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_sample_generate_dict_output`

Occurrences: 2

Context: ...self.has_attentions = old_has_attentions      def test_sample_generate_dict_output(self):         # This model has a custom attentio...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_simple_generate`

Occurrences: 1

Context: ...Tokenizer.from_pretrained(self.model_id)      def test_simple_generate(self):         expected_output = "Hello my name i...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_simple_generate_bf16`

Occurrences: 1

Context: ...tEqual(output_sentence, expected_output)      def test_simple_generate_bf16(self):         expected_output = "Hello my name i...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_state_equivalency`

Occurrences: 1

Context: ...e_and_check_causl_lm(*config_and_inputs)      def test_state_equivalency(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... RwkvConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_rwkv.py_docs.md)

### `token_labels`

Occurrences: 4

Context: ...q_length)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `token_type_ids`

Occurrences: 7

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `torch`

Occurrences: 8

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         RwkvForCa...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...nittest from unittest.util import safe_repr  from transformers import AutoTokenizer, RwkvConfig, is_torch_availa...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...utoTokenizer, RwkvConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_rwkv.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         num_labels=3,         num_choices=4,  ...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         n...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...ons and # limitations under the License.   import unittest from unittest.util import safe_repr  from transfo...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `unittest.util`

Occurrences: 1

Context: ...tations under the License.   import unittest from unittest.util import safe_repr  from transformers import AutoTo...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             use_cache=True,             bos_token_id=self.bos_token_id,...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...g=True,         use_token_type_ids=False,         use_input_mask=True,         use_labels=True,         use_mc_tok...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...e_ids=False,         use_input_mask=True,         use_labels=True,         use_mc_token_ids=True,         voca...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `use_mc_token_ids`

Occurrences: 4

Context: ...input_mask=True,         use_labels=True,         use_mc_token_ids=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_token_type_ids=False,         use_input_mask=True,         use_l...

[View in documentation](test_modeling_rwkv.py_docs.md)

### `vocab_size`

Occurrences: 11

Context: ...bels=True,         use_mc_token_ids=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_rwkv.py_docs.md)

