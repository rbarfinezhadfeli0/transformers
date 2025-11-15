# Keywords: test_modeling_convnextv2.py

**File**: `tests/models/convnextv2/test_modeling_convnextv2.py`
**Keywords extracted**: 115

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoImageProcessor   class ConvNextV2ModelTester:     def __init__( ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `ConvNextV2Backbone`

Occurrences: 2

Context: ...):     import torch      from transformers import ConvNextV2Backbone, ConvNextV2ForImageClassification, ConvNextV2Mode...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `ConvNextV2Config`

Occurrences: 3

Context: ... import cached_property  from transformers import ConvNextV2Config from transformers.models.auto import get_values f...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `ConvNextV2ModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class ConvNextV2ModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `ConvNextV2ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ConvNextV2ModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `ConvNextV2ModelTester`

Occurrences: 2

Context: ...om transformers import AutoImageProcessor   class ConvNextV2ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import AutoImageProcessor ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `MODEL_FOR_BACKBONE_MAPPING_NAMES`

Occurrences: 3

Context: ...rom transformers.models.auto.modeling_auto import MODEL_FOR_BACKBONE_MAPPING_NAMES, MODEL_MAPPING_NAMES from transformers.testing_ut...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `ModelTester`

Occurrences: 2

Context: ...er.is_training:             self.skipTest(reason="ModelTester is not set to test training")          for model_...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch ConvNextV2 model."""  import unittest from functo...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...eProcessor   class ConvNextV2ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (         (             ConvNextV2Model,       ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ... -0.4386]).to(torch_device)         torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=1e-4,...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...NextV2 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=32,         num_channels=3...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  from transformers import ConvNextV2Config from t...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...ty=False,             hidden_size=37,             common_properties=["hidden_sizes", "num_channels"],         )      ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=ConvNextV2Config,             has_text_modality=F...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...tester = ConvNextV2ModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ...// 32, self.image_size // 32),         )      def create_and_check_for_image_classification(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...   num_labels=self.num_labels,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return AutoImageProcessor.from_pre...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `expected_num_stages`

Occurrences: 2

Context: ...r_decoder else outputs.hidden_states              expected_num_stages = self.model_tester.num_stages             self.a...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...al(outputs.logits.shape, expected_shape)          expected_slice = torch.tensor([0.9996, 0.1966, -0.4386]).to(torc...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...xtv2-tiny-1k-224"         model = ConvNextV2Model.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `functools`

Occurrences: 1

Context: ...yTorch ConvNextV2 model."""  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `get_values`

Occurrences: 5

Context: ...NextV2Config from transformers.models.auto import get_values from transformers.models.auto.modeling_auto impor...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...         model.to(torch_device)             model.gradient_checkpointing_enable()             model.train()             inputs = ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     has_attentions = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...       config_class=ConvNextV2Config,             has_text_modality=False,             hidden_size=37,             co...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...abels=True,         intermediate_size=37,         hidden_act="gelu",         num_labels=10,         initialize...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...             has_text_modality=False,             hidden_size=37,             common_properties=["hidden_sizes"...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `hidden_sizes`

Occurrences: 7

Context: ...    num_channels=3,         num_stages=4,         hidden_sizes=[10, 20, 30, 40],         depths=[2, 2, 3, 2],   ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...f,         parent,         batch_size=13,         image_size=32,         num_channels=3,         num_stages=4,...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...hidden_act="gelu",         num_labels=10,         initializer_range=0.02,         out_features=["stage2", "stage3", "...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...st_modeling_common.py, as ConvNextV2 does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `inputs_dict`

Occurrences: 15

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ..._common.py, as ConvNextV2 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...s_training=True,         use_labels=True,         intermediate_size=37,         hidden_act="gelu",         num_labels...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...          hidden_act=self.hidden_act,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ..._states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_states              expected_...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...20, 30, 40],         depths=[2, 2, 3, 2],         is_training=True,         use_labels=True,         intermedia...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape,             (self.batch_size, self.hidden_...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `model_class`

Occurrences: 15

Context: ...Tester is not set to test training")          for model_class in self.all_model_classes:             config, in...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "facebook/convnextv2-tiny-1k-224"         model...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `model_tester`

Occurrences: 13

Context: ...ortable = True      def setUp(self):         self.model_tester = ConvNextV2ModelTester(self)         self.config...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...o import get_values from transformers.models.auto.modeling_auto import MODEL_FOR_BACKBONE_MAPPING_NAMES, MODEL_MA...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...    batch_size=13,         image_size=32,         num_channels=3,         num_stages=4,         hidden_sizes=[10...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...diate_size=37,         hidden_act="gelu",         num_labels=10,         initializer_range=0.02,         out_f...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `num_stages`

Occurrences: 6

Context: ...   image_size=32,         num_channels=3,         num_stages=4,         hidden_sizes=[10, 20, 30, 40],        ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `out_features`

Occurrences: 5

Context: ...abels=10,         initializer_range=0.02,         out_features=["stage2", "stage3", "stage4"],         out_indic...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ..._features=["stage2", "stage3", "stage4"],         out_indices=[2, 3, 4],         scope=None,     ):         sel...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"image-feature-extraction": ConvNext...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...= out_indices         self.scope = scope      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `prepare_config_and_inputs_with_labels`

Occurrences: 3

Context: ...lues}         return config, inputs_dict      def prepare_config_and_inputs_with_labels(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...PING_NAMES from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...onfig_and_inputs_with_labels()             config.return_dict = True              if model_class.__name__ in [ ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             loss = model(**inputs).loss    ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...img()         inputs = preprocessor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="ConvNextV2 does not...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (         (    ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = ConvNextV2Mode...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...APPING_NAMES)]                 or not model_class.supports_gradient_checkpointing             ):                 continue          ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...idden_sizes", "num_channels"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...extV2 does not use feedforward chunking")     def test_feed_forward_chunking(self):         pass      def test_training(self):...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_image_classification_head(self):         model = ConvNextV2ForImageClassifi...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...="ConvNextV2 does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "facebook/convnextv2-...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     has_attentions = False     test_torch...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...embeddings = False     has_attentions = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...eed_forward_chunking(self):         pass      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_training_gradient_checkpointing(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...PING_NAMES, MODEL_MAPPING_NAMES from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `torch`

Occurrences: 6

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import ConvNextV2Backbone,...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `torch_device`

Occurrences: 9

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...ttest from functools import cached_property  from transformers import ConvNextV2Config from transformers.models....

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `transformers.models.auto`

Occurrences: 2

Context: ...y  from transformers import ConvNextV2Config from transformers.models.auto import get_values from transformers.models.auto.m...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.models.auto.modeling_auto import MODEL_FOR_BACKBONE_MAPPING_NAMES, MODEL_MA...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._BACKBONE_MAPPING_NAMES, MODEL_MAPPING_NAMES from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...uite for the PyTorch ConvNextV2 model."""  import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...onfig_and_inputs_with_labels()             config.use_cache = False             config.return_dict = True    ...

[View in documentation](test_modeling_convnextv2.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...s=[2, 2, 3, 2],         is_training=True,         use_labels=True,         intermediate_size=37,         hidde...

[View in documentation](test_modeling_convnextv2.py_docs.md)

