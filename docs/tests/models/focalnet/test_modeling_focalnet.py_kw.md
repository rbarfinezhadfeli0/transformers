# Keywords: test_modeling_focalnet.py

**File**: `tests/models/focalnet/test_modeling_focalnet.py`
**Keywords extracted**: 134

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoImageProcessor   class FocalNetModelTester:     def __init__(   ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `BackboneTesterMixin`

Occurrences: 2

Context: ...on_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `Expectations`

Occurrences: 2

Context: ...lNetConfig from transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `FocalNet`

Occurrences: 4

Context: ...der the License. """Testing suite for the PyTorch FocalNet model."""  import collections import unittest fro...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `FocalNetBackbone`

Occurrences: 5

Context: ...import nn      from transformers import (         FocalNetBackbone,         FocalNetForImageClassification,         ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `FocalNetBackboneTest`

Occurrences: 1

Context: ...rgmax(dim=-1).item(), 281)   @require_torch class FocalNetBackboneTest(BackboneTesterMixin, unittest.TestCase):     all_...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `FocalNetConfig`

Occurrences: 4

Context: ... import cached_property  from transformers import FocalNetConfig from transformers.testing_utils import Expectatio...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `FocalNetForImageClassification`

Occurrences: 6

Context: ...ormers import (         FocalNetBackbone,         FocalNetForImageClassification,         FocalNetForMaskedImageModeling,         ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `FocalNetForMaskedImageModeling`

Occurrences: 4

Context: ...,         FocalNetForImageClassification,         FocalNetForMaskedImageModeling,         FocalNetModel,     )  if is_vision_avail...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `FocalNetModel`

Occurrences: 5

Context: ...,         FocalNetForMaskedImageModeling,         FocalNetModel,     )  if is_vision_available():     from PIL im...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `FocalNetModelIntegrationTest`

Occurrences: 1

