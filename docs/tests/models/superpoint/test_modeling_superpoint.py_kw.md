# Keywords: test_modeling_superpoint.py

**File**: `tests/models/superpoint/test_modeling_superpoint.py`
**Keywords extracted**: 106

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoImageProcessor   class SuperPointModelTester:     def __init__( ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `Image`

Occurrences: 3

Context: ... )  if is_vision_available():     from PIL import Image      from transformers import AutoImageProcessor ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_torch_available():     imp...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `SuperPoint`

Occurrences: 3

Context: ...   def prepare_config_and_inputs(self):         # SuperPoint expects a grayscale image as input         pixel_...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `SuperPointConfig`

Occurrences: 3

Context: ...models.superpoint.configuration_superpoint import SuperPointConfig from transformers.testing_utils import is_flaky, ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `SuperPointForKeypointDetection`

Occurrences: 12

Context: ...ort torch      from transformers import (         SuperPointForKeypointDetection,     )  if is_vision_available():     from PIL im...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `SuperPointModelIntegrationTest`

Occurrences: 1

Context: ...1, image2]   @require_torch @require_vision class SuperPointModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `SuperPointModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SuperPointModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `SuperPointModelTester`

Occurrences: 2

Context: ...om transformers import AutoImageProcessor   class SuperPointModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ss SuperPointModelTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (SuperPointForKeypointD...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...28, 128))                  with self.assertRaises(ValueError) as cm:                     model(**model_inputs)...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...eProcessor   class SuperPointModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...delTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (SuperPointForKeypointDetection,) if is_torch_a...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...-4,             )         )         torch.testing.assert_close(predicted_scores_image0_values, expected_scores_i...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=3,         image_width=80,         image_height=6...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `border_removal_distance`

Occurrences: 5

Context: ...s: int = -1,         nms_radius: int = 4,         border_removal_distance: int = 4,     ):         self.parent = parent    ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...ort inspect import unittest from functools import cached_property  from transformers.models.superpoint.configuratio...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...ty=False,             hidden_size=37,             common_properties=["encoder_hidden_sizes", "decoder_hidden_size"], ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=SuperPointConfig,             has_text_modality=F...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...tester = SuperPointModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `configuration_superpoint`

Occurrences: 1

Context: ...hed_property  from transformers.models.superpoint.configuration_superpoint import SuperPointConfig from transformers.testing...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `conv_layer_size`

Occurrences: 2

Context: ..., num_channels, width, height)             for i, conv_layer_size in enumerate(self.model_tester.encoder_hidden_siz...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `create_and_check_keypoint_detection`

Occurrences: 2

Context: ...=self.border_removal_distance,         )      def create_and_check_keypoint_detection(self, config, pixel_values):         model = Supe...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `decoder_hidden_size`

Occurrences: 6

Context: ...dden_sizes: list[int] = [32, 32, 64, 64],         decoder_hidden_size: int = 128,         keypoint_decoder_dim: int = 6...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return AutoImageProcessor.from_pre...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `descriptor_decoder_dim`

Occurrences: 5

Context: ...,         keypoint_decoder_dim: int = 65,         descriptor_decoder_dim: int = 128,         keypoint_threshold: float = 0...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `encoder_hidden_sizes`

Occurrences: 8

Context: ... image_width=80,         image_height=60,         encoder_hidden_sizes: list[int] = [32, 32, 64, 64],         decoder_hi...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `expected_descriptors_shape`

Occurrences: 2

Context: ...number_keypoints,             )         )         expected_descriptors_shape = torch.Size((len(images), expected_max_number_ke...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `expected_keypoints_shape`

Occurrences: 2

Context: ...image0, expected_number_keypoints_image1)         expected_keypoints_shape = torch.Size((len(images), expected_max_number_ke...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `expected_max_number_keypoints`

Occurrences: 4

Context: ...   expected_number_keypoints_image1 = 830         expected_max_number_keypoints = max(expected_number_keypoints_image0, expected_...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `expected_scores_shape`

Occurrences: 2

Context: ...ages), expected_max_number_keypoints, 2))         expected_scores_shape = torch.Size(             (                 len(i...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...):         model = SuperPointForKeypointDetection.from_pretrained(self.from_pretrained_id)         self.assertIsNot...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `from_pretrained_id`

Occurrences: 2

Context: ...embeddings = False     has_attentions = False     from_pretrained_id = "magic-leap-community/superpoint"      def setU...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `functools`

Occurrences: 1

Context: ... the License. import inspect import unittest from functools import cached_property  from transformers.models....

[View in documentation](test_modeling_superpoint.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._height, self.image_width])         config = self.get_config()         return config, pixel_values      def ge...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     has_attentions = False     from_pretrained_id = "magic-leap-comm...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...       config_class=SuperPointConfig,             has_text_modality=False,             hidden_size=37,             co...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...             has_text_modality=False,             hidden_size=37,             common_properties=["encoder_hidde...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...      self.parent.assertEqual(             result.hidden_states[-1].shape,             (                 self.bat...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `image_height`

Occurrences: 6

Context: ...    batch_size=3,         image_width=80,         image_height=60,         encoder_hidden_sizes: list[int] = [32...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `image_width`

Occurrences: 6

Context: ...lf,         parent,         batch_size=3,         image_width=80,         image_height=60,         encoder_hidd...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `inputs_dict`

Occurrences: 11

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...ason="SuperPointForKeypointDetection does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...sions and # limitations under the License. import inspect import unittest from functools import cached_prop...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...ointConfig from transformers.testing_utils import is_flaky, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `keypoint_decoder_dim`

Occurrences: 5

Context: ...,         decoder_hidden_size: int = 128,         keypoint_decoder_dim: int = 65,         descriptor_decoder_dim: int = ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `keypoint_threshold`

Occurrences: 5

Context: ...       descriptor_decoder_dim: int = 128,         keypoint_threshold: float = 0.005,         max_keypoints: int = -1, ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...e0 - 1]))         self.assertTrue(torch.all(torch.logical_not(outputs.mask[0, expected_number_keypoints_image0:...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `max_keypoints`

Occurrences: 5

Context: ...       keypoint_threshold: float = 0.005,         max_keypoints: int = -1,         nms_radius: int = 4,         b...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `model_class`

Occurrences: 11

Context: ...l_tester.prepare_config_and_inputs()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...            with torch.no_grad():                 model_inputs = self._prepare_for_class(inputs_dict, model_clas...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `model_tester`

Occurrences: 9

Context: ...ty/superpoint"      def setUp(self):         self.model_tester = SuperPointModelTester(self)         self.config...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `nms_radius`

Occurrences: 5

Context: ...= 0.005,         max_keypoints: int = -1,         nms_radius: int = 4,         border_removal_distance: int = ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...perPoint's feature maps are of shape (batch_size, num_channels, width, height)             for i, conv_layer_siz...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `output_hidden_states`

Occurrences: 5

Context: ...ape[-1], 2)          result = model(pixel_values, output_hidden_states=True)         self.parent.assertEqual(           ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...rPoint expects a grayscale image as input         pixel_values = floats_tensor([self.batch_size, 3, self.image_h...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...moval_distance = border_removal_distance      def prepare_config_and_inputs(self):         # SuperPoint expects a grayscale i...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...age_width // 8,             ),         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `prepare_imgs`

Occurrences: 2

Context: ...rtEqual(ValueError, cm.exception.__class__)   def prepare_imgs():     image1 = Image.open("./tests/fixtures/test...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... from transformers.testing_utils import is_flaky, require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ers.testing_utils import is_flaky, require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...gs()         inputs = preprocessor(images=images, return_tensors="pt").to(torch_device)         with torch.no_grad...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @is_flaky(description="The `indices` compu...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...d_id = "magic-leap-community/superpoint"      def setUp(self):         self.model_tester = SuperPointMode...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...()` in `top_k_keypoints` is not stable.")     def test_batching_equivalence(self):         super().test_batching_equivalence(...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...izes", "decoder_hidden_size"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...ction does not use feedforward chunking")     def test_feed_forward_chunking(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_forward_labels_should_be_none`

