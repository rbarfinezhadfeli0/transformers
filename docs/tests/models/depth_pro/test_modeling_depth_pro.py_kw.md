# Keywords: test_modeling_depth_pro.py

**File**: `tests/models/depth_pro/test_modeling_depth_pro.py`
**Keywords extracted**: 135

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `DepthPro`

Occurrences: 6

Context: ...der the License. """Testing suite for the PyTorch DepthPro model."""  import unittest  import pytest  from t...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `DepthProConfig`

Occurrences: 3

Context: ...unittest  import pytest  from transformers import DepthProConfig from transformers.file_utils import is_torch_avai...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `DepthProForDepthEstimation`

Occurrences: 9

Context: ...rom torch import nn      from transformers import DepthProForDepthEstimation, DepthProModel     from transformers.models.auto....

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `DepthProImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import DepthProImageProcessor   class DepthProModelTester:     def __init__(   ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `DepthProModel`

Occurrences: 5

Context: ...m transformers import DepthProForDepthEstimation, DepthProModel     from transformers.models.auto.modeling_auto i...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `DepthProModelIntegrationTest`

Occurrences: 1

Context: ...mage   @require_torch @require_vision @slow class DepthProModelIntegrationTest(unittest.TestCase):     def test_inference_depth_...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `DepthProModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class DepthProModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `DepthProModelTester`

Occurrences: 2

Context: ...ransformers import DepthProImageProcessor   class DepthProModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `Image`

Occurrences: 2

Context: ...S   if is_vision_available():     from PIL import Image      from transformers import DepthProImageProces...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `MODEL_MAPPING_NAMES`

Occurrences: 3

