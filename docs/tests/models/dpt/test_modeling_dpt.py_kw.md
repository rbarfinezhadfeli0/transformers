# Keywords: test_modeling_dpt.py

**File**: `tests/models/dpt/test_modeling_dpt.py`
**Keywords extracted**: 143

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_dpt.py_docs.md)

### `DPTConfig`

Occurrences: 3

Context: ...unittest  import pytest  from transformers import DPTConfig from transformers.file_utils import is_torch_avai...

[View in documentation](test_modeling_dpt.py_docs.md)

### `DPTForDepthEstimation`

Occurrences: 9

Context: ...rom torch import nn      from transformers import DPTForDepthEstimation, DPTForSemanticSegmentation, DPTModel     from tr...

[View in documentation](test_modeling_dpt.py_docs.md)

### `DPTImageProcessor`

Occurrences: 6

Context: ...om PIL import Image      from transformers import DPTImageProcessor   class DPTModelTester:     def __init__(        ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `DPTModelIntegrationTest`

Occurrences: 1

Context: ...mage   @require_torch @require_vision @slow class DPTModelIntegrationTest(unittest.TestCase):     def test_inference_depth_...

[View in documentation](test_modeling_dpt.py_docs.md)

### `DPTModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class DPTModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_dpt.py_docs.md)

### `DPTModelTester`

Occurrences: 2

Context: ...rom transformers import DPTImageProcessor   class DPTModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `Expectations`

Occurrences: 2

Context: ...l_than_2_4 from transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_dpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_dpt.py_docs.md)

### `Image`

Occurrences: 2

Context: ...S   if is_vision_available():     from PIL import Image      from transformers import DPTImageProcessor  ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `MODEL_MAPPING_NAMES`

Occurrences: 3