Occurrences: 1

Context: ..._id)         self.assertIsNotNone(model)      def test_forward_labels_should_be_none(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...k_keypoint_detection(*config_and_inputs)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference(self):         model = SuperPointForKeypointDetec...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...intDetection does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_keypoint_detection`

Occurrences: 1

Context: ...en_states_attentions(self):         pass      def test_keypoint_detection(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...uts_dict, config, model_class)      @slow     def test_model_from_pretrained(self):         model = SuperPointForKeypointDetec...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_to...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...tDetection,) if is_torch_available() else ()      test_resize_embeddings = False     has_attentions = False     from_pretr...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...utput any loss term in the forward pass")     def test_retain_grad_hidden_states_attentions(self):         pass      def test_keypoint_detect...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...ointDetection does not support training")     def test_training(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...ointDetection does not support training")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...ointDetection does not support training")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...ointDetection does not support training")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...erpoint import SuperPointConfig from transformers.testing_utils import is_flaky, require_torch, require_vision, s...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `tests_samples`

Occurrences: 2

Context: ...imgs():     image1 = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     image2 = Image.open("...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `top_k_keypoints`

Occurrences: 1

Context: ...ription="The `indices` computed with `topk()` in `top_k_keypoints` is not stable.")     def test_batching_equivalen...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `torch`

Occurrences: 18

Context: ...oats_tensor   if is_torch_available():     import torch      from transformers import (         SuperPoin...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `torch_device`

Occurrences: 9

Context: ...rt is_flaky, require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers.models.superpoint.configuration_superpoint import...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `transformers.models.superpoint.configuration_superpoint`

Occurrences: 1

Context: ...ttest from functools import cached_property  from transformers.models.superpoint.configuration_superpoint import SuperPointConfig from transformers.testing...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...iguration_superpoint import SuperPointConfig from transformers.testing_utils import is_flaky, require_torch, require_vision, s...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_superpoint.py_docs.md)

### `unittest`

Occurrences: 11

Context: ...itations under the License. import inspect import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_superpoint.py_docs.md)

