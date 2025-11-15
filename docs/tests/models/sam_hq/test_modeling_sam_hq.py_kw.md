# Keywords: test_modeling_sam_hq.py

**File**: `tests/models/sam_hq/test_modeling_sam_hq.py`
**Keywords extracted**: 211

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `Expectations`

Occurrences: 4

Context: ...ipeline, ) from transformers.testing_utils import Expectations, cleanup, require_torch, slow, torch_device from ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `Image`

Occurrences: 3

Context: ...r   if is_vision_available():     from PIL import Image   class SamHQVisionModelTester:     def __init__(...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...tions under the License. """Testing suite for the PyTorch SAM-HQ model."""  import tempfile import unittest...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `SamHQMaskDecoderTester`

Occurrences: 2

Context: ...ig()          return config, dummy_points   class SamHQMaskDecoderTester:     def __init__(         self,         hidden_s...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `SamHQModel`

Occurrences: 27

Context: ...rom torch import nn      from transformers import SamHQModel, SamHQProcessor   if is_vision_available():     f...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `SamHQModelIntegrationTest`

Occurrences: 1

Context: ...convert("RGB")     return raw_image   @slow class SamHQModelIntegrationTest(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `SamHQModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SamHQModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `SamHQModelTester`

Occurrences: 2

Context: ...    }         return config, dummy_inputs   class SamHQModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `SamHQPromptEncoderTester`

Occurrences: 2

Context: ...SAM model can't be compiled dynamic yet")   class SamHQPromptEncoderTester:     def __init__(         self,         hidden_s...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `SamHQVisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SamHQVisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `SamHQVisionModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class SamHQVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `SamVisionModel`

Occurrences: 3

Context: ...shape),             )      @unittest.skip(reason="SamVisionModel does not support training")     def test_training...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `SdpaAttention`

Occurrences: 2

Context: ...module.__class__.__name__                     if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_na...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `SdpaSelfAttention`

Occurrences: 2

Context: ...             if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_name:                         has_sdpa ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...s SamHQVisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...nd attn_impl == "sdpa":                     raise ValueError("The SDPA model should have SDPA attention layers...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...ort Image   class SamHQVisionModelTester:     def __init__(         self,         parent,         hidden_siz...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `all_model_classes`

Occurrences: 8

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (SamHQVisionModel,) if is_torch_available() els...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `assert_close`

Occurrences: 7

Context: ...ctation()).to(torch_device)         torch.testing.assert_close(masks, EXPECTED_MASKS, atol=2e-3, rtol=2e-3)     ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `attention_downsample_rate`

Occurrences: 5

Context: ...layers=12,         num_attention_heads=4,         attention_downsample_rate=2,         num_multimask_outputs=3,         iou_h...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ...ayer_norm_eps=1e-06,         dropout=0.0,         attention_dropout=0.0,         initializer_range=0.02,         init...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...ncoder does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `attn_impl`

Occurrences: 4

Context: ...oot model determines SDPA support                 attn_impl = "sdpa" if model._supports_sdpa else "eager"    ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `attn_implementation`

Occurrences: 4

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `batch_size`

Occurrences: 19

Context: ...  num_pos_feats=16,         mlp_dim=None,         batch_size=2,     ):         self.parent = parent         se...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `check_pt_tf_outputs`

Occurrences: 2

Context: ...hidden_states_output(self):         pass      def check_pt_tf_outputs(self, tf_outputs, pt_outputs, model_class, tol=5e...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `class_name`

Occurrences: 6

Context: ...n model_sdpa.named_modules():                     class_name = submodule.__class__.__name__                   ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...elf.model_tester = SamHQModelTester(self)         common_properties = ["initializer_range"]         self.config_teste...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `config_and_inputs`

Occurrences: 16

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...)         self.config_tester = ConfigTester(self, config_class=SamHQVisionConfig, has_text_modality=False)      ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...ester = SamHQVisionModelTester(self)         self.config_tester = ConfigTester(self, config_class=SamHQVisionConf...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `create_and_check_get_image_and_intermediate_embeddings`

Occurrences: 2

Context: ...].shape, (self.output_channels, 12, 12))      def create_and_check_get_image_and_intermediate_embeddings(self, config, pixel_values):         model = SamH...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `create_and_check_get_image_features`

Occurrences: 2

Context: ...asks.shape[:3], (self.batch_size, 1, 3))      def create_and_check_get_image_features(self, config, pixel_values):         model = SamH...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `create_and_check_get_image_hidden_states`

Occurrences: 2

Context: ...f.batch_size, 12, 12, self.hidden_size))      def create_and_check_get_image_hidden_states(self, config, pixel_values):         model = SamH...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `create_and_check_get_image_intermediate_embeddings`

Occurrences: 2

Context: ...0][0].shape, (12, 12, self.hidden_size))      def create_and_check_get_image_intermediate_embeddings(self, config, pixel_values):         model = SamH...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ...g()          return config, pixel_values      def create_and_check_model(self, config, pixel_values):         model = SamH...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `dummy_inputs`

Occurrences: 2

Context: ...elf):         config = self.get_config()          dummy_inputs = {             "image_embedding": floats_tensor(...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `dummy_points`

Occurrences: 2

Context: ...     def prepare_config_and_inputs(self):         dummy_points = floats_tensor([self.batch_size, 3, 2])         ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `expected_attention_shape`

Occurrences: 2

Context: ...mmon()         config.return_dict = True          expected_attention_shape = (             self.model_tester.batch_size * se...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `expected_hidden_states_shape`

Occurrences: 4

Context: ...fter computing the convolutional features         expected_hidden_states_shape = (self.batch_size, 12, 12, 36)         self.pare...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `expected_mask_decoder_attention_shape`

Occurrences: 2

Context: ...          196,             196,         )         expected_mask_decoder_attention_shape = (self.model_tester.batch_size, 1, 144, 32)     ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `expected_vision_attention_shape`

Occurrences: 2

Context: ...mmon()         config.return_dict = True          expected_vision_attention_shape = (             self.model_tester.batch_size * se...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `floats_tensor`

Occurrences: 5

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `from_pretrained`

Occurrences: 29

Context: ...unity/sam-hq-vit-base"         model = SamHQModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...occupied by PyTorch         cleanup(torch_device, gc_collect=True)      def test_inference_mask_generation_no_...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `get_config`

Occurrences: 10

Context: ...       self.seq_length = num_patches + 1      def get_config(self):         return SamHQVisionConfig(         ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `get_expectation`

Occurrences: 3

Context: ...       EXPECTED_MASKS = torch.tensor(expectations.get_expectation()).to(torch_device)         torch.testing.assert_...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `get_image_embeddings`

Occurrences: 3

Context: ...h.no_grad():             image_embeddings = model.get_image_embeddings(pixel_values)         self.parent.assertEqual(ima...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `global_attn_indexes`

Occurrences: 10

Context: ..._zero_init=False,         window_size=14,         global_attn_indexes=[2, 5, 8, 11],         num_pos_feats=16,         ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...rwrite this test.         """         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `has_sdpa`

Occurrences: 3

Context: ... Verify SDPA/eager layer presence                 has_sdpa = False                 for name, submodule in mo...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...onfigTester(self, config_class=SamHQVisionConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `hidden_act`

Occurrences: 16

Context: ...     image_size=24,         patch_size=2,         hidden_act="gelu",         layer_norm_eps=1e-06,         dro...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `hidden_size`

Occurrences: 23

Context: ...f __init__(         self,         parent,         hidden_size=36,         intermediate_size=72,         project...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...2, 36)         self.parent.assertEqual(len(result.hidden_states), self.num_hidden_layers + 1)         self.parent...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `image_embedding`

Occurrences: 1

Context: ...t_config()          dummy_inputs = {             "image_embedding": floats_tensor([self.batch_size, self.hidden_siz...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `image_embeddings`

Occurrences: 5

Context: ....eval()         with torch.no_grad():             image_embeddings = model.get_image_embeddings(pixel_values)       ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `image_size`

Occurrences: 18

Context: ...ttention_heads=4,         num_channels=3,         image_size=24,         patch_size=2,         hidden_act="gel...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...           input_labels=input_labels,             images_kwargs={"point_pad_value": -10},             return_tens...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `img_url`

Occurrences: 4

Context: ...DPA attention layers")   def prepare_image():     img_url = "https://huggingface.co/ybelkada/segment-anythi...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `initializer_factor`

Occurrences: 10

Context: ...pout=0.0,         initializer_range=0.02,         initializer_factor=1.0,         qkv_bias=True,         mlp_ratio=4.0...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `initializer_range`

Occurrences: 11

Context: ...opout=0.0,         attention_dropout=0.0,         initializer_range=0.02,         initializer_factor=1.0,         qkv...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `input_boxes`

Occurrences: 14

Context: ...al()          raw_image = prepare_image()         input_boxes = [[[650, 900, 1000, 1250]]]         input_points...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...g_common.py, as SAM's vision encoder does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `input_image_size`

Occurrences: 4

Context: ...__(         self,         hidden_size=32,         input_image_size=24,         patch_size=2,         mask_input_chan...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `input_labels`

Occurrences: 10

Context: ...           input_points=input_points,             input_labels=labels,             return_tensors="pt",         ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `input_points`

Occurrences: 35

Context: ... input_boxes = [[[650, 900, 1000, 1250]]]         input_points = [[[820, 1080]]]          inputs = processor(   ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `inputs_dict`

Occurrences: 17

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ..., as SAM's vision encoder does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `intermediate_embeddings`

Occurrences: 6

Context: ...th torch.no_grad():             image_embeddings, intermediate_embeddings = model.get_image_embeddings(pixel_values)       ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ...,         parent,         hidden_size=36,         intermediate_size=72,         projection_dim=62,         output_cha...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `iou_head_depth`

Occurrences: 5

Context: ..._rate=2,         num_multimask_outputs=3,         iou_head_depth=3,         iou_head_hidden_dim=32,         layer_...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `iou_head_hidden_dim`

Occurrences: 5

Context: ...mask_outputs=3,         iou_head_depth=3,         iou_head_hidden_dim=32,         layer_norm_eps=1e-6,         vit_dim=...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `iou_scores`

Occurrences: 21

Context: ...put=True)          self.parent.assertEqual(result.iou_scores.shape, (self.batch_size, 1, 3))         self.pare...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...tests/test_pipeline_mixin.py` not working     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.output_channels, ou...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `layer_norm_eps`

Occurrences: 11

Context: ... patch_size=2,         hidden_act="gelu",         layer_norm_eps=1e-06,         dropout=0.0,         attention_dro...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `mask_decoder`

Occurrences: 2

Context: ..._impl)                 self.assertTrue(model_sdpa.mask_decoder.config._attn_implementation == attn_impl)        ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `mask_decoder_attentions`

Occurrences: 7

Context: ...self.model_tester.num_hidden_layers)              mask_decoder_attentions = outputs.mask_decoder_attentions             sel...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `mask_decoder_config`

Occurrences: 3

Context: ... self.prompt_encoder_tester.get_config()          mask_decoder_config = self.mask_decoder_tester.get_config()          ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `mask_decoder_tester`

Occurrences: 4

Context: ..._tester = SamHQPromptEncoderTester()         self.mask_decoder_tester = SamHQMaskDecoderTester()      def prepare_confi...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `mask_input_channels`

Occurrences: 5

Context: ...nput_image_size=24,         patch_size=2,         mask_input_channels=4,         num_point_embeddings=4,         hidden...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `mlp_dim`

Occurrences: 15

Context: ...=[2, 5, 8, 11],         num_pos_feats=16,         mlp_dim=None,         batch_size=2,     ):         self.p...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `mlp_ratio`

