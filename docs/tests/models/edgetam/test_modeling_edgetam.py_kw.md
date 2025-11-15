# Keywords: test_modeling_edgetam.py

**File**: `tests/models/edgetam/test_modeling_edgetam.py`
**Keywords extracted**: 198

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...):     import torch      from transformers import AutoConfig, EdgeTamModel, Sam2Processor   if is_vision_avail...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...d_video  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `EdgeTamConfig`

Occurrences: 3

Context: ...  import requests  from transformers import (     EdgeTamConfig,     EdgeTamMaskDecoderConfig,     EdgeTamPromptE...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `EdgeTamMaskDecoderConfig`

Occurrences: 2

Context: ...from transformers import (     EdgeTamConfig,     EdgeTamMaskDecoderConfig,     EdgeTamPromptEncoderConfig,     EdgeTamVisio...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `EdgeTamMaskDecoderTester`

Occurrences: 2

Context: ...ig()          return config, dummy_points   class EdgeTamMaskDecoderTester:     def __init__(         self,         hidden_s...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `EdgeTamModel`

Occurrences: 8

Context: ...t torch      from transformers import AutoConfig, EdgeTamModel, Sam2Processor   if is_vision_available():     fr...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `EdgeTamModelIntegrationTest`

Occurrences: 1

Context: ...deo(video_url)     return raw_video   @slow class EdgeTamModelIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `EdgeTamModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class EdgeTamModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `EdgeTamModelTester`

Occurrences: 2

Context: ...   }          return config, dummy_inputs   class EdgeTamModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `EdgeTamPromptEncoderConfig`

Occurrences: 2

Context: ... EdgeTamConfig,     EdgeTamMaskDecoderConfig,     EdgeTamPromptEncoderConfig,     EdgeTamVisionConfig,     Sam2Processor,     ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `EdgeTamPromptEncoderTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class EdgeTamPromptEncoderTester:     def __init__(         self,         hidden_s...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `EdgeTamVisionConfig`

Occurrences: 2

Context: ...ecoderConfig,     EdgeTamPromptEncoderConfig,     EdgeTamVisionConfig,     Sam2Processor,     pipeline, ) from transfor...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `Image`

Occurrences: 4

Context: ...r   if is_vision_available():     from PIL import Image   class EdgeTamPromptEncoderTester:     def __ini...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...tions under the License. """Testing suite for the PyTorch EDGETAM model."""  import gc import tempfile impo...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `TimmWrapperModel`

Occurrences: 4

Context: ...atol=atol, rtol=rtol)      @unittest.skip(reason="TimmWrapperModel does not support an attention implementation")   ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...implementation is self configured and won't raise ValueError on global attention implementation."     )     de...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...Image   class EdgeTamPromptEncoderTester:     def __init__(         self,         hidden_size=32,         in...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (EdgeTamModel,) if is_torch_available() else ()...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `assert_close`

Occurrences: 16

Context: ...[sorted_indices][0, :3, :3]         torch.testing.assert_close(             scores, torch.tensor([0.7621, 0.4859...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `attention_downsample_rate`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         attention_downsample_rate=2,         num_multimask_outputs=3,         iou_h...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...ncoder does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `attn_implementation`

Occurrences: 7

Context: ...es     def flash_attn_inference_equivalence(self, attn_implementation: str, padding_side: str):         r"""         Te...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `backbone_channel_list`

Occurrences: 6

Context: ...    patch_padding=3,         dim_mul=2.0,         backbone_channel_list=[96, 48, 24, 12],         backbone_feature_sizes=...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `backbone_config`

Occurrences: 1

Context: ... vision_config = EdgeTamVisionConfig(             backbone_config=AutoConfig.from_pretrained(                 "timm...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `backbone_feature_sizes`

Occurrences: 5

Context: ...  backbone_channel_list=[96, 48, 24, 12],         backbone_feature_sizes=[[32, 32], [16, 16], [8, 8]],         fpn_hidden_...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     backend_empty_cache,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...self):         dummy_points = floats_tensor([self.batch_size, 3, 2])         config = self.get_config()       ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...f.model_tester = EdgeTamModelTester(self)         common_properties = ["initializer_range"]         self.config_teste...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=EdgeTamConfig, has_text_modality=False, common_pr...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...n_properties = ["initializer_range"]         self.config_tester = ConfigTester(             self, config_class=Ed...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...n_feed_forward_hidden_size=32,         )      def create_and_check_model(self, config, pixel_values):         model = Edge...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...ids": decoder_input_ids,                         "decoder_attention_mask": dummy_attention_mask,                         "...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `decoder_input_ids`

Occurrences: 8

Context: ...el.config.is_encoder_decoder:                     decoder_input_ids = inputs_dict.get("decoder_input_ids", dummy_inpu...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `dim_mul`

Occurrences: 3

Context: ... patch_stride=4,         patch_padding=3,         dim_mul=2.0,         backbone_channel_list=[96, 48, 24, 1...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `dummy_attention_mask`

Occurrences: 13

Context: ...= dummy_input.to(torch.bfloat16)                  dummy_attention_mask = inputs_dict.get("attention_mask", None)        ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `dummy_input`

Occurrences: 14

Context: ...          model.to(torch_device)                  dummy_input = inputs_dict[model.main_input_name][:1]         ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `dummy_inputs`

Occurrences: 2

Context: ...elf):         config = self.get_config()          dummy_inputs = {             "image_embedding": floats_tensor(...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `dummy_points`

Occurrences: 2

Context: ...     def prepare_config_and_inputs(self):         dummy_points = floats_tensor([self.batch_size, 3, 2])         ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ..."out_indices": (0, 1, 2, 3),                     "embed_dim": self.backbone_channel_list[::-1],              ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `features_only`

Occurrences: 1

Context: ...              "in_chans": 3,                     "features_only": True,                     "out_indices": (0, 1,...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `flash_attn_inference_equivalence`

Occurrences: 1

Context: ...s EdgeTamModel doesn't have hidden states     def flash_attn_inference_equivalence(self, attn_implementation: str, padding_side: str...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `floats_tensor`

Occurrences: 4

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `fpn_hidden_size`

Occurrences: 5

Context: ...ature_sizes=[[32, 32], [16, 16], [8, 8]],         fpn_hidden_size=32,         memory_encoder_hidden_size=32,       ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...ionConfig(             backbone_config=AutoConfig.from_pretrained(                 "timm/repvit_m1.dist_in1k",     ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `get_config`

Occurrences: 8

Context: ...ngs         self.hidden_act = hidden_act      def get_config(self):         return EdgeTamPromptEncoderConfig(...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...=torch.bfloat16`.         """         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...er(             self, config_class=EdgeTamConfig, has_text_modality=False, common_properties=common_properties       ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `hidden_act`

Occurrences: 10

Context: ...annels=8,         num_point_embeddings=4,         hidden_act="gelu",     ):         self.hidden_size = hidden_...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...erTester:     def __init__(         self,         hidden_size=32,         input_image_size=128,         patch_s...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `image_embedding`

Occurrences: 1

Context: ...t_config()          dummy_inputs = {             "image_embedding": floats_tensor([self.batch_size, self.hidden_siz...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `image_embeddings`

Occurrences: 4

Context: ...          input_masks=mask_input,                 image_embeddings=outputs.image_embeddings,                 multima...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...   return EdgeTamPromptEncoderConfig(             image_size=self.input_image_size,             patch_size=sel...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `img_url`

Occurrences: 6

Context: ...compiled dynamic yet")   def prepare_image():     img_url = "https://huggingface.co/datasets/hf-internal-te...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `in_chans`

Occurrences: 1

Context: ...                model_args={                     "in_chans": 3,                     "features_only": True,  ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...amModelTester(self)         common_properties = ["initializer_range"]         self.config_tester = ConfigTester(     ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `input_boxes`

Occurrences: 3

Context: ...   raw_image2 = prepare_groceries_image()         input_boxes = [             [[75, 275, 1725, 850], [425, 600,...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...g_common.py, as SAM's vision encoder does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `input_image_size`

Occurrences: 4

Context: ...__(         self,         hidden_size=32,         input_image_size=128,         patch_size=16,         mask_input_ch...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `input_labels`

Occurrences: 17

Context: ...)         input_points = [[[[500, 375]]]]         input_labels = [[[1]]]          inputs = self.processor(      ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `input_masks`

Occurrences: 2

Context: ....model(                 **inputs,                 input_masks=mask_input,                 image_embeddings=outp...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `input_points`

Occurrences: 17

Context: ...elf):         raw_image = prepare_image()         input_points = [[[[500, 375]]]]         input_labels = [[[1]]]...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ..., as SAM's vision encoder does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `iou_head_depth`

Occurrences: 5

Context: ..._rate=2,         num_multimask_outputs=3,         iou_head_depth=3,         iou_head_hidden_dim=32,     ):        ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `iou_head_hidden_dim`

Occurrences: 5

Context: ...mask_outputs=3,         iou_head_depth=3,         iou_head_hidden_dim=32,     ):         self.hidden_size = hidden_size...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `iou_scores`

Occurrences: 20

Context: ...el_values)         self.parent.assertEqual(result.iou_scores.shape, (self.batch_size, 1, 3))         self.pare...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ..._mask[:, -1:] = 0                 if model.config.is_encoder_decoder:                     decoder_input_ids = inputs_d...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available from transformers.video_util...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...der_hidden_size=32,         batch_size=2,         is_training=False,     ):         self.parent = parent       ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available from transformers.video_utils import load_video  ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...  pass      @unittest.skip("EdgeTAM does not have language_model, vision_tower, multi_modal_projector.")     def t...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `load_video`

Occurrences: 2

Context: ...on_available from transformers.video_utils import load_video  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `logits_fa`

Occurrences: 5

Context: ... outputs.vision_hidden_states[-1]                 logits_fa = outputs_fa.vision_hidden_states[-1]            ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...                  dummy_input = inputs_dict[model.main_input_name][:1]                 if dummy_input.dtype in [tor...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `mask_decoder_config`

Occurrences: 3

Context: ... self.prompt_encoder_tester.get_config()          mask_decoder_config = self.mask_decoder_tester.get_config()          ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `mask_decoder_tester`

Occurrences: 2

Context: ...ester = EdgeTamPromptEncoderTester()         self.mask_decoder_tester = EdgeTamMaskDecoderTester()      def prepare_con...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `mask_downsampler_embed_dim`

Occurrences: 1

Context: ...          image_size=self.image_size,             mask_downsampler_embed_dim=32,             memory_fuser_embed_dim=32,       ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `mask_input`

Occurrences: 3

Context: ... best mask to use as input for new points         mask_input = outputs.pred_masks[:, :, torch.argmax(outputs.i...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `mask_input_channels`

Occurrences: 5

Context: ...ut_image_size=128,         patch_size=16,         mask_input_channels=8,         num_point_embeddings=4,         hidden...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `masks_logits`

Occurrences: 8

Context: ...puts.iou_scores.squeeze()[sorted_indices]         masks_logits = outputs.pred_masks.squeeze()[sorted_indices][0,...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `memory_attention_feed_forward_hidden_size`

Occurrences: 1

Context: ...       memory_attention_num_layers=1,             memory_attention_feed_forward_hidden_size=32,         )      def create_and_check_model(sel...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `memory_attention_hidden_size`

Occurrences: 1

Context: ...k_decoder_config=mask_decoder_config,             memory_attention_hidden_size=self.hidden_size,             memory_encoder_hidd...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `memory_attention_num_layers`

Occurrences: 1

Context: ...           memory_fuser_embed_dim=32,             memory_attention_num_layers=1,             memory_attention_feed_forward_hidd...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `memory_encoder_hidden_size`

Occurrences: 5

Context: ...16], [8, 8]],         fpn_hidden_size=32,         memory_encoder_hidden_size=32,         batch_size=2,         is_training=Fal...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `memory_fuser_embed_dim`

Occurrences: 1

Context: ...       mask_downsampler_embed_dim=32,             memory_fuser_embed_dim=32,             memory_attention_num_layers=1,   ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `mlp_dim`

Occurrences: 5

Context: ...idden_size=32,         hidden_act="relu",         mlp_dim=64,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `model_args`

Occurrences: 1

Context: ...      "timm/repvit_m1.dist_in1k",                 model_args={                     "in_chans": 3,             ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `model_class`

Occurrences: 7

Context: ...ecture does not support attentions")          for model_class in self.all_model_classes:             if (attn_i...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...ce/documentation-images/resolve/main/transformers/model_doc/dog-sam.png"     raw_image = Image.open(requests....

[View in documentation](test_modeling_edgetam.py_docs.md)

### `model_fa`

Occurrences: 7

Context: ...model.save_pretrained(tmpdirname)                 model_fa = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `model_id`

Occurrences: 1

Context: ... ## correct configuration:     ## from_pretrained(model_id, attn_implementation={"text_config": "flash_atten...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "yonigozlan/EdgeTAM-hf"         model = EdgeTam...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `model_tester`

Occurrences: 4

Context: ...mposite = True      def setUp(self):         self.model_tester = EdgeTamModelTester(self)         common_propert...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...geTAM does not have language_model, vision_tower, multi_modal_projector.")     def test_sdpa_can_dispatch_composite_model...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `multimask_output`

Occurrences: 5

Context: ...rad():             outputs = self.model(**inputs, multimask_output=False)         self.assertEqual(outputs.iou_score...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `new_input_labels`

Occurrences: 4

Context: ...ut_points = [[[[500, 375], [1125, 625]]]]         new_input_labels = [[[1, 1]]]         inputs = self.processor(    ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `new_input_points`

Occurrences: 4

Context: ...[:, :, torch.argmax(outputs.iou_scores)]          new_input_points = [[[[500, 375], [1125, 625]]]]         new_input...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `no_grad`

Occurrences: 9

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ... mlp_dim=64,         num_hidden_layers=2,         num_attention_heads=4,         attention_downsample_rate=2,         n...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...f __init__(         self,         parent,         num_channels=3,         image_size=128,         hidden_size=12...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   hidden_act="relu",         mlp_dim=64,         num_hidden_layers=2,         num_attention_heads=4,         attenti...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `num_multimask_outputs`

Occurrences: 5

Context: ...s=4,         attention_downsample_rate=2,         num_multimask_outputs=3,         iou_head_depth=3,         iou_head_hid...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `num_point_embeddings`

Occurrences: 5

Context: ...h_size=16,         mask_input_channels=8,         num_point_embeddings=4,         hidden_act="gelu",     ):         self...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `original_inputs`

Occurrences: 4

Context: ...0, 375]]]]         input_labels = [[[1]]]         original_inputs = self.processor(             images=raw_image, i...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `original_sizes`

Occurrences: 4

Context: ...       input_labels=new_input_labels,             original_sizes=original_inputs["original_sizes"],             re...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `other_inputs`

Occurrences: 9

Context: ...el.config.is_encoder_decoder:                     other_inputs = {                         "decoder_input_ids": ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...      "features_only": True,                     "out_indices": (0, 1, 2, 3),                     "embed_dim": ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `output_attentions`

Occurrences: 3

Context: ...f):         pass      @unittest.skip("Cannot set `output_attentions` for timm models.")     def test_attention_output...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...dummy_input, decoder_input_ids=decoder_input_ids, output_hidden_states=True)                     outputs_fa = model_fa(d...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `outputs_fa`

Occurrences: 6

Context: ...s, output_hidden_states=True)                     outputs_fa = model_fa(dummy_input, decoder_input_ids=decoder...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `padding_side`

Occurrences: 3

Context: ...rence_equivalence(self, attn_implementation: str, padding_side: str):         r"""         Tests the equivalence...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `patch_kernel_size`

Occurrences: 3

Context: ...  image_size=128,         hidden_size=12,         patch_kernel_size=7,         patch_stride=4,         patch_padding=...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `patch_padding`

Occurrences: 3

Context: ...ch_kernel_size=7,         patch_stride=4,         patch_padding=3,         dim_mul=2.0,         backbone_channel_...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...en_size=32,         input_image_size=128,         patch_size=16,         mask_input_channels=8,         num_po...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `patch_stride`

Occurrences: 3

Context: ...den_size=12,         patch_kernel_size=7,         patch_stride=4,         patch_padding=3,         dim_mul=2.0, ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...dgeTamModel,) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": EdgeTamModel, ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `points_per_batch`

Occurrences: 1

Context: ...prepare_image()          _ = generator(raw_image, points_per_batch=64) ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `pred_masks`

Occurrences: 17

Context: ...ze, 1, 3))         self.parent.assertEqual(result.pred_masks.shape[:3], (self.batch_size, 1, 3))      def prep...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...   hidden_act=self.hidden_act,         )      def prepare_config_and_inputs(self):         dummy_points = floats_tensor([self...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...asks.shape[:3], (self.batch_size, 1, 3))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `prepare_dog_img`

Occurrences: 2

Context: ...e).raw).convert("RGB")     return raw_image   def prepare_dog_img():     img_url = "https://huggingface.co/datasets...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `prepare_groceries_image`

Occurrences: 3

Context: ...e).raw).convert("RGB")     return raw_image   def prepare_groceries_image():     img_url = "https://huggingface.co/datasets...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `prepare_image`

Occurrences: 8

Context: ...GETAM model can't be compiled dynamic yet")   def prepare_image():     img_url = "https://huggingface.co/datasets...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `prepare_video`

Occurrences: 1

Context: ...e).raw).convert("RGB")     return raw_image   def prepare_video():     video_url = "https://huggingface.co/datase...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `prompt_encoder_config`

Occurrences: 3

Context: ...den_size=self.fpn_hidden_size,         )          prompt_encoder_config = self.prompt_encoder_tester.get_config()        ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `prompt_encoder_tester`

Occurrences: 2

Context: ...n_size = memory_encoder_hidden_size          self.prompt_encoder_tester = EdgeTamPromptEncoderTester()         self.mask_...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `raw_image`

Occurrences: 14

Context: ...testing/sam2-fixtures/resolve/main/truck.jpg"     raw_image = Image.open(requests.get(img_url, stream=True).r...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `raw_video`

Occurrences: 2

Context: ...sting/sam2-fixtures/resolve/main/bedroom.mp4"     raw_video, _ = load_video(video_url)     return raw_video  ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `requests`

Occurrences: 4

Context: ...import gc import tempfile import unittest  import requests  from transformers import (     EdgeTamConfig,   ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...sting_utils import (     backend_empty_cache,     require_torch,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_edgetam.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...t_points=input_points, input_labels=input_labels, return_tensors="pt"         ).to(torch_device)          with tor...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="Timm model does not...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_fa = model_clas...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (EdgeTamModel,)...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...eddings = False     _is_composite = True      def setUp(self):         self.model_tester = EdgeTamModelTe...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `sorted_indices`

Occurrences: 9

Context: ...ts.pred_masks.shape, (1, 1, 3, 256, 256))         sorted_indices = torch.argsort(outputs.iou_scores.squeeze(), des...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...(torch_device)         self.model.eval()      def tearDown(self):         super().tearDown()         # clean...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...r the PyTorch EDGETAM model."""  import gc import tempfile import unittest  import requests  from transforme...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...et `output_attentions` for timm models.")     def test_attention_outputs(self):         pass      @unittest.skip("Cannot s...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...ence slightly higher than the threshold     # def test_batching_equivalence(self, atol=5e-4, rtol=5e-4):     #     super().te...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_can_be_initialized_on_meta`

Occurrences: 1

Context: ...Model cannot be tested with meta device")     def test_can_be_initialized_on_meta(self):         pass      @unittest.skip("TimmWrap...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_can_init_all_missing_weights`

Occurrences: 1

Context: ...t be fully constructed in _init_weights")     def test_can_init_all_missing_weights(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_can_load_with_meta_device_context_manager`

Occurrences: 1

Context: ...Model cannot be tested with meta device")     def test_can_load_with_meta_device_context_manager(self):         pass      ## Skip flash attention ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_can_set_attention_dynamically_composite_model`

Occurrences: 1

Context: ...not support an attention implementation")     def test_can_set_attention_dynamically_composite_model(self):         pass      @unittest.skip(reason="v...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...n_properties=common_properties         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ansformers.video_utils import load_video  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_dummy_pipeline_generation`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_dummy_pipeline_generation(self):         generator = pipeline("mask-generat...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_eager_matches_fa2_generate`

Occurrences: 1

Context: ...configure vision/timm model to 'eager'.")     def test_eager_matches_fa2_generate(self):         pass      @unittest.skip("Flash at...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 1

Context: ...configure vision/timm model to 'eager'.")     def test_eager_matches_sdpa_generate(self):         pass      @unittest.skip("Flash at...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_eager_matches_sdpa_generate_with_dynamic_cache`

Occurrences: 1

Context: ...configure vision/timm model to 'eager'.")     def test_eager_matches_sdpa_generate_with_dynamic_cache(self):         pass      @unittest.skip("Flash at...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_flash_attn_2_can_dispatch_composite_models`

Occurrences: 1

Context: ...n global attention implementation."     )     def test_flash_attn_2_can_dispatch_composite_models(self):         pass      @unittest.skip("TimmWrap...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_flash_attn_2_fp32_ln`

Occurrences: 1

Context: ...configure vision/timm model to 'eager'.")     def test_flash_attn_2_fp32_ln(self):         pass      @unittest.skip("Flash at...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_flash_attn_2_from_config`

Occurrences: 1

Context: ...configure vision/timm model to 'eager'.")     def test_flash_attn_2_from_config(self):         pass      @unittest.skip("SDPA tes...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_flash_attn_2_inference_equivalence`

Occurrences: 1

Context: ...configure vision/timm model to 'eager'.")     def test_flash_attn_2_inference_equivalence(self):         pass      @unittest.skip("EdgeTAM ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...configure vision/timm model to 'eager'.")     def test_flash_attn_2_inference_equivalence_right_padding(self):         pass      @unittest.skip("SDPA tes...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_generate_compilation_all_outputs`

Occurrences: 1

Context: ...et `output_attentions` for timm models.")     def test_generate_compilation_all_outputs(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...ion_hidden_states from TimmWrapperModel")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_inference_batched_images_batched_boxes`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_batched_images_batched_boxes(self):         raw_image1 = prepare_image()      ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_inference_mask_generation_batched_images_batched_points_multi_points`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_mask_generation_batched_images_batched_points_multi_points(self):         raw_image1 = prepare_image()      ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_inference_mask_generation_batched_images_multi_points`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_mask_generation_batched_images_multi_points(self):         raw_image1 = prepare_image()      ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_inference_mask_generation_from_existing_points_and_mask`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_mask_generation_from_existing_points_and_mask(self):         raw_image = prepare_image()       ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_inference_mask_generation_one_point_multimask`

Occurrences: 1

Context: ...       backend_empty_cache(torch_device)      def test_inference_mask_generation_one_point_multimask(self):         raw_image = prepare_image()       ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_inference_mask_generation_one_point_no_multimask`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_mask_generation_one_point_no_multimask(self):         raw_image = prepare_image()       ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...="Timm model does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ll_outputs(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "yonigozlan/EdgeTAM-h...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...'t get or set embeddings for Timm model")     def test_model_get_set_embeddings(self):         pass      def test_model(self):   ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...Model} if is_torch_available() else {}     )      test_resize_embeddings = False     _is_composite = True      def setUp(s...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...et `output_attentions` for timm models.")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip("Cannot s...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_sdpa_can_compile_dynamic(self):         self.skipTest(reason="EDGETAM mode...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...l, vision_tower, multi_modal_projector.")     def test_sdpa_can_dispatch_composite_models(self):         pass      @unittest.skip("Cannot s...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... Sam2Processor,     pipeline, ) from transformers.testing_utils import (     backend_empty_cache,     require_tor...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...# from_pretrained(model_id, attn_implementation={"text_config": "flash_attention_2", "vision_config": "eager"} ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `torch`

Occurrences: 56

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import AutoConfig, EdgeTam...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `torch_device`

Occurrences: 31

Context: ...end_empty_cache,     require_torch,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `torch_dtype`

Occurrences: 3

Context: ...   This test is only for inference and runs with `torch_dtype=torch.bfloat16`.         """         if not self....

[View in documentation](test_modeling_edgetam.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...t tempfile import unittest  import requests  from transformers import (     EdgeTamConfig,     EdgeTamMaskDecode...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...onConfig,     Sam2Processor,     pipeline, ) from transformers.testing_utils import (     backend_empty_cache,     require_tor...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...require_torch,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `transformers.video_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.video_utils import load_video  from ...test_configuration_com...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `unittest`

Occurrences: 22

Context: ...GETAM model."""  import gc import tempfile import unittest  import requests  from transformers import (     ...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `video_url`

Occurrences: 2

Context: ...)     return raw_image   def prepare_video():     video_url = "https://huggingface.co/datasets/hf-internal-te...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.video_utils import load_video  from ...test_configuration_com...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ..., pixel_values      def get_config(self):         vision_config = EdgeTamVisionConfig(             backbone_confi...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `vision_hidden_states`

Occurrences: 5

Context: ...en_states=True)                  logits = outputs.vision_hidden_states[-1]                 logits_fa = outputs_fa.vision...

[View in documentation](test_modeling_edgetam.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...ttest.skip("EdgeTAM does not have language_model, vision_tower, multi_modal_projector.")     def test_sdpa_can_d...

[View in documentation](test_modeling_edgetam.py_docs.md)

