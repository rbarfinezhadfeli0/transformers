# Keywords: test_modeling_mobilevitv2.py

**File**: `tests/models/mobilevitv2/test_modeling_mobilevitv2.py`
**Keywords extracted**: 119

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...)   if is_vision_available():     from PIL import Image      from transformers import MobileViTImageProce...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `MobileViTImageProcessor`

Occurrences: 4

Context: ...om PIL import Image      from transformers import MobileViTImageProcessor   class MobileViTV2ConfigTester(ConfigTester):   ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `MobileViTV2Config`

Occurrences: 3

Context: ... import cached_property  from transformers import MobileViTV2Config from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `MobileViTV2ConfigTester`

Occurrences: 2

Context: ...ansformers import MobileViTImageProcessor   class MobileViTV2ConfigTester(ConfigTester):     def create_and_test_config_com...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `MobileViTV2ForImageClassification`

Occurrences: 5

Context: ...):     import torch      from transformers import MobileViTV2ForImageClassification, MobileViTV2ForSemanticSegmentation, MobileViTV2M...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `MobileViTV2ModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class MobileViTV2ModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `MobileViTV2ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MobileViTV2ModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `MobileViTV2ModelTester`

Occurrences: 2

Context: ...True(hasattr(config, "width_multiplier"))   class MobileViTV2ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch MobileViTV2 model."""  import unittest from funct...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...iplier"))   class MobileViTV2ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (         (MobileViTV2Model, MobileViTV2ForImag...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `aspp_out_channels`

Occurrences: 1

Context: ...             n_attn_blocks=[1, 1, 2],             aspp_out_channels=32,         )      def create_and_check_model(sel...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...tation()).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=2e-4,...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...eViTV2 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `attn_dropout`

Occurrences: 3

Context: ...multiplier=0.25,         ffn_dropout=0.0,         attn_dropout=0.0,     ):         self.parent = parent         ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `attn_dropout_prob`

Occurrences: 2

Context: ... self.ffn_dropout_prob = ffn_dropout         self.attn_dropout_prob = attn_dropout      def prepare_config_and_inputs...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `base_attn_unit_dims`

Occurrences: 1

Context: ... attn_dropout=self.attn_dropout_prob,             base_attn_unit_dims=[16, 24, 32],             n_attn_blocks=[1, 1, 2]...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=64,         patch_size=2, ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  from transformers import MobileViTV2Config from ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 5

Context: ..._kernel_size=3,         output_stride=32,         classifier_dropout_prob=0.1,         initializer_range=0.02,         is_t...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...ig_common_properties(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTru...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ester = MobileViTV2ModelTester(self)         self.config_tester = MobileViTV2ConfigTester(self, config_class=Mobi...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `conv_kernel_size`

Occurrences: 5

Context: ...m_channels=3,         hidden_act="swish",         conv_kernel_size=3,         output_stride=32,         classifier_d...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ....output_stride,             ),         )      def create_and_check_for_image_classification(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `create_and_check_for_semantic_segmentation`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_semantic_segmentation(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...         aspp_out_channels=32,         )      def create_and_check_model(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `create_and_test_config_common_properties`

Occurrences: 1

Context: ...ss MobileViTV2ConfigTester(ConfigTester):     def create_and_test_config_common_properties(self):         config = self.config_class(**self....

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return (             MobileViTImag...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `expected_num_stages`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_stages = 5             self.assertEqual(len(hidden_state...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `expected_shape`

Occurrences: 8

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...0.0732, -0.5188],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `ffn_dropout`

Occurrences: 3

Context: ...cope=None,         width_multiplier=0.25,         ffn_dropout=0.0,         attn_dropout=0.0,     ):         sel...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `ffn_dropout_prob`

Occurrences: 2

Context: ....width_multiplier = width_multiplier         self.ffn_dropout_prob = ffn_dropout         self.attn_dropout_prob = at...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...-imagenet1k-256"         model = MobileViTV2Model.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `functools`

Occurrences: 1

Context: ...Torch MobileViTV2 model."""  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ge_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels, p...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)          torch.testing.assert...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     has_attentions = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...onfigTester(self, config_class=MobileViTV2Config, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...    patch_size=2,         num_channels=3,         hidden_act="swish",         conv_kernel_size=3,         outp...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...).to(             torch_device         )          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `image_size`

Occurrences: 17

Context: ...f,         parent,         batch_size=13,         image_size=64,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...=32,         classifier_dropout_prob=0.1,         initializer_range=0.02,         is_training=True,         use_label...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...t_modeling_common.py, as MobileViTV2 does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `inputs_dict`

Occurrences: 10