Occurrences: 10

Context: ...alizer_factor=1.0,         qkv_bias=True,         mlp_ratio=4.0,         use_abs_pos=True,         use_rel_po...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `model_class`

Occurrences: 20

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...ce/documentation-images/resolve/main/transformers/model_doc/dog-sam.png"     raw_image = Image.open(requests....

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `model_eager`

Occurrences: 7

Context: ...del_sdpa.eval().to(torch_device)                  model_eager = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "syscv-community/sam-hq-vit-base"         model...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `model_sdpa`

Occurrences: 7

Context: ...model.save_pretrained(tmpdirname)                 model_sdpa = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `model_tester`

Occurrences: 30

Context: ...ortable = True      def setUp(self):         self.model_tester = SamHQVisionModelTester(self)         self.confi...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `multimask_output`

Occurrences: 2

Context: ...th torch.no_grad():             # Explicitly pass multimask_output=True             result = model(pixel_values, mul...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...                for name, submodule in model_sdpa.named_modules():                     class_name = submodule.__c...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `no_grad`

Occurrences: 25

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `num_attention_heads`

Occurrences: 17

Context: ...channels=32,         num_hidden_layers=2,         num_attention_heads=4,         num_channels=3,         image_size=24,...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `num_channels`

Occurrences: 12

