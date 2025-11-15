# Keywords: test_modeling_bros.py

**File**: `tests/models/bros/test_modeling_bros.py`
**Keywords extracted**: 110

---

## Keyword Index

### `BrosConfig`

Occurrences: 3

Context: ...ort torch      from transformers import (         BrosConfig,         BrosForTokenClassification,         Bros...

[View in documentation](test_modeling_bros.py_docs.md)

### `BrosForTokenClassification`

Occurrences: 5

Context: ...transformers import (         BrosConfig,         BrosForTokenClassification,         BrosModel,         BrosSpadeEEForTokenCl...

[View in documentation](test_modeling_bros.py_docs.md)

### `BrosModel`

Occurrences: 6

Context: ...nfig,         BrosForTokenClassification,         BrosModel,         BrosSpadeEEForTokenClassification,      ...

[View in documentation](test_modeling_bros.py_docs.md)

### `BrosModelIntegrationTest`

Occurrences: 1

Context: ..._ids, bbox, attention_mask   @require_torch class BrosModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_bros.py_docs.md)

### `BrosModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BrosModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_bros.py_docs.md)

### `BrosModelTester`

Occurrences: 2

Context: ... BrosSpadeELForTokenClassification,     )   class BrosModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bros.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_bros.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_bros.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_bros.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_bros.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Bros model."""  import copy import unittest  from...

[View in documentation](test_modeling_bros.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     test_mismatched_shapes = False      all_mod...

[View in documentation](test_modeling_bros.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ification,     )   class BrosModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_bros.py_docs.md)

### `_prepare_for_class`

Occurrences: 1

Context: ...config_class=BrosConfig, hidden_size=37)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_bros.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...estCase):     test_mismatched_shapes = False      all_model_classes = (         (             BrosForTokenClassificat...

[View in documentation](test_modeling_bros.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...intoptions(sci_mode=False)          torch.testing.assert_close(outputs.last_hidden_state[0, :3, :3], expected_sl...

[View in documentation](test_modeling_bros.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...al()         result = model(input_ids, bbox=bbox, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_bros.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_bros.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_bros.py_docs.md)

### `bbox_first_token_mask`

Occurrences: 14

Context: ...mask([self.batch_size, self.seq_length])          bbox_first_token_mask = None         if self.use_bbox_first_token_mask:...

[View in documentation](test_modeling_bros.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_bros.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_bros.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = BrosModelTester(self)         self.config_tester = ConfigTester(self, config_class=BrosConfig, hid...

[View in documentation](test_modeling_bros.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_bros.py_docs.md)

### `create_and_check_for_spade_ee_token_classification`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_spade_ee_token_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_bros.py_docs.md)

### `create_and_check_for_spade_el_token_classification`

Occurrences: 2

Context: ...q_length, self.seq_length + 1)         )      def create_and_check_for_spade_el_token_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_bros.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_token_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_bros.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_bros.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...           )          # verify the logits         expected_shape = torch.Size((2, 13, 768))         self.assertEqu...

[View in documentation](test_modeling_bros.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...last_hidden_state.shape, expected_shape)          expected_slice = torch.tensor(             [[-0.3074, 0.1363, 0....

[View in documentation](test_modeling_bros.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_bros.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...8345/bros-base-uncased"         model = BrosModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_bros.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.num_labels)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_bros.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_bros.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_bros.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=64,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_bros.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_bros.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_bros.py_docs.md)

### `initial_token_labels`

Occurrences: 9

Context: ...e, self.seq_length], self.num_labels)             initial_token_labels = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_bros.py_docs.md)

### `initial_token_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.initial_token_logits.shape, (self.batch_size, self.seq_length, self.nu...

[View in documentation](test_modeling_bros.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_bros.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_bros.py_docs.md)

### `input_mask`

Occurrences: 13

Context: ...0]                     bbox[i, j, 0] = t          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_bros.py_docs.md)

### `inputs_dict`

Occurrences: 11

Context: ...ken_labels,         ) = config_and_inputs         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_bros.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_bros.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_bros.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...b.com/huggingface/transformers/pull/26294     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_bros.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_bros.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_bros.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...bbox=bbox)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_bros.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_bros.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_bros.py_docs.md)

### `model_class`

Occurrences: 3

Context: ...7)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy...

[View in documentation](test_modeling_bros.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "jinho8345/bros-base-uncased"         model = B...

[View in documentation](test_modeling_bros.py_docs.md)

### `model_tester`

Occurrences: 19

Context: ...   return True      def setUp(self):         self.model_tester = BrosModelTester(self)         self.config_teste...

[View in documentation](test_modeling_bros.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...= prepare_bros_batch_inputs()          with torch.no_grad():             outputs = model(                 i...

[View in documentation](test_modeling_bros.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=64,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_bros.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_bros.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=64,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_bros.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_bros.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"feature-extraction": BrosModel, "to...

[View in documentation](test_modeling_bros.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_bros.py_docs.md)

### `prepare_bros_batch_inputs`

Occurrences: 2

Context: ...l_name)         self.assertIsNotNone(model)   def prepare_bros_batch_inputs():     attention_mask = torch.tensor([[1, 1, 1, 1...

[View in documentation](test_modeling_bros.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ...nge         self.num_labels = num_labels      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_bros.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ..., self.seq_length, self.seq_length + 1))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_bros.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True      def setUp(self):...

[View in documentation](test_modeling_bros.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_bros.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... unittest  from transformers.testing_utils import require_torch, require_torch_multi_gpu, slow, torch_device from...

[View in documentation](test_modeling_bros.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torch_multi_gpu, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_bros.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...=attention_mask.to(torch_device),                 return_dict=True,             )          # verify the logits ...

[View in documentation](test_modeling_bros.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_bros.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_bros.py_docs.md)

### `sci_mode`

Occurrences: 1

Context: ...).to(torch_device)         torch.set_printoptions(sci_mode=False)          torch.testing.assert_close(output...

[View in documentation](test_modeling_bros.py_docs.md)

### `seq_length`

Occurrences: 23

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_bros.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ocessor_name,     ):         return True      def setUp(self):         self.model_tester = BrosModelTeste...

[View in documentation](test_modeling_bros.py_docs.md)

### `set_printoptions`

Occurrences: 1

Context: ...0.1285]]         ).to(torch_device)         torch.set_printoptions(sci_mode=False)          torch.testing.assert_clo...

[View in documentation](test_modeling_bros.py_docs.md)

### `subsequent_token_labels`

Occurrences: 9

Context: ...e, self.seq_length], self.num_labels)             subsequent_token_labels = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_bros.py_docs.md)

### `subsequent_token_logits`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.subsequent_token_logits.shape, (self.batch_size, self.seq_length, self.se...

[View in documentation](test_modeling_bros.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...           )          return inputs_dict      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_bros.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...sformers.utils import is_torch_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_bros.py_docs.md)

### `test_for_spade_ee_token_classification`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_spade_ee_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bros.py_docs.md)

### `test_for_spade_el_token_classification`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_spade_el_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bros.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...).test_multi_gpu_data_parallel_forward()      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bros.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_no_head(self):         model = BrosModel.from_pretrained(...

[View in documentation](test_modeling_bros.py_docs.md)

### `test_mismatched_shapes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     test_mismatched_shapes = False      all_model_classes = (         (     ...

[View in documentation](test_modeling_bros.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bros.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "jinho8345/bros-base-...

[View in documentation](test_modeling_bros.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_bros.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 2

Context: ...and_inputs)      @require_torch_multi_gpu     def test_multi_gpu_data_parallel_forward(self):         super().test_multi_gpu_data_parall...

[View in documentation](test_modeling_bros.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_bros.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..."  import copy import unittest  from transformers.testing_utils import require_torch, require_torch_multi_gpu, sl...

[View in documentation](test_modeling_bros.py_docs.md)

### `token_labels`

Occurrences: 12

Context: ... self.seq_length], self.type_vocab_size)          token_labels = None         if self.use_labels:             to...

[View in documentation](test_modeling_bros.py_docs.md)

### `token_type_ids`

Occurrences: 20

Context: ...gth], dtype=torch.bool).to(torch_device)          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_bros.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_bros.py_docs.md)

### `torch`

Occurrences: 21

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         BrosConfi...

[View in documentation](test_modeling_bros.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...ort require_torch, require_torch_multi_gpu, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_bros.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...Bros model."""  import copy import unittest  from transformers.testing_utils import require_torch, require_torch...

[View in documentation](test_modeling_bros.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...Bros model."""  import copy import unittest  from transformers.testing_utils import require_torch, require_torch_multi_gpu, sl...

[View in documentation](test_modeling_bros.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ... require_torch_multi_gpu, slow, torch_device from transformers.utils import is_torch_available  from ...test_configura...

[View in documentation](test_modeling_bros.py_docs.md)

### `type_sequence_label_size`

Occurrences: 3

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_bros.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_bros.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...or the PyTorch Bros model."""  import copy import unittest  from transformers.testing_utils import require_t...

[View in documentation](test_modeling_bros.py_docs.md)

### `use_bbox_first_token_mask`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_bbox_first_token_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_bros.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_bros.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...,         use_bbox_first_token_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_bros.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_bbox_first_token_mask=True,    ...

[View in documentation](test_modeling_bros.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...token_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=64,         num_hidden_la...

[View in documentation](test_modeling_bros.py_docs.md)

