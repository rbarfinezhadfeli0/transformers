# Keywords: test_modeling_vitpose.py

**File**: `tests/models/vitpose/test_modeling_vitpose.py`
**Keywords extracted**: 121

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...version  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `Image`

Occurrences: 2

Context: ...n   if is_vision_available():     from PIL import Image      from transformers import VitPoseImageProcess...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch VitPose model."""  import inspect import unittest...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...class VitPoseModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `VitPose`

Occurrences: 10

Context: ...der the License. """Testing suite for the PyTorch VitPose model."""  import inspect import unittest from fu...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `VitPoseBackboneConfig`

Occurrences: 2

Context: ...operty  import requests  from transformers import VitPoseBackboneConfig, VitPoseConfig from transformers.testing_utils im...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `VitPoseConfig`

Occurrences: 3

Context: ...  from transformers import VitPoseBackboneConfig, VitPoseConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `VitPoseForPoseEstimation`

Occurrences: 6

Context: ...):     import torch      from transformers import VitPoseForPoseEstimation   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `VitPoseImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import VitPoseImageProcessor   class VitPoseModelTester:     def __init__(    ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `VitPoseModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class VitPoseModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `VitPoseModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class VitPoseModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `VitPoseModelTester`

Occurrences: 2

Context: ...transformers import VitPoseImageProcessor   class VitPoseModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...mageProcessor   class VitPoseModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (VitPoseForPoseEstimation,) if is_torch_availab...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ...Equal(len(pose_results), 2)         torch.testing.assert_close(pose_results[1]["bbox"].cpu(), expected_bbox, rto...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...itPose does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 3

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,        ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `backbone_config`

Occurrences: 1

Context: ...(self):         return VitPoseConfig(             backbone_config=self.get_backbone_config(),         )      def ge...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=[16 * 8, 12 * 8],         ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...ort inspect import unittest from functools import cached_property  import requests  from transformers import VitPos...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `check_config_arguments_init`

Occurrences: 1

Context: ..._init_without_params()         self.config_tester.check_config_arguments_init()      def test_batching_equivalence(self, atol=3...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `check_config_can_be_init_without_params`

Occurrences: 1

Context: ...nfig_with_num_labels()         self.config_tester.check_config_can_be_init_without_params()         self.config_tester.check_config_argumen...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=VitPoseConfig, has_text_modality=False, hidden_si...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `config_tester`

Occurrences: 7

Context: ...el_tester = VitPoseModelTester(self)         self.config_tester = ConfigTester(self, config_class=VitPoseConfig, ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `create_and_check_for_pose_estimation`

Occurrences: 2

Context: ... out_indices=self.out_indices,         )      def create_and_check_for_pose_estimation(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `create_and_test_config_from_and_save_pretrained`

Occurrences: 1

Context: ..._config_to_json_file()         self.config_tester.create_and_test_config_from_and_save_pretrained()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `create_and_test_config_to_json_file`

Occurrences: 1

Context: ...onfig_to_json_string()         self.config_tester.create_and_test_config_to_json_file()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `create_and_test_config_to_json_string`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.create_and_test_config_to_json_string()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `create_and_test_config_with_num_labels`

Occurrences: 1

Context: ..._and_save_pretrained()         self.config_tester.create_and_test_config_with_num_labels()         self.config_tester.check_config_can_be_...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `default_image_processor`

Occurrences: 3

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return (             VitPoseImageP...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `device_map`

Occurrences: 2

Context: ..._pretrained("usyd-community/vitpose-base-simple", device_map=torch_device)          image = prepare_img()     ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `expected_bbox`

Occurrences: 4

Context: ...pose_estimation(outputs, boxes=boxes)[0]          expected_bbox = torch.tensor([391.9900, 190.0800, 391.1575, 189...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `expected_height`

Occurrences: 2

Context: ...l()         result = model(pixel_values)          expected_height = (self.image_size[0] // self.patch_size[0]) * se...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `expected_keypoints`

Occurrences: 4

Context: ...[391.9900, 190.0800, 391.1575, 189.3034])         expected_keypoints = torch.tensor(             [                 [3....

[View in documentation](test_modeling_vitpose.py_docs.md)

### `expected_scores`

Occurrences: 4

Context: ...6e02, 1.7948e02],             ]         )         expected_scores = torch.tensor([8.7529e-01, 8.4315e-01, 9.2678e-0...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...assert heatmaps.shape == (2, 17, 64, 48)          expected_slice = torch.tensor(             [                 [9....

[View in documentation](test_modeling_vitpose.py_docs.md)

### `expected_width`

Occurrences: 2

Context: .../ self.patch_size[0]) * self.scale_factor         expected_width = (self.image_size[1] // self.patch_size[1]) * se...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...-simple"         model = VitPoseForPoseEstimation.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `functools`

Occurrences: 1

Context: ...se model."""  import inspect import unittest from functools import cached_property  import requests  from tra...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `get_backbone_config`

Occurrences: 2

Context: ...n VitPoseConfig(             backbone_config=self.get_backbone_config(),         )      def get_backbone_config(self): ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `get_torch_major_and_minor_version`