Context: ..._layers=2,         num_attention_heads=4,         num_channels=3,         image_size=24,         patch_size=2,  ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `num_hidden_layers`

Occurrences: 23

Context: ...ction_dim=62,         output_channels=32,         num_hidden_layers=2,         num_attention_heads=4,         num_cha...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `num_multimask_outputs`

Occurrences: 5

Context: ...s=4,         attention_downsample_rate=2,         num_multimask_outputs=3,         iou_head_depth=3,         iou_head_hid...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `num_point_embeddings`

Occurrences: 5

Context: ...ch_size=2,         mask_input_channels=4,         num_point_embeddings=4,         hidden_act="gelu",     ):         self...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `num_pos_feats`

Occurrences: 10

Context: ...       global_attn_indexes=[2, 5, 8, 11],         num_pos_feats=16,         mlp_dim=None,         batch_size=2,  ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `output_attentions`

Occurrences: 9

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `output_channels`

Occurrences: 13

Context: ...diate_size=72,         projection_dim=62,         output_channels=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `output_size`

Occurrences: 3

Context: ...             result = model(pixel_values)         output_size = self.image_size // self.patch_size         self...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `patch_size`

Occurrences: 18

Context: ...   num_channels=3,         image_size=24,         patch_size=2,         hidden_act="gelu",         layer_norm_...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...(SamHQModel,) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": SamHQModel, "m...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `point_pad_value`

