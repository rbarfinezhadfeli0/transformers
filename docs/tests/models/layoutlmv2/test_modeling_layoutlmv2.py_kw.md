# Keywords: test_modeling_layoutlmv2.py

**File**: `tests/models/layoutlmv2/test_modeling_layoutlmv2.py`
**Keywords extracted**: 138

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `DataParallel`

Occurrences: 1

Context: ...` which doesn't work well"             " with `nn.DataParallel`"         )     )     def test_multi_gpu_data_par...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `ImageList`

Occurrences: 4

Context: ...     from detectron2.structures.image_list import ImageList   class LayoutLMv2ModelTester:     def __init__( ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2ModelIntegrationTest`

Occurrences: 1

Context: ...pe_ids   @require_torch @require_detectron2 class LayoutLMv2ModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2ModelTest`

Occurrences: 1

Context: ..._non_xpu @require_torch @require_detectron2 class LayoutLMv2ModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `LayoutLMv2ModelTester`

Occurrences: 2

Context: ...n2.structures.image_list import ImageList   class LayoutLMv2ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     i...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch LayoutLMv2 model."""  import unittest  from trans...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     test_mismatched_shapes = False      all_mod...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... ImageList   class LayoutLMv2ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `add_module`

Occurrences: 1

Context: ...s dependency `detectron2` have some layers using `add_module` which doesn't work well"             " with `nn....

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `added_hidden_states`

Occurrences: 3

