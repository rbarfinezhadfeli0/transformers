# Keywords: test_modeling_bit.py

**File**: `tests/models/bit/test_modeling_bit.py`
**Keywords extracted**: 112

---

## Keyword Index

### `BackboneTesterMixin`

Occurrences: 2

Context: ...on_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_bit.py_docs.md)

### `BitBackbone`

Occurrences: 5

Context: ...):     import torch      from transformers import BitBackbone, BitForImageClassification, BitImageProcessor, Bi...

[View in documentation](test_modeling_bit.py_docs.md)

### `BitBackboneTest`

Occurrences: 1

Context: ...ice, rtol=1e-4, atol=1e-4)   @require_torch class BitBackboneTest(BackboneTesterMixin, unittest.TestCase):     all_...

[View in documentation](test_modeling_bit.py_docs.md)

### `BitConfig`

Occurrences: 4

Context: ... import cached_property  from transformers import BitConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_bit.py_docs.md)

### `BitForImageClassification`

Occurrences: 5

Context: ... torch      from transformers import BitBackbone, BitForImageClassification, BitImageProcessor, BitModel   if is_vision_avail...

[View in documentation](test_modeling_bit.py_docs.md)

### `BitImageProcessor`

Occurrences: 2

Context: ...rs import BitBackbone, BitForImageClassification, BitImageProcessor, BitModel   if is_vision_available():     from PI...

[View in documentation](test_modeling_bit.py_docs.md)

### `BitModel`

Occurrences: 5

Context: ...ne, BitForImageClassification, BitImageProcessor, BitModel   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_bit.py_docs.md)

### `BitModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class BitModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_bit.py_docs.md)

### `BitModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BitModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_bit.py_docs.md)

### `BitModelTester`

Occurrences: 3