Occurrences: 1

Context: ..._labels=input_labels,             images_kwargs={"point_pad_value": -10},             return_tensors="pt",         ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `points_per_batch`

Occurrences: 1

Context: ...prepare_image()          _ = generator(raw_image, points_per_batch=64) ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `pred_masks`

Occurrences: 4

Context: ...ze, 1, 3))         self.parent.assertEqual(result.pred_masks.shape[:3], (self.batch_size, 1, 3))      def crea...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 12

Context: ...         mlp_dim=self.mlp_dim,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ...els, output_size, output_size)         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `prepare_dog_img`

Occurrences: 2

Context: ...e).raw).convert("RGB")     return raw_image   def prepare_dog_img():     img_url = "https://huggingface.co/datasets...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `prepare_image`

Occurrences: 15

Context: ...del should not have SDPA attention layers")   def prepare_image():     img_url = "https://huggingface.co/ybelkada...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True      def setUp(self):...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `projection_dim`

Occurrences: 10

Context: ...en_size=36,         intermediate_size=72,         projection_dim=62,         output_channels=32,         num_hidde...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `prompt_encoder_config`

Occurrences: 3

Context: ...         mlp_dim=self.mlp_dim,         )          prompt_encoder_config = self.prompt_encoder_tester.get_config()        ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `prompt_encoder_tester`

Occurrences: 2

Context: ...  self.seq_length = num_patches + 1          self.prompt_encoder_tester = SamHQPromptEncoderTester()         self.mask_de...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `pt_outputs`

Occurrences: 2