Context: ...rom transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch DepthPro model."""  import unittest  import pytes...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ageProcessor   class DepthProModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (DepthProModel, DepthProForDepthEstimation) if ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...         ).to(torch_device)         torch.testing.assert_close(outputs.predicted_depth[0, :3, :3], expected_slic...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...pthPro does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=8,         image_size=64,         patch_size=16, ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `batched_pixel_values`

Occurrences: 2

Context: ....parent.assertIsNotNone(model.fov_model)          batched_pixel_values = pixel_values         row_pixel_values = pixel_v...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=DepthProConfig, has_text_modality=False, hidden_s...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = DepthProModelTester(self)         self.config_tester = ConfigTester(self, config_class=DepthProConfig,...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `create_and_check_for_depth_estimation`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_depth_estimation(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `create_and_check_for_fov`

Occurrences: 2

Context: ...ize, self.expected_depth_size)         )      def create_and_check_for_fov(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._fov_model=self.use_fov_model,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `expected_depth_size`

Occurrences: 6

Context: ...ook_ids) + len(scaled_images_ratios)         self.expected_depth_size = 2 ** (n_fusion_blocks + 1) * self.out_size     ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ... = 2 ** (n_fusion_blocks + 1) * out_size          expected_shape = torch.Size((1, expected_depth_size, expected_de...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...s.predicted_depth.shape, expected_shape)          expected_slice = torch.tensor(             [[1.0582, 1.1225, 1.1...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `field_of_view`

Occurrences: 4

Context: ..._batched_output_fov = model(batched_pixel_values).field_of_view             model_row_output_fov = model(row_pixe...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...nsformers import DepthProConfig from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `fov_model`

Occurrences: 2

Context: ...ice)         model.eval()          # check if the fov_model (DinoV2-based encoder) is created         self.pa...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `fov_model_config`

Occurrences: 5

Context: ...,             "patch_size": 6,         },         fov_model_config={             "model_type": "vit",             "n...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ..."apple/DepthPro-hf"         model = DepthProModel.from_pretrained(model_path)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `fusion_hidden_size`

Occurrences: 5

Context: ...s_training=True,         use_labels=True,         fusion_hidden_size=16,         intermediate_hook_ids=[1, 0],        ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ge_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...         model.to(torch_device)             model.gradient_checkpointing_enable()             model.train()             inputs = ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...= ConfigTester(self, config_class=DepthProConfig, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...             "num_hidden_layers": 2,             "hidden_size": 16,             "num_attention_heads": 1,      ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `image_model_config`

Occurrences: 11

Context: ..._range=0.02,         use_fov_model=False,         image_model_config={             "model_type": "dinov2",            ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...         model_path = "apple/DepthPro-hf"         image_processor = DepthProImageProcessor.from_pretrained(model_pa...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...lf,         parent,         batch_size=8,         image_size=64,         patch_size=16,         num_channels=3...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...     scaled_images_feature_dims=[12, 12],         initializer_range=0.02,         use_fov_model=False,         image_...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...test_modeling_common.py, as DepthPro does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ng_common.py, as DepthPro does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `intermediate_feature_dims`

Occurrences: 5

Context: ...16,         intermediate_hook_ids=[1, 0],         intermediate_feature_dims=[10, 8],         scaled_images_ratios=[0.5, 1.0],...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `intermediate_hook_ids`

Occurrences: 7

Context: ...bels=True,         fusion_hidden_size=16,         intermediate_hook_ids=[1, 0],         intermediate_feature_dims=[10, 8]...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...epthProConfig from transformers.file_utils import is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...   patch_size=16,         num_channels=3,         is_training=True,         use_labels=True,         fusion_hid...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ransformers.file_utils import is_torch_available, is_vision_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `kaiming_normal`

Occurrences: 1

Context: ...arted when switched from normal initialization to kaiming_normal initialization     # maybe because the magnitude ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...el_values)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `model_batched_output_fov`

Occurrences: 4

Context: ...es[:1]          with torch.no_grad():             model_batched_output_fov = model(batched_pixel_values).field_of_view      ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `model_class`

Occurrences: 13

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...tput_fov - model_batched_output_fov[:1]))         model_name = model.__class__.__name__         self.parent.as...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `model_path`

Occurrences: 8

Context: ...    def test_model_from_pretrained(self):         model_path = "apple/DepthPro-hf"         model = DepthProMod...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `model_row_output_fov`

Occurrences: 3

Context: ...l(batched_pixel_values).field_of_view             model_row_output_fov = model(row_pixel_values).field_of_view          ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `model_tester`

Occurrences: 10

Context: ...ortable = True      def setUp(self):         self.model_tester = DepthProModelTester(self)         self.config_t...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...=False,         image_model_config={             "model_type": "dinov2",             "num_hidden_layers": 2,  ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ..., DepthProModel     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `n_fusion_blocks`

Occurrences: 4

Context: ...e**2 + 1  # we add 1 for the [CLS] token          n_fusion_blocks = len(intermediate_hook_ids) + len(scaled_images_...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...xel_values = pixel_values[:1]          with torch.no_grad():             model_batched_output_fov = model(b...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `normal`

Occurrences: 1

Context: ...      pass      # this started when switched from normal initialization to kaiming_normal initialization  ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...": 2,             "hidden_size": 16,             "num_attention_heads": 1,             "patch_size": 4,         },     ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...    image_size=64,         patch_size=16,         num_channels=3,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...             "model_type": "dinov2",             "num_hidden_layers": 2,             "hidden_size": 16,             "...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...,             "patch_size": 8,         },         num_labels=3,     ):         self.parent = parent         se...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `out_size`

Occurrences: 5

Context: ...ent for a backbone other than dinov2         self.out_size = patch_size // image_model_config["patch_size"] ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `patch_model_config`

Occurrences: 5

Context: ...,             "patch_size": 4,         },         patch_model_config={             "model_type": "vit",             "n...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...     batch_size=8,         image_size=64,         patch_size=16,         num_channels=3,         is_training=T...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...thEstimation) if is_torch_available() else ()     pipeline_model_mapping = (         {             "depth-estimation": Dep...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...odel(**inputs)          outputs = image_processor.post_process_depth_estimation(             outputs,             target_sizes=[[...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `predicted_depth`

Occurrences: 6

Context: ...      self.parent.assertEqual(             result.predicted_depth.shape, (self.batch_size, self.expected_depth_size...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...** (n_fusion_blocks + 1) * self.out_size      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...for fov. Difference={diff}."),         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `prepare_img`

Occurrences: 3

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...Torch DepthPro model."""  import unittest  import pytest  from transformers import DepthProConfig from tra...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, require_vision, slow, torch_device  from ...test...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...config_and_inputs_for_common()             config.return_dict = True              if model_class.__name__ in MO...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             loss = model(**inputs).loss    ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `row_pixel_values`

