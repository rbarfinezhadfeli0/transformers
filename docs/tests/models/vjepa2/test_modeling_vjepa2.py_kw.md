# Keywords: test_modeling_vjepa2.py

**File**: `tests/models/vjepa2/test_modeling_vjepa2.py`
**Keywords extracted**: 121

---

## Keyword Index

### `AutoVideoProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import AutoVideoProcessor  VJEPA_HF_MODEL = "facebook/vjepa2-vitl-fpc64-256...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import AutoVideoProcessor ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin from ...test_video_processing_common import (    ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch V-JEPA2 model."""  import unittest from functools...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `VJEPA2Config`

Occurrences: 3

Context: ...rty  import numpy as np  from transformers import VJEPA2Config from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `VJEPA2ForVideoClassification`

Occurrences: 3

Context: ...rom torch import nn      from transformers import VJEPA2ForVideoClassification, VJEPA2Model   if is_vision_available():     from...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `VJEPA2ModelIntegrationTest`

Occurrences: 1

Context: ...urn videos   @require_torch @require_vision class VJEPA2ModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `VJEPA2ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class VJEPA2ModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `VJEPA2ModelTester`

Occurrences: 2

Context: ..._MODEL = "facebook/vjepa2-vitl-fpc64-256"   class VJEPA2ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...itl-fpc64-256"   class VJEPA2ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...h.     """      test_torch_exportable = True      all_model_classes = (VJEPA2Model, VJEPA2ForVideoClassification) if ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...ice=torch_device,         )         torch.testing.assert_close(outputs.last_hidden_state[0, :3, :3], expected_sl...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...VJEPA2 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      test_torch_exportabl...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...ask_tokens=10,         is_training=False,         attn_implementation="sdpa",         mask_ratio=0.5,     ):         se...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=2,         image_size=16,         patch_size=16, ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  import numpy as np  from transformers import VJE...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=VJEPA2Config, has_text_modality=False, hidden_siz...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = VJEPA2ModelTester(self)         self.config_tester = ConfigTester(self, config_class=VJEPA2Config, h...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `context_mask`

Occurrences: 7

Context: ...rd pass         with torch.no_grad():             context_mask = [torch.arange(2048, device=pixel_values_videos....

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...ens=self.pred_num_mask_tokens,         )      def create_and_check_model(self, config, pixel_values_videos):         model...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...g(self):         return VJEPA2Config(             crop_size=self.image_size,             frames_per_clip=self...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `default_video_processor`

Occurrences: 6

Context: ...(unittest.TestCase):     @cached_property     def default_video_processor(self):         return AutoVideoProcessor.from_pre...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `equal_resolution`

Occurrences: 1

Context: ..._size,         max_resolution=image_size,         equal_resolution=True,         return_tensors="torch",     )     r...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `expected_logits`

Occurrences: 2

Context: ...ertEqual(outputs.logits.shape, (1, 174))          expected_logits = torch.tensor([0.8814, -0.1195, -0.6389], device...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `expected_shape`

Occurrences: 10

Context: ...          # verify the last hidden states         expected_shape = torch.Size((1, 8192, 1024))         self.assert...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...last_hidden_state.shape, expected_shape)          expected_slice = torch.tensor(             [[-0.0061, -1.8365, 2...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `frames_per_clip`

Occurrences: 2

Context: ...           crop_size=self.image_size,             frames_per_clip=self.num_frames,             hidden_size=self.hid...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...rom_pretrained(self):         model = VJEPA2Model.from_pretrained(VJEPA_HF_MODEL)         self.assertIsNotNone(mode...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `functools`

Occurrences: 1

Context: ...e PyTorch V-JEPA2 model."""  import unittest from functools import cached_property  import numpy as np  from ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...e,             ]         )          config = self.get_config()          return config, pixel_values_videos    ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...r = ConfigTester(self, config_class=VJEPA2Config, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...   patch_size=16,         num_channels=3,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `image_size`

Occurrences: 10

Context: ...lf,         parent,         batch_size=2,         image_size=16,         patch_size=16,         num_channels=3...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...f test_modeling_common.py, as VJEPA2 does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ues_videos,         ) = config_and_inputs         inputs_dict = {"pixel_values_videos": pixel_values_videos}   ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ling_common.py, as VJEPA2 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...ayers=2,         pred_num_mask_tokens=10,         is_training=False,         attn_implementation="sdpa",       ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `last_hidden_state`

Occurrences: 7

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape,             (self.batch_size, self.seq_len...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `mask_length`

Occurrences: 1

Context: ...t(self.mask_ratio * self.seq_length)         self.mask_length = num_patches      def prepare_config_and_inputs(...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `mask_ratio`

Occurrences: 4

Context: ...alse,         attn_implementation="sdpa",         mask_ratio=0.5,     ):         self.parent = parent         ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `max_resolution`

Occurrences: 1

Context: ...els=3,         min_resolution=image_size,         max_resolution=image_size,         equal_resolution=True,       ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `min_resolution`

Occurrences: 1

Context: ...   num_frames=16,         num_channels=3,         min_resolution=image_size,         max_resolution=image_size,   ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `mlp_ratio`

Occurrences: 5

Context: ..._attention_heads=2,         num_frames=2,         mlp_ratio=1,         pred_hidden_size=32,         pred_num_...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `model_tester`

Occurrences: 4

Context: ...ddings = False      def setUp(self):         self.model_tester = VJEPA2ModelTester(self)         self.config_tes...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ... 1, 1)          # forward pass         with torch.no_grad():             outputs = model(pixel_values_video...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=2,         num_frames=2,         mlp_ratio=1,    ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...    image_size=16,         patch_size=16,         num_channels=3,         hidden_size=32,         num_hidden_lay...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `num_frames`

Occurrences: 7

Context: ..._layers=2,         num_attention_heads=2,         num_frames=2,         mlp_ratio=1,         pred_hidden_size=...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...  num_channels=3,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=2,         num_fra...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `num_masks`

Occurrences: 5

Context: ...       self.seq_length = num_patches         self.num_masks = int(self.mask_ratio * self.seq_length)         ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `num_patches`

Occurrences: 7

Context: ...ing         self.mask_ratio = mask_ratio          num_patches = ((image_size // patch_size) ** 2) * (num_frames...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...est from functools import cached_property  import numpy as np  from transformers import VJEPA2Config from...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     batch_size=2,         image_size=16,         patch_size=16,         num_channels=3,         hidden_size=3...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ssification) if is_torch_available() else ()      pipeline_model_mapping = {}      test_resize_embeddings = False      def...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `pixel_values_videos`

Occurrences: 26

Context: ...     def prepare_config_and_inputs(self):         pixel_values_videos = floats_tensor(             [                 se...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `pos_ids`

Occurrences: 3

Context: ...rd pass         with torch.no_grad():             pos_ids = torch.arange(num_patches, device=pixel_values_v...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `pred_hidden_size`

Occurrences: 5

Context: ...       num_frames=2,         mlp_ratio=1,         pred_hidden_size=32,         pred_num_attention_heads=2,         p...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `pred_num_attention_heads`

Occurrences: 5

Context: ...mlp_ratio=1,         pred_hidden_size=32,         pred_num_attention_heads=2,         pred_num_hidden_layers=2,         pred...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `pred_num_hidden_layers`

Occurrences: 5

Context: ...e=32,         pred_num_attention_heads=2,         pred_num_hidden_layers=2,         pred_num_mask_tokens=10,         is_tr...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `pred_num_mask_tokens`

Occurrences: 5

Context: ...eads=2,         pred_num_hidden_layers=2,         pred_num_mask_tokens=10,         is_training=False,         attn_imple...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `predictor_mask`

Occurrences: 4

Context: ...l_values_videos.device).unsqueeze(0)]             predictor_mask = context_mask             outputs = model(pixel_...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `predictor_output`

Occurrences: 3

Context: ...(1, 2048, 1024))         self.assertEqual(outputs.predictor_output.last_hidden_state.shape, expected_shape)      @sl...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...)         self.mask_length = num_patches      def prepare_config_and_inputs(self):         pixel_values_videos = floats_tenso...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...seq_length, self.hidden_size),         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `prepare_random_video`

Occurrences: 5

Context: ...es/COCO/000000039769.png")     return image   def prepare_random_video(image_size=256):     videos = prepare_video_input...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `prepare_video_inputs`

Occurrences: 2

Context: ...from ...test_video_processing_common import (     prepare_video_inputs, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...nfig from transformers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `resulted_logits`

Occurrences: 2

Context: ..., -0.1195, -0.6389], device=torch_device)         resulted_logits = outputs.logits[0, 100:103]         torch.testin...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...mage_size,         equal_resolution=True,         return_tensors="torch",     )     return videos   @require_torch...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="VJEPA2 does not use...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `sample_video`

Occurrences: 2

Context: ...deoProcessor.from_pretrained(checkpoint)          sample_video = np.ones((16, 3, 256, 256))         inputs = vid...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...atch_size) ** 2) * (num_frames // 2)         self.seq_length = num_patches         self.num_masks = int(self.m...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= {}      test_resize_embeddings = False      def setUp(self):         self.model_tester = VJEPA2ModelTes...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `target_mask`

Occurrences: 2

Context: ...l(pixel_values_videos, context_mask=context_mask, target_mask=predictor_mask)          # verify the last hidden...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...es not support feedforward chunking yet")     def test_feed_forward_chunking(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_inference_image`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_image(self):         model = VJEPA2Model.from_pretraine...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_inference_video`

Occurrences: 1

Context: ...d_slice, rtol=8e-2, atol=8e-2)      @slow     def test_inference_video(self):         model = VJEPA2Model.from_pretraine...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ason="VJEPA2 does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...d_chunking(self):         pass      @slow     def test_model_from_pretrained(self):         model = VJEPA2Model.from_pretraine...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ..._use_reentrant_false(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin from ...test_video_pro...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_predictor_full_mask`