Context: ...ss      def check_pt_tf_outputs(self, tf_outputs, pt_outputs, model_class, tol=5e-5, name="outputs", attribute...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...odel."""  import tempfile import unittest  import pytest import requests  from transformers import (     S...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `qkv_bias`

Occurrences: 10

Context: ...nge=0.02,         initializer_factor=1.0,         qkv_bias=True,         mlp_ratio=4.0,         use_abs_pos=...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `raw_dog_image`

Occurrences: 3

Context: ...al()          raw_image = prepare_image()         raw_dog_image = prepare_dog_img()          input_points = [[[82...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `raw_image`

Occurrences: 34

Context: ...segment-anything/resolve/main/assets/car.png"     raw_image = Image.open(requests.get(img_url, stream=True).r...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `rel_pos_zero_init`

Occurrences: 10

Context: ...e_abs_pos=True,         use_rel_pos=True,         rel_pos_zero_init=False,         window_size=14,         global_att...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `requests`

Occurrences: 3

Context: ...rt tempfile import unittest  import pytest import requests  from transformers import (     SamHQConfig,     ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...rmers.testing_utils import Expectations, cleanup, require_torch, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          expected_attention_shape = (     ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `return_tensors`

Occurrences: 14

Context: ...ge()         inputs = processor(images=raw_image, return_tensors="pt").to(torch_device)          with torch.no_gra...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `run_batch_test`

Occurrences: 1

Context: ...safetensors = False      # TODO: Fix me @Arthur: `run_batch_test` in `tests/test_pipeline_mixin.py` not working   ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="SAM's vision encode...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_sdpa = model_cl...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `scores_batched`

Occurrences: 2

Context: ...():             outputs = model(**inputs)         scores_batched = outputs.iou_scores.squeeze()          input_poi...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `scores_single`

Occurrences: 2

Context: ...():             outputs = model(**inputs)         scores_single = outputs.iou_scores.squeeze()         self.asser...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def get_config(self):     ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = SamHQVisionMod...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...QModelIntegrationTest(unittest.TestCase):     def tearDown(self):         super().tearDown()         # clean...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ng suite for the PyTorch SAM-HQ model."""  import tempfile import unittest  import pytest import requests  f...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...HQVisionConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_cpu_offload = False     test_disk_offload_bin = False     tes...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...beddings = False     test_cpu_offload = False     test_disk_offload_bin = False     test_disk_offload_safetensors = False...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...oad = False     test_disk_offload_bin = False     test_disk_offload_safetensors = False      # TODO: Fix me @Arthur: `run_batch_t...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_dummy_pipeline_generation`

Occurrences: 1

Context: ...res, EXPECTED_IOU, atol=1e-4, rtol=1e-4)      def test_dummy_pipeline_generation(self):         generator = pipeline("mask-generat...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_get_image_and_intermediate_embeddings`

Occurrences: 1

Context: ...k_get_image_features(*config_and_inputs)      def test_get_image_and_intermediate_embeddings(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_get_image_features`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_get_image_features(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_get_image_intermediate_embeddings`

Occurrences: 1

Context: ...ermediate_embeddings(*config_and_inputs)      def test_get_image_intermediate_embeddings(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_hidden_states_output`

Occurrences: 2

Context: ... tested in create_and_check_model tests")     def test_hidden_states_output(self):         pass      @pytest.mark.torch_compi...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_image_hidden_states`

Occurrences: 1

Context: ...ermediate_embeddings(*config_and_inputs)      def test_image_hidden_states(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_inference_mask_generation_batched_image_one_point`

Occurrences: 1

Context: ...s[-1], torch.tensor(0.6265), atol=1e-4))      def test_inference_mask_generation_batched_image_one_point(self):         model = SamHQModel.from_pretrained...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_inference_mask_generation_batched_points_batched_images`

Occurrences: 1

Context: ..._device), atol=3e-2, rtol=3e-2         )      def test_inference_mask_generation_batched_points_batched_images(self):         model = SamHQModel.from_pretrained...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_inference_mask_generation_no_point`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_inference_mask_generation_no_point(self):         model = SamHQModel.from_pretrained...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_inference_mask_generation_one_box`

Occurrences: 1

Context: ...][-1], torch.tensor(0.4482), atol=1e-4))      def test_inference_mask_generation_one_box(self):         model = SamHQModel.from_pretrained...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_inference_mask_generation_one_point_one_bb`

Occurrences: 1

Context: ...s, EXPECTED_MASKS, atol=2e-3, rtol=2e-3)      def test_inference_mask_generation_one_point_one_bb(self):         model = SamHQModel.from_pretrained...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_inference_mask_generation_one_point_one_bb_zero`

Occurrences: 1

Context: ...s, EXPECTED_MASKS, atol=9e-3, rtol=9e-3)      def test_inference_mask_generation_one_point_one_bb_zero(self):         model = SamHQModel.from_pretrained...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_inference_mask_generation_three_boxes_point_batch`

Occurrences: 1

Context: ...7932]]]), atol=1e-3, rtol=1e-3         )      def test_inference_mask_generation_three_boxes_point_batch(self):         model = SamHQModel.from_pretrained...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_inference_mask_generation_two_points_batched`

Occurrences: 1