Context: ...on_available():     from PIL import Image   class BitModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bit.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_bit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_bit.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image   class BitModelTester:     def __init__(        ...

[View in documentation](test_modeling_bit.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_bit.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_bit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Bit model."""  import unittest from functools imp...

[View in documentation](test_modeling_bit.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_bit.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... PIL import Image   class BitModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_bit.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (BitModel, BitForImageClassification, BitBackbo...

[View in documentation](test_modeling_bit.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...1.4398]]).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=1e-4,...

[View in documentation](test_modeling_bit.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...as Bit does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_bit.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...f __init__(         self,         parent,         batch_size=3,         image_size=32,         num_channels=3,...

[View in documentation](test_modeling_bit.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  from transformers import BitConfig from transfor...

[View in documentation](test_modeling_bit.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_bit.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ... config_class=BitConfig, has_text_modality=False, common_properties=["num_channels"]         )      def test_config(s...

[View in documentation](test_modeling_bit.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_bit.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...f.config_tester = ConfigTester(             self, config_class=BitConfig, has_text_modality=False, common_proper...

[View in documentation](test_modeling_bit.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = BitModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Bi...

[View in documentation](test_modeling_bit.py_docs.md)

### `create_and_check_backbone`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_backbone(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_bit.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ...// 32, self.image_size // 32),         )      def create_and_check_for_image_classification(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_bit.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...   num_groups=self.num_groups,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_bit.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return BitImageProcessor.from_pret...

[View in documentation](test_modeling_bit.py_docs.md)

### `embeddings_size`

Occurrences: 5

Context: ...   image_size=32,         num_channels=3,         embeddings_size=10,         hidden_sizes=[8, 16, 32, 64],        ...

[View in documentation](test_modeling_bit.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_bit.py_docs.md)

### `expected_num_stages`

Occurrences: 2

Context: ...r_decoder else outputs.hidden_states              expected_num_stages = self.model_tester.num_stages             self.a...

[View in documentation](test_modeling_bit.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_bit.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...al(outputs.logits.shape, expected_shape)          expected_slice = torch.tensor([[-0.6526, -0.5263, -1.4398]]).to(...

[View in documentation](test_modeling_bit.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...e maps         self.parent.assertEqual(len(result.feature_maps), len(config.out_features))         self.parent.a...

[View in documentation](test_modeling_bit.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_bit.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...l_name = "google/bit-50"         model = BitModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_bit.py_docs.md)

### `functools`

Occurrences: 1

Context: ...r the PyTorch Bit model."""  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_bit.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_bit.py_docs.md)

### `has_attentions`

Occurrences: 2

Context: ... {}     )      test_resize_embeddings = False     has_attentions = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_bit.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...Tester(             self, config_class=BitConfig, has_text_modality=False, common_properties=["num_channels"]        ...

[View in documentation](test_modeling_bit.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...s_training=True,         use_labels=True,         hidden_act="relu",         num_labels=3,         scope=None,...

[View in documentation](test_modeling_bit.py_docs.md)

### `hidden_sizes`

Occurrences: 11

Context: ...m_channels=3,         embeddings_size=10,         hidden_sizes=[8, 16, 32, 64],         depths=[1, 1, 2, 1],    ...

[View in documentation](test_modeling_bit.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_bit.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_bit.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...rained("google/bit-50").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_bit.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...lf,         parent,         batch_size=3,         image_size=32,         num_channels=3,         embeddings_si...

[View in documentation](test_modeling_bit.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...s of test_modeling_common.py, as Bit does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_bit.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_bit.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...odeling_common.py, as Bit does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_bit.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ..._states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_states              expected_...

[View in documentation](test_modeling_bit.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_backbone_commo...

[View in documentation](test_modeling_bit.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...16, 32, 64],         depths=[1, 1, 2, 1],         is_training=True,         use_labels=True,         hidden_act...

[View in documentation](test_modeling_bit.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_backbone_common import BackboneTest...

[View in documentation](test_modeling_bit.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape,             (self.batch_size, self.hidden_...

[View in documentation](test_modeling_bit.py_docs.md)

### `layer_type`

Occurrences: 3

Context: ..._class in self.all_model_classes:             for layer_type in layers_type:                 config.layer_type...

[View in documentation](test_modeling_bit.py_docs.md)

### `layers_type`

Occurrences: 2

Context: ...er.prepare_config_and_inputs_for_common()         layers_type = ["preactivation", "bottleneck"]         for mod...

[View in documentation](test_modeling_bit.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...f check_hidden_states_output(inputs_dict, config, model_class):             model = model_class(config)        ...

[View in documentation](test_modeling_bit.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "google/bit-50"         model = BitModel.from_p...

[View in documentation](test_modeling_bit.py_docs.md)

### `model_tester`

Occurrences: 12

Context: ...ortable = True      def setUp(self):         self.model_tester = BitModelTester(self)         self.config_tester...

[View in documentation](test_modeling_bit.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_bit.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...     batch_size=3,         image_size=32,         num_channels=3,         embeddings_size=10,         hidden_siz...

[View in documentation](test_modeling_bit.py_docs.md)

### `num_groups`

Occurrences: 5

Context: ..."stage4"],         out_indices=[2, 3, 4],         num_groups=1,     ):         self.parent = parent         se...

[View in documentation](test_modeling_bit.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...e_labels=True,         hidden_act="relu",         num_labels=3,         scope=None,         out_features=["sta...

[View in documentation](test_modeling_bit.py_docs.md)

### `num_stages`

Occurrences: 2

Context: ...um_labels         self.scope = scope         self.num_stages = len(hidden_sizes)         self.out_features = o...

[View in documentation](test_modeling_bit.py_docs.md)

### `out_features`

Occurrences: 9

Context: ...        num_labels=3,         scope=None,         out_features=["stage2", "stage3", "stage4"],         out_indic...

[View in documentation](test_modeling_bit.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ..._features=["stage2", "stage3", "stage4"],         out_indices=[2, 3, 4],         num_groups=1,     ):         s...

[View in documentation](test_modeling_bit.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ...er_type = layer_type                 inputs_dict["output_hidden_states"] = True                 check_hidden_states_outp...

[View in documentation](test_modeling_bit.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... BitBackbone) if is_torch_available() else ()     pipeline_model_mapping = (         {"image-feature-extraction": BitModel...

[View in documentation](test_modeling_bit.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_bit.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...ces         self.num_groups = num_groups      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_bit.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...del.channels, [config.hidden_sizes[-1]])      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_bit.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_bit.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ... BitConfig from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_bit.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_bit.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_bit.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="Bit does not output...

[View in documentation](test_modeling_bit.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (BitModel, BitF...

[View in documentation](test_modeling_bit.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = BitModelTester...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...(reason="Bit does not output attentions")     def test_attention_outputs(self):         pass      @unittest.skip(reason="B...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_backbone`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_backbone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configura...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...on_properties=["num_channels"]         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ackbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...="Bit does not use feedforward chunking")     def test_feed_forward_chunking(self):         pass      def test_for_image_class...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...eed_forward_chunking(self):         pass      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...e_and_check_backbone(*config_and_inputs)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_image_classification_head(self):         model = BitForImageClassification....

[View in documentation](test_modeling_bit.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...(reason="Bit does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="B...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "google/bit-50"      ...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      def test_model(self):   ...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     has_attentions = False     test_torch...

[View in documentation](test_modeling_bit.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...embeddings = False     has_attentions = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_bit.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...m transformers import BitConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_bit.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_bit.py_docs.md)

### `torch`

Occurrences: 6

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import BitBackbone, BitFor...

[View in documentation](test_modeling_bit.py_docs.md)

### `torch_device`

Occurrences: 9

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_bit.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ttest from functools import cached_property  from transformers import BitConfig from transformers.testing_utils ...

[View in documentation](test_modeling_bit.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...property  from transformers import BitConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_bit.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_bit.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...sting suite for the PyTorch Bit model."""  import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_bit.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...s=[1, 1, 2, 1],         is_training=True,         use_labels=True,         hidden_act="relu",         num_labe...

[View in documentation](test_modeling_bit.py_docs.md)

