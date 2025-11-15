# Keywords: test_modeling_prompt_depth_anything.py

**File**: `tests/models/prompt_depth_anything/test_modeling_prompt_depth_anything.py`
**Keywords extracted**: 123

---

## Keyword Index

### `AutoBackbone`

Occurrences: 2

Context: ....skip(         reason="Prompt Depth Anything with AutoBackbone does not have a base model and hence no input_emb...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...om PIL import Image      from transformers import AutoImageProcessor   class PromptDepthAnythingModelTester:     def _...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...version  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `DepthAnything`

Occurrences: 2

Context: ... def prepare_img():     url = "https://github.com/DepthAnything/PromptDA/blob/main/assets/example_images/image.jp...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `Dinov2Config`

Occurrences: 2

Context: ... pytest import requests  from transformers import Dinov2Config, PromptDepthAnythingConfig from transformers.file...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `Image`

Occurrences: 3

Context: ...n   if is_vision_available():     from PIL import Image      from transformers import AutoImageProcessor ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingConfig`

Occurrences: 3

Context: ... requests  from transformers import Dinov2Config, PromptDepthAnythingConfig from transformers.file_utils import is_torch_avai...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingForDepthEstimation`

Occurrences: 8

Context: ...):     import torch      from transformers import PromptDepthAnythingForDepthEstimation   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingModelIntegrationTest`

Occurrences: 1

Context: ...epth   @require_torch @require_vision @slow class PromptDepthAnythingModelIntegrationTest(unittest.TestCase):     def test_inference_wo_pro...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class PromptDepthAnythingModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingModelTester`

Occurrences: 2

