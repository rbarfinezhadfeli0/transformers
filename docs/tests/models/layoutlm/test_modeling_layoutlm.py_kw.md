# Keywords: test_modeling_layoutlm.py

**File**: `tests/models/layoutlm/test_modeling_layoutlm.py`
**Keywords extracted**: 97

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `LayoutLMConfig`

Occurrences: 3

Context: ...icense. import unittest  from transformers import LayoutLMConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `LayoutLMModelIntegrationTest`

Occurrences: 1

Context: ...ox, token_type_ids, labels   @require_torch class LayoutLMModelIntegrationTest(unittest.TestCase):     @slow     def test_forwar...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `LayoutLMModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class LayoutLMModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `LayoutLMModelTester`

Occurrences: 3

Context: ...ssification,         LayoutLMModel,     )   class LayoutLMModelTester:     """You can also import this e.g from .test_m...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...g_layoutlm import LayoutLMModelTester"""      def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             LayoutLMModel,         ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...ce=torch_device,         )          torch.testing.assert_close(outputs.last_hidden_state[0, :3, :3], expected_sl...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `attention_mask`

Occurrences: 20

Context: ...el.eval()         result = model(input_ids, bbox, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `choice_labels`

Occurrences: 9

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=LayoutLMConfig, hidden_size=37)      def test_con...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = LayoutLMModelTester(self)         self.config_tester = ConfigTester(self, config_class=LayoutLMConfig,...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_for_masked_lm(         self, config, input_ids, bbox, token_typ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_question_answering(         self, config, input_ids, bbox, token_typ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_sequence_classification(         self, config, input_ids, bbox, token_typ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self, config, input_ids, bbox, token_typ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_model(         self, config, input_ids, bbox, token_typ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `end_logits`

Occurrences: 2

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `expected_loss`

Occurrences: 2

Context: ... the loss calculation to be around 2.65         # expected_loss = torch.tensor(2.65, device=torch_device)        ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `expected_shape`

Occurrences: 9

Context: ...s as a scalar         loss = outputs.loss         expected_shape = torch.Size([])         self.assertEqual(loss.sh...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...# test the sequence output on [0, :3, :3]         expected_slice = torch.tensor(             [[0.1785, -0.1947, -0...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...pass_no_head(self):         model = LayoutLMModel.from_pretrained("microsoft/layoutlm-base-uncased").to(torch_devic...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, bbox, token_...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `ids_tensor`

Occurrences: 8

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `input_ids`

Occurrences: 31

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `input_mask`

Occurrences: 15

Context: ...0]                     bbox[i, j, 0] = t          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...nittest  from transformers import LayoutLMConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...ids, bbox)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `model_tester`

Occurrences: 11

Context: ... else {}     )      def setUp(self):         self.model_tester = LayoutLMModelTester(self)         self.config_t...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,         range_bbox=1000,  ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `num_labels`

Occurrences: 12

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... is_torch_available()         else None     )     pipeline_model_mapping = (         {             "document-question-answ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 7

Context: ...ope         self.range_bbox = range_bbox      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ape, (self.batch_size, self.seq_length))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `prepare_layoutlm_batch_inputs`

Occurrences: 5

Context: ...ing_use_reentrant_false(self):         pass   def prepare_layoutlm_batch_inputs():     # Here we prepare a batch of 2 sequences t...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `range_bbox`

Occurrences: 4

Context: ...       num_choices=4,         scope=None,         range_bbox=1000,     ):         self.parent = parent        ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `seq_length`

Occurrences: 13

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `sequence_labels`

Occurrences: 12

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = LayoutLMModelT...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `start_logits`

Occurrences: 2

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ig_class=LayoutLMConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_forward_pass_no_head`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_forward_pass_no_head(self):         model = LayoutLMModel.from_pretrai...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_forward_pass_question_answering`

Occurrences: 1

Context: ...(logits.shape, expected_shape)      @slow     def test_forward_pass_question_answering(self):         # initialize model with randomly i...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_forward_pass_sequence_classification`

Occurrences: 1

Context: ...d_slice, rtol=1e-3, atol=1e-3)      @slow     def test_forward_pass_sequence_classification(self):         # initialize model with randomly i...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_forward_pass_token_classification`

Occurrences: 1

Context: ...(logits.shape, expected_shape)      @slow     def test_forward_pass_token_classification(self):         # initialize model with randomly i...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_modeling_layoutlm`

Occurrences: 1

Context: ...Tester:     """You can also import this e.g from .test_modeling_layoutlm import LayoutLMModelTester"""      def __init__( ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass   def prepare_layoutlm_batch_...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...outLMConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `this`

Occurrences: 2

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `token_labels`

Occurrences: 11

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `token_type_ids`

Occurrences: 37

Context: ...ch_size, self.seq_length], vocab_size=2)          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `torch`

Occurrences: 17

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         LayoutLMF...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...itations under the License. import unittest  from transformers import LayoutLMConfig, is_torch_available from tr...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rs import LayoutLMConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...sions and # limitations under the License. import unittest  from transformers import LayoutLMConfig, is_torc...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_layoutlm.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_layoutlm.py_docs.md)