Context: ...rom transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_dpt.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_dpt.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_dpt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch DPT model."""  import unittest  import pytest  fr...

[View in documentation](test_modeling_dpt.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...DPTImageProcessor   class DPTModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_dpt.py_docs.md)

### `_validate_backbone_init`

Occurrences: 3

Context: ...   def test_backbone_selection(self):         def _validate_backbone_init():             for model_class in self.all_model_...

[View in documentation](test_modeling_dpt.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...0).unsqueeze(1), size=(500, 500), mode="bicubic", align_corners=False         ).squeeze()         self.assertTrue...

[View in documentation](test_modeling_dpt.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (DPTModel, DPTForDepthEstimation, DPTForSemanti...

[View in documentation](test_modeling_dpt.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...tation()).to(torch_device)          torch.testing.assert_close(outputs.predicted_depth[0, :3, :3], expected_slic...

[View in documentation](test_modeling_dpt.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...as DPT does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         initializer_range=0.02,         num_...

[View in documentation](test_modeling_dpt.py_docs.md)

### `backbone_config`

Occurrences: 1

Context: ...fig.use_pretrained_backbone = True         config.backbone_config = None         config.backbone_kwargs = {"out_ind...

[View in documentation](test_modeling_dpt.py_docs.md)

### `backbone_kwargs`

Occurrences: 1

Context: ...     config.backbone_config = None         config.backbone_kwargs = {"out_indices": [-2, -1]}         # Force load_...

[View in documentation](test_modeling_dpt.py_docs.md)

### `backbone_out_indices`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         backbone_out_indices=[0, 1, 2, 3],         num_attention_heads=4,     ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=2,         image_size=32,         patch_size=16, ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_dpt.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=DPTConfig, has_text_modality=False, hidden_size=3...

[View in documentation](test_modeling_dpt.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = DPTModelTester(self)         self.config_tester = ConfigTester(self, config_class=DPTConfig, has_...

[View in documentation](test_modeling_dpt.py_docs.md)

### `create_and_check_for_depth_estimation`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_depth_estimation(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_dpt.py_docs.md)

### `create_and_check_for_semantic_segmentation`

Occurrences: 2

Context: ...size, self.image_size, self.image_size))      def create_and_check_for_semantic_segmentation(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_dpt.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._sizes=self.neck_hidden_sizes,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_dpt.py_docs.md)

### `eager_outputs`

Occurrences: 3

Context: ...        with torch.no_grad():                     eager_outputs = model(**inputs)                     exported_ou...

[View in documentation](test_modeling_dpt.py_docs.md)

### `expected_shape`

Occurrences: 13

Context: ...pth          # verify the predicted depth         expected_shape = torch.Size((1, 384, 384))         self.assertEq...

[View in documentation](test_modeling_dpt.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...6.3176, 6.3575]],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_dpt.py_docs.md)

### `exported_outputs`

Occurrences: 3

Context: ...ger_outputs = model(**inputs)                     exported_outputs = exported_program.module().forward(inputs["pixel...

[View in documentation](test_modeling_dpt.py_docs.md)

### `exported_program`

Occurrences: 2

Context: ...n_tensors="pt").to(torch_device)                  exported_program = torch.export.export(                     model,...

[View in documentation](test_modeling_dpt.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...m transformers import DPTConfig from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_dpt.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_dpt.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...name = "Intel/dpt-large"         model = DPTModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `fusion_hidden_size`

Occurrences: 1

Context: ...        hidden_size=self.hidden_size,             fusion_hidden_size=self.hidden_size,             num_hidden_layers=s...

[View in documentation](test_modeling_dpt.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ge_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)          torch.testing.assert...

[View in documentation](test_modeling_dpt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_dpt.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_dpt.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...         model.to(torch_device)             model.gradient_checkpointing_enable()             model.train()             inputs = ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ster = ConfigTester(self, config_class=DPTConfig, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_dpt.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         backbone...

[View in documentation](test_modeling_dpt.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_dpt.py_docs.md)

### `image_processor`

Occurrences: 14

Context: ...ef test_inference_depth_estimation(self):         image_processor = DPTImageProcessor.from_pretrained("Intel/dpt-la...

[View in documentation](test_modeling_dpt.py_docs.md)

### `image_size`

Occurrences: 14

Context: ...lf,         parent,         batch_size=2,         image_size=32,         patch_size=16,         num_channels=3...

[View in documentation](test_modeling_dpt.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         initializer_range=0.02,         num_labels=3,         neck_hidden_s...

[View in documentation](test_modeling_dpt.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...s of test_modeling_common.py, as DPT does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_dpt.py_docs.md)

### `inputs_dict`

Occurrences: 7

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_dpt.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...odeling_common.py, as DPT does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ... 1, 2, 3],         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_dpt.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_dpt.py_docs.md)

### `is_hybrid`

Occurrences: 6

Context: ...ls=3,         neck_hidden_sizes=[16, 32],         is_hybrid=False,         scope=None,     ):         self.pa...

[View in documentation](test_modeling_dpt.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ort DPTConfig from transformers.file_utils import is_torch_available, is_vision_available from transformers.pytorch_ut...

[View in documentation](test_modeling_dpt.py_docs.md)

### `is_torch_greater_or_equal_than_2_4`

Occurrences: 2

Context: ..._available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from transformers.testing_utils import Expectatio...

[View in documentation](test_modeling_dpt.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...   patch_size=16,         num_channels=3,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_dpt.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ransformers.file_utils import is_torch_available, is_vision_available from transformers.pytorch_utils import is_torch_g...

[View in documentation](test_modeling_dpt.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...el_values)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_dpt.py_docs.md)

### `load_backbone`

Occurrences: 1

Context: ...wargs = {"out_indices": [-2, -1]}         # Force load_backbone path         config.is_hybrid = False          # ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `model_class`

Occurrences: 15

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_dpt.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "Intel/dpt-large"         model = DPTModel.from...

[View in documentation](test_modeling_dpt.py_docs.md)

### `model_tester`

Occurrences: 11

Context: ...ortable = True      def setUp(self):         self.model_tester = DPTModelTester(self)         self.config_tester...

[View in documentation](test_modeling_dpt.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...ation, DPTModel     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_dpt.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 5

Context: ...ializer_range=0.02,         num_labels=3,         neck_hidden_sizes=[16, 32],         is_hybrid=False,         scope=...

[View in documentation](test_modeling_dpt.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...evice)          # forward pass         with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...       backbone_out_indices=[0, 1, 2, 3],         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_dpt.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...    image_size=32,         patch_size=16,         num_channels=3,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_dpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         backbone_out_indices=[0, 1, 2, 3],    ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...prob=0.1,         initializer_range=0.02,         num_labels=3,         neck_hidden_sizes=[16, 32],         is...

[View in documentation](test_modeling_dpt.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...k_hidden_sizes         # sequence length of DPT = num_patches + 1 (we add 1 for the [CLS] token)         num_pa...

[View in documentation](test_modeling_dpt.py_docs.md)

### `out_indices`

Occurrences: 3

Context: ...orDepthEstimation":                     # Confirm out_indices propagated to backbone                     self.a...

[View in documentation](test_modeling_dpt.py_docs.md)

### `output_enlarged`

Occurrences: 3

Context: ...edicted_depth_l.shape == expected_shape)          output_enlarged = torch.nn.functional.interpolate(             pr...

[View in documentation](test_modeling_dpt.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...     batch_size=2,         image_size=32,         patch_size=16,         num_channels=3,         is_training=T...

[View in documentation](test_modeling_dpt.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...Segmentation) if is_torch_available() else ()     pipeline_model_mapping = (         {             "depth-estimation": DPT...

[View in documentation](test_modeling_dpt.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_dpt.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 2

Context: ...nputs)          predicted_depth = image_processor.post_process_depth_estimation(outputs=outputs)[0]["predicted_depth"]         ex...

[View in documentation](test_modeling_dpt.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...h().cpu()          segmentation = image_processor.post_process_semantic_segmentation(outputs=outputs, target_sizes=[(500, 300)])      ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `predicted_depth`

Occurrences: 10

Context: ...el_values)         self.parent.assertEqual(result.predicted_depth.shape, (self.batch_size, self.image_size, self.im...

[View in documentation](test_modeling_dpt.py_docs.md)

### `predicted_depth_l`

Occurrences: 5

Context: ...predicted_depth.shape == expected_shape)          predicted_depth_l = image_processor.post_process_depth_estimation(o...

[View in documentation](test_modeling_dpt.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...       self.seq_length = num_patches + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_dpt.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...f.image_size, self.image_size)         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_dpt.py_docs.md)

### `prepare_img`

Occurrences: 6

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_dpt.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...he PyTorch DPT model."""  import unittest  import pytest  from transformers import DPTConfig from transfor...

