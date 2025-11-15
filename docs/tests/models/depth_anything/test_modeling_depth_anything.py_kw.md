# Keywords: test_modeling_depth_anything.py

**File**: `tests/models/depth_anything/test_modeling_depth_anything.py`
**Keywords extracted**: 126

---

## Keyword Index

### `AutoBackbone`

Occurrences: 2

Context: ...)      @unittest.skip(reason="Depth Anything with AutoBackbone does not have a base model and hence no input_emb...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...version  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `DPTImageProcessor`

Occurrences: 4

Context: ...om PIL import Image      from transformers import DPTImageProcessor   class DepthAnythingModelTester:     # Copied fr...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `DepthAnything`

Occurrences: 1

Context: ...r.create_and_check_for_depth_estimation with DPT->DepthAnything     def create_and_check_for_depth_estimation(sel...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `DepthAnythingConfig`

Occurrences: 3

Context: ...unittest  import pytest  from transformers import DepthAnythingConfig, Dinov2Config from transformers.file_utils import...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `DepthAnythingForDepthEstimation`

Occurrences: 8

Context: ...):     import torch      from transformers import DepthAnythingForDepthEstimation   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `DepthAnythingModelIntegrationTest`

Occurrences: 1

Context: ...mage   @require_torch @require_vision @slow class DepthAnythingModelIntegrationTest(unittest.TestCase):     def test_inference(self):...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `DepthAnythingModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class DepthAnythingModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `DepthAnythingModelTester`

Occurrences: 2

Context: ...rom transformers import DPTImageProcessor   class DepthAnythingModelTester:     # Copied from tests.models.dpt.test_modeling...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `Image`

Occurrences: 2

Context: ...n   if is_vision_available():     from PIL import Image      from transformers import DPTImageProcessor  ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `LiheYoung`

Occurrences: 5

Context: ...odel_from_pretrained(self):         model_name = "LiheYoung/depth-anything-small-hf"         model = DepthAny...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Depth Anything model."""  import unittest  import...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...pt.test_modeling_dpt_auto_backbone.DPTModelTester.__init__     def __init__(         self,         parent,  ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `_validate_backbone_init`

Occurrences: 3

Context: ...   def test_backbone_selection(self):         def _validate_backbone_init():             for model_class in self.all_model_...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (DepthAnythingForDepthEstimation,) if is_torch_...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `apply_layernorm`

Occurrences: 3

Context: ...       out_features=["stage1", "stage2"],         apply_layernorm=False,         reshape_hidden_states=False,      ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...        ).to(torch_device)          torch.testing.assert_close(predicted_depth[0, :3, :3], expected_slice, rtol=...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ything does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `backbone_config`

Occurrences: 3

Context: ...:         return DepthAnythingConfig(             backbone_config=self.get_backbone_config(),             reassembl...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `backbone_kwargs`

Occurrences: 2

Context: ...ndices or just return the features         config.backbone_kwargs = {"out_indices": (-2, -1)}         _validate_bac...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=2,         num_channels=3,         image_size=32,...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...ty=False,             hidden_size=37,             common_properties=["patch_size"],         )      def test_config(se...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=DepthAnythingConfig,             has_text_modalit...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ter = DepthAnythingModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `create_and_check_for_depth_estimation`

Occurrences: 3

Context: ...pt.test_modeling_dpt_auto_backbone.DPTModelTester.create_and_check_for_depth_estimation with DPT->DepthAnything     def create_and_check_...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `eager_outputs`

Occurrences: 3

Context: ...        with torch.no_grad():                     eager_outputs = model(**inputs)                     exported_ou...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...pth          # verify the predicted depth         expected_shape = torch.Size([1, 518, 686])         self.assertEq...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...l(predicted_depth.shape, expected_shape)          expected_slice = torch.tensor(             [[8.8223, 8.6483, 8.6...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `exported_outputs`

Occurrences: 3

Context: ...ger_outputs = model(**inputs)                     exported_outputs = exported_program.module().forward(inputs["pixel...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `exported_program`

Occurrences: 2

Context: ...n_tensors="pt").to(torch_device)                  exported_program = torch.export.export(                     model,...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...pthAnythingConfig, Dinov2Config from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ..."         model = DepthAnythingForDepthEstimation.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `fusion_hidden_size`

Occurrences: 5

Context: ...=False,         neck_hidden_sizes=[2, 2],         fusion_hidden_size=6,     ):         self.parent = parent         se...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `get_backbone_config`

Occurrences: 3

Context: ...hAnythingConfig(             backbone_config=self.get_backbone_config(),             reassemble_hidden_size=self.hidden...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ge_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `get_torch_major_and_minor_version`

Occurrences: 3

Context: ...evice from transformers.utils.import_utils import get_torch_major_and_minor_version  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...    config_class=DepthAnythingConfig,             has_text_modality=False,             hidden_size=37,             co...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  num_labels=3,         is_training=True,         hidden_size=4,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...):         # -- `relative` depth model --         image_processor = DPTImageProcessor.from_pretrained("LiheYoung/de...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `image_size`

Occurrences: 12

Context: ...    batch_size=2,         num_channels=3,         image_size=32,         patch_size=16,         use_labels=Tru...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ision, slow, torch_device from transformers.utils.import_utils import get_torch_major_and_minor_version  from .....

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `input_embeddings`

Occurrences: 2

Context: ...oBackbone does not have a base model and hence no input_embeddings")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...odeling_common.py, as Depth Anything does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `inputs_dict`

Occurrences: 3

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...mon.py, as Depth Anything does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         intermediate_size=8,         out_features=["stage1", "stage2"],    ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ... Dinov2Config from transformers.file_utils import is_torch_available, is_vision_available from transformers.pytorch_ut...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `is_torch_greater_or_equal_than_2_4`

Occurrences: 2

Context: ..._available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from transformers.testing_utils import require_to...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...   use_labels=True,         num_labels=3,         is_training=True,         hidden_size=4,         num_hidden_l...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ransformers.file_utils import is_torch_available, is_vision_available from transformers.pytorch_utils import is_torch_g...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...   def _validate_backbone_init():             for model_class in self.all_model_classes:                 model ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "LiheYoung/depth-anything-small-hf"         mod...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `model_tester`

Occurrences: 4

Context: ...ion() != "2.7"      def setUp(self):         self.model_tester = DepthAnythingModelTester(self)         self.con...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 5

Context: ...lse,         reshape_hidden_states=False,         neck_hidden_sizes=[2, 2],         fusion_hidden_size=6,     ):     ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...evice)          # forward pass         with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...dden_size=4,         num_hidden_layers=2,         num_attention_heads=2,         intermediate_size=8,         out_featu...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=2,         num_channels=3,         image_size=32,         patch_size=16, ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... is_training=True,         hidden_size=4,         num_hidden_layers=2,         num_attention_heads=2,         interme...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...  patch_size=16,         use_labels=True,         num_labels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `out_features`

Occurrences: 5

Context: ...ion_heads=2,         intermediate_size=8,         out_features=["stage1", "stage2"],         apply_layernorm=Fal...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ...          model.eval()                  # Confirm out_indices propagated to backbone                 self.asser...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ...   num_channels=3,         image_size=32,         patch_size=16,         use_labels=True,         num_labels=3...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...hEstimation,) if is_torch_available() else ()     pipeline_model_mapping = {"depth-estimation": DepthAnythingForDepthEstim...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `predicted_depth`

Occurrences: 13

Context: ...el_values)         self.parent.assertEqual(result.predicted_depth.shape, (self.batch_size, self.image_size, self.im...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...pt.test_modeling_dpt_auto_backbone.DPTModelTester.prepare_config_and_inputs     def prepare_config_and_inputs(self):         ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...pt.test_modeling_dpt_auto_backbone.DPTModelTester.prepare_config_and_inputs_for_common     def prepare_config_and_inputs_for_common(self...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `prepare_img`

Occurrences: 3

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...Depth Anything model."""  import unittest  import pytest  from transformers import DepthAnythingConfig, Di...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from tr...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `reassemble_hidden_size`

Occurrences: 1

Context: ...ne_config=self.get_backbone_config(),             reassemble_hidden_size=self.hidden_size,             patch_size=self.pat...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...l_than_2_4 from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils.impor...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `reshape_hidden_states`

Occurrences: 5

Context: ..."stage2"],         apply_layernorm=False,         reshape_hidden_states=False,         neck_hidden_sizes=[2, 2],         ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="Depth Anything with...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...size         # DPT's sequence length         self.seq_length = (self.image_size // self.patch_size) ** 2 + 1  ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...torch_major_and_minor_version() != "2.7"      def setUp(self):         self.model_tester = DepthAnythingM...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_backbone_selection`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_backbone_selection(self):         def _validate_backbone_init():    ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...mon_properties=["patch_size"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import get_torch_major_and_minor_version  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_export`

Occurrences: 1

Context: ...1e-4)      @pytest.mark.torch_export_test     def test_export(self):         for strict in [False, True]:      ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_for_depth_estimation`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_for_depth_estimation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...gModelIntegrationTest(unittest.TestCase):     def test_inference(self):         # -- `relative` depth model --    ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ase model and hence no input_embeddings")     def test_inputs_embeds(self):         pass      def test_for_depth_estim...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "LiheYoung/depth-anyt...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...ase model and hence no input_embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_modeling_dpt_auto_backbone`

Occurrences: 5

Context: ...ngModelTester:     # Copied from tests.models.dpt.test_modeling_dpt_auto_backbone.DPTModelTester.__init__     def __init__(        ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...hEstimation} if is_torch_available() else {}      test_resize_embeddings = False     test_torch_exportable = True     test...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...) else {}      test_resize_embeddings = False     test_torch_exportable = True     test_torch_exportable_strictly = get_t...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_torch_exportable_strictly`

Occurrences: 1

Context: ...ings = False     test_torch_exportable = True     test_torch_exportable_strictly = get_torch_major_and_minor_version() != "2.7"   ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_training`

Occurrences: 1

Context: ... Anything does not support training yet")     def test_training(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ... Anything does not support training yet")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...torch_greater_or_equal_than_2_4 from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `tests.models.dpt.test_modeling_dpt_auto_backbone.DPTModelTester.__init__`

Occurrences: 1

Context: ...class DepthAnythingModelTester:     # Copied from tests.models.dpt.test_modeling_dpt_auto_backbone.DPTModelTester.__init__     def __init__(         self,         parent,  ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `tests.models.dpt.test_modeling_dpt_auto_backbone.DPTModelTester.create_and_check_for_depth_estimation`

Occurrences: 1

Context: ...shape_hidden_states,         )      # Copied from tests.models.dpt.test_modeling_dpt_auto_backbone.DPTModelTester.create_and_check_for_depth_estimation with DPT->DepthAnything     def create_and_check_...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `tests.models.dpt.test_modeling_dpt_auto_backbone.DPTModelTester.get_backbone_config`

Occurrences: 1

Context: ....fusion_hidden_size,         )      # Copied from tests.models.dpt.test_modeling_dpt_auto_backbone.DPTModelTester.get_backbone_config     def get_backbone_config(self):         return...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `tests.models.dpt.test_modeling_dpt_auto_backbone.DPTModelTester.prepare_config_and_inputs`

Occurrences: 1

Context: ...e // self.patch_size) ** 2 + 1      # Copied from tests.models.dpt.test_modeling_dpt_auto_backbone.DPTModelTester.prepare_config_and_inputs     def prepare_config_and_inputs(self):         ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `tests.models.dpt.test_modeling_dpt_auto_backbone.DPTModelTester.prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ....image_size, self.image_size))      # Copied from tests.models.dpt.test_modeling_dpt_auto_backbone.DPTModelTester.prepare_config_and_inputs_for_common     def prepare_config_and_inputs_for_common(self...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `torch`

Occurrences: 14

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import DepthAnythingForDep...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils.import_utils import get_t...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...ed_slice, rtol=1e-4, atol=1e-4)      @pytest.mark.torch_export_test     def test_export(self):         for strict in ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...g model."""  import unittest  import pytest  from transformers import DepthAnythingConfig, Dinov2Config from tra...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `transformers.file_utils`

Occurrences: 1

Context: ...ers import DepthAnythingConfig, Dinov2Config from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `transformers.pytorch_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from tr...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ls import is_torch_greater_or_equal_than_2_4 from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils.import_utils import get_torch_major_and_minor_version  from .....

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `unittest`

Occurrences: 9

Context: ... for the PyTorch Depth Anything model."""  import unittest  import pytest  from transformers import DepthAny...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...    image_size=32,         patch_size=16,         use_labels=True,         num_labels=3,         is_training=T...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 2

Context: ...      config.backbone = "resnet18"         config.use_pretrained_backbone = True         config.use_timm_backbone = True   ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

### `use_timm_backbone`

Occurrences: 2

Context: ...fig.use_pretrained_backbone = True         config.use_timm_backbone = True         config.backbone_config = None     ...

[View in documentation](test_modeling_depth_anything.py_docs.md)

