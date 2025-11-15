# Keywords: test_modeling_dinov2_with_registers.py

**File**: `tests/models/dinov2_with_registers/test_modeling_dinov2_with_registers.py`
**Keywords extracted**: 118

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoImageProcessor   class Dinov2WithRegistersModelTester:     def _...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `BackboneTesterMixin`

Occurrences: 2

Context: ...on_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersBackboneTest`

Occurrences: 1

Context: ...ice, rtol=1e-4, atol=1e-4)   @require_torch class Dinov2WithRegistersBackboneTest(unittest.TestCase, BackboneTesterMixin):     all_...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersConfig`

Occurrences: 4

Context: ... import cached_property  from transformers import Dinov2WithRegistersConfig from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class Dinov2WithRegistersModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Dinov2WithRegistersModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersModelTester`

Occurrences: 3

Context: ...om transformers import AutoImageProcessor   class Dinov2WithRegistersModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `Image`

Occurrences: 2

Context: ...)   if is_vision_available():     from PIL import Image      from transformers import AutoImageProcessor ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Dinov2WithRegisters model."""  import unittest fr...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...r   class Dinov2WithRegistersModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (         (             Dinov2WithRegistersMode...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `apply_layernorm`

Occurrences: 2

Context: ...annels), 1)          # verify backbone works with apply_layernorm=False and reshape_hidden_states=False         con...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...ice=torch_device,         )         torch.testing.assert_close(outputs.last_hidden_state[0, :3, :3], expected_sl...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...isters does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,        ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  from transformers import Dinov2WithRegistersConf...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...f.config_tester = ConfigTester(             self, config_class=Dinov2WithRegistersConfig, has_text_modality=Fals...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...Dinov2WithRegistersModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Di...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `create_and_check_backbone`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_backbone(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ....seq_length, self.hidden_size]         )      def create_and_check_for_image_classification(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...kens=self.num_register_tokens,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...LS] token)         num_patches = (image_processor.crop_size["height"] // model.config.patch_size) ** 2       ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return (             AutoImageProc...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `expected_seq_length`

Occurrences: 2

Context: ...height"] // model.config.patch_size) ** 2         expected_seq_length = num_patches + 1 + model.config.num_register_tok...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...es + 1 + model.config.num_register_tokens         expected_shape = torch.Size((1, expected_seq_length, model.confi...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `expected_size`

Occurrences: 5

Context: ....feature_maps), len(config.out_features))         expected_size = self.image_size // config.patch_size         se...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...last_hidden_state.shape, expected_shape)          expected_slice = torch.tensor(             [[-0.4636, -1.4582, -...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `feature_maps`

Occurrences: 6

Context: ...states         self.parent.assertEqual(len(result.feature_maps), len(config.out_features))         expected_size...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...rs-base"         model = Dinov2WithRegistersModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `functools`

Occurrences: 1

Context: ...nov2WithRegisters model."""  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...    config_class = Dinov2WithRegistersConfig      has_attentions = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...    self, config_class=Dinov2WithRegistersConfig, has_text_modality=False, hidden_size=37         )      def test_con...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...2-with-registers-base").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `image_size`

Occurrences: 11

Context: ...f,         parent,         batch_size=13,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_register_tokens=2,         mask...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ng_common.py, as Dinov2WithRegisters does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...    labels,         ) = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...y, as Dinov2WithRegisters does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_backbone_commo...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_backbone_common import BackboneTest...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...el_values)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `mask_length`

Occurrences: 1

Context: ... = int(mask_ratio * self.seq_length)         self.mask_length = num_patches      def prepare_config_and_inputs(...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `mask_ratio`

Occurrences: 4

Context: ...ange=0.02,         num_register_tokens=2,         mask_ratio=0.5,         scope=None,     ):         self.pare...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "facebook/dinov2-with-registers-base"         m...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `model_tester`

Occurrences: 9

Context: ...ortable = True      def setUp(self):         self.model_tester = Dinov2WithRegistersModelTester(self)         se...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...evice)          # forward pass         with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...lf, config, pixel_values, labels):         config.num_labels = self.type_sequence_label_size         model = D...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `num_masks`

Occurrences: 1

Context: ...        self.mask_ratio = mask_ratio         self.num_masks = int(mask_ratio * self.seq_length)         self....

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...ter_tokens (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `num_register_tokens`

Occurrences: 9

Context: ..._size=10,         initializer_range=0.02,         num_register_tokens=2,         mask_ratio=0.5,         scope=None,   ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `out_features`

Occurrences: 4

Context: ....assertEqual(len(result.feature_maps), len(config.out_features))         expected_size = self.image_size // conf...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...    batch_size=13,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "image-feature-extracti...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `pixel_values`

Occurrences: 15

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...)         self.mask_length = num_patches      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ch_size, self.type_sequence_label_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...nfig from transformers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `reshape_hidden_states`

Occurrences: 2

Context: ...ify backbone works with apply_layernorm=False and reshape_hidden_states=False         config.apply_layernorm = False     ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...are_img()         inputs = image_processor(image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="Dinov2WithRegisters...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1 + self.num_register_tokens     ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = Dinov2WithRegi...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_backbone`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_backbone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configura...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...modality=False, hidden_size=37         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ackbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...es not support feedforward chunking yet")     def test_feed_forward_chunking(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...e_and_check_backbone(*config_and_inputs)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...           else None         )      @slow     def test_inference_no_head(self):         model = Dinov2WithRegistersModel.f...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ithRegisters does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...d_chunking(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "facebook/dinov2-with...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ..._use_reentrant_false(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...mport Dinov2WithRegistersConfig from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `torch`

Occurrences: 6

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ... require_torch,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...ttest from functools import cached_property  from transformers import Dinov2WithRegistersConfig from transformer...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ransformers import Dinov2WithRegistersConfig from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `type_sequence_label_size`

Occurrences: 7

Context: ...        attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_r...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...the PyTorch Dinov2WithRegisters model."""  import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...num_channels=3,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_dinov2_with_registers.py_docs.md)

