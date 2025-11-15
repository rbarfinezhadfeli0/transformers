# Keywords: test_modeling_rt_detr_v2.py

**File**: `tests/models/rt_detr_v2/test_modeling_rt_detr_v2.py`
**Keywords extracted**: 187

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding = utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `HybridEncoder`

Occurrences: 1

Context: ...e         backbone_config=None,         # encoder HybridEncoder         encoder_hidden_dim=32,         encoder_in...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...el  if is_vision_available():     from PIL import Image      from transformers import RTDetrImageProcesso...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch RT_DETR_V2 model."""  import inspect import math ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `RTDetrImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import RTDetrImageProcessor   CHECKPOINT = "PekingU/rtdetr_v2_r18vd"   class ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `RTDetrV2ForObjectDetection`

Occurrences: 9

Context: ...):     import torch      from transformers import RTDetrV2ForObjectDetection, RTDetrV2Model  if is_vision_available():     fro...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `RTDetrV2ModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class RTDetrV2ModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `RTDetrV2ModelTest`

Occurrences: 1

Context: ...ize, self.num_queries, 4))   @require_torch class RTDetrV2ModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `RTDetrV2ModelTester`

Occurrences: 2

Context: ...   CHECKPOINT = "PekingU/rtdetr_v2_r18vd"   class RTDetrV2ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...self.all_model_classes:             with tempfile.TemporaryDirectory() as tmpdirname:                 model_class(conf...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (RTDetrV2Model, RTDetrV...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...tr_v2_r18vd"   class RTDetrV2ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `_prepare_for_class`

Occurrences: 12

Context: ... True      # special case for head models     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `activation_dropout`

Occurrences: 5

Context: ...r_attention_heads=2,         dropout=0.0,         activation_dropout=0.0,         encode_proj_layers=[2],         posi...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `activation_function`

Occurrences: 5

Context: ...      encoder_activation_function="gelu",         activation_function="silu",         eval_size=None,         normalize...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `added_hidden_states`

Occurrences: 3

Context: ...ster, "num_hidden_states_types"):                 added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `all_model_classes`

Occurrences: 9

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (RTDetrV2Model, RTDetrV2ForObjectDetection) if ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `anchor_image_size`

Occurrences: 9

Context: ...e=1.0,         learn_initial_query=False,         anchor_image_size=None,         image_size=64,         disable_cust...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `arg_names`

Occurrences: 2

Context: ...re = inspect.signature(model.forward)             arg_names = [*signature.parameters.keys()]             expe...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...tation()).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3, :3], expected_logits, atol=...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...      decoder_activation_function="relu",         attention_dropout=0.0,         num_denoising=0,         label_noise...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `backbone_config`

Occurrences: 8

Context: ...  batch_norm_eps=1e-5,         # backbone         backbone_config=None,         # encoder HybridEncoder         enc...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `backbone_kwargs`

Occurrences: 2

Context: ...   config.use_timm_backbone = True         config.backbone_kwargs = {"out_indices": [2, 3, 4]}          for model_c...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `batch_norm_eps`

Occurrences: 3

Context: ..._range=0.02,         layer_norm_eps=1e-5,         batch_norm_eps=1e-5,         # backbone         backbone_config=...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...f __init__(         self,         parent,         batch_size=3,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `box_noise_scale`

Occurrences: 5

Context: ...noising=0,         label_noise_ratio=0.5,         box_noise_scale=1.0,         learn_initial_query=False,         a...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...rt tempfile import unittest from functools import cached_property  from parameterized import parameterized  from tr...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `class_labels`

Occurrences: 2

Context: ...              target = {}                 target["class_labels"] = torch.randint(                     high=self....

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...             has_text_modality=False,             common_properties=["hidden_size", "num_attention_heads"],         )...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...ests()      def test_rt_detr_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=RTDetrV2Config,             has_text_modality=Fal...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = RTDetrV2ModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `correct_outlen`

Occurrences: 4

Context: ...)             out_len = len(outputs)              correct_outlen = 13              # loss is at first position    ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `create_and_check_rt_detr_model`

Occurrences: 2

Context: ...lues}         return config, inputs_dict      def create_and_check_rt_detr_model(self, config, pixel_values, pixel_mask, labels): ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `create_and_check_rt_detr_object_detection_head_model`

Occurrences: 2

Context: ...h_size, self.num_queries, self.d_model))      def create_and_check_rt_detr_object_detection_head_model(self, config, pixel_values, pixel_mask, labels): ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `cross_attentions`

Occurrences: 9

Context: ...    )              # cross attentions             cross_attentions = outputs.cross_attentions             self.asser...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `d_model`

Occurrences: 7

Context: ...se,         # decoder RTDetrV2Transformer         d_model=32,         num_queries=30,         decoder_in_ch...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `decoder_activation_function`

Occurrences: 5

Context: ...ers=2,         decoder_attention_heads=2,         decoder_activation_function="relu",         attention_dropout=0.0,         nu...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `decoder_attention_heads`

Occurrences: 7

Context: ...der_n_levels=3,         decoder_layers=2,         decoder_attention_heads=2,         decoder_activation_function="relu",   ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `decoder_attentions`

Occurrences: 9

Context: ...en)              # decoder attentions             decoder_attentions = outputs.decoder_attentions             self.ass...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 5

Context: ...        decoder_in_channels=[32, 32, 32],         decoder_ffn_dim=64,         num_feature_levels=3,         decoder...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ..._decoder:                 hidden_states = outputs.decoder_hidden_states                  expected_num_layers = getattr(  ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `decoder_in_channels`

Occurrences: 5

Context: ...      d_model=32,         num_queries=30,         decoder_in_channels=[32, 32, 32],         decoder_ffn_dim=64,        ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `decoder_layers`

Occurrences: 8

Context: ...r_n_points=4,         decoder_n_levels=3,         decoder_layers=2,         decoder_attention_heads=2,         dec...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `decoder_n_levels`

Occurrences: 6

Context: ...ure_levels=3,         decoder_n_points=4,         decoder_n_levels=3,         decoder_layers=2,         decoder_atte...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `decoder_n_points`

Occurrences: 6

Context: ...ffn_dim=64,         num_feature_levels=3,         decoder_n_points=4,         decoder_n_levels=3,         decoder_la...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return RTDetrImageProcessor.from_p...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...            tmpdirname, anchor_image_size=[h, w], device_map=torch_device, dtype=dtype                 ).eval(...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `disable_custom_kernels`

Occurrences: 5

Context: ...r_image_size=None,         image_size=64,         disable_custom_kernels=True,         with_box_refine=True,     ):       ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `dtype_str`

Occurrences: 4

Context: ...   def test_inference_with_different_dtypes(self, dtype_str):         dtype = {             "float32": torch....

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `embeddings_size`

Occurrences: 1

Context: ...backbone_config = RTDetrResNetConfig(             embeddings_size=10,             hidden_sizes=hidden_sizes,       ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `encode_proj_layers`

Occurrences: 5

Context: ...pout=0.0,         activation_dropout=0.0,         encode_proj_layers=[2],         positional_encoding_temperature=1000...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `encoder_activation_function`

Occurrences: 5

Context: ...   positional_encoding_temperature=10000,         encoder_activation_function="gelu",         activation_function="silu",      ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `encoder_attention_heads`

Occurrences: 7

Context: ...der_layers=1,         encoder_ffn_dim=64,         encoder_attention_heads=2,         dropout=0.0,         activation_dropou...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `encoder_attentions`

Occurrences: 7

Context: ...t, model_class))             attentions = outputs.encoder_attentions             self.assertEqual(len(attentions), sel...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 5

Context: ...es=[8, 16, 32],         encoder_layers=1,         encoder_ffn_dim=64,         encoder_attention_heads=2,         dr...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `encoder_hidden_dim`

Occurrences: 5

Context: ...fig=None,         # encoder HybridEncoder         encoder_hidden_dim=32,         encoder_in_channels=[128, 256, 512], ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 6

Context: ...  else:                 # RTDetrV2 should maintin encoder_hidden_states output                 added_hidden_states = 2   ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `encoder_in_channels`

Occurrences: 5

Context: ...ridEncoder         encoder_hidden_dim=32,         encoder_in_channels=[128, 256, 512],         feat_strides=[8, 16, 32]...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `encoder_layers`

Occurrences: 8

Context: ..., 512],         feat_strides=[8, 16, 32],         encoder_layers=1,         encoder_ffn_dim=64,         encoder_at...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `encoder_seq_length`

Occurrences: 5

Context: ...f.with_box_refine = with_box_refine          self.encoder_seq_length = math.ceil(self.image_size / 32) * math.ceil(sel...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `eval_size`

Occurrences: 5

Context: ...elu",         activation_function="silu",         eval_size=None,         normalize_before=False,         # d...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...ames = [*signature.parameters.keys()]             expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `expected_boxes`

Occurrences: 2

Context: ...0.4146, 0.4669]],             }         )         expected_boxes = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `expected_labels`

Occurrences: 2

Context: ...ions.get_expectation()).to(torch_device)          expected_labels = [15, 15, 65, 57]          expectations = Expect...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `expected_logits`

Occurrences: 2

Context: ....7468, -5.8641]],             }         )         expected_logits = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 2

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", len(self.model_tester.encoder_in_channels) - 1 ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `expected_num_layers`

Occurrences: 4

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `expected_scores`

Occurrences: 2

Context: ... 0.9461, 0.8613],             }         )         expected_scores = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ... == "RTDetrV2ForObjectDetection":                 expected_shape = (                     self.model_tester.batch_s...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `expected_shape_boxes`

Occurrences: 2

Context: ..., expected_logits, atol=2e-4, rtol=2e-4)          expected_shape_boxes = torch.Size((1, 300, 4))         self.assertEqua...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `expected_shape_logits`

Occurrences: 2

Context: ...):             outputs = model(**inputs)          expected_shape_logits = torch.Size((1, 300, model.config.num_labels))  ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `expected_slice_boxes`

Occurrences: 2

Context: ...               ],             }         )         expected_slice_boxes = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `feat_strides`

Occurrences: 7

Context: ...     encoder_in_channels=[128, 256, 512],         feat_strides=[8, 16, 32],         encoder_layers=1,         en...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...rname)                 model_static = model_class.from_pretrained(                     tmpdirname, anchor_image_siz...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import math import tempfile import unittest from functools import cached_property  from parameterized import...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...     labels.append(target)          config = self.get_config()         config.num_labels = self.num_labels    ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `get_expectation`

Occurrences: 4

Context: ...      expected_logits = torch.tensor(expectations.get_expectation()).to(torch_device)          expectations = Expec...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...         config_class=RTDetrV2Config,             has_text_modality=False,             common_properties=["hidden_siz...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...t_modality=False,             common_properties=["hidden_size", "num_attention_heads"],         )      def test...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...l_mask, labels      def get_config(self):         hidden_sizes = [10, 20, 30, 40]         backbone_config = RTDe...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ..._pretrained(CHECKPOINT).to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...ry=False,         anchor_image_size=None,         image_size=64,         disable_custom_kernels=True,         ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...      n_targets=3,         num_labels=10,         initializer_range=0.02,         layer_norm_eps=1e-5,         batch_...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `inputs_dict`

Occurrences: 40

Context: ...labels = self.prepare_config_and_inputs()         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...     @unittest.skip(reason="RTDetrV2 does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...uite for the PyTorch RT_DETR_V2 model."""  import inspect import math import tempfile import unittest from ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `intermediate_channel_sizes`

Occurrences: 4

Context: ...        self.assertEqual(len(model.model.backbone.intermediate_channel_sizes), 3)             else:                 # Confirm ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True      test_missing_keys = False     test_to...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...(     RTDetrResNetConfig,     RTDetrV2Config,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...lf,         parent,         batch_size=3,         is_training=True,         use_labels=True,         n_targets=...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...,     RTDetrV2Config,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `label_noise_ratio`

Occurrences: 5

Context: ...ion_dropout=0.0,         num_denoising=0,         label_noise_ratio=0.5,         box_noise_scale=1.0,         learn_i...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...l_values)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.num_queries, self.d...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...abels=10,         initializer_range=0.02,         layer_norm_eps=1e-5,         batch_norm_eps=1e-5,         # back...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `learn_initial_query`

Occurrences: 5

Context: ...e_ratio=0.5,         box_noise_scale=1.0,         learn_initial_query=False,         anchor_image_size=None,         im...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `math`

Occurrences: 3

Context: ...Torch RT_DETR_V2 model."""  import inspect import math import tempfile import unittest from functools im...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `model_class`

Occurrences: 39

Context: ...els     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `model_dynamic`

Occurrences: 3

Context: ...pe=dtype                 ).eval()                 model_dynamic = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `model_static`

Occurrences: 3

Context: ...nfig).save_pretrained(tmpdirname)                 model_static = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `model_tester`

Occurrences: 52

Context: ...  labels = []                 for i in range(self.model_tester.batch_size):                     target = {}     ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `n_targets`

Occurrences: 7

Context: ...s_training=True,         use_labels=True,         n_targets=3,         num_labels=10,         initializer_ran...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `no_grad`

Occurrences: 9

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `normalize_before`

Occurrences: 5

Context: ..._function="silu",         eval_size=None,         normalize_before=False,         # decoder RTDetrV2Transformer     ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...e,             common_properties=["hidden_size", "num_attention_heads"],         )      def test_config(self):         ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...        self.batch_size = batch_size         self.num_channels = 3         self.is_training = is_training       ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `num_denoising`

Occurrences: 5

Context: ...on="relu",         attention_dropout=0.0,         num_denoising=0,         label_noise_ratio=0.5,         box_noi...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `num_feature_levels`

Occurrences: 5

Context: ...[32, 32, 32],         decoder_ffn_dim=64,         num_feature_levels=3,         decoder_n_points=4,         decoder_n_...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `num_hidden_states_types`

Occurrences: 2

Context: ...ass))              if hasattr(self.model_tester, "num_hidden_states_types"):                 added_hidden_states = self.mod...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `num_labels`

Occurrences: 11

Context: ...    use_labels=True,         n_targets=3,         num_labels=10,         initializer_range=0.02,         layer...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `num_queries`

Occurrences: 16

Context: ...r RTDetrV2Transformer         d_model=32,         num_queries=30,         decoder_in_channels=[32, 32, 32],    ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...zes,             depths=[1, 1, 2, 1],             out_features=["stage2", "stage3", "stage4"],             out_i...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `out_indices`

Occurrences: 7

Context: ...tures=["stage2", "stage3", "stage4"],             out_indices=[2, 3, 4],         )         return RTDetrV2Confi...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...gth,                 ],             )             out_len = len(outputs)              correct_outlen = 13  ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `outputs_dynamic`

Occurrences: 3

Context: ..._class(inputs_dict, model_class))                 outputs_dynamic = model_dynamic(**self._prepare_for_class(inputs_...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `outputs_static`

Occurrences: 3

Context: ...            with torch.no_grad():                 outputs_static = model_static(**self._prepare_for_class(inputs_d...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...ttest from functools import cached_property  from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ectDetection) if is_torch_available() else ()     pipeline_model_mapping = (         {"image-feature-extraction": RTDetrV2...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `pixel_mask`

Occurrences: 11

Context: ...nels, self.image_size, self.image_size])          pixel_mask = torch.ones([self.batch_size, self.image_size, s...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `positional_encoding_temperature`

Occurrences: 5

Context: ...pout=0.0,         encode_proj_layers=[2],         positional_encoding_temperature=10000,         encoder_activation_function="gelu"...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ... postprocessing         results = image_processor.post_process_object_detection(             outputs, threshold=0.0, target_sizes...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `pred_boxes`

Occurrences: 5

Context: ...m_labels))         self.parent.assertEqual(result.pred_boxes.shape, (self.batch_size, self.num_queries, 4))   ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `pred_logits`

Occurrences: 1

Context: ...ning             # Object Detection model returns pred_logits and pred_boxes             if model_class.__name_...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ... / 32) * math.ceil(self.image_size / 32)      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 9

Context: ...x_refine=self.with_box_refine,         )      def prepare_config_and_inputs_for_common(self):         config, pixel_values, pixel_mask, ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...mers.testing_utils import (     Expectations,     require_torch,     require_torch_accelerator,     require_visio...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...import (     Expectations,     require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `retain_grad`

Occurrences: 4

Context: ...coder_attentions[0]         encoder_hidden_states.retain_grad()         encoder_attentions.retain_grad()       ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(encoder_hidde...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          with torch.no_gra...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_rt_detr_model(self):         conf...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...s tmpdirname:                 model_class(config).save_pretrained(tmpdirname)                 model_static = model_...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions              self.as...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...s"] = labels          return inputs_dict      def setUp(self):         self.model_tester = RTDetrV2ModelT...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...ct_detection(             outputs, threshold=0.0, target_sizes=[image.size[::-1]]         )[0]          expectat...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...R_V2 model."""  import inspect import math import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...eed_forward_chunking(self):         pass      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...size", "num_attention_heads"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...re_vision,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_different_timm_backbone`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_different_timm_backbone(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...eed forward chunking is not implemented")     def test_feed_forward_chunking(self):         pass      def test_attention_outpu...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...f.assertIsNotNone(cross_attentions.grad)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_hf_backbone`

Occurrences: 1

Context: ...3)              self.assertTrue(outputs)      def test_hf_backbone(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...length,                 ],             )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_inference_equivalence_for_static_and_dynamic_anchors`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_inference_equivalence_for_static_and_dynamic_anchors(self, dtype_str):         dtype = {             "...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_inference_object_detection_head`