Occurrences: 2

Context: ...      batched_pixel_values = pixel_values         row_pixel_values = pixel_values[:1]          with torch.no_grad():...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="Inductor error: nam...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `scaled_images_feature_dims`

Occurrences: 5

Context: ... scaled_images_overlap_ratios=[0.0, 0.2],         scaled_images_feature_dims=[12, 12],         initializer_range=0.02,        ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `scaled_images_overlap_ratios`

Occurrences: 5

Context: ...         scaled_images_ratios=[0.5, 1.0],         scaled_images_overlap_ratios=[0.0, 0.2],         scaled_images_feature_dims=[1...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `scaled_images_ratios`

Occurrences: 7

Context: ...       intermediate_feature_dims=[10, 8],         scaled_images_ratios=[0.5, 1.0],         scaled_images_overlap_ratios=...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ... // image_model_config["patch_size"]         self.seq_length = self.out_size**2 + 1  # we add 1 for the [CLS] ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = DepthProModelT...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...n MODEL_MAPPING_NAMES.values() or not model_class.supports_gradient_checkpointing:                 continue             model = mod...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...epth_estimation(             outputs,             target_sizes=[[image.height, image.width]],         )         ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ... when followed by many convolution layers     def test_batching_equivalence(self, atol=1e-4, rtol=1e-4):         super().test...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...orch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_for_depth_estimation`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_depth_estimation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_for_fov`

Occurrences: 1

Context: ...for_depth_estimation(*config_and_inputs)      def test_for_fov(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_inference_depth_estimation`

Occurrences: 1

Context: ...oModelIntegrationTest(unittest.TestCase):     def test_inference_depth_estimation(self):         model_path = "apple/DepthPro-hf"  ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...on="DepthPro does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ivalence(atol=atol, rtol=rtol)      @slow     def test_model_from_pretrained(self):         model_path = "apple/DepthPro-hf"  ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_post_processing_depth_estimation`

Occurrences: 1

Context: ...w, expected_slice, atol=1e-4, rtol=1e-4)      def test_post_processing_depth_estimation(self):         model_path = "apple/DepthPro-hf"  ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...ned")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...te_and_check_for_fov(*config_and_inputs)      def test_training(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_training_gradient_checkpointing(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      # this started when swit...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `torch`

Occurrences: 14

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...ueUnaryFn_log2' is not defined")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...utils import require_torch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...o model."""  import unittest  import pytest  from transformers import DepthProConfig from transformers.file_util...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `transformers.file_utils`

Occurrences: 1

Context: ...est  from transformers import DepthProConfig from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...epthProForDepthEstimation, DepthProModel     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `unittest`

Occurrences: 7

Context: ... suite for the PyTorch DepthPro model."""  import unittest  import pytest  from transformers import DepthPro...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...config_and_inputs_for_common()             config.use_cache = False             config.return_dict = True    ...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `use_fov_model`

Occurrences: 6

Context: ...[12, 12],         initializer_range=0.02,         use_fov_model=False,         image_model_config={             "...

[View in documentation](test_modeling_depth_pro.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...num_channels=3,         is_training=True,         use_labels=True,         fusion_hidden_size=16,         inte...

[View in documentation](test_modeling_depth_pro.py_docs.md)

