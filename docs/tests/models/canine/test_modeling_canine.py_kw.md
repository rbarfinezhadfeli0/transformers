# Keywords: test_modeling_canine.py

**File**: `tests/models/canine/test_modeling_canine.py`
**Keywords extracted**: 143

---

## Keyword Index

### `CanineConfig`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import CanineConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_canine.py_docs.md)

### `CanineForMultipleChoice`

Occurrences: 3

Context: ...ort torch      from transformers import (         CanineForMultipleChoice,         CanineForQuestionAnswering,         Cani...

[View in documentation](test_modeling_canine.py_docs.md)

### `CanineForQuestionAnswering`

Occurrences: 4

Context: ...import (         CanineForMultipleChoice,         CanineForQuestionAnswering,         CanineForSequenceClassification,        ...

[View in documentation](test_modeling_canine.py_docs.md)

### `CanineForSequenceClassification`

Occurrences: 5

Context: ...oice,         CanineForQuestionAnswering,         CanineForSequenceClassification,         CanineForTokenClassification,         Ca...

[View in documentation](test_modeling_canine.py_docs.md)

### `CanineForTokenClassification`

Occurrences: 4

Context: ...         CanineForSequenceClassification,         CanineForTokenClassification,         CanineModel,     )   class CanineModelTe...

[View in documentation](test_modeling_canine.py_docs.md)

### `CanineModel`

Occurrences: 6

Context: ...on,         CanineForTokenClassification,         CanineModel,     )   class CanineModelTester:     def __init_...

[View in documentation](test_modeling_canine.py_docs.md)

### `CanineModelIntegrationTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class CanineModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_canine.py_docs.md)

### `CanineModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class CanineModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_canine.py_docs.md)

### `CanineModelTester`

Occurrences: 2

