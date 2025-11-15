# Keywords: test_modeling_sam2.py

**File**: `tests/models/sam2/test_modeling_sam2.py`
**Keywords extracted**: 202

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ...d_video  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_sam2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_sam2.py_docs.md)

### `Image`

Occurrences: 4

Context: ...l   if is_vision_available():     from PIL import Image   class Sam2VisionModelTester:     def __init__( ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_sam2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_sam2.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...tions under the License. """Testing suite for the PyTorch SAM2 model."""  import gc import tempfile import ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `Sam2MaskDecoderTester`

Occurrences: 2

Context: ...ig()          return config, dummy_points   class Sam2MaskDecoderTester:     def __init__(         self,         hidden_s...

[View in documentation](test_modeling_sam2.py_docs.md)

### `Sam2Model`

Occurrences: 10

Context: ...rom torch import nn      from transformers import Sam2Model, Sam2Processor, Sam2VisionModel   if is_vision_av...

[View in documentation](test_modeling_sam2.py_docs.md)

### `Sam2ModelIntegrationTest`

Occurrences: 1

Context: ...deo(video_url)     return raw_video   @slow class Sam2ModelIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `Sam2ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Sam2ModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_sam2.py_docs.md)

### `Sam2ModelTester`

Occurrences: 2

Context: ...   }          return config, dummy_inputs   class Sam2ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `Sam2PromptEncoderTester`

Occurrences: 2

Context: ...SAM model can't be compiled dynamic yet")   class Sam2PromptEncoderTester:     def __init__(         self,         hidden_s...

[View in documentation](test_modeling_sam2.py_docs.md)

### `Sam2VisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Sam2VisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `Sam2VisionModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class Sam2VisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_sam2.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...ss Sam2VisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...                 ):                         raise ValueError("The eager model should not have SDPA attention l...

[View in documentation](test_modeling_sam2.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...port Image   class Sam2VisionModelTester:     def __init__(         self,         parent,         hidden_siz...

[View in documentation](test_modeling_sam2.py_docs.md)

### `all_model_classes`

Occurrences: 10

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (Sam2VisionModel,) if is_torch_available() else...

[View in documentation](test_modeling_sam2.py_docs.md)

### `assert_close`

Occurrences: 16

Context: ...[sorted_indices][0, :3, :3]         torch.testing.assert_close(             scores, torch.tensor([0.9547, 0.4932...

[View in documentation](test_modeling_sam2.py_docs.md)

### `attention_downsample_rate`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         attention_downsample_rate=2,         num_multimask_outputs=3,         iou_h...

[View in documentation](test_modeling_sam2.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...ncoder does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `attn_implementation`

Occurrences: 11

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `backbone_channel_list`

Occurrences: 10

Context: ...2,         blocks_per_stage=[1, 2, 7, 2],         backbone_channel_list=[96, 48, 24, 12],         backbone_feature_sizes=...

[View in documentation](test_modeling_sam2.py_docs.md)

### `backbone_config`

Occurrences: 11

Context: ...pn_hidden_size      def get_config(self):         backbone_config = Sam2HieraDetConfig(             hidden_size=sel...

[View in documentation](test_modeling_sam2.py_docs.md)

### `backbone_feature_sizes`

Occurrences: 10

Context: ...  backbone_channel_list=[96, 48, 24, 12],         backbone_feature_sizes=[[32, 32], [16, 16], [8, 8]],         fpn_hidden_...

[View in documentation](test_modeling_sam2.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     backend_empty_cache,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_sam2.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ... patch_stride=4,         patch_padding=3,         batch_size=2,         blocks_per_stage=[1, 2, 7, 2],        ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `blocks_per_stage`

Occurrences: 15

Context: ...   patch_padding=3,         batch_size=2,         blocks_per_stage=[1, 2, 7, 2],         backbone_channel_list=[96, ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `check_config_arguments_init`

Occurrences: 1

Context: ..._init_without_params()         self.config_tester.check_config_arguments_init()      @unittest.skip(reason="SAM's vision encode...

[View in documentation](test_modeling_sam2.py_docs.md)

### `check_config_can_be_init_without_params`

Occurrences: 1

Context: ...nfig_with_num_labels()         self.config_tester.check_config_can_be_init_without_params()         self.config_tester.check_config_argumen...

[View in documentation](test_modeling_sam2.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class, image_size):   ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `class_name`

Occurrences: 2

Context: ... model_eager.named_modules():                     class_name = submodule.__class__.__name__                   ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...self.model_tester = Sam2ModelTester(self)         common_properties = ["initializer_range"]         self.config_teste...

[View in documentation](test_modeling_sam2.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_sam2.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=Sam2VisionConfig, has_text_modality=False)      d...

[View in documentation](test_modeling_sam2.py_docs.md)

### `config_tester`

Occurrences: 9

Context: ...tester = Sam2VisionModelTester(self)         self.config_tester = ConfigTester(self, config_class=Sam2VisionConfi...

[View in documentation](test_modeling_sam2.py_docs.md)

### `create_and_check_model`

Occurrences: 4

Context: ...g()          return config, pixel_values      def create_and_check_model(self, config, pixel_values):         model = Sam2...

[View in documentation](test_modeling_sam2.py_docs.md)

### `create_and_test_config_from_and_save_pretrained`

Occurrences: 1

Context: ..._config_to_json_file()         self.config_tester.create_and_test_config_from_and_save_pretrained()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_sam2.py_docs.md)

### `create_and_test_config_to_json_file`

Occurrences: 1

Context: ...onfig_to_json_string()         self.config_tester.create_and_test_config_to_json_file()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_sam2.py_docs.md)

### `create_and_test_config_to_json_string`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.create_and_test_config_to_json_string()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_sam2.py_docs.md)

### `create_and_test_config_with_num_labels`

Occurrences: 1

Context: ..._and_save_pretrained()         self.config_tester.create_and_test_config_with_num_labels()         self.config_tester.check_config_can_be_...

[View in documentation](test_modeling_sam2.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...ids": decoder_input_ids,                         "decoder_attention_mask": dummy_attention_mask,                         "...

[View in documentation](test_modeling_sam2.py_docs.md)

### `decoder_input_ids`

Occurrences: 8

Context: ...el.config.is_encoder_decoder:                     decoder_input_ids = inputs_dict.get("decoder_input_ids", dummy_inpu...

[View in documentation](test_modeling_sam2.py_docs.md)

### `dummy_attention_mask`

Occurrences: 13

Context: ...= dummy_input.to(torch.bfloat16)                  dummy_attention_mask = inputs_dict.get("attention_mask", None)        ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `dummy_input`

Occurrences: 14

Context: ...          model.to(torch_device)                  dummy_input = inputs_dict[model.main_input_name][:1]         ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `dummy_inputs`

Occurrences: 2

Context: ...elf):         config = self.get_config()          dummy_inputs = {             "image_embedding": floats_tensor(...

[View in documentation](test_modeling_sam2.py_docs.md)

### `dummy_points`

Occurrences: 2

Context: ...     def prepare_config_and_inputs(self):         dummy_points = floats_tensor([self.batch_size, 3, 2])         ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `embed_dim_per_stage`

Occurrences: 10

Context: ...,         parent,         hidden_size=12,         embed_dim_per_stage=[12, 24, 48, 96],         num_attention_heads_per...

[View in documentation](test_modeling_sam2.py_docs.md)

### `expected_num_attentions`

Occurrences: 8

Context: ...      attentions = outputs.attentions             expected_num_attentions = sum(self.model_tester.blocks_per_stage)        ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = sum(self.model_tester.blocks_per_stage) + 1    ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `flash_attn_inference_equivalence`

Occurrences: 1

Context: ...e as Sam2Model doesn't have hidden states     def flash_attn_inference_equivalence(         self, attn_implementation: str, padding_...

[View in documentation](test_modeling_sam2.py_docs.md)

### `floats_tensor`

Occurrences: 5

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_sam2.py_docs.md)

### `fpn_hidden_size`

Occurrences: 10

Context: ...ature_sizes=[[32, 32], [16, 16], [8, 8]],         fpn_hidden_size=32,         is_training=False,     ):         sel...

[View in documentation](test_modeling_sam2.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...dirname)                 model_sdpa = model_class.from_pretrained(tmpdirname, attn_implementation="sdpa")          ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `get_config`

Occurrences: 10

Context: ...  self.fpn_hidden_size = fpn_hidden_size      def get_config(self):         backbone_config = Sam2HieraDetConf...

[View in documentation](test_modeling_sam2.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_sam2.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_sam2.py_docs.md)

### `has_attentions`

Occurrences: 2

Context: ...rwrite this test.         """         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_sam2.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...ConfigTester(self, config_class=Sam2VisionConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_sam2.py_docs.md)

### `hidden_act`

Occurrences: 10

Context: ...annels=8,         num_point_embeddings=4,         hidden_act="gelu",     ):         self.hidden_size = hidden_...

[View in documentation](test_modeling_sam2.py_docs.md)

### `hidden_size`

Occurrences: 26

Context: ...f __init__(         self,         parent,         hidden_size=12,         embed_dim_per_stage=[12, 24, 48, 96],...

[View in documentation](test_modeling_sam2.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_sam2.py_docs.md)

### `image_embedding`

Occurrences: 1

Context: ...t_config()          dummy_inputs = {             "image_embedding": floats_tensor([self.batch_size, self.hidden_siz...

[View in documentation](test_modeling_sam2.py_docs.md)

### `image_embeddings`

Occurrences: 4

Context: ...          input_masks=mask_input,                 image_embeddings=outputs.image_embeddings,                 multima...

[View in documentation](test_modeling_sam2.py_docs.md)

### `image_size`

Occurrences: 27

Context: ...age=[1, 2, 4, 8],         num_channels=3,         image_size=128,         patch_kernel_size=7,         patch_s...

[View in documentation](test_modeling_sam2.py_docs.md)

### `img_url`

Occurrences: 6

Context: ...compiled dynamic yet")   def prepare_image():     img_url = "https://huggingface.co/datasets/hf-internal-te...

[View in documentation](test_modeling_sam2.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...m2ModelTester(self)         common_properties = ["initializer_range"]         self.config_tester = ConfigTester(     ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `input_boxes`

Occurrences: 3

Context: ...   raw_image2 = prepare_groceries_image()         input_boxes = [             [[75, 275, 1725, 850], [425, 600,...

[View in documentation](test_modeling_sam2.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...g_common.py, as SAM's vision encoder does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_sam2.py_docs.md)

### `input_image_size`

Occurrences: 4

Context: ...__(         self,         hidden_size=32,         input_image_size=128,         patch_size=16,         mask_input_ch...

[View in documentation](test_modeling_sam2.py_docs.md)

### `input_labels`

Occurrences: 17

Context: ...)         input_points = [[[[500, 375]]]]         input_labels = [[[1]]]          inputs = self.processor(      ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `input_masks`

Occurrences: 2

Context: ....model(                 **inputs,                 input_masks=mask_input,                 image_embeddings=outp...

[View in documentation](test_modeling_sam2.py_docs.md)

### `input_points`

Occurrences: 17

Context: ...elf):         raw_image = prepare_image()         input_points = [[[[500, 375]]]]         input_labels = [[[1]]]...

[View in documentation](test_modeling_sam2.py_docs.md)

### `inputs_dict`

Occurrences: 34

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_sam2.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ..., as SAM's vision encoder does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `iou_head_depth`

Occurrences: 5

Context: ..._rate=2,         num_multimask_outputs=3,         iou_head_depth=3,         iou_head_hidden_dim=32,     ):        ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `iou_head_hidden_dim`

Occurrences: 5

Context: ...mask_outputs=3,         iou_head_depth=3,         iou_head_hidden_dim=32,     ):         self.hidden_size = hidden_size...

[View in documentation](test_modeling_sam2.py_docs.md)

### `iou_scores`

Occurrences: 20

Context: ...el_values)         self.parent.assertEqual(result.iou_scores.shape, (self.batch_size, 1, 3))         self.pare...

[View in documentation](test_modeling_sam2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ..._mask[:, -1:] = 0                 if model.config.is_encoder_decoder:                     decoder_input_ids = inputs_d...

[View in documentation](test_modeling_sam2.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available from transformers.video_util...

[View in documentation](test_modeling_sam2.py_docs.md)

### `is_training`

Occurrences: 6

Context: ...16], [8, 8]],         fpn_hidden_size=32,         is_training=False,     ):         self.parent = parent       ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available from transformers.video_utils import load_video  ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, output_size, output_size...

[View in documentation](test_modeling_sam2.py_docs.md)

### `load_video`

Occurrences: 2

Context: ...on_available from transformers.video_utils import load_video  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_sam2.py_docs.md)

### `logits_fa`

Occurrences: 5

Context: ... outputs.vision_hidden_states[-1]                 logits_fa = outputs_fa.vision_hidden_states[-1]            ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...                  dummy_input = inputs_dict[model.main_input_name][:1]                 if dummy_input.dtype in [tor...

[View in documentation](test_modeling_sam2.py_docs.md)

### `mask_decoder`

Occurrences: 2

Context: ...         mask_decoder_sdpa = getattr(model_sdpa, "mask_decoder")                  # `None` as it is the requeste...

[View in documentation](test_modeling_sam2.py_docs.md)

### `mask_decoder_config`

Occurrences: 4

Context: ... self.prompt_encoder_tester.get_config()          mask_decoder_config = self.mask_decoder_tester.get_config()          ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `mask_decoder_sdpa`

Occurrences: 2

Context: ...ttr(model_sdpa, "vision_encoder")                 mask_decoder_sdpa = getattr(model_sdpa, "mask_decoder")            ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `mask_decoder_tester`

Occurrences: 2

Context: ...r_tester = Sam2PromptEncoderTester()         self.mask_decoder_tester = Sam2MaskDecoderTester()      def prepare_config...

[View in documentation](test_modeling_sam2.py_docs.md)

### `mask_downsampler_embed_dim`

Occurrences: 1

Context: ...          image_size=self.image_size,             mask_downsampler_embed_dim=32,             memory_fuser_embed_dim=32,       ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `mask_input`

Occurrences: 3

Context: ... best mask to use as input for new points         mask_input = outputs.pred_masks[:, :, torch.argmax(outputs.i...

[View in documentation](test_modeling_sam2.py_docs.md)

### `mask_input_channels`

Occurrences: 5

Context: ...ut_image_size=128,         patch_size=16,         mask_input_channels=8,         num_point_embeddings=4,         hidden...

[View in documentation](test_modeling_sam2.py_docs.md)

### `masks_logits`

Occurrences: 8

Context: ...puts.iou_scores.squeeze()[sorted_indices]         masks_logits = outputs.pred_masks.squeeze()[sorted_indices][0,...

[View in documentation](test_modeling_sam2.py_docs.md)

### `memory_attention_feed_forward_hidden_size`

Occurrences: 1

Context: ...       memory_attention_num_layers=1,             memory_attention_feed_forward_hidden_size=32,         )      def create_and_check_model(sel...

[View in documentation](test_modeling_sam2.py_docs.md)

### `memory_attention_hidden_size`

Occurrences: 1

Context: ...k_decoder_config=mask_decoder_config,             memory_attention_hidden_size=self.hidden_size,             memory_encoder_hidd...

[View in documentation](test_modeling_sam2.py_docs.md)

### `memory_attention_num_layers`

Occurrences: 1

Context: ...           memory_fuser_embed_dim=32,             memory_attention_num_layers=1,             memory_attention_feed_forward_hidd...

[View in documentation](test_modeling_sam2.py_docs.md)

### `memory_encoder_hidden_size`

Occurrences: 5

Context: ...16], [8, 8]],         fpn_hidden_size=32,         memory_encoder_hidden_size=32,         batch_size=2,         is_training=Fal...

[View in documentation](test_modeling_sam2.py_docs.md)

### `memory_fuser_embed_dim`

Occurrences: 1

Context: ...       mask_downsampler_embed_dim=32,             memory_fuser_embed_dim=32,             memory_attention_num_layers=1,   ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `mlp_dim`

Occurrences: 5

Context: ...idden_size=32,         hidden_act="relu",         mlp_dim=64,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_sam2.py_docs.md)

### `model_class`

Occurrences: 36

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_sam2.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...ce/documentation-images/resolve/main/transformers/model_doc/dog-sam.png"     raw_image = Image.open(requests....

[View in documentation](test_modeling_sam2.py_docs.md)

### `model_eager`

Occurrences: 6

Context: ...._attn_implementation == "sdpa")                  model_eager = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_sam2.py_docs.md)

### `model_fa`

Occurrences: 7

Context: ...model.save_pretrained(tmpdirname)                 model_fa = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "facebook/sam2.1-hiera-tiny"         model = Sa...

[View in documentation](test_modeling_sam2.py_docs.md)

### `model_sdpa`

Occurrences: 5

Context: ...model.save_pretrained(tmpdirname)                 model_sdpa = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_sam2.py_docs.md)

### `model_tester`

Occurrences: 28

Context: ...ortable = True      def setUp(self):         self.model_tester = Sam2VisionModelTester(self)         self.config...

[View in documentation](test_modeling_sam2.py_docs.md)

### `multimask_output`

Occurrences: 5

Context: ...rad():             outputs = self.model(**inputs, multimask_output=False)         self.assertEqual(outputs.iou_score...

[View in documentation](test_modeling_sam2.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...               for name, submodule in model_eager.named_modules():                     class_name = submodule.__c...

[View in documentation](test_modeling_sam2.py_docs.md)

### `new_input_labels`

Occurrences: 4

Context: ...ut_points = [[[[500, 375], [1125, 625]]]]         new_input_labels = [[[1, 1]]]         inputs = self.processor(    ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `new_input_points`

Occurrences: 4

Context: ...[:, :, torch.argmax(outputs.iou_scores)]          new_input_points = [[[[500, 375], [1125, 625]]]]         new_input...

[View in documentation](test_modeling_sam2.py_docs.md)

### `no_grad`

Occurrences: 17

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ... mlp_dim=64,         num_hidden_layers=2,         num_attention_heads=4,         attention_downsample_rate=2,         n...

[View in documentation](test_modeling_sam2.py_docs.md)

### `num_attention_heads_per_stage`

Occurrences: 5

Context: ...    embed_dim_per_stage=[12, 24, 48, 96],         num_attention_heads_per_stage=[1, 2, 4, 8],         num_channels=3,         ima...

[View in documentation](test_modeling_sam2.py_docs.md)

### `num_channels`

Occurrences: 12

Context: ...m_attention_heads_per_stage=[1, 2, 4, 8],         num_channels=3,         image_size=128,         patch_kernel_s...

[View in documentation](test_modeling_sam2.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   hidden_act="relu",         mlp_dim=64,         num_hidden_layers=2,         num_attention_heads=4,         attenti...

[View in documentation](test_modeling_sam2.py_docs.md)

### `num_multimask_outputs`

Occurrences: 5

Context: ...s=4,         attention_downsample_rate=2,         num_multimask_outputs=3,         iou_head_depth=3,         iou_head_hid...

[View in documentation](test_modeling_sam2.py_docs.md)

### `num_point_embeddings`

Occurrences: 5

Context: ...h_size=16,         mask_input_channels=8,         num_point_embeddings=4,         hidden_act="gelu",     ):         self...

[View in documentation](test_modeling_sam2.py_docs.md)

### `num_windows`

Occurrences: 6

Context: ...= config.backbone_config.patch_stride             num_windows = (                 self.model_tester.batch_size ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `original_inputs`

Occurrences: 4

Context: ...0, 375]]]]         input_labels = [[[1]]]         original_inputs = self.processor(             images=raw_image, i...

[View in documentation](test_modeling_sam2.py_docs.md)

### `original_sizes`

Occurrences: 4

Context: ...       input_labels=new_input_labels,             original_sizes=original_inputs["original_sizes"],             re...

[View in documentation](test_modeling_sam2.py_docs.md)

### `other_inputs`

Occurrences: 9

Context: ...el.config.is_encoder_decoder:                     other_inputs = {                         "decoder_input_ids": ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `out_dim`

Occurrences: 6

Context: ...kbone_config.window_size_per_stage[0]             out_dim = config.backbone_config.hidden_size             ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `output_attentions`

Occurrences: 12

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_sam2.py_docs.md)

### `output_channels`

Occurrences: 2

Context: ...tride // (2 * len(self.blocks_per_stage))         output_channels = self.hidden_size * 2 * len(self.blocks_per_stag...

[View in documentation](test_modeling_sam2.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `output_size`

Occurrences: 3

Context: ...             result = model(pixel_values)         output_size = self.image_size // self.patch_stride // (2 * le...

[View in documentation](test_modeling_sam2.py_docs.md)

### `outputs_fa`

Occurrences: 6

Context: ...s, output_hidden_states=True)                     outputs_fa = model_fa(dummy_input, decoder_input_ids=decoder...

[View in documentation](test_modeling_sam2.py_docs.md)

### `padding_side`

Occurrences: 3

Context: ...ivalence(         self, attn_implementation: str, padding_side: str, atol: float = 4e-2, rtol: float = 4e-2     ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `patch_kernel_size`

Occurrences: 10

Context: ...  num_channels=3,         image_size=128,         patch_kernel_size=7,         patch_stride=4,         patch_padding=...

[View in documentation](test_modeling_sam2.py_docs.md)

### `patch_padding`

Occurrences: 10

Context: ...ch_kernel_size=7,         patch_stride=4,         patch_padding=3,         batch_size=2,         blocks_per_stage...

[View in documentation](test_modeling_sam2.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...en_size=32,         input_image_size=128,         patch_size=16,         mask_input_channels=8,         num_po...

[View in documentation](test_modeling_sam2.py_docs.md)

### `patch_stride`

Occurrences: 19

Context: ...ge_size=128,         patch_kernel_size=7,         patch_stride=4,         patch_padding=3,         batch_size=2,...

[View in documentation](test_modeling_sam2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... (Sam2Model,) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": Sam2Model, "ma...

[View in documentation](test_modeling_sam2.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_sam2.py_docs.md)

### `points_per_batch`

Occurrences: 1

Context: ...prepare_image()          _ = generator(raw_image, points_per_batch=64) ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `pred_masks`

Occurrences: 17

Context: ...ze, 1, 3))         self.parent.assertEqual(result.pred_masks.shape[:3], (self.batch_size, 1, 3))      def prep...

[View in documentation](test_modeling_sam2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 8

Context: ...den_size=self.fpn_hidden_size,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_sam2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 9

Context: ... output_size, output_channels)         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_sam2.py_docs.md)

### `prepare_dog_img`

Occurrences: 2

Context: ...e).raw).convert("RGB")     return raw_image   def prepare_dog_img():     img_url = "https://huggingface.co/datasets...

[View in documentation](test_modeling_sam2.py_docs.md)

### `prepare_groceries_image`

Occurrences: 3

Context: ...e).raw).convert("RGB")     return raw_image   def prepare_groceries_image():     img_url = "https://huggingface.co/datasets...

[View in documentation](test_modeling_sam2.py_docs.md)

### `prepare_image`

Occurrences: 8

Context: ..."SAM2 model can't be compiled dynamic yet")   def prepare_image():     img_url = "https://huggingface.co/datasets...

[View in documentation](test_modeling_sam2.py_docs.md)

### `prepare_video`

Occurrences: 1

Context: ...e).raw).convert("RGB")     return raw_image   def prepare_video():     video_url = "https://huggingface.co/datase...

[View in documentation](test_modeling_sam2.py_docs.md)

### `prompt_encoder_config`

Occurrences: 3

Context: ...den_size=self.fpn_hidden_size,         )          prompt_encoder_config = self.prompt_encoder_tester.get_config()        ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `prompt_encoder_tester`

Occurrences: 2

Context: ...n_size = memory_encoder_hidden_size          self.prompt_encoder_tester = Sam2PromptEncoderTester()         self.mask_dec...

[View in documentation](test_modeling_sam2.py_docs.md)

### `raw_image`

Occurrences: 14

Context: ...testing/sam2-fixtures/resolve/main/truck.jpg"     raw_image = Image.open(requests.get(img_url, stream=True).r...

[View in documentation](test_modeling_sam2.py_docs.md)

### `raw_video`

Occurrences: 2

Context: ...sting/sam2-fixtures/resolve/main/bedroom.mp4"     raw_video, _ = load_video(video_url)     return raw_video  ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `requests`

Occurrences: 4

Context: ...import gc import tempfile import unittest  import requests  from transformers import (     Sam2Config,     S...

[View in documentation](test_modeling_sam2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...sting_utils import (     backend_empty_cache,     require_torch,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_sam2.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_sam2.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...t_points=input_points, input_labels=input_labels, return_tensors="pt"         ).to(torch_device)          with tor...

[View in documentation](test_modeling_sam2.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="SAM's vision encode...

[View in documentation](test_modeling_sam2.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_sdpa = model_cl...

[View in documentation](test_modeling_sam2.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (Sam2VisionMode...

[View in documentation](test_modeling_sam2.py_docs.md)

### `setUp`

Occurrences: 4

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = Sam2VisionMode...

[View in documentation](test_modeling_sam2.py_docs.md)

### `sorted_indices`

Occurrences: 9

Context: ...ts.pred_masks.shape, (1, 1, 3, 256, 256))         sorted_indices = torch.argsort(outputs.iou_scores.squeeze(), des...

[View in documentation](test_modeling_sam2.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...(torch_device)         self.model.eval()      def tearDown(self):         super().tearDown()         # clean...

[View in documentation](test_modeling_sam2.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ... for the PyTorch SAM2 model."""  import gc import tempfile import unittest  import requests  from transforme...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ...as attention shape depends on window_size     def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_batching_equivalence`

Occurrences: 4

Context: ...ffence slightly higher than the threshold     def test_batching_equivalence(self, atol=5e-4, rtol=5e-4):         super().test...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...m2VisionConfig, has_text_modality=False)      def test_config(self):         self.config_tester.create_and_test...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ansformers.video_utils import load_video  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_dummy_pipeline_generation`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_dummy_pipeline_generation(self):         generator = pipeline("mask-generat...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_hidden_states_output`

Occurrences: 2

Context: ...as attention shape depends on window_size     def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_inference_batched_images_batched_boxes`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_batched_images_batched_boxes(self):         raw_image1 = prepare_image()      ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_inference_mask_generation_batched_images_batched_points_multi_points`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_mask_generation_batched_images_batched_points_multi_points(self):         raw_image1 = prepare_image()      ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_inference_mask_generation_batched_images_multi_points`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_mask_generation_batched_images_multi_points(self):         raw_image1 = prepare_image()      ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_inference_mask_generation_from_existing_points_and_mask`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_mask_generation_from_existing_points_and_mask(self):         raw_image = prepare_image()       ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_inference_mask_generation_one_point_multimask`

Occurrences: 1

Context: ...       backend_empty_cache(torch_device)      def test_inference_mask_generation_one_point_multimask(self):         raw_image = prepare_image()       ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_inference_mask_generation_one_point_no_multimask`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_mask_generation_one_point_no_multimask(self):         raw_image = prepare_image()       ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 2

Context: ...sion encoder does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...tes_output(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "facebook/sam2.1-hier...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_modeling_common`

Occurrences: 3

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...on="Sam2Model does not support training")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="H...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 2

Context: ...tching_equivalence(atol=atol, rtol=rtol)      def test_sdpa_can_compile_dynamic(self):         self.skipTest(reason="SAM model ca...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...de as Sam2Model has different sub-modules     def test_sdpa_can_dispatch_composite_models(self):         """         Tests if composite mod...

[View in documentation](test_modeling_sam2.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_sam2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...m2VisionConfig,     pipeline, ) from transformers.testing_utils import (     backend_empty_cache,     require_tor...

[View in documentation](test_modeling_sam2.py_docs.md)

### `torch`

Occurrences: 65

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_sam2.py_docs.md)

### `torch_device`

Occurrences: 41

Context: ...end_empty_cache,     require_torch,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_sam2.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...t tempfile import unittest  import requests  from transformers import (     Sam2Config,     Sam2HieraDetConfig, ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...onfig,     Sam2VisionConfig,     pipeline, ) from transformers.testing_utils import (     backend_empty_cache,     require_tor...

[View in documentation](test_modeling_sam2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...require_torch,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_sam2.py_docs.md)

### `transformers.video_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.video_utils import load_video  from ...test_configuration_com...

[View in documentation](test_modeling_sam2.py_docs.md)

### `unittest`

Occurrences: 8

Context: ... SAM2 model."""  import gc import tempfile import unittest  import requests  from transformers import (     ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `video_url`

Occurrences: 2

Context: ...)     return raw_image   def prepare_video():     video_url = "https://huggingface.co/datasets/hf-internal-te...

[View in documentation](test_modeling_sam2.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.video_utils import load_video  from ...test_configuration_com...

[View in documentation](test_modeling_sam2.py_docs.md)

### `vision_attentions`

Occurrences: 3

Context: ...t, model_class))             attentions = outputs.vision_attentions             expected_num_attentions = sum(self.mo...

[View in documentation](test_modeling_sam2.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ...stage=self.embed_dim_per_stage,         )         vision_config = Sam2VisionConfig(             backbone_config=b...

[View in documentation](test_modeling_sam2.py_docs.md)

### `vision_encoder`

Occurrences: 2

Context: ...       vision_encoder_sdpa = getattr(model_sdpa, "vision_encoder")                 mask_decoder_sdpa = getattr(mod...

[View in documentation](test_modeling_sam2.py_docs.md)

### `vision_encoder_sdpa`

Occurrences: 2

Context: ...del_sdpa.eval().to(torch_device)                  vision_encoder_sdpa = getattr(model_sdpa, "vision_encoder")          ...

[View in documentation](test_modeling_sam2.py_docs.md)

### `vision_hidden_states`

Occurrences: 4

Context: ...en_states=True)                  logits = outputs.vision_hidden_states[-1]                 logits_fa = outputs_fa.vision...

[View in documentation](test_modeling_sam2.py_docs.md)

### `window_size`

Occurrences: 15

Context: ...)      # Overriding as attention shape depends on window_size     def test_attention_outputs(self):         con...

[View in documentation](test_modeling_sam2.py_docs.md)

### `window_size_per_stage`

Occurrences: 2

Context: ...             window_size = config.backbone_config.window_size_per_stage[0]             out_dim = config.backbone_config.h...

[View in documentation](test_modeling_sam2.py_docs.md)