Context: ...(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTrue(hasattr(config, "...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...common.py, as MobileViTV2 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...prob=0.1,         initializer_range=0.02,         is_training=True,         use_labels=True,         num_labels...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `last_hidden_size`

Occurrences: 2

Context: ...    self.num_channels = num_channels         self.last_hidden_size = make_divisible(512 * width_multiplier, divisor=...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape,             (                 self.batch_s...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `make_divisible`

Occurrences: 2

Context: ...mobilevitv2.modeling_mobilevitv2 import (         make_divisible,     )   if is_vision_available():     from PIL i...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...f check_hidden_states_output(inputs_dict, config, model_class):             model = model_class(config)        ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "apple/mobilevitv2-1.0-imagenet1k-256"         ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `model_tester`

Occurrences: 11

Context: ...ortable = True      def setUp(self):         self.model_tester = MobileViTV2ModelTester(self)         self.confi...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `n_attn_blocks`

Occurrences: 1

Context: ...    base_attn_unit_dims=[16, 24, 32],             n_attn_blocks=[1, 1, 2],             aspp_out_channels=32,     ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...     image_size=64,         patch_size=2,         num_channels=3,         hidden_act="swish",         conv_kerne...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `num_labels`

Occurrences: 12

Context: ...s_training=True,         use_labels=True,         num_labels=10,         scope=None,         width_multiplier=...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `output_stride`

Occurrences: 12

Context: ..._act="swish",         conv_kernel_size=3,         output_stride=32,         classifier_dropout_prob=0.1,         ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...    batch_size=13,         image_size=64,         patch_size=2,         num_channels=3,         hidden_act="sw...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...f is_torch_available()         else ()     )      pipeline_model_mapping = (         {             "image-feature-extracti...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `pixel_labels`

Occurrences: 8

Context: ... self.image_size])          labels = None         pixel_labels = None         if self.use_labels:             la...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...h().cpu()          segmentation = image_processor.post_process_semantic_segmentation(outputs=outputs, target_sizes=[(50, 60)])        ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...   self.attn_dropout_prob = attn_dropout      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ....output_stride,             ),         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...mers.testing_utils import (     Expectations,     require_torch,     require_torch_multi_gpu,     require_vision,...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...import (     Expectations,     require_torch,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...  require_torch,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="MobileViTV2 does no...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (         (Mobi...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = MobileViTV2Mod...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...st_process_semantic_segmentation(outputs=outputs, target_sizes=[(50, 60)])         expected_shape = torch.Size((...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ..."MobileViTV2 does not output attentions")     def test_attention_outputs(self):         pass      @require_torch_multi_gpu...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ileViTV2Config, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_for_semantic_segmentation`

Occurrences: 1

Context: ...image_classification(*config_and_inputs)      def test_for_semantic_segmentation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ...           else None         )      @slow     def test_inference_image_classification_head(self):         model = MobileViTV2ForImageClassif...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_inference_semantic_segmentation`

Occurrences: 1

Context: ...d_slice, rtol=2e-4, atol=2e-4)      @slow     def test_inference_semantic_segmentation(self):         model = MobileViTV2ForSemanticSegm...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ..."MobileViTV2 does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...ata_parallel_forward(self):         pass      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...gmentation(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "apple/mobilevitv2-1....

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...ss` for tests after this one being run.")     def test_multi_gpu_data_parallel_forward(self):         pass      def test_model(self):   ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_post_processing_semantic_segmentation`

Occurrences: 1

Context: ...d_slice, rtol=2e-4, atol=2e-4)      @slow     def test_post_processing_semantic_segmentation(self):         model = MobileViTV2ForSemanticSegm...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     has_attentions = False     test_torch...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...embeddings = False     has_attentions = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ormers import MobileViTV2Config from transformers.testing_utils import (     Expectations,     require_torch,    ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `torch`

Occurrences: 13

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import MobileViTV2ForImage...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...orch_multi_gpu,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ttest from functools import cached_property  from transformers import MobileViTV2Config from transformers.testin...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `transformers.models.mobilevitv2.modeling_mobilevitv2`

Occurrences: 1

Context: ...orSemanticSegmentation, MobileViTV2Model     from transformers.models.mobilevitv2.modeling_mobilevitv2 import (         make_divisible,     )   if is_vi...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...  from transformers import MobileViTV2Config from transformers.testing_utils import (     Expectations,     require_torch,    ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...ite for the PyTorch MobileViTV2 model."""  import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...zer_range=0.02,         is_training=True,         use_labels=True,         num_labels=10,         scope=None, ...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

### `width_multiplier`

Occurrences: 7

Context: ...)         self.parent.assertTrue(hasattr(config, "width_multiplier"))   class MobileViTV2ModelTester:     def __init...

[View in documentation](test_modeling_mobilevitv2.py_docs.md)

