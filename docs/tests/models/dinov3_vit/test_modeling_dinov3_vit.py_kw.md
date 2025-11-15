# Keywords: test_modeling_dinov3_vit.py

**File**: `tests/models/dinov3_vit/test_modeling_dinov3_vit.py`
**Keywords extracted**: 119

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoImageProcessor   class DINOv3ViTModelTester:     def __init__(  ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTBackbone`

Occurrences: 3

Context: ...rom torch import nn      from transformers import DINOv3ViTBackbone, DINOv3ViTModel   if is_vision_available():     f...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTConfig`

Occurrences: 3

Context: ... import cached_property  from transformers import DINOv3ViTConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class DINOv3ViTModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `DINOv3ViTModelTester`

Occurrences: 2

Context: ...om transformers import AutoImageProcessor   class DINOv3ViTModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `Dinov3ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Dinov3ModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import AutoImageProcessor ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch DINOv3 model."""  import unittest from functools ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...geProcessor   class DINOv3ViTModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...uts_for_common()          for model_class in self.all_model_classes:             model = model_class(config)         ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...2865], device=torch_device)         torch.testing.assert_close(last_layer_cls_token[0, :5], expected_slice, rtol...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...Dinov3 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,        ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  from transformers import DINOv3ViTConfig from tr...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=DINOv3ViTConfig, has_text_modality=False, hidden_...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._tester = DINOv3ViTModelTester(self)         self.config_tester = ConfigTester(self, config_class=DINOv3ViTConfig...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `create_and_check_backbone`

Occurrences: 2

Context: ...   reshape_hidden_states=True,         )      def create_and_check_backbone(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...qual(hidden_state.shape, expected_shape)      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return (             AutoImageProc...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `expected_num_hidden_states`

Occurrences: 2

Context: ...ssertIsNotNone(outputs.hidden_states)             expected_num_hidden_states = config.num_hidden_layers + 1             self.a...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `expected_seq_length`

Occurrences: 2

Context: ...ize) * (width // model.config.patch_size)         expected_seq_length = num_patches + 1 + model.config.num_register_tok...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...n_state in outputs.hidden_states:                 expected_shape = (                     self.model_tester.batch_s...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...t_layer_cls_token = outputs.pooler_output         expected_slice = torch.tensor([0.4637, -0.4160, 0.4086, -0.1265,...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `feature_maps`

Occurrences: 2

Context: ...ues)          self.parent.assertEqual(len(outputs.feature_maps), 2)         for fm in outputs.feature_maps:     ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...pretrain-lvd1689m"         model = DINOv3ViTModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `functools`

Occurrences: 1

Context: ...he PyTorch DINOv3 model."""  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... ConfigTester(self, config_class=DINOv3ViTConfig, has_text_modality=False, hidden_size=37)      def test_backbone(sel...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ..._training=False,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `hidden_state`

Occurrences: 2

Context: ...es), expected_num_hidden_states)              for hidden_state in outputs.hidden_states:                 expecte...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ...s=True)              self.assertIsNotNone(outputs.hidden_states)             expected_num_hidden_states = config....

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...s16-pretrain-lvd1689m").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...f,         parent,         batch_size=13,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_register_tokens=2,         mask...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...f test_modeling_common.py, as Dinov3 does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `inputs_dict`

Occurrences: 4

Context: ... test_output_hidden_states(self):         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ling_common.py, as Dinov3 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    patch_size=2,         num_channels=3,         is_training=False,         use_labels=True,         hidden_si...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape,             (self.batch_size, self.seq_len...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `last_layer_cls_token`

Occurrences: 2

Context: ...last_hidden_state.shape, expected_shape)          last_layer_cls_token = outputs.pooler_output         expected_slice = ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `last_layer_patch_tokens`

Occurrences: 2

Context: ...], expected_slice, rtol=1e-4, atol=1e-4)          last_layer_patch_tokens = outputs.last_hidden_state[:, model.config.num_r...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `mask_length`

Occurrences: 1

Context: ... = int(mask_ratio * self.seq_length)         self.mask_length = num_patches      def prepare_config_and_inputs(...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `mask_ratio`

Occurrences: 4

Context: ...ange=0.02,         num_register_tokens=2,         mask_ratio=0.5,         scope=None,     ):         self.pare...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "facebook/dinov3-vits16-pretrain-lvd1689m"     ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `model_tester`

Occurrences: 10

Context: ..._states(self):         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()          f...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ..._device)         model.eval()          with torch.no_grad():             outputs = model(pixel_values)     ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=False,         use_labels=...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `num_masks`

Occurrences: 1

Context: ...        self.mask_ratio = mask_ratio         self.num_masks = int(mask_ratio * self.seq_length)         self....

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...gister_tokens         self.scope = scope          num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `num_register_tokens`

Occurrences: 9

Context: ..._size=10,         initializer_range=0.02,         num_register_tokens=2,         mask_ratio=0.5,         scope=None,   ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...lf, config, pixel_values, labels):         config.out_features = ["stage1", "stage2"]         config.reshape_hid...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...ange(1, self.num_hidden_layers + 1)],             out_indices=[0, 1],             reshape_hidden_states=True,  ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...):                 outputs = model(**inputs_dict, output_hidden_states=True)              self.assertIsNotNone(outputs.h...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...    batch_size=13,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Fa...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...3ViTBackbone) if is_torch_available() else ()     pipeline_model_mapping = (         {             "image-feature-extracti...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...ed_shape)          last_layer_cls_token = outputs.pooler_output         expected_slice = torch.tensor([0.4637, -0...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...)         self.mask_length = num_patches      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...:         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()          for model_class in self.all_model_clas...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...3ViTConfig from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `reshape_hidden_states`

Occurrences: 2

Context: ... 1)],             out_indices=[0, 1],             reshape_hidden_states=True,         )      def create_and_check_backbon...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...are_img()         inputs = image_processor(image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="Dinov3 does not use...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1 + self.num_register_tokens     ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `setUp`

Occurrences: 1

Context: ... True     test_attention_outputs = False      def setUp(self):         self.model_tester = DINOv3ViTModel...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ...ster_tokens=self.num_register_tokens,             stage_names=["embeddings"] + [f"stage{i}" for i in range(1, s...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...ings = False     test_torch_exportable = True     test_attention_outputs = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_backbone`

Occurrences: 1

Context: ...has_text_modality=False, hidden_size=37)      def test_backbone(self):         config, pixel_values, labels = sel...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...k_backbone(config, pixel_values, labels)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...es not support feedforward chunking yet")     def test_feed_forward_chunking(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...           else None         )      @slow     def test_inference_no_head(self):         model = DINOv3ViTModel.from_pretra...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ason="Dinov3 does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...d_chunking(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "facebook/dinov3-vits...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ..._use_reentrant_false(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_output_hidden_states`

Occurrences: 1

Context: ...         self.parent.assertGreater(w, 0)      def test_output_hidden_states(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True     test...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True     test_attention_outputs = False      de...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...sformers import DINOv3ViTConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `torch`

Occurrences: 10

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...ttest from functools import cached_property  from transformers import DINOv3ViTConfig from transformers.testing_...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ty  from transformers import DINOv3ViTConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...        attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_r...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...ng suite for the PyTorch DINOv3 model."""  import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...um_channels=3,         is_training=False,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_dinov3_vit.py_docs.md)