Context: ...om transformers import AutoImageProcessor   class PromptDepthAnythingModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Prompt Depth Anything model."""  import unittest ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...r   class PromptDepthAnythingModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `_validate_backbone_init`

Occurrences: 2

Context: ...   def test_backbone_selection(self):         def _validate_backbone_init():             for model_class in self.all_model_...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (PromptDepthAnythingForDepthEstimation,) if is_...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `apply_layernorm`

Occurrences: 3

Context: ...       out_features=["stage1", "stage2"],         apply_layernorm=False,         reshape_hidden_states=False,      ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `arkit_depth`

Occurrences: 1

Context: ...Anything/PromptDA/blob/main/assets/example_images/arkit_depth.png?raw=true"     )     prompt_depth = Image.open...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ything does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `backbone_config`

Occurrences: 2

Context: ...    return PromptDepthAnythingConfig(             backbone_config=self.get_backbone_config(),             reassembl...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `backbone_kwargs`

Occurrences: 1

Context: ...     config.backbone_config = None         config.backbone_kwargs = {"out_indices": [-2, -1]}         _validate_bac...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=2,         num_channels=3,         image_size=32,...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...ty=False,             hidden_size=37,             common_properties=["patch_size"],         )      def test_config(se...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=PromptDepthAnythingConfig,             has_text_m...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...PromptDepthAnythingModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `create_and_check_for_depth_estimation`

Occurrences: 2

Context: ...es=self.reshape_hidden_states,         )      def create_and_check_for_depth_estimation(self, config, pixel_values, labels, prompt_depth)...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `eager_outputs`

Occurrences: 3

Context: ...        with torch.no_grad():                     eager_outputs = model(**inputs)                     exported_ou...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `example_images`

Occurrences: 2

Context: ...ithub.com/DepthAnything/PromptDA/blob/main/assets/example_images/image.jpg?raw=true"     image = Image.open(reques...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...redicted_depth = outputs.predicted_depth          expected_shape = torch.Size([1, 756, 1008])         self.assertE...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...l(predicted_depth.shape, expected_shape)          expected_slice = torch.tensor(             [[0.5029, 0.5120, 0.5...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `exported_outputs`

Occurrences: 3

Context: ...ger_outputs = model(**inputs)                     exported_outputs = exported_program.module().forward(             ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `exported_program`

Occurrences: 2

Context: ...n_tensors="pt").to(torch_device)                  exported_program = torch.export.export(                     model,...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...nfig, PromptDepthAnythingConfig from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...    model = PromptDepthAnythingForDepthEstimation.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `fusion_hidden_size`

Occurrences: 5

Context: ...=False,         neck_hidden_sizes=[2, 2],         fusion_hidden_size=6,     ):         self.parent = parent         se...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `get_backbone_config`

Occurrences: 2

Context: ...hAnythingConfig(             backbone_config=self.get_backbone_config(),             reassemble_hidden_size=self.hidden...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `get_config`

Occurrences: 2

Context: ... 4, self.image_size // 4])          config = self.get_config()          return config, pixel_values, labels, p...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `get_torch_major_and_minor_version`

Occurrences: 2

Context: ...evice from transformers.utils.import_utils import get_torch_major_and_minor_version  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...nfig_class=PromptDepthAnythingConfig,             has_text_modality=False,             hidden_size=37,             co...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  num_labels=3,         is_training=True,         hidden_size=4,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...def test_inference_wo_prompt_depth(self):         image_processor = AutoImageProcessor.from_pretrained("depth-anyth...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `image_size`

Occurrences: 14

Context: ...    batch_size=2,         num_channels=3,         image_size=32,         patch_size=16,         use_labels=Tru...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ision, slow, torch_device from transformers.utils.import_utils import get_torch_major_and_minor_version  from .....

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `input_embeddings`

Occurrences: 2

Context: ...oBackbone does not have a base model and hence no input_embeddings"     )     def test_inputs_embeds(self):         ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ..._common.py, as Prompt Depth Anything does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `inputs_dict`

Occurrences: 3

Context: ... labels, prompt_depth = config_and_inputs         inputs_dict = {"pixel_values": pixel_values, "prompt_depth": ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ... as Prompt Depth Anything does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         intermediate_size=8,         out_features=["stage1", "stage2"],    ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...nythingConfig from transformers.file_utils import is_torch_available, is_vision_available from transformers.pytorch_ut...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `is_torch_greater_or_equal_than_2_4`

Occurrences: 2

Context: ..._available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from transformers.testing_utils import require_to...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...   use_labels=True,         num_labels=3,         is_training=True,         hidden_size=4,         num_hidden_l...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ransformers.file_utils import is_torch_available, is_vision_available from transformers.pytorch_utils import is_torch_g...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...   def _validate_backbone_init():             for model_class in self.all_model_classes:                 model ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "depth-anything/prompt-depth-anything-vits-hf" ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `model_tester`

Occurrences: 4

Context: ...ddings = False      def setUp(self):         self.model_tester = PromptDepthAnythingModelTester(self)         se...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 5

Context: ...lse,         reshape_hidden_states=False,         neck_hidden_sizes=[2, 2],         fusion_hidden_size=6,     ):     ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...ensors="pt").to(torch_device)          with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...dden_size=4,         num_hidden_layers=2,         num_attention_heads=2,         intermediate_size=8,         out_featu...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=2,         num_channels=3,         image_size=32,         patch_size=16, ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... is_training=True,         hidden_size=4,         num_hidden_layers=2,         num_attention_heads=2,         interme...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...  patch_size=16,         use_labels=True,         num_labels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `out_features`

Occurrences: 5

Context: ...ion_heads=2,         intermediate_size=8,         out_features=["stage1", "stage2"],         apply_layernorm=Fal...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...              self.assertEqual(len(model.backbone.out_indices), 2)          config, inputs_dict = self.model_te...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ...   num_channels=3,         image_size=32,         patch_size=16,         use_labels=True,         num_labels=3...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...hEstimation,) if is_torch_available() else ()     pipeline_model_mapping = (         {"depth-estimation": PromptDepthAnyth...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `predicted_depth`

Occurrences: 13

Context: ...mpt_depth)         self.parent.assertEqual(result.predicted_depth.shape, (self.batch_size, self.image_size, self.im...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ....image_size // self.patch_size) ** 2 + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...size, self.image_size, self.image_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...[-2, -1]}         _validate_backbone_init()   def prepare_img():     url = "https://github.com/DepthAnything/Pr...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `prepare_prompt_depth`

Occurrences: 3

Context: ...get(url, stream=True).raw)     return image   def prepare_prompt_depth():     prompt_depth_url = (         "https://gith...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `prompt_depth`

Occurrences: 18

Context: ...size, self.image_size], self.num_labels)          prompt_depth = floats_tensor([self.batch_size, 1, self.image_s...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `prompt_depth_url`

Occurrences: 2

Context: ...   return image   def prepare_prompt_depth():     prompt_depth_url = (         "https://github.com/DepthAnything/Pro...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...Depth Anything model."""  import unittest  import pytest import requests  from transformers import Dinov2C...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from tr...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `reassemble_hidden_size`