Occurrences: 2

Context: ...lable from transformers.utils.import_utils import get_torch_major_and_minor_version  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... = ConfigTester(self, config_class=VitPoseConfig, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...def test_inference_pose_estimation(self):         image_processor = self.default_image_processor         model = Vi...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `image_size`

Occurrences: 11

Context: ...f,         parent,         batch_size=13,         image_size=[16 * 8, 12 * 8],         patch_size=[8, 8],     ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...able, is_vision_available from transformers.utils.import_utils import get_torch_major_and_minor_version  from .....

[View in documentation](test_modeling_vitpose.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_labels=2,         scale_factor=...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ... test_modeling_common.py, as VitPose does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...    labels,         ) = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...ing_common.py, as VitPose does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...g suite for the PyTorch VitPose model."""  import inspect import unittest from functools import cached_prop...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available from transformers.utils.impo...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...atch_size=[8, 8],         num_channels=3,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available from transformers.utils.import_utils import get_t...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "usyd-community/vitpose-base-simple"         mo...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `model_tester`

Occurrences: 4

Context: ...ion() != "2.7"      def setUp(self):         self.model_tester = VitPoseModelTester(self)         self.config_te...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ensors="pt").to(torch_device)          with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ... * 8, 12 * 8],         patch_size=[8, 8],         num_channels=3,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ..._size=10,         initializer_range=0.02,         num_labels=2,         scale_factor=4,         out_indices=[-...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...e seq length equals the number of patches         num_patches = (image_size[0] // patch_size[0]) * (image_size[...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ...    num_labels=2,         scale_factor=4,         out_indices=[-1],         scope=None,     ):         self.par...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ...=13,         image_size=[16 * 8, 12 * 8],         patch_size=[8, 8],         num_channels=3,         is_traini...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `pose_results`

Occurrences: 12

Context: ..., 0, :3, :3], expected_slice, atol=1e-4)          pose_results = image_processor.post_process_pose_estimation(ou...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `post_process_pose_estimation`

Occurrences: 2

Context: ...tol=1e-4)          pose_results = image_processor.post_process_pose_estimation(outputs, boxes=boxes)[0]          expected_bbox =...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...])         self.seq_length = num_patches      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...pected_height, expected_width)         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `prepare_img`

Occurrences: 3

Context: ...fy our results on an image of people in house def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `requests`

Occurrences: 2

Context: ...est from functools import cached_property  import requests  from transformers import VitPoseBackboneConfig, ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...PoseConfig from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...puts = image_processor(images=image, boxes=boxes, return_tensors="pt").to(torch_device)          with torch.no_gra...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `scale_factor`

Occurrences: 5

Context: ...ializer_range=0.02,         num_labels=2,         scale_factor=4,         out_indices=[-1],         scope=None, ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...) * (image_size[1] // patch_size[1])         self.seq_length = num_patches      def prepare_config_and_inputs(...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...torch_major_and_minor_version() != "2.7"      def setUp(self):         self.model_tester = VitPoseModelTe...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_batched_inference`

Occurrences: 1

Context: ..._scores, rtol=1e-4, atol=1e-4)      @slow     def test_batched_inference(self):         image_processor = self.default_ima...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...fig_tester.check_config_arguments_init()      def test_batching_equivalence(self, atol=3e-4, rtol=3e-4):         super().test...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.create_and_test...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import get_torch_major_and_minor_version  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_for_pose_estimation`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_for_pose_estimation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ..._use_reentrant_false(self):         pass      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_inference_pose_estimation`

Occurrences: 1

Context: ...           else None         )      @slow     def test_inference_pose_estimation(self):         image_processor = self.default_ima...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_model_common_attributes`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_common_attributes(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...estimation(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "usyd-community/vitpo...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...Estimation,) if is_torch_available() else ()      test_resize_embeddings = False     test_torch_exportable = True     test...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     test_torch_exportable = True     test_torch_exportable_strictly = get_t...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_torch_exportable_strictly`

Occurrences: 1

Context: ...ings = False     test_torch_exportable = True     test_torch_exportable_strictly = get_torch_major_and_minor_version() != "2.7"   ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...="VitPose does not support training yet")     def test_training(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...="VitPose does not support training yet")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...="VitPose does not support training yet")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...="VitPose does not support training yet")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      def test_forward_signatu...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...seBackboneConfig, VitPoseConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `torch`

Occurrences: 19

Context: ... ids_tensor   if is_torch_available():     import torch      from transformers import VitPoseForPoseEstim...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ols import cached_property  import requests  from transformers import VitPoseBackboneConfig, VitPoseConfig from ...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... import VitPoseBackboneConfig, VitPoseConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.utils.import_utils import get_torch_major_and_minor_version  from .....

[View in documentation](test_modeling_vitpose.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...        attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_l...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `unittest`

Occurrences: 10

Context: ... PyTorch VitPose model."""  import inspect import unittest from functools import cached_property  import req...

[View in documentation](test_modeling_vitpose.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...num_channels=3,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_vitpose.py_docs.md)