Occurrences: 1

Context: ...n_state.shape, expected_shape)      @slow     def test_predictor_full_mask(self):         model = VJEPA2Model.from_pretraine...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_predictor_outputs`

Occurrences: 1

Context: ...n_state.shape, expected_shape)      @slow     def test_predictor_outputs(self):         model = VJEPA2Model.from_pretraine...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_predictor_partial_mask`

Occurrences: 1

Context: ...n_state.shape, expected_shape)      @slow     def test_predictor_partial_mask(self):         model = VJEPA2Model.from_pretraine...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...e() else ()      pipeline_model_mapping = {}      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...,     attention_mask and seq_length.     """      test_torch_exportable = True      all_model_classes = (VJEPA2Model, VJE...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_video_classification`

Occurrences: 1

Context: ...n_state.shape, expected_shape)      @slow     def test_video_classification(self):         checkpoint = "facebook/vjepa2-vitl...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `test_video_processing_common`

Occurrences: 1

Context: ...pipeline_mixin import PipelineTesterMixin from ...test_video_processing_common import (     prepare_video_inputs, )   if is_torc...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ransformers import VJEPA2Config from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   def pr...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `torch`

Occurrences: 21

Context: ...o_inputs, )   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ... require_torch,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `transformers`

Occurrences: 8

Context: ... import cached_property  import numpy as np  from transformers import VJEPA2Config from transformers.testing_uti...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...as np  from transformers import VJEPA2Config from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...g suite for the PyTorch V-JEPA2 model."""  import unittest from functools import cached_property  import num...

[View in documentation](test_modeling_vjepa2.py_docs.md)

### `video_processor`

Occurrences: 12

Context: ...trained(VJEPA_HF_MODEL).to(torch_device)          video_processor = self.default_video_processor         image = pr...

[View in documentation](test_modeling_vjepa2.py_docs.md)