Occurrences: 1

Context: ...ne_config=self.get_backbone_config(),             reassemble_hidden_size=self.hidden_size,             patch_size=self.pat...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `requests`

Occurrences: 3

Context: ... model."""  import unittest  import pytest import requests  from transformers import Dinov2Config, PromptDep...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...l_than_2_4 from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils.impor...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `reshape_hidden_states`

Occurrences: 5

Context: ..."stage2"],         apply_layernorm=False,         reshape_hidden_states=False,         neck_hidden_sizes=[2, 2],         ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          with torch.no_gra...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(         reason="Prompt Dep...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...ion_hidden_size = fusion_hidden_size         self.seq_length = (self.image_size // self.patch_size) ** 2 + 1  ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...   )      test_resize_embeddings = False      def setUp(self):         self.model_tester = PromptDepthAny...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_backbone_selection`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_backbone_selection(self):         def _validate_backbone_init():    ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...mon_properties=["patch_size"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import get_torch_major_and_minor_version  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_export`

Occurrences: 1

Context: ...e-3))      @pytest.mark.torch_export_test     def test_export(self):         for strict in [False, True]:      ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_for_depth_estimation`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_for_depth_estimation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...[0, :3, :3], expected_slice, atol=1e-3))      def test_inference(self):         image_processor = AutoImageProcess...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_inference_wo_prompt_depth`

Occurrences: 1

Context: ...gModelIntegrationTest(unittest.TestCase):     def test_inference_wo_prompt_depth(self):         image_processor = AutoImageProcess...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...odel and hence no input_embeddings"     )     def test_inputs_embeds(self):         pass      def test_for_depth_estim...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "depth-anything/promp...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...odel and hence no input_embeddings"     )     def test_model_get_set_embeddings(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...ation} if is_torch_available() else {}     )      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_training`

Occurrences: 1

Context: ... Anything does not support training yet")     def test_training(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ... Anything does not support training yet")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...torch_greater_or_equal_than_2_4 from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `torch`

Occurrences: 14

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import PromptDepthAnything...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils.import_utils import get_t...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...3], expected_slice, atol=1e-3))      @pytest.mark.torch_export_test     def test_export(self):         for strict in ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...ort unittest  import pytest import requests  from transformers import Dinov2Config, PromptDepthAnythingConfig fr...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `transformers.file_utils`

Occurrences: 1

Context: ...port Dinov2Config, PromptDepthAnythingConfig from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `transformers.pytorch_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from tr...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ls import is_torch_greater_or_equal_than_2_4 from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils.import_utils import get_torch_major_and_minor_version  from .....

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...e PyTorch Prompt Depth Anything model."""  import unittest  import pytest import requests  from transformers...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...    image_size=32,         patch_size=16,         use_labels=True,         num_labels=3,         is_training=T...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ...backbone = "facebook/dinov2-small"         config.use_pretrained_backbone = True         config.use_timm_backbone = False  ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

### `use_timm_backbone`

Occurrences: 1

Context: ...fig.use_pretrained_backbone = True         config.use_timm_backbone = False         config.backbone_config = None    ...

[View in documentation](test_modeling_prompt_depth_anything.py_docs.md)

