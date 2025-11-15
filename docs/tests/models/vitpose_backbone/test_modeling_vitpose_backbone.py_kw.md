# Keywords: test_modeling_vitpose_backbone.py

**File**: `tests/models/vitpose_backbone/test_modeling_vitpose_backbone.py`
**Keywords extracted**: 90

---

## Keyword Index

### `BackboneTesterMixin`

Occurrences: 2

Context: ...ch_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch VitPose backbone model."""  import inspect import...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...tPoseBackboneModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `VitPose`

Occurrences: 1

Context: ...der the License. """Testing suite for the PyTorch VitPose backbone model."""  import inspect import unittes...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackbone`

Occurrences: 14

Context: ...):     import torch      from transformers import VitPoseBackbone   class VitPoseBackboneModelTester:     def __ini...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackboneConfig`

Occurrences: 4

Context: ...unittest  import pytest  from transformers import VitPoseBackboneConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackboneModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class VitPoseBackboneModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackboneModelTester`

Occurrences: 3

Context: ... from transformers import VitPoseBackbone   class VitPoseBackboneModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `VitPoseBackboneTest`

Occurrences: 1

Context: ..., inputs_dict=inputs_dict)   @require_torch class VitPoseBackboneTest(unittest.TestCase, BackboneTesterMixin):     all_...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...kbone   class VitPoseBackboneModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (VitPoseBackbone,) if is_torch_available() else...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ckbone does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,        ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=[16 * 8, 12 * 8],         ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...f.config_tester = ConfigTester(             self, config_class=VitPoseBackboneConfig, has_text_modality=False, h...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...r = VitPoseBackboneModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Vi...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `dataset_index`

Occurrences: 1

Context: ...n_size // config.num_experts         inputs_dict["dataset_index"] = torch.tensor([0] * self.model_tester.batch_si...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... ()     config_class = VitPoseBackboneConfig      has_attentions = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...        self, config_class=VitPoseBackboneConfig, has_text_modality=False, hidden_size=37         )      def test_con...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...f,         parent,         batch_size=13,         image_size=[16 * 8, 12 * 8],         patch_size=[8, 8],     ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_labels=2,         scope=None,  ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...deling_common.py, as VitPoseBackbone does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ...    labels,         ) = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...on.py, as VitPoseBackbone does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...or the PyTorch VitPose backbone model."""  import inspect import unittest  import pytest  from transformers...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...orch, torch_device from transformers.utils import is_torch_available  from ...test_backbone_common import BackboneTest...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...atch_size=[8, 8],         num_channels=3,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `model_tester`

Occurrences: 5

Context: ...ortable = True      def setUp(self):         self.model_tester = VitPoseBackboneModelTester(self)         self.c...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ... * 8, 12 * 8],         patch_size=[8, 8],         num_channels=3,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `num_experts`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.num_experts = 2         config.part_features = config.hidden_...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ..._size=10,         initializer_range=0.02,         num_labels=2,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...e seq length equals the number of patches         num_patches = (image_size[0] // patch_size[0]) * (image_size[...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `part_features`

Occurrences: 1

Context: ...n()         config.num_experts = 2         config.part_features = config.hidden_size // config.num_experts       ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...=13,         image_size=[16 * 8, 12 * 8],         patch_size=[8, 8],         num_channels=3,         is_traini...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...])         self.seq_length = num_patches      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...   num_labels=self.num_labels,         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...model."""  import inspect import unittest  import pytest  from transformers import VitPoseBackboneConfig f...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...boneConfig from transformers.testing_utils import require_torch, torch_device from transformers.utils import is_t...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_batching_equivalence(self, atol=3...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...) * (image_size[1] // patch_size[1])         self.seq_length = num_patches      def prepare_config_and_inputs(...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = VitPoseBackbon...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ...sformers.utils import is_torch_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configura...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...   self.config_tester.run_common_tests()      def test_batching_equivalence(self, atol=3e-4, rtol=3e-4):         super().test...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...modality=False, hidden_size=37         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ackbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...e does not support feedforward chunking")     def test_feed_forward_chunking(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ..._use_reentrant_false(self):         pass      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_model_common_attributes`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_common_attributes(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...seBackbone,) if is_torch_available() else ()      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ..."VitPoseBackbone does not output a loss")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_torch_export`

Occurrences: 3

Context: ...ames)      @pytest.mark.torch_export_test     def test_torch_export(self):         # Dense architecture         super...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...eBackbone does not support training yet")     def test_training(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...eBackbone does not support training yet")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...eBackbone does not support training yet")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...eBackbone does not support training yet")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      def test_forward_signatu...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rs import VitPoseBackboneConfig from transformers.testing_utils import require_torch, torch_device from transform...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `torch`

Occurrences: 2

Context: ... ids_tensor   if is_torch_available():     import torch      from transformers import VitPoseBackbone   c...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ..._names[:1], expected_arg_names)      @pytest.mark.torch_export_test     def test_torch_export(self):         # Dense ...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port inspect import unittest  import pytest  from transformers import VitPoseBackboneConfig from transformers.te...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...om transformers import VitPoseBackboneConfig from transformers.testing_utils import require_torch, torch_device from transform...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ing_utils import require_torch, torch_device from transformers.utils import is_torch_available  from ...test_backbone_...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...        attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_l...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `unittest`

Occurrences: 12

Context: ...VitPose backbone model."""  import inspect import unittest  import pytest  from transformers import VitPoseB...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...num_channels=3,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_vitpose_backbone.py_docs.md)

