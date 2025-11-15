# Keywords: test_modeling_mobilevit.py

**File**: `tests/models/mobilevit/test_modeling_mobilevit.py`
**Keywords extracted**: 113

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `Expectations`

Occurrences: 3

Context: ...eViTConfig from transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import MobileViTImageProce...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `MobileViTConfig`

Occurrences: 3

Context: ... import cached_property  from transformers import MobileViTConfig from transformers.testing_utils import Expectatio...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `MobileViTConfigTester`

Occurrences: 2

Context: ...ansformers import MobileViTImageProcessor   class MobileViTConfigTester(ConfigTester):     def create_and_test_config_com...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `MobileViTForImageClassification`

Occurrences: 5

Context: ...):     import torch      from transformers import MobileViTForImageClassification, MobileViTForSemanticSegmentation, MobileViTModel...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `MobileViTImageProcessor`

Occurrences: 4

Context: ...om PIL import Image      from transformers import MobileViTImageProcessor   class MobileViTConfigTester(ConfigTester):     ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `MobileViTModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class MobileViTModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `MobileViTModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MobileViTModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `MobileViTModelTester`

Occurrences: 2

Context: ...e(hasattr(config, "num_attention_heads"))   class MobileViTModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch MobileViT model."""  import unittest from functoo...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...on_heads"))   class MobileViTModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (         (MobileViTModel, MobileViTForImageCla...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...tation()).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=2e-4,...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ileViT does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...ride=32,         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         classifier_dropout_prob=0.1,        ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=32,         patch_size=2, ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  from transformers import MobileViTConfig from tr...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         classifier_dropout_prob=0.1,         initializer_range=0.02,         is_t...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...ig_common_properties(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTru...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._tester = MobileViTModelTester(self)         self.config_tester = MobileViTConfigTester(self, config_class=Mobile...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `conv_kernel_size`

Occurrences: 5

Context: ...ntion_heads=4,         hidden_act="silu",         conv_kernel_size=3,         output_stride=32,         hidden_dropo...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ....output_stride,             ),         )      def create_and_check_for_image_classification(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `create_and_check_for_semantic_segmentation`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_semantic_segmentation(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...es=[8, 8, 16, 16, 32, 32, 32],         )      def create_and_check_model(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `create_and_test_config_common_properties`

Occurrences: 1

Context: ...lass MobileViTConfigTester(ConfigTester):     def create_and_test_config_common_properties(self):         config = self.config_class(**self....

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return MobileViTImageProcessor.fro...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `expected_num_stages`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_stages = 5             self.assertEqual(len(hidden_state...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `expected_shape`

Occurrences: 8

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...1.2327, -0.4653],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...e/mobilevit-small"         model = MobileViTModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `functools`

Occurrences: 1

Context: ...PyTorch MobileViT model."""  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ge_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels, p...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)          torch.testing.assert...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     has_attentions = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...TConfigTester(self, config_class=MobileViTConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...n_size=32,         num_attention_heads=4,         hidden_act="silu",         conv_kernel_size=3,         outpu...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ..._kernel_size=3,         output_stride=32,         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `hidden_sizes`

Occurrences: 2

Context: ...)         self.parent.assertTrue(hasattr(config, "hidden_sizes"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...le/mobilevit-xx-small").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `image_size`

Occurrences: 17

Context: ...f,         parent,         batch_size=13,         image_size=32,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...0.1,         classifier_dropout_prob=0.1,         initializer_range=0.02,         is_training=True,         use_label...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...est_modeling_common.py, as MobileViT does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `inputs_dict`

Occurrences: 10

Context: ...(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTrue(hasattr(config, "...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...g_common.py, as MobileViT does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...prob=0.1,         initializer_range=0.02,         is_training=True,         use_labels=True,         num_labels...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `last_hidden_size`

Occurrences: 4

Context: ...    patch_size=2,         num_channels=3,         last_hidden_size=32,         num_attention_heads=4,         hidden...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape,             (                 self.batch_s...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...f check_hidden_states_output(inputs_dict, config, model_class):             model = model_class(config)        ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "apple/mobilevit-small"         model = MobileV...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `model_tester`

Occurrences: 11

Context: ...ortable = True      def setUp(self):         self.model_tester = MobileViTModelTester(self)         self.config_...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 2

Context: ...)         self.parent.assertTrue(hasattr(config, "neck_hidden_sizes"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...)         self.parent.assertTrue(hasattr(config, "num_attention_heads"))   class MobileViTModelTester:     def __init__...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...     image_size=32,         patch_size=2,         num_channels=3,         last_hidden_size=32,         num_atten...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `num_labels`

Occurrences: 12

Context: ...s_training=True,         use_labels=True,         num_labels=10,         scope=None,     ):         self.paren...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `output_stride`

Occurrences: 12

Context: ...n_act="silu",         conv_kernel_size=3,         output_stride=32,         hidden_dropout_prob=0.1,         atte...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...    batch_size=13,         image_size=32,         patch_size=2,         num_channels=3,         last_hidden_si...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "image-feature-extracti...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `pixel_labels`

Occurrences: 8

Context: ... self.image_size])          labels = None         pixel_labels = None         if self.use_labels:             la...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...h().cpu()          segmentation = image_processor.post_process_semantic_segmentation(outputs=outputs, target_sizes=[(50, 60)])        ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...ializer_range         self.scope = scope      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ....output_stride,             ),         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...m transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...testing_utils import Expectations, require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="MobileViT does not ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (         (Mobi...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = MobileViTModel...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...st_process_semantic_segmentation(outputs=outputs, target_sizes=[(50, 60)])         expected_shape = torch.Size((...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...n="MobileViT does not output attentions")     def test_attention_outputs(self):         pass      def test_model(self):   ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...obileViTConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_for_semantic_segmentation`

Occurrences: 1

Context: ...image_classification(*config_and_inputs)      def test_for_semantic_segmentation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_image_classification_head(self):         model = MobileViTForImageClassific...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_inference_semantic_segmentation`

Occurrences: 1

Context: ...d_slice, rtol=2e-4, atol=2e-4)      @slow     def test_inference_semantic_segmentation(self):         model = MobileViTForSemanticSegmen...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...n="MobileViT does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...st_attention_outputs(self):         pass      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...gmentation(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "apple/mobilevit-smal...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_post_processing_semantic_segmentation`

Occurrences: 1

Context: ...d_slice, rtol=2e-4, atol=2e-4)      @slow     def test_post_processing_semantic_segmentation(self):         model = MobileViTForSemanticSegmen...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     has_attentions = False     test_torch...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...embeddings = False     has_attentions = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...sformers import MobileViTConfig from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `torch`

Occurrences: 13

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import MobileViTForImageCl...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...xpectations, require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers import MobileViTConfig from transformers.testing_...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ty  from transformers import MobileViTConfig from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...suite for the PyTorch MobileViT model."""  import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_mobilevit.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...zer_range=0.02,         is_training=True,         use_labels=True,         num_labels=10,         scope=None, ...

[View in documentation](test_modeling_mobilevit.py_docs.md)