Context: ...one(model)   @require_vision @require_torch class FocalNetModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `FocalNetModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class FocalNetModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `FocalNetModelTester`

Occurrences: 3

Context: ...om transformers import AutoImageProcessor   class FocalNetModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `Image`

Occurrences: 2

Context: ... )  if is_vision_available():     from PIL import Image      from transformers import AutoImageProcessor ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch FocalNet model."""  import collections import uni...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ageProcessor   class FocalNetModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             FocalNetModel,         ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...tation()).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=2e-4,...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...as=True,         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,         drop_path_rate=0.1,         hidden_a...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=32,         patch_size=2, ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...collections import unittest from functools import cached_property  from transformers import FocalNetConfig from tra...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `check_hidden_states_output`

Occurrences: 5

Context: ...e(x is None or isinstance(x, nn.Linear))      def check_hidden_states_output(self, inputs_dict, config, model_class, image_siz...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `collections`

Occurrences: 5

Context: ... suite for the PyTorch FocalNet model."""  import collections import unittest from functools import cached_prop...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...             has_text_modality=False,             common_properties=["image_size", "patch_size", "num_channels", "hid...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()          confi...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...ter = ConfigTester(             self,             config_class=FocalNetConfig,             embed_dim=37,        ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = FocalNetModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `create_and_check_backbone`

Occurrences: 2

Context: ...h_size, expected_seq_len, expected_dim))      def create_and_check_backbone(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ...e, 1, self.image_size, self.image_size))      def create_and_check_for_image_classification(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `create_and_check_for_masked_image_modeling`

Occurrences: 2

Context: ...del.channels, [config.hidden_sizes[-1]])      def create_and_check_for_masked_image_modeling(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ... out_indices=self.out_indices,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         # TODO update organization        ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.0,         drop_path_rate=0.1,         hidden_act="gelu",         use_absol...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `embed_dim`

Occurrences: 9

Context: ...    patch_size=2,         num_channels=3,         embed_dim=16,         hidden_sizes=[32, 64, 128],         d...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `encoder_stride`

Occurrences: 5

Context: ...rue,         type_sequence_label_size=10,         encoder_stride=8,         out_features=["stage1", "stage2"],    ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `expected_dim`

Occurrences: 2

Context: ... ** 2) // (4 ** (len(config.depths) - 1))         expected_dim = int(config.embed_dim * 2 ** (len(config.depths)...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...layers = getattr(             self.model_tester, "expected_num_hidden_layers", len(self.model_tester.depths) + 1         )    ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...   hidden_states = outputs.hidden_states          expected_num_layers = getattr(             self.model_tester, "expect...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `expected_seq_len`

Occurrences: 2

Context: ...l()         result = model(pixel_values)          expected_seq_len = ((config.image_size // config.patch_size) ** 2)...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...-0.4367, 0.2190],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...e maps         self.parent.assertEqual(len(result.feature_maps), len(config.out_features))         self.parent.a...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `floats_tensor`

Occurrences: 4

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...soft/focalnet-tiny"         model = FocalNetModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `functools`

Occurrences: 1

Context: ...odel."""  import collections import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)          torch.testing.assert...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `has_attentions`

Occurrences: 2

Context: ... {}     )      test_resize_embeddings = False     has_attentions = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...lNetConfig,             embed_dim=37,             has_text_modality=False,             common_properties=["image_size...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...out_prob=0.0,         drop_path_rate=0.1,         hidden_act="gelu",         use_absolute_embeddings=False,   ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...    mlp_ratio=2.0,         qkv_bias=True,         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,   ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `hidden_sizes`

Occurrences: 8

Context: ...    num_channels=3,         embed_dim=16,         hidden_sizes=[32, 64, 128],         depths=[1, 2, 1],         ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...are_for_class(inputs_dict, model_class))          hidden_states = outputs.hidden_states          expected_num_lay...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...icrosoft/focalnet-tiny").to(torch_device)         image_processor = self.default_image_processor          image = I...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `image_size`

Occurrences: 38

Context: ...f,         parent,         batch_size=13,         image_size=32,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...mbeddings=False,         patch_norm=True,         initializer_range=0.02,         layer_norm_eps=1e-5,         is_tra...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `inputs_dict`

Occurrences: 14

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...     @unittest.skip(reason="FocalNet does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_backbone_commo...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `is_training`

Occurrences: 3

Context: ..._range=0.02,         layer_norm_eps=1e-5,         is_training=True,         scope=None,         use_labels=True...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_backbone_common import BackboneTest...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...hs) - 1))          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, expected_seq_len, expect...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...orm=True,         initializer_range=0.02,         layer_norm_eps=1e-5,         is_training=True,         scope=Non...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `mlp_ratio`

Occurrences: 5

Context: ...m_heads=[2, 2, 4],         window_size=2,         mlp_ratio=2.0,         qkv_bias=True,         hidden_dropou...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `model_class`

Occurrences: 11

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes[:-1]:             model...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "microsoft/focalnet-tiny"         model = Focal...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `model_tester`

Occurrences: 25

Context: ...ortable = True      def setUp(self):         self.model_tester = FocalNetModelTester(self)         self.config_t...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ..._device)         model.eval()          with torch.no_grad():             outputs = model(**self._prepare_fo...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `num_channels`

Occurrences: 12

Context: ...     image_size=32,         patch_size=2,         num_channels=3,         embed_dim=16,         hidden_sizes=[32...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...=[32, 64, 128],         depths=[1, 2, 1],         num_heads=[2, 2, 4],         window_size=2,         mlp_rat...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...lf, config, pixel_values, labels):         config.num_labels = self.type_sequence_label_size         model = F...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...patch_size, config.patch_size)         )          num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `out_features`

Occurrences: 9

Context: ..._label_size=10,         encoder_stride=8,         out_features=["stage1", "stage2"],         out_indices=[1, 2],...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ...       out_features=["stage1", "stage2"],         out_indices=[1, 2],     ):         self.parent = parent      ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ....all_model_classes[:-1]:             inputs_dict["output_hidden_states"] = True             self.check_hidden_states_out...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `padded_height`

Occurrences: 3

Context: ...patch_size, config.patch_size)         )          padded_height = image_size[0] + patch_size[0] - (image_size[0] ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `padded_width`

Occurrences: 3

Context: ...size[0] - (image_size[0] % patch_size[0])         padded_width = image_size[1] + patch_size[1] - (image_size[1] ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `patch_norm`

Occurrences: 4

Context: ...",         use_absolute_embeddings=False,         patch_norm=True,         initializer_range=0.02,         lay...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `patch_size`

Occurrences: 24

Context: ...    batch_size=13,         image_size=32,         patch_size=2,         num_channels=3,         embed_dim=16, ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `path_norm`

Occurrences: 1

Context: ...eddings=self.use_absolute_embeddings,             path_norm=self.patch_norm,             layer_norm_eps=self....

[View in documentation](test_modeling_focalnet.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"image-feature-extraction": FocalNet...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `pixel_values`

Occurrences: 18

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ...s         self.out_indices = out_indices      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...ch_size, self.type_sequence_label_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `qkv_bias`

Occurrences: 5

Context: ...    window_size=2,         mlp_ratio=2.0,         qkv_bias=True,         hidden_dropout_prob=0.0,         at...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...m transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...testing_utils import Expectations, require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `reshaped_hidden_states`

Occurrences: 7

Context: ... self.model_tester.embed_dim],         )          reshaped_hidden_states = outputs.reshaped_hidden_states         self.ass...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...")         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...d_num_layers)          # FocalNet has a different seq_length         patch_size = (             config.patch_s...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = FocalNetModelT...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_backbone`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_backbone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configura...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...um_channels", "hidden_sizes"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ackbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...alNet does not use feedforward chunking")     def test_feed_forward_chunking(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...asked_image_modeling(*config_and_inputs)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_for_masked_image_modeling`

Occurrences: 1

Context: ...e_and_check_backbone(*config_and_inputs)      def test_for_masked_image_modeling(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ... self.model_tester.embed_dim],         )      def test_hidden_states_output(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_hidden_states_output_with_padding`

Occurrences: 1

Context: ...s_dict, config, model_class, image_size)      def test_hidden_states_output_with_padding(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_image_classification_head(self):         model = FocalNetForImageClassifica...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...on="FocalNet does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="F...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...(padded_height, padded_width))      @slow     def test_model_from_pretrained(self):         model_name = "microsoft/focalnet-t...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...eed_forward_chunking(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     has_attentions = False     test_torch...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...embeddings = False     has_attentions = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nsformers import FocalNetConfig from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...sor          image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         inputs = image_pr...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `torch`

Occurrences: 7

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...xpectations, require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers import FocalNetConfig from transformers.testing_u...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rty  from transformers import FocalNetConfig from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `type_sequence_label_size`

Occurrences: 7

Context: ...     scope=None,         use_labels=True,         type_sequence_label_size=10,         encoder_stride=8,         out_feature...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...rch FocalNet model."""  import collections import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 5

Context: ...path_rate=0.1,         hidden_act="gelu",         use_absolute_embeddings=False,         patch_norm=True,         initializ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...    is_training=True,         scope=None,         use_labels=True,         type_sequence_label_size=10,       ...

[View in documentation](test_modeling_focalnet.py_docs.md)

### `window_size`

Occurrences: 5

Context: ...s=[1, 2, 1],         num_heads=[2, 2, 4],         window_size=2,         mlp_ratio=2.0,         qkv_bias=True, ...

[View in documentation](test_modeling_focalnet.py_docs.md)