Occurrences: 1

Context: ...OINT) if is_vision_available() else None      def test_inference_object_detection_head(self):         model = RTDetrV2ForObjectDetection...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_inference_with_different_dtypes`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_inference_with_different_dtypes(self, dtype_str):         dtype = {             "...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...on="RTDetrV2 does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="R...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 2

Context: ...     @unittest.skip(reason="RTDetrV2 does not use test_inputs_embeds_matches_input_ids")     def test_inputs_embeds_matches_input_ids(se...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ... else {}     )     is_encoder_decoder = True      test_missing_keys = False     test_torch_exportable = True      # s...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_model_common_attributes`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_common_attributes(self):         pass      @unittest.skip(reason="R...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="R...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ..."RTDetrV2 does not use token embeddings")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip(reason="F...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_rt_detr_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_rt_detr_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_rt_detr_object_detection_head_model`

Occurrences: 1

Context: ..._check_rt_detr_model(*config_and_inputs)      def test_rt_detr_object_detection_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...decoder = True      test_missing_keys = False     test_torch_exportable = True      # special case for head models     de...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     require_torch,    ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `torch`

Occurrences: 36

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import RTDetrV2ForObjectDe...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `torch_device`

Occurrences: 24

Context: ...ch_accelerator,     require_vision,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ty  from parameterized import parameterized  from transformers import (     RTDetrResNetConfig,     RTDetrV2Conf...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     require_torch,    ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...import inspect import math import tempfile import unittest from functools import cached_property  from param...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...  batch_size=3,         is_training=True,         use_labels=True,         n_targets=3,         num_labels=10,...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ...  config.use_timm_backbone = False         config.use_pretrained_backbone = True         config.backbone_kwargs = {"out_ind...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `use_timm_backbone`

Occurrences: 2

Context: ...     config.backbone_config = None         config.use_timm_backbone = True         config.backbone_kwargs = {"out_ind...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

### `with_box_refine`

Occurrences: 5

Context: ...=64,         disable_custom_kernels=True,         with_box_refine=True,     ):         self.parent = parent        ...

[View in documentation](test_modeling_rt_detr_v2.py_docs.md)

