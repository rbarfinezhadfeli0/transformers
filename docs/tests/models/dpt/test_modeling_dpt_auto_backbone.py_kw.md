# Keywords: test_modeling_dpt_auto_backbone.py

**File**: `tests/models/dpt/test_modeling_dpt_auto_backbone.py`
**Keywords extracted**: 113

---

## Keyword Index

### `AutoBackbone`

Occurrences: 2

Context: ...mmon_tests()      @unittest.skip(reason="DPT with AutoBackbone does not have a base model and hence no input_emb...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...version  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `DPTForDepthEstimation`

Occurrences: 10

Context: ...):     import torch      from transformers import DPTForDepthEstimation     from transformers.models.auto.modeling_auto i...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `DPTImageProcessor`

Occurrences: 4

Context: ...om PIL import Image      from transformers import DPTImageProcessor   class DPTModelTester:     def __init__(        ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `DPTModelIntegrationTest`

Occurrences: 1

Context: ...mage   @require_torch @require_vision @slow class DPTModelIntegrationTest(unittest.TestCase):     def test_inference_depth_...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `DPTModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class DPTModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `DPTModelTester`

Occurrences: 2

Context: ...rom transformers import DPTImageProcessor   class DPTModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `Dinov2Config`

Occurrences: 2

Context: ...el."""  import unittest  from transformers import Dinov2Config, DPTConfig from transformers.file_utils import is...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `Expectations`

Occurrences: 4

Context: ..._available from transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `Image`

Occurrences: 2

Context: ...S   if is_vision_available():     from PIL import Image      from transformers import DPTImageProcessor  ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `MODEL_MAPPING_NAMES`

Occurrences: 3

Context: ...rom transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch DPT model."""  import unittest  from transformers...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...DPTImageProcessor   class DPTModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (DPTForDepthEstimation,) if is_torch_available(...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `apply_layernorm`

Occurrences: 3

Context: ...       out_features=["stage1", "stage2"],         apply_layernorm=False,         reshape_hidden_states=False,      ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...tation()).to(torch_device)          torch.testing.assert_close(outputs.predicted_depth[0, :3, :3], expected_slic...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...as DPT does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `backbone_config`

Occurrences: 1

Context: ...nfig(self):         return DPTConfig(             backbone_config=self.get_backbone_config(),             backbone=...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=2,         num_channels=3,         image_size=32,...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=DPTConfig, has_text_modality=False, hidden_size=3...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = DPTModelTester(self)         self.config_tester = ConfigTester(self, config_class=DPTConfig, has_...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `create_and_check_for_depth_estimation`

Occurrences: 2

Context: ...es=self.reshape_hidden_states,         )      def create_and_check_for_depth_estimation(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...pth          # verify the predicted depth         expected_shape = torch.Size((1, 576, 736))         self.assertEq...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `expected_slice`

Occurrences: 6

Context: ...8.0538, 8.0145]],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ... import Dinov2Config, DPTConfig from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: .../dpt-large"         model = DPTForDepthEstimation.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `fusion_hidden_size`

Occurrences: 5

Context: ...=False,         neck_hidden_sizes=[2, 2],         fusion_hidden_size=6,     ):         self.parent = parent         se...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `get_backbone_config`

Occurrences: 2

Context: ...eturn DPTConfig(             backbone_config=self.get_backbone_config(),             backbone=None,             neck_hi...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ge_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `get_expectation`

Occurrences: 3

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)          torch.testing.assert...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `get_torch_major_and_minor_version`

Occurrences: 2

Context: ...evice from transformers.utils.import_utils import get_torch_major_and_minor_version  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...         model.to(torch_device)             model.gradient_checkpointing_enable()             model.train()             inputs = ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ster = ConfigTester(self, config_class=DPTConfig, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...  num_labels=3,         is_training=True,         hidden_size=4,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ..._inference_depth_estimation_dinov2(self):         image_processor = DPTImageProcessor.from_pretrained("facebook/dpt...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `image_size`

Occurrences: 12

Context: ...    batch_size=2,         num_channels=3,         image_size=32,         patch_size=16,         use_labels=Tru...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ision, slow, torch_device from transformers.utils.import_utils import get_torch_major_and_minor_version  from .....

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `input_embeddings`

Occurrences: 2

Context: ...oBackbone does not have a base model and hence no input_embeddings")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...s of test_modeling_common.py, as DPT does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...odeling_common.py, as DPT does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         intermediate_size=8,         out_features=["stage1", "stage2"],    ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ig, DPTConfig from transformers.file_utils import is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...   use_labels=True,         num_labels=3,         is_training=True,         hidden_size=4,         num_hidden_l...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ransformers.file_utils import is_torch_available, is_vision_available from transformers.testing_utils import Expectatio...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `model_class`

Occurrences: 11

Context: ...inputs)      def test_training(self):         for model_class in self.all_model_classes:             if model_c...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "Intel/dpt-large"         model = DPTForDepthEs...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `model_tester`

Occurrences: 5

Context: ...ion() != "2.7"      def setUp(self):         self.model_tester = DPTModelTester(self)         self.config_tester...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...DepthEstimation     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 5

Context: ...lse,         reshape_hidden_states=False,         neck_hidden_sizes=[2, 2],         fusion_hidden_size=6,     ):     ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...evice)          # forward pass         with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...dden_size=4,         num_hidden_layers=2,         num_attention_heads=2,         intermediate_size=8,         out_featu...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=2,         num_channels=3,         image_size=32,         patch_size=16, ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... is_training=True,         hidden_size=4,         num_hidden_layers=2,         num_attention_heads=2,         interme...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...  patch_size=16,         use_labels=True,         num_labels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `out_features`

Occurrences: 5

Context: ...ion_heads=2,         intermediate_size=8,         out_features=["stage1", "stage2"],         apply_layernorm=Fal...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...   num_channels=3,         image_size=32,         patch_size=16,         use_labels=True,         num_labels=3...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...hEstimation,) if is_torch_available() else ()     pipeline_model_mapping = {"depth-estimation": DPTForDepthEstimation} if ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `predicted_depth`

Occurrences: 13

Context: ...el_values)         self.parent.assertEqual(result.predicted_depth.shape, (self.batch_size, self.image_size, self.im...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ....image_size // self.patch_size) ** 2 + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...size, self.image_size, self.image_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...m transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...testing_utils import Expectations, require_torch, require_vision, slow, torch_device from transformers.utils.impor...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `reshape_hidden_states`

Occurrences: 5

Context: ..."stage2"],         apply_layernorm=False,         reshape_hidden_states=False,         neck_hidden_sizes=[2, 2],         ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...config_and_inputs_for_common()             config.return_dict = True              if model_class.__name__ in MO...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             loss = model(**inputs).loss    ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="DPT with AutoBackbo...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...size         # DPT's sequence length         self.seq_length = (self.image_size // self.patch_size) ** 2 + 1  ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...torch_major_and_minor_version() != "2.7"      def setUp(self):         self.model_tester = DPTModelTester...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...n MODEL_MAPPING_NAMES.values() or not model_class.supports_gradient_checkpointing:                 continue             model = mod...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import get_torch_major_and_minor_version  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_for_depth_estimation`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_for_depth_estimation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_inference_depth_estimation_beit`

Occurrences: 1

Context: ...], expected_slice, rtol=2e-4, atol=2e-4)      def test_inference_depth_estimation_beit(self):         image_processor = DPTImageProcesso...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_inference_depth_estimation_dinov2`

Occurrences: 1

Context: ...TModelIntegrationTest(unittest.TestCase):     def test_inference_depth_estimation_dinov2(self):         image_processor = DPTImageProcesso...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_inference_depth_estimation_swinv2`

Occurrences: 1

Context: ...], expected_slice, rtol=2e-4, atol=2e-4)      def test_inference_depth_estimation_swinv2(self):         image_processor = DPTImageProcesso...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ase model and hence no input_embeddings")     def test_inputs_embeds(self):         pass      def test_for_depth_estim...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "Intel/dpt-large"    ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...ase model and hence no input_embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...hEstimation} if is_torch_available() else {}      test_resize_embeddings = False     test_torch_exportable = True     test...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...) else {}      test_resize_embeddings = False     test_torch_exportable = True     test_torch_exportable_strictly = get_t...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_torch_exportable_strictly`

Occurrences: 1

Context: ...ings = False     test_torch_exportable = True     test_torch_exportable_strictly = get_torch_major_and_minor_version() != "2.7"   ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...for_depth_estimation(*config_and_inputs)      def test_training(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_training_gradient_checkpointing(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `torch`

Occurrences: 13

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import DPTForDepthEstimati...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...xpectations, require_torch, require_vision, slow, torch_device from transformers.utils.import_utils import get_t...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `transformers`

Occurrences: 9

Context: ... the PyTorch DPT model."""  import unittest  from transformers import Dinov2Config, DPTConfig from transformers....

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `transformers.file_utils`

Occurrences: 1

Context: ... transformers import Dinov2Config, DPTConfig from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...ransformers import DPTForDepthEstimation     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils.import_utils import get_torch_major_and_minor_version  from .....

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...sting suite for the PyTorch DPT model."""  import unittest  from transformers import Dinov2Config, DPTConfig...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...config_and_inputs_for_common()             config.use_cache = False             config.return_dict = True    ...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...    image_size=32,         patch_size=16,         use_labels=True,         num_labels=3,         is_training=T...

[View in documentation](test_modeling_dpt_auto_backbone.py_docs.md)