Context: ...ster, "num_hidden_states_types"):                 added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...estCase):     test_mismatched_shapes = False      all_model_classes = (         (             LayoutLMv2Model,       ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...vice=torch_device         )         torch.testing.assert_close(outputs.last_hidden_state[0, :3, :3], expected_sl...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...result = model(input_ids, bbox=bbox, image=image, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ...f __init__(         self,         parent,         batch_size=2,         num_channels=3,         image_size=4, ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `batched_input`

Occurrences: 2

Context: ...            ),                 )          config, batched_input = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `batched_input_prepared`

Occurrences: 3

Context: ...    model_name = model_class.__name__             batched_input_prepared = self._prepare_for_class(batched_input, model_cl...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `batched_object`

Occurrences: 5

Context: ...ten(), dim=0, eps=0)          def recursive_check(batched_object, single_row_object, model_name, key):            ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `batched_object_value`

Occurrences: 2

Context: ...tched_object, (list, tuple)):                 for batched_object_value, single_row_object_value in zip(batched_object, s...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `batched_row`

Occurrences: 5

Context: ...         return             else:                 batched_row = batched_object[:1]                 self.assertF...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=LayoutLMv2Config, hidden_size=37)      def test_c...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...tester = LayoutLMv2ModelTester(self)         self.config_tester = ConfigTester(self, config_class=LayoutLMv2Confi...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `coordinate_size`

Occurrences: 5

Context: ...     image_feature_pool_shape=[7, 7, 32],         coordinate_size=6,         shape_size=6,         num_labels=3,   ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `cosine_similarity`

Occurrences: 1

Context: ...nce(tensor1, tensor2):             return 1.0 - F.cosine_similarity(tensor1.float().flatten(), tensor2.float().flatte...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_question_answering(         self, config, input_ids, bbox, image, to...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_for_sequence_classification(         self, config, input_ids, bbox, image, to...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self, config, input_ids, bbox, image, to...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...nput_mask, sequence_labels, token_labels      def create_and_check_model(         self, config, input_ids, bbox, image, to...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `detectron2.structures.image_list`

Occurrences: 1

Context: ...el,     )  if is_detectron2_available():     from detectron2.structures.image_list import ImageList   class LayoutLMv2ModelTester:  ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `equivalence`

Occurrences: 3

Context: ... def test_batching_equivalence(self):         def equivalence(tensor1, tensor2):             return 1.0 - F.cos...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `expected_seq_len`

Occurrences: 9

Context: ...ngth, namely also visual tokens are added         expected_seq_len = self.seq_length + self.image_feature_pool_shape...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...  )          # verify the sequence output         expected_shape = torch.Size(             (                 2,   ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...last_hidden_state.shape, expected_shape)          expected_slice = torch.tensor(             [[-0.1087, 0.0727, -0...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...mv2-base-uncased"         model = LayoutLMv2Model.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=36,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `image_feature_pool_shape`

Occurrences: 13

Context: ...l_size=2,         initializer_range=0.02,         image_feature_pool_shape=[7, 7, 32],         coordinate_size=6,         sh...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `image_list`

Occurrences: 1

Context: ...tron2_available():     from detectron2.structures.image_list import ImageList   class LayoutLMv2ModelTester:  ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...    batch_size=2,         num_channels=3,         image_size=4,         seq_length=7,         is_training=True...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...    image = ImageList(torch.randn((2,3,224,224)), image_sizes=[(224,224), (224,224)])  # noqa: E231     attenti...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         image_feature_pool_shape=[7, 7, 32]...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `input_mask`

Occurrences: 13

Context: ...,             self.image_size,         )          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `inputs_dict`

Occurrences: 18

Context: ...ken_labels,         ) = config_and_inputs         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `is_detectron2_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_detectron2_available, is_torch_available  from ...test_configuration_c...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ransformers.utils import is_detectron2_available, is_torch_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...      image_size=4,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...l_shape[1]         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, expected_seq_len, self.h...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `model_batched_output`

Occurrences: 3

Context: ...            with torch.no_grad():                 model_batched_output = model(**batched_input_prepared)                ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `model_class`

Occurrences: 17

Context: ...mage_feature_pool_shape[1]         )          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `model_name`

Occurrences: 11

Context: ...    def test_model_from_pretrained(self):         model_name = "microsoft/layoutlmv2-base-uncased"         mod...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `model_row_output`

Occurrences: 2

Context: ...= model(**batched_input_prepared)                 model_row_output = model(**single_row_input)              for key ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `model_tester`

Occurrences: 29

Context: ... else {}     )      def setUp(self):         self.model_tester = LayoutLMv2ModelTester(self)         self.config...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...den_size=36,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...lf,         parent,         batch_size=2,         num_channels=3,         image_size=4,         seq_length=7,   ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `num_choices`

Occurrences: 3

Context: ...      shape_size=6,         num_labels=3,         num_choices=4,         scope=None,         range_bbox=1000,  ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `num_hidden_layers`

Occurrences: 9

Context: ...   vocab_size=99,         hidden_size=36,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `num_hidden_states_types`

Occurrences: 2

Context: ...ass))              if hasattr(self.model_tester, "num_hidden_states_types"):                 added_hidden_states = self.mod...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ... coordinate_size=6,         shape_size=6,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...len, expected_seq_len],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"document-question-answering": Layou...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ...lf.detectron2_config = detectron2_config      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...ape, (self.batch_size, self.seq_length))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `prepare_layoutlmv2_batch_inputs`

Occurrences: 2

Context: ...y], model_row_output[key], model_name, key)   def prepare_layoutlmv2_batch_inputs():     # Here we prepare a batch of 2 sequences t...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `range_bbox`

Occurrences: 4

Context: ...       num_choices=4,         scope=None,         range_bbox=1000,     ):         self.parent = parent        ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `recursive_check`

Occurrences: 3

Context: ...or2.float().flatten(), dim=0, eps=0)          def recursive_check(batched_object, single_row_object, model_name, ke...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `require_non_xpu`

Occurrences: 2

Context: ...esting_utils import (     require_detectron2,     require_non_xpu,     require_torch,     require_torch_multi_gpu, ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...     require_detectron2,     require_non_xpu,     require_torch,     require_torch_multi_gpu,     slow,     torch...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...ron2,     require_non_xpu,     require_torch,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          # LayoutLMv2 has a different expe...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `seq_length`

Occurrences: 14

Context: ...    num_channels=3,         image_size=4,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `sequence_labels`

Occurrences: 11

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         if sel...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = LayoutLMv2Mode...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `shape_size`

Occurrences: 5

Context: ...pe=[7, 7, 32],         coordinate_size=6,         shape_size=6,         num_labels=3,         num_choices=4,  ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `single_batch_shape`

Occurrences: 3

Context: ...e.shape[0] % batch_size == 0:                     single_batch_shape = value.shape[0] // batch_size                   ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `single_row_input`

Occurrences: 4

Context: ..._size = self.model_tester.batch_size              single_row_input = {}             for key, value in batched_input_...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `single_row_object`

Occurrences: 6

Context: ...s=0)          def recursive_check(batched_object, single_row_object, model_name, key):             if isinstance(batc...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `single_row_object_value`

Occurrences: 2

Context: ...uple)):                 for batched_object_value, single_row_object_value in zip(batched_object, single_row_object):       ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_batching_equivalence(self):         def equivalence(tensor1, tensor2):...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_config`

Occurrences: 1

Context: ..._class=LayoutLMv2Config, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...detectron2_available, is_torch_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...ata_parallel_forward(self):         pass      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...eq_len, expected_seq_len],             )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_no_head(self):         model = LayoutLMv2Model.from_pretr...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_mismatched_shapes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     test_mismatched_shapes = False      all_model_classes = (         (     ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...uts_dict, config, model_class)      @slow     def test_model_from_pretrained(self):         model_name = "microsoft/layoutlmv2...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ..." with `nn.DataParallel`"         )     )     def test_multi_gpu_data_parallel_forward(self):         pass      def test_for_sequence_cl...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...Mv2 model."""  import unittest  from transformers.testing_utils import (     require_detectron2,     require_non_...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `token_labels`

Occurrences: 9

Context: ...cab_size)          sequence_labels = None         token_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `token_type_ids`

Occurrences: 25

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `torch`

Occurrences: 22

Context: ...TesterMixin   if is_torch_available():     import torch     import torch.nn.functional as F      from tra...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...is_torch_available():     import torch     import torch.nn.functional as F      from transformers import (         Layo...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `torch_device`

Occurrences: 18

Context: ...torch,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers.utils import is_detectron2_a...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...Torch LayoutLMv2 model."""  import unittest  from transformers.testing_utils import (     require_detectron2,   ...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...Torch LayoutLMv2 model."""  import unittest  from transformers.testing_utils import (     require_detectron2,     require_non_...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rch_multi_gpu,     slow,     torch_device, ) from transformers.utils import is_detectron2_available, is_torch_availabl...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         image_...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...uite for the PyTorch LayoutLMv2 model."""  import unittest  from transformers.testing_utils import (     req...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=36,         num_hidden_la...

[View in documentation](test_modeling_layoutlmv2.py_docs.md)