Context: ...s[-1], torch.tensor(0.8859), atol=1e-3))      def test_inference_mask_generation_two_points_batched(self):         model = SamHQModel.from_pretrained...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_inference_mask_generation_two_points_point_batch`

Occurrences: 1

Context: ...atched[1, :], scores_single, atol=1e-4))      def test_inference_mask_generation_two_points_point_batch(self):         model = SamHQModel.from_pretrained...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_inference_mask_generation_two_points_with_labels`

Occurrences: 1

Context: ...s[-1], torch.tensor(0.9137), atol=1e-3))      def test_inference_mask_generation_two_points_with_labels(self):         model = SamHQModel.from_pretrained...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_inference_mask_generation_two_points_without_labels`

Occurrences: 1

Context: ...s[-1], torch.tensor(0.8859), atol=1e-3))      def test_inference_mask_generation_two_points_without_labels(self):         model = SamHQModel.from_pretrained...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_inference_mask_generation_with_labels`

Occurrences: 1

Context: ...s[-1], torch.tensor(0.8680), atol=1e-3))      def test_inference_mask_generation_with_labels(self):         model = SamHQModel.from_pretrained...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_inference_mask_generation_without_labels`

Occurrences: 1

Context: ...s[-1], torch.tensor(0.9137), atol=1e-4))      def test_inference_mask_generation_without_labels(self):         model = SamHQModel.from_pretrained...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_inputs_embeds`

Occurrences: 2

Context: ...sion encoder does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...e=name, attributes=attributes)      @slow     def test_model_from_pretrained(self):         model_name = "syscv-community/sam-...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_modeling_common`

Occurrences: 3

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 2

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...amVisionModel does not support training")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="H...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 2

Context: ...pass      @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         self.skipTest(reason="SAM model ca...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...mHQModel can't be compiled dynamic yet")      def test_sdpa_can_dispatch_composite_models(self):         """         Tests if composite mod...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...mpile not yet supported in SamHQ models")     def test_sdpa_can_dispatch_on_flash(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_training`

Occurrences: 2

Context: ...amVisionModel does not support training")     def test_training(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 2

Context: ...amVisionModel does not support training")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...mHQVisionModel,     pipeline, ) from transformers.testing_utils import Expectations, cleanup, require_torch, slow...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `tf_outputs`

Occurrences: 2

Context: ...:         pass      def check_pt_tf_outputs(self, tf_outputs, pt_outputs, model_class, tol=5e-5, name="outputs...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `torch`

Occurrences: 62

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `torch_compile_test`

Occurrences: 2

Context: ...ates_output(self):         pass      @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `torch_device`

Occurrences: 47

Context: ...mport Expectations, cleanup, require_torch, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...ort unittest  import pytest import requests  from transformers import (     SamHQConfig,     SamHQMaskDecoderCon...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...onfig,     SamHQVisionModel,     pipeline, ) from transformers.testing_utils import Expectations, cleanup, require_torch, slow...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ..., cleanup, require_torch, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `unittest`

Occurrences: 19

Context: ... PyTorch SAM-HQ model."""  import tempfile import unittest  import pytest import requests  from transformers...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `use_abs_pos`

Occurrences: 10

Context: ...    qkv_bias=True,         mlp_ratio=4.0,         use_abs_pos=True,         use_rel_pos=True,         rel_pos_z...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `use_rel_pos`

Occurrences: 10

Context: ... mlp_ratio=4.0,         use_abs_pos=True,         use_rel_pos=True,         rel_pos_zero_init=False,         wi...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `vision_attentions`

Occurrences: 7

Context: ...for_class(inputs_dict, model_class))              vision_attentions = outputs.vision_attentions             self.asse...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ..., pixel_values      def get_config(self):         vision_config = SamHQVisionConfig(             image_size=self....

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `vision_encoder`

Occurrences: 4

Context: ... with torch.no_grad():             result = model.vision_encoder(                 pixel_values,                 ou...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `vit_dim`

Occurrences: 5

Context: ...dden_dim=32,         layer_norm_eps=1e-6,         vit_dim=36,     ):         self.hidden_size = hidden_size...

[View in documentation](test_modeling_sam_hq.py_docs.md)

### `window_size`

Occurrences: 10

Context: ...os=True,         rel_pos_zero_init=False,         window_size=14,         global_attn_indexes=[2, 5, 8, 11],   ...

[View in documentation](test_modeling_sam_hq.py_docs.md)