[View in documentation](test_modeling_dpt.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from tr...

[View in documentation](test_modeling_dpt.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...m transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_device  from ...test...

[View in documentation](test_modeling_dpt.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...testing_utils import Expectations, require_torch, require_vision, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_dpt.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...config_and_inputs_for_common()             config.return_dict = True              if model_class.__name__ in MO...

[View in documentation](test_modeling_dpt.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             loss = model(**inputs).loss    ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="DPT does not use in...

[View in documentation](test_modeling_dpt.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def prepare_config_and_inp...

[View in documentation](test_modeling_dpt.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = DPTModelTester...

[View in documentation](test_modeling_dpt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...n MODEL_MAPPING_NAMES.values() or not model_class.supports_gradient_checkpointing:                 continue             model = mod...

[View in documentation](test_modeling_dpt.py_docs.md)

### `target_sizes`

Occurrences: 2

Context: ...st_process_semantic_segmentation(outputs=outputs, target_sizes=[(500, 300)])         expected_shape = torch.Size...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_backbone_selection`

Occurrences: 1

Context: ..._can_compile_dynamic(self):         pass      def test_backbone_selection(self):         def _validate_backbone_init():    ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...orch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_export`

Occurrences: 1

Context: ...1e-3)      @pytest.mark.torch_export_test     def test_export(self):         for strict in [True, False]:      ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_for_depth_estimation`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_depth_estimation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_for_semantic_segmentation`

Occurrences: 1

Context: ...for_depth_estimation(*config_and_inputs)      def test_for_semantic_segmentation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_inference_depth_estimation`

Occurrences: 1

Context: ...TModelIntegrationTest(unittest.TestCase):     def test_inference_depth_estimation(self):         image_processor = DPTImageProcesso...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_inference_semantic_segmentation`

Occurrences: 1

Context: ...], expected_slice, rtol=2e-4, atol=2e-4)      def test_inference_semantic_segmentation(self):         image_processor = DPTImageProcesso...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...(reason="DPT does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...     _validate_backbone_init()      @slow     def test_model_from_pretrained(self):         model_name = "Intel/dpt-large"    ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_post_processing_depth_estimation`

Occurrences: 1

Context: ...l(segmentation[0].shape, expected_shape)      def test_post_processing_depth_estimation(self):         image_processor = DPTImageProcesso...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_post_processing_semantic_segmentation`

Occurrences: 1

Context: ...], expected_slice, rtol=1e-4, atol=1e-4)      def test_post_processing_semantic_segmentation(self):         image_processor = DPTImageProcesso...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...ape")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass      def test_backbone_select...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...emantic_segmentation(*config_and_inputs)      def test_training(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_training_gradient_checkpointing(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_dpt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...torch_greater_or_equal_than_2_4 from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_dpt.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_dpt.py_docs.md)

### `torch`

Occurrences: 22

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_dpt.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...ductor error for dynamic shape")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `torch_device`

Occurrences: 17

Context: ...xpectations, require_torch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_dpt.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...enlarged, atol=1e-3, rtol=1e-3)      @pytest.mark.torch_export_test     def test_export(self):         for strict in ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...T model."""  import unittest  import pytest  from transformers import DPTConfig from transformers.file_utils imp...

[View in documentation](test_modeling_dpt.py_docs.md)

### `transformers.file_utils`

Occurrences: 1

Context: ...t pytest  from transformers import DPTConfig from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_dpt.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...on, DPTForSemanticSegmentation, DPTModel     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_dpt.py_docs.md)

### `transformers.pytorch_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from tr...

[View in documentation](test_modeling_dpt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ls import is_torch_greater_or_equal_than_2_4 from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_dpt.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...sting suite for the PyTorch DPT model."""  import unittest  import pytest  from transformers import DPTConfi...

[View in documentation](test_modeling_dpt.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...config_and_inputs_for_common()             config.use_cache = False             config.return_dict = True    ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...num_channels=3,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_dpt.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.use_pretrained_backbone = True         config.backbone_config = None     ...

[View in documentation](test_modeling_dpt.py_docs.md)

### `use_timm_backbone`

Occurrences: 2

Context: ...      config.backbone = "resnet18"         config.use_timm_backbone = True         _validate_backbone_init()         ...

[View in documentation](test_modeling_dpt.py_docs.md)

