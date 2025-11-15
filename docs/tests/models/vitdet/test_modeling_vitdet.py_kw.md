# Keywords: test_modeling_vitdet.py

**File**: `tests/models/vitdet/test_modeling_vitdet.py`
**Keywords extracted**: 107

---

## Keyword Index

### `BackboneTesterMixin`

Occurrences: 2

Context: ...ch_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch ViTDet model."""  import unittest  from transform...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `VitDet`

Occurrences: 6

Context: ... some of the tests of test_modeling_common.py, as VitDet does not use input_ids, inputs_embeds,     attent...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `VitDetBackbone`

Occurrences: 5

Context: ...rom torch import nn      from transformers import VitDetBackbone, VitDetModel   class VitDetModelTester:     def _...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `VitDetBackboneTest`

Occurrences: 1

Context: ...ate.shape, expected_shape)   @require_torch class VitDetBackboneTest(unittest.TestCase, BackboneTesterMixin):     all_...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `VitDetConfig`

Occurrences: 4

Context: ...el."""  import unittest  from transformers import VitDetConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `VitDetModel`

Occurrences: 5

Context: ... nn      from transformers import VitDetBackbone, VitDetModel   class VitDetModelTester:     def __init__(     ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `VitDetModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class VitDetModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `VitDetModelTester`

Occurrences: 3

Context: ...ormers import VitDetBackbone, VitDetModel   class VitDetModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...e, VitDetModel   class VitDetModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (VitDetModel, VitDetBackbone) if is_torch_avail...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...VitDet does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,        ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=VitDetConfig, has_text_modality=False, hidden_siz...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = VitDetModelTester(self)         self.config_tester = ConfigTester(self, config_class=VitDetConfig, h...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `create_and_check_backbone`

Occurrences: 2

Context: ...lf.num_patches_one_direction),         )      def create_and_check_backbone(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `expected_height`

Occurrences: 2

Context: ... )          result = model(pixel_values)          expected_height = non_square_image_size[0] / patch_size[0]       ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `expected_num_stages`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_stages = self.model_tester.num_hidden_layers            ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ... non_square_image_size[1] / patch_size[1]         expected_shape = (batch_size, config.hidden_size, expected_heigh...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `expected_width`

Occurrences: 2

Context: ... non_square_image_size[0] / patch_size[0]         expected_width = non_square_image_size[1] / patch_size[1]       ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...states         self.parent.assertEqual(len(result.feature_maps), len(config.out_features))         self.parent.a...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `get_config`

Occurrences: 3

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `has_attentions`

Occurrences: 2

Context: ...es = True         config.output_attentions = self.has_attentions          # no need to test all models as differen...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...r = ConfigTester(self, config_class=VitDetConfig, has_text_modality=False, hidden_size=37)      # TODO: Fix me (once ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `image_size`

Occurrences: 11

Context: ...f,         parent,         batch_size=13,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...0.1,         type_sequence_label_size=10,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...f test_modeling_common.py, as VitDet does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `inputs_dict`

Occurrences: 11

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ling_common.py, as VitDet does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...orch, torch_device from transformers.utils import is_torch_available  from ...test_backbone_common import BackboneTest...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape,             (self.batch_size, self.hidden_...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `model_class`

Occurrences: 11

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `model_tester`

Occurrences: 14

Context: ...ortable = True      def setUp(self):         self.model_tester = VitDetModelTester(self)         self.config_tes...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `non_square_image_size`

Occurrences: 6

Context: ...ass      def test_non_square_image(self):         non_square_image_size = (32, 40)         patch_size = (2, 2)         co...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `num_patches_one_direction`

Occurrences: 9

Context: ...er_range         self.scope = scope          self.num_patches_one_direction = self.image_size // self.patch_size         self...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `out_features`

Occurrences: 4

Context: ....assertEqual(len(result.feature_maps), len(config.out_features))         self.parent.assertListEqual(           ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...config.output_hidden_states = True         config.output_attentions = self.has_attentions          # no need to test ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `output_hidden_states`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `patch_size`

Occurrences: 12

Context: ...    batch_size=13,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...tDetBackbone) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": VitDetModel} if is_torch...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...self.image_size // self.patch_size) ** 2      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...al(model.channels, [config.hidden_size])      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `pretrain_image_size`

Occurrences: 1

Context: ...          image_size=self.image_size,             pretrain_image_size=self.image_size,             patch_size=self.patc...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...tDetConfig from transformers.testing_utils import require_torch, torch_device from transformers.utils import is_t...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `retain_grad`

Occurrences: 1

Context: ... = outputs.hidden_states[0]         hidden_states.retain_grad()          output.flatten()[0].backward(retain_gr...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(hidden_states...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="VitDet does not use...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...= self.image_size // self.patch_size         self.seq_length = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = VitDetModelTes...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_backbone`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_backbone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ...sformers.utils import is_torch_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configura...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...st_model_parallelism(self):         pass      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ackbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...ny model as we keep hitting edge cases.")     def test_cpu_offload(self):         pass      # TODO: Fix me (once thi...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...ny model as we keep hitting edge cases.")     def test_disk_offload_bin(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...ny model as we keep hitting edge cases.")     def test_disk_offload_safetensors(self):         pass      # TODO: Fix me (once thi...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...t does not support feedforward chunking")     def test_feed_forward_chunking(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...e_and_check_backbone(*config_and_inputs)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ason="VitDet does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...nce it used as backbone in other models")     def test_model_from_pretrained(self):         pass      def test_non_square_imag...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_model_parallelism`

Occurrences: 1

Context: ...ny model as we keep hitting edge cases.")     def test_model_parallelism(self):         pass      def test_config(self):  ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_non_square_image`

Occurrences: 1

Context: ...odel_from_pretrained(self):         pass      def test_non_square_image(self):         non_square_image_size = (32, 40)  ...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...VitDetModel} if is_torch_available() else {}      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...rts retraining gradients of hidden states     def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...) else {}      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ransformers import VitDetConfig from transformers.testing_utils import require_torch, torch_device from transform...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `torch`

Occurrences: 3

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ... transformers.testing_utils import require_torch, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...e PyTorch ViTDet model."""  import unittest  from transformers import VitDetConfig from transformers.testing_uti...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ttest  from transformers import VitDetConfig from transformers.testing_utils import require_torch, torch_device from transform...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ing_utils import require_torch, torch_device from transformers.utils import is_torch_available  from ...test_backbone_...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...        attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,         initializer_range=0.02,         scope...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...ng suite for the PyTorch ViTDet model."""  import unittest  from transformers import VitDetConfig from trans...

[View in documentation](test_modeling_vitdet.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...num_channels=3,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_vitdet.py_docs.md)