Context: ...lassification,         CanineModel,     )   class CanineModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_canine.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_canine.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_canine.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_canine.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_canine.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch CANINE model."""  import unittest  from transform...

[View in documentation](test_modeling_canine.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_canine.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...neModel,     )   class CanineModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_canine.py_docs.md)

### `added_hidden_states`

Occurrences: 3

Context: ...ster, "num_hidden_states_types"):                 added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_canine.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_canine.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             CanineModel,           ...

[View in documentation](test_modeling_canine.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...],             ]         )          torch.testing.assert_close(outputs.last_hidden_state[0, :3, :3], expected_sl...

[View in documentation](test_modeling_canine.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_canine.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_canine.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_canine.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_canine.py_docs.md)

### `check_equivalence`

Occurrences: 8

Context: ...  t[t != t] = 0             return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_canine.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_canine.py_docs.md)

### `choice_labels`

Occurrences: 10

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_canine.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_canine.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...e         self.config_tester = ConfigTester(self, config_class=CanineConfig, has_text_modality=False, hidden_siz...

[View in documentation](test_modeling_canine.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...e config has no vocab_size attribute         self.config_tester = ConfigTester(self, config_class=CanineConfig, h...

[View in documentation](test_modeling_canine.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_canine.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_question_answering(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_canine.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_for_sequence_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_canine.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_canine.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...buckets=self.num_hash_buckets,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_canine.py_docs.md)

### `dict_inputs`

Occurrences: 16

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_canine.py_docs.md)

### `dict_iterable_value`

Occurrences: 2

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_canine.py_docs.md)

### `dict_object`

Occurrences: 6

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_canine.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_canine.py_docs.md)

### `downsampling_rate`

Occurrences: 1

Context: ...]),                         [seq_length // config.downsampling_rate, self.model_tester.hidden_size],                 ...

[View in documentation](test_modeling_canine.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_canine.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_canine.py_docs.md)

### `expected_num_layers`

Occurrences: 5

Context: ...dden_states = outputs.hidden_states             # expected_num_layers equals num_hidden_layers of the deep encoder + 1,...

[View in documentation](test_modeling_canine.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...pe_ids)          # verify sequence output         expected_shape = torch.Size((1, 2048, 768))         self.assertE...

[View in documentation](test_modeling_canine.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...last_hidden_state.shape, expected_shape)          expected_slice = torch.tensor(             [                 [-0...

[View in documentation](test_modeling_canine.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...e = "google/canine-s"         model = CanineModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_canine.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_canine.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...    @unittest.skip(reason="CANINE does not have a get_input_embeddings() method.")     def test_inputs_embeds(self):    ...

[View in documentation](test_modeling_canine.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...tester = CanineModelTester(self)         # we set has_text_modality to False as the config has no vocab_size attribut...

[View in documentation](test_modeling_canine.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_canine.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_canine.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ... just an input         vocab_size=100000,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_canine.py_docs.md)

### `hidden_states`

Occurrences: 7

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states             # expected_nu...

[View in documentation](test_modeling_canine.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_canine.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_canine.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_canine.py_docs.md)

### `input_mask`

Occurrences: 15

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_canine.py_docs.md)

### `inputs_dict`

Occurrences: 33

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_canine.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...t_inputs_embeds(self):         # ViT does not use inputs_embeds         pass      @unittest.skip(reason="Canine T...

[View in documentation](test_modeling_canine.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_canine.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_canine.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ... unittest  from transformers import CanineConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_canine.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_canine.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_canine.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_canine.py_docs.md)

### `model_class`

Occurrences: 30

Context: ...f check_hidden_states_output(inputs_dict, config, model_class):             model = model_class(config)        ...

[View in documentation](test_modeling_canine.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "google/canine-s"         model = CanineModel.f...

[View in documentation](test_modeling_canine.py_docs.md)

### `model_tester`

Occurrences: 26

Context: ...ddings = False      def setUp(self):         self.model_tester = CanineModelTester(self)         # we set has_te...

[View in documentation](test_modeling_canine.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_canine.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_canine.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_canine.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_canine.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_canine.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         num_hash_buckets=16,         scope=Non...

[View in documentation](test_modeling_canine.py_docs.md)

### `num_hash_buckets`

Occurrences: 5

Context: ...     num_labels=3,         num_choices=4,         num_hash_buckets=16,         scope=None,     ):         self.paren...

[View in documentation](test_modeling_canine.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...ocab_size=100000,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_canine.py_docs.md)

### `num_hidden_states_types`

Occurrences: 2

Context: ...ass))              if hasattr(self.model_tester, "num_hidden_states_types"):                 added_hidden_states = self.mod...

[View in documentation](test_modeling_canine.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         num_hash_bucket...

[View in documentation](test_modeling_canine.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...ads, seq_len, seq_len],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_canine.py_docs.md)

### `output_attentions`

Occurrences: 8

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_canine.py_docs.md)

### `output_hidden_states`

Occurrences: 9

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_canine.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": C...

[View in documentation](test_modeling_canine.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...h.Size((1, 768))         self.assertEqual(outputs.pooler_output.shape, expected_shape)          expected_slice = ...

[View in documentation](test_modeling_canine.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 7

Context: ..._hash_buckets         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_canine.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_canine.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_canine.py_docs.md)

### `recursive_check`

Occurrences: 3

Context: ...dditional_kwargs).to_tuple()                  def recursive_check(tuple_object, dict_object):                     i...

[View in documentation](test_modeling_canine.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_canine.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_len = getattr(self.model_test...

[View in documentation](test_modeling_canine.py_docs.md)

### `return_labels`

Occurrences: 8

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             dict_inputs = self._prepare_for...

[View in documentation](test_modeling_canine.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_canine.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_canine.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...mmon()         config.return_dict = True          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_canine.py_docs.md)

### `seq_length`

Occurrences: 16

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_canine.py_docs.md)

### `sequence_labels`

Occurrences: 12

Context: ...r(input_ids.shape, self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_canine.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...False     test_resize_embeddings = False      def setUp(self):         self.model_tester = CanineModelTes...

[View in documentation](test_modeling_canine.py_docs.md)

### `set_nan_tensor_to_zero`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def set_nan_tensor_to_zero(t):             t[t != t] = 0             return ...

[View in documentation](test_modeling_canine.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_canine.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_no_head(self):         model = CanineModel.from_pretraine...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...t have a get_input_embeddings() method.")     def test_inputs_embeds(self):         # ViT does not use inputs_embeds  ...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...Canine Tower does not use inputs_embeds")     def test_inputs_embeds_matches_input_ids(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_mismatched_shapes`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_mismatched_shapes = False     test_resize_embeddings = False      d...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "google/canine-s"    ...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...t have a get_input_embeddings() method.")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ..._heads, seq_len, seq_len],             )      def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ... {}     )      test_mismatched_shapes = False     test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_canine.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_canine.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...anineConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_canine.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ct_inputs, return_dict=True, **additional_kwargs).to_tuple()                  def recursive_check(tuple_obje...

[View in documentation](test_modeling_canine.py_docs.md)

### `token_labels`

Occurrences: 10

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_canine.py_docs.md)

### `token_type_ids`

Occurrences: 27

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_canine.py_docs.md)

### `torch`

Occurrences: 22

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         CanineFor...

[View in documentation](test_modeling_canine.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_canine.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...e PyTorch CANINE model."""  import unittest  from transformers import CanineConfig, is_torch_available from tran...

[View in documentation](test_modeling_canine.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mers import CanineConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_canine.py_docs.md)

### `tuple_inputs`

Occurrences: 16

Context: ...   return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_canine.py_docs.md)

### `tuple_iterable_value`

Occurrences: 2

Context: ...ject, (list, tuple)):                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_canine.py_docs.md)

### `tuple_object`

Occurrences: 8

Context: ...).to_tuple()                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_canine.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_canine.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_canine.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_canine.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...ng suite for the PyTorch CANINE model."""  import unittest  from transformers import CanineConfig, is_torch_...

[View in documentation](test_modeling_canine.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_canine.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         # let's use a vocab size that's way...

[View in documentation](test_modeling_canine.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         # let's us...

[View in documentation](test_modeling_canine.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...s is not a model parameter, just an input         vocab_size=100000,         hidden_size=32,         num_hidde...

[View in documentation](test_modeling_canine.py_docs.md)

