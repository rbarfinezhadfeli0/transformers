# Keywords: test_modeling_lilt.py

**File**: `tests/models/lilt/test_modeling_lilt.py`
**Keywords extracted**: 98

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_lilt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_lilt.py_docs.md)

### `LiltConfig`

Occurrences: 3

Context: ...ense.   import unittest  from transformers import LiltConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_lilt.py_docs.md)

### `LiltForQuestionAnswering`

Occurrences: 4

Context: ...ort torch      from transformers import (         LiltForQuestionAnswering,         LiltForSequenceClassification,         L...

[View in documentation](test_modeling_lilt.py_docs.md)

### `LiltForSequenceClassification`

Occurrences: 4

Context: ...mport (         LiltForQuestionAnswering,         LiltForSequenceClassification,         LiltForTokenClassification,         Lilt...

[View in documentation](test_modeling_lilt.py_docs.md)

### `LiltForTokenClassification`

Occurrences: 4

Context: ...g,         LiltForSequenceClassification,         LiltForTokenClassification,         LiltModel,     )   class LiltModelTester...

[View in documentation](test_modeling_lilt.py_docs.md)

### `LiltModel`

Occurrences: 6

Context: ...tion,         LiltForTokenClassification,         LiltModel,     )   class LiltModelTester:     def __init__(...

[View in documentation](test_modeling_lilt.py_docs.md)

### `LiltModelIntegrationTest`

Occurrences: 1

Context: ...sertIsNotNone(model)   @require_torch @slow class LiltModelIntegrationTest(unittest.TestCase):     def test_inference_no_hea...

[View in documentation](test_modeling_lilt.py_docs.md)

### `LiltModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class LiltModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_lilt.py_docs.md)

### `LiltModelTester`

Occurrences: 2

Context: ...nClassification,         LiltModel,     )   class LiltModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_lilt.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...LiltModel,     )   class LiltModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_lilt.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             LiltModel,             ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...tate.shape, expected_shape)         torch.testing.assert_close(outputs.last_hidden_state[0, :, :3], expected_sli...

[View in documentation](test_modeling_lilt.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...al()         result = model(input_ids, bbox=bbox, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_lilt.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_lilt.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = LiltModelTester(self)         self.config_tester = ConfigTester(self, config_class=LiltConfig, hid...

[View in documentation](test_modeling_lilt.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_question_answering(         self,         config,         input_ids,...

[View in documentation](test_modeling_lilt.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_for_token_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_lilt.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_lilt.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_lilt.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_lilt.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ... = model(input_ids=input_ids, bbox=bbox)          expected_shape = torch.Size([1, 2, 768])         expected_slice ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ... expected_shape = torch.Size([1, 2, 768])         expected_slice = torch.tensor(             [[-0.0653, 0.0950, -0...

[View in documentation](test_modeling_lilt.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_lilt.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...b/lilt-roberta-en-base"         model = LiltModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.num_labels)          config = self.get_config()          return config, input_ids, bbox, token_...

[View in documentation](test_modeling_lilt.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=6,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=24,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_lilt.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_lilt.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_lilt.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         scope=None,  ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `input_mask`

Occurrences: 11

Context: ...0]                     bbox[i, j, 0] = t          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ken_labels,         ) = config_and_inputs         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=6,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_lilt.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...}     )      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...rt unittest  from transformers import LiltConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_lilt.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_lilt.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...box=bbox)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_lilt.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_lilt.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_lilt.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "SCUT-DLVCLab/lilt-roberta-en-base"         mod...

[View in documentation](test_modeling_lilt.py_docs.md)

### `model_tester`

Occurrences: 7

Context: ...   return True      def setUp(self):         self.model_tester = LiltModelTester(self)         self.config_teste...

[View in documentation](test_modeling_lilt.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...evice)          # forward pass         with torch.no_grad():             outputs = model(input_ids=input_id...

[View in documentation](test_modeling_lilt.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=24,         num_hidden_layers=2,         num_attention_heads=6,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_lilt.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=24,         num_hidden_layers=2,         num_attention_heads=6,         interme...

[View in documentation](test_modeling_lilt.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         scope=None,         range_bbox=1000,  ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": L...

[View in documentation](test_modeling_lilt.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_lilt.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...ope         self.range_bbox = range_bbox      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_lilt.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ape, (self.batch_size, self.seq_length))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_lilt.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True      def setUp(self):...

[View in documentation](test_modeling_lilt.py_docs.md)

### `range_bbox`

Occurrences: 4

Context: ...        num_labels=3,         scope=None,         range_bbox=1000,     ):         self.parent = parent        ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_lilt.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_lilt.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_lilt.py_docs.md)

### `sequence_labels`

Occurrences: 9

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         if sel...

[View in documentation](test_modeling_lilt.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ocessor_name,     ):         return True      def setUp(self):         self.model_tester = LiltModelTeste...

[View in documentation](test_modeling_lilt.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_lilt.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...config_class=LiltConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_lilt.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_lilt.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_lilt.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...tModelIntegrationTest(unittest.TestCase):     def test_inference_no_head(self):         model = LiltModel.from_pretrained(...

[View in documentation](test_modeling_lilt.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_lilt.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "SCUT-DLVCLab/lilt-ro...

[View in documentation](test_modeling_lilt.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_lilt.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_lilt.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_lilt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... LiltConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_lilt.py_docs.md)

### `token_labels`

Occurrences: 8

Context: ...cab_size)          sequence_labels = None         token_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_lilt.py_docs.md)

### `token_type_ids`

Occurrences: 17

Context: ...ch_size, self.seq_length], vocab_size=2)          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_lilt.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_lilt.py_docs.md)

### `torch`

Occurrences: 7

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         LiltForQu...

[View in documentation](test_modeling_lilt.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_lilt.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ations under the License.   import unittest  from transformers import LiltConfig, is_torch_available from transf...

[View in documentation](test_modeling_lilt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers import LiltConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_lilt.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_lilt.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_lilt.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...ons and # limitations under the License.   import unittest  from transformers import LiltConfig, is_torch_av...

[View in documentation](test_modeling_lilt.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_lilt.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_lilt.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_lilt.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=24,         num_hidden_la...

[View in documentation](test_modeling_lilt.py_docs.md)

