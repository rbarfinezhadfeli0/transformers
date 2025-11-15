# Keywords: test_modeling_detr.py

**File**: `tests/models/detr/test_modeling_detr.py`
**Keywords extracted**: 187

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_detr.py_docs.md)

### `DetrConfig`

Occurrences: 3

Context: ... import cached_property  from transformers import DetrConfig, ResNetConfig, is_torch_available, is_vision_avai...

[View in documentation](test_modeling_detr.py_docs.md)

### `DetrForObjectDetection`

Occurrences: 9

Context: ...):     import torch      from transformers import DetrForObjectDetection, DetrForSegmentation, DetrModel   if is_vision_av...

[View in documentation](test_modeling_detr.py_docs.md)

### `DetrForSegmentation`

Occurrences: 8

Context: ... from transformers import DetrForObjectDetection, DetrForSegmentation, DetrModel   if is_vision_available():     from P...

[View in documentation](test_modeling_detr.py_docs.md)

### `DetrImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import DetrImageProcessor   class DetrModelTester:     def __init__(       ...

[View in documentation](test_modeling_detr.py_docs.md)

### `DetrModel`

Occurrences: 6

Context: ...port DetrForObjectDetection, DetrForSegmentation, DetrModel   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_detr.py_docs.md)

### `DetrModelIntegrationTests`

Occurrences: 1

Context: ...s=3)   @require_vision @require_torch @slow class DetrModelIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_detr.py_docs.md)

### `DetrModelIntegrationTestsTimmBackbone`

Occurrences: 1

Context: ...image   @require_timm @require_vision @slow class DetrModelIntegrationTestsTimmBackbone(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_detr.py_docs.md)

### `DetrModelTest`

Occurrences: 1

Context: ...ize, self.num_queries, 4))   @require_torch class DetrModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_detr.py_docs.md)

### `DetrModelTester`

Occurrences: 2

Context: ...om transformers import DetrImageProcessor   class DetrModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_detr.py_docs.md)

### `Expectations`

Occurrences: 7

Context: ..._available from transformers.testing_utils import Expectations, require_timm, require_torch, require_vision, slo...

[View in documentation](test_modeling_detr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_detr.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import DetrImageProcessor ...

[View in documentation](test_modeling_detr.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_detr.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_detr.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_detr.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...tions under the License. """Testing suite for the PyTorch DETR model."""  import inspect import math import...

[View in documentation](test_modeling_detr.py_docs.md)

### `ResNetConfig`

Occurrences: 2

Context: ...ed_property  from transformers import DetrConfig, ResNetConfig, is_torch_available, is_vision_available from tra...

[View in documentation](test_modeling_detr.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_detr.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...trImageProcessor   class DetrModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_detr.py_docs.md)

### `_prepare_for_class`

Occurrences: 10

Context: ... True      # special case for head models     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_detr.py_docs.md)

### `added_hidden_states`

Occurrences: 4

Context: ...ster, "num_hidden_states_types"):                 added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_detr.py_docs.md)

### `all_model_classes`

Occurrences: 8

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             DetrModel,             ...

[View in documentation](test_modeling_detr.py_docs.md)

### `arg_names`

Occurrences: 4

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_detr.py_docs.md)

### `assert_close`

Occurrences: 10

Context: ...ion(), device=torch_device)         torch.testing.assert_close(outputs.last_hidden_state[0, :3, :3], expected_sl...

[View in documentation](test_modeling_detr.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             nu...

[View in documentation](test_modeling_detr.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         num_queries=12,         num_channels...

[View in documentation](test_modeling_detr.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_detr.py_docs.md)

### `auxiliary_loss`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.auxiliary_loss = True          # only test for object detection ...

[View in documentation](test_modeling_detr.py_docs.md)

### `auxiliary_outputs`

Occurrences: 2

Context: ...inputs)              self.assertIsNotNone(outputs.auxiliary_outputs)             self.assertEqual(len(outputs.auxilia...

[View in documentation](test_modeling_detr.py_docs.md)

### `backbone_config`

Occurrences: 4

Context: ...             use_timm_backbone=False,             backbone_config=resnet_config,             backbone=None,        ...

[View in documentation](test_modeling_detr.py_docs.md)

### `backbone_kwargs`

Occurrences: 2

Context: ...   config.use_timm_backbone = True         config.backbone_kwargs = {"out_indices": [2, 3, 4]}          for model_c...

[View in documentation](test_modeling_detr.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...f __init__(         self,         parent,         batch_size=8,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_detr.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...import math import unittest from functools import cached_property  from transformers import DetrConfig, ResNetConfi...

[View in documentation](test_modeling_detr.py_docs.md)

### `class_labels`

Occurrences: 2

Context: ...              target = {}                 target["class_labels"] = torch.randint(                     high=self....

[View in documentation](test_modeling_detr.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...n_tests()      def test_detr_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_detr.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=DetrConfig, has_text_modality=False)      def tes...

[View in documentation](test_modeling_detr.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = DetrModelTester(self)         self.config_tester = ConfigTester(self, config_class=DetrConfig, has...

[View in documentation](test_modeling_detr.py_docs.md)

### `conv_encoder`

Occurrences: 6

Context: ...        self.assertEqual(len(model.model.backbone.conv_encoder.intermediate_channel_sizes), 3)             elif ...

[View in documentation](test_modeling_detr.py_docs.md)

### `correct_outlen`

Occurrences: 6

Context: ...      if self.is_encoder_decoder:                 correct_outlen = 5                  # loss is at first position ...

[View in documentation](test_modeling_detr.py_docs.md)

### `create_and_check_detr_model`

Occurrences: 2

Context: ...mask}         return config, inputs_dict      def create_and_check_detr_model(self, config, pixel_values, pixel_mask, labels): ...

[View in documentation](test_modeling_detr.py_docs.md)

### `create_and_check_detr_object_detection_head_model`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def create_and_check_detr_object_detection_head_model(self, config, pixel_values, pixel_mask, labels): ...

[View in documentation](test_modeling_detr.py_docs.md)

### `cross_attentions`

Occurrences: 9

Context: ...               # cross attentions                 cross_attentions = outputs.cross_attentions                 self.a...

[View in documentation](test_modeling_detr.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...         )         return DetrConfig(             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_detr.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_detr.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...ected_arg_names = ["pixel_values", "pixel_mask", "decoder_attention_mask", "encoder_outputs"]                 self.assertL...

[View in documentation](test_modeling_detr.py_docs.md)

### `decoder_attentions`

Occurrences: 9

Context: ...             # decoder attentions                 decoder_attentions = outputs.decoder_attentions                 self...

[View in documentation](test_modeling_detr.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_detr.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ...(self):         # removed retain_grad and grad on decoder_hidden_states, as queries don't require grad          config, i...

[View in documentation](test_modeling_detr.py_docs.md)

### `decoder_key_length`

Occurrences: 2

Context: ...th = self.model_tester.encoder_seq_length         decoder_key_length = self.model_tester.decoder_seq_length         en...

[View in documentation](test_modeling_detr.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_detr.py_docs.md)

### `decoder_seq_length`

Occurrences: 7

Context: ... 32) * math.ceil(self.max_size / 32)         self.decoder_seq_length = self.num_queries      def prepare_config_and_in...

[View in documentation](test_modeling_detr.py_docs.md)

### `default_image_processor`

Occurrences: 6

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return DetrImageProcessor.from_pre...

[View in documentation](test_modeling_detr.py_docs.md)

### `embeddings_size`

Occurrences: 1

Context: ...etConfig(             num_channels=3,             embeddings_size=10,             hidden_sizes=[10, 20, 30, 40],   ...

[View in documentation](test_modeling_detr.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_detr.py_docs.md)

### `encoder_attentions`

Occurrences: 7

Context: ...t, model_class))             attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_detr.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_detr.py_docs.md)

### `encoder_hidden_states`

Occurrences: 4

Context: ...l(**inputs)          output = outputs[0]          encoder_hidden_states = outputs.encoder_hidden_states[0]         encode...

[View in documentation](test_modeling_detr.py_docs.md)

### `encoder_key_length`

Occurrences: 4

Context: ...th = self.model_tester.decoder_seq_length         encoder_key_length = self.model_tester.encoder_seq_length          f...

[View in documentation](test_modeling_detr.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_detr.py_docs.md)

### `encoder_outputs`

Occurrences: 1

Context: ...values", "pixel_mask", "decoder_attention_mask", "encoder_outputs"]                 self.assertListEqual(arg_names[...

[View in documentation](test_modeling_detr.py_docs.md)

### `encoder_seq_length`

Occurrences: 6

Context: ... length for both encoder and decoder         self.encoder_seq_length = math.ceil(self.min_size / 32) * math.ceil(self....

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_arg_names`

Occurrences: 5

Context: ... model.config.is_encoder_decoder:                 expected_arg_names = ["pixel_values", "pixel_mask", "decoder_attenti...

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_first_segment`

Occurrences: 5

Context: ...)         expected_number_of_segments = 5         expected_first_segment = {"id": 1, "label_id": 17, "was_fused": False, "...

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_labels`

Occurrences: 2

Context: ...0.9955, 0.9988, 0.9987]).to(torch_device)         expected_labels = [75, 75, 63, 17, 17]         expected_slice_box...

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_number_of_segments`

Occurrences: 3

Context: ...2).to(             torch_device         )         expected_number_of_segments = 5         expected_first_segment = {"id": 1, "l...

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_scores`

Occurrences: 2

Context: ...get_sizes=[image.size[::-1]]         )[0]         expected_scores = torch.tensor([0.9982, 0.9960, 0.9955, 0.9988, 0...

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_shape`

Occurrences: 10

Context: ...me__ == "DetrForObjectDetection":                 expected_shape = (                     self.model_tester.batch_s...

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_shape_boxes`

Occurrences: 4

Context: ...cted_slice_logits, rtol=2e-4, atol=2e-4)          expected_shape_boxes = torch.Size((1, model.config.num_queries, 4))   ...

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_shape_logits`

Occurrences: 4

Context: ...es, pixel_mask)          # verify outputs         expected_shape_logits = torch.Size((1, model.config.num_queries, model....

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_shape_masks`

Occurrences: 2

Context: ...ected_slice_boxes, rtol=2e-4, atol=2e-4)          expected_shape_masks = torch.Size((1, model.config.num_queries, 200, 2...

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...  ],             }         )  # fmt: skip         expected_slice = torch.tensor(expected_slices.get_expectation(),...

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_slice_boxes`

Occurrences: 6

Context: ...s.pred_boxes.shape, expected_shape_boxes)         expected_slice_boxes = torch.tensor(             [                 [0....

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_slice_logits`

Occurrences: 4

Context: ...  ],             }         )  # fmt: skip         expected_slice_logits = torch.tensor(expected_slices.get_expectation(),...

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_slice_masks`

Occurrences: 2

Context: ...  ],             }         )  # fmt: skip         expected_slice_masks = torch.tensor(expected_slices.get_expectation(),...

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_slice_segmentation`

Occurrences: 2

Context: ...  expected_shape = torch.Size([480, 640])         expected_slice_segmentation = torch.tensor([[4, 4, 4], [4, 4, 4], [4, 4, 4]],...

[View in documentation](test_modeling_detr.py_docs.md)

### `expected_slices`

Occurrences: 12

Context: ...last_hidden_state.shape == expected_shape         expected_slices = Expectations(             {                 (No...

[View in documentation](test_modeling_detr.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_detr.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...rocessor(self):         return DetrImageProcessor.from_pretrained("facebook/detr-resnet-50") if is_vision_available...

[View in documentation](test_modeling_detr.py_docs.md)

### `functools`

Occurrences: 1

Context: ...  import inspect import math import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_detr.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...     labels.append(target)          config = self.get_config()         return config, pixel_values, pixel_mask...

[View in documentation](test_modeling_detr.py_docs.md)

### `get_expectation`

Occurrences: 6

Context: ...    expected_slice = torch.tensor(expected_slices.get_expectation(), device=torch_device)         torch.testing.ass...

[View in documentation](test_modeling_detr.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...      @unittest.skip(reason="DETR does not have a get_input_embeddings method")     def test_model_get_set_embeddings(se...

[View in documentation](test_modeling_detr.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ter = ConfigTester(self, config_class=DetrConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_detr.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ion_heads=8,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_detr.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_detr.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_detr.py_docs.md)

### `hidden_sizes`

Occurrences: 1

Context: ...ls=3,             embeddings_size=10,             hidden_sizes=[10, 20, 30, 40],             depths=[1, 1, 2, 1]...

[View in documentation](test_modeling_detr.py_docs.md)

### `image_processor`

Occurrences: 10

Context: ...cebook/detr-resnet-50").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_detr.py_docs.md)

### `inputs_dict`

Occurrences: 28

Context: ...labels = self.prepare_config_and_inputs()         inputs_dict = {"pixel_values": pixel_values, "pixel_mask": pi...

[View in documentation](test_modeling_detr.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ass      @unittest.skip(reason="DETR does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_detr.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ting suite for the PyTorch DETR model."""  import inspect import math import unittest from functools import...

[View in documentation](test_modeling_detr.py_docs.md)

### `intermediate_channel_sizes`

Occurrences: 6

Context: ...assertEqual(len(model.model.backbone.conv_encoder.intermediate_channel_sizes), 3)             elif model_class.__name__ == "De...

[View in documentation](test_modeling_detr.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=8,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_detr.py_docs.md)

### `is_encoder_decoder`

Occurrences: 7

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True      test_missing_keys = False     zero_in...

[View in documentation](test_modeling_detr.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...rom transformers import DetrConfig, ResNetConfig, is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_detr.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...lf,         parent,         batch_size=8,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_detr.py_docs.md)

### `is_vision_available`

Occurrences: 4

Context: ...ort DetrConfig, ResNetConfig, is_torch_available, is_vision_available from transformers.testing_utils import Expectatio...

[View in documentation](test_modeling_detr.py_docs.md)

### `label_id`

Occurrences: 3

Context: ...s = 5         expected_first_segment = {"id": 1, "label_id": 17, "was_fused": False, "score": 0.9941}       ...

[View in documentation](test_modeling_detr.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.decoder_seq_length,...

[View in documentation](test_modeling_detr.py_docs.md)

### `math`

Occurrences: 3

Context: ...the PyTorch DETR model."""  import inspect import math import unittest from functools import cached_prop...

[View in documentation](test_modeling_detr.py_docs.md)

### `max_size`

Occurrences: 9

Context: ...    num_channels=3,         min_size=200,         max_size=200,         n_targets=8,         num_labels=91, ...

[View in documentation](test_modeling_detr.py_docs.md)

### `min_size`

Occurrences: 9

Context: ...  num_queries=12,         num_channels=3,         min_size=200,         max_size=200,         n_targets=8,  ...

[View in documentation](test_modeling_detr.py_docs.md)

### `model_class`

Occurrences: 33

Context: ...els     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_detr.py_docs.md)

### `model_tester`

Occurrences: 43

Context: ...  labels = []                 for i in range(self.model_tester.batch_size):                     target = {}     ...

[View in documentation](test_modeling_detr.py_docs.md)

### `n_targets`

Occurrences: 9

Context: ...      min_size=200,         max_size=200,         n_targets=8,         num_labels=91,     ):         self.par...

[View in documentation](test_modeling_detr.py_docs.md)

### `no_grad`

Occurrences: 10

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_detr.py_docs.md)

### `no_timm`

Occurrences: 2

Context: ...m_pretrained("facebook/detr-resnet-50", revision="no_timm")             if is_vision_available()           ...

[View in documentation](test_modeling_detr.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=8,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_detr.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...dropout_prob=0.1,         num_queries=12,         num_channels=3,         min_size=200,         max_size=200,   ...

[View in documentation](test_modeling_detr.py_docs.md)

### `num_hidden_layers`

Occurrences: 11

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=8,         interme...

[View in documentation](test_modeling_detr.py_docs.md)

### `num_hidden_states_types`

Occurrences: 2

Context: ...ass))              if hasattr(self.model_tester, "num_hidden_states_types"):                 added_hidden_states = self.mod...

[View in documentation](test_modeling_detr.py_docs.md)

### `num_labels`

Occurrences: 13

Context: ...       max_size=200,         n_targets=8,         num_labels=91,     ):         self.parent = parent         s...

[View in documentation](test_modeling_detr.py_docs.md)

### `num_queries`

Occurrences: 17

Context: ...        attention_probs_dropout_prob=0.1,         num_queries=12,         num_channels=3,         min_size=200,...

[View in documentation](test_modeling_detr.py_docs.md)

### `number_of_unique_segments`

Occurrences: 2

Context: ...17, "was_fused": False, "score": 0.9941}          number_of_unique_segments = len(torch.unique(results["segmentation"]))     ...

[View in documentation](test_modeling_detr.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...act="relu",             num_labels=3,             out_features=["stage2", "stage3", "stage4"],             out_i...

[View in documentation](test_modeling_detr.py_docs.md)

### `out_indices`

Occurrences: 9

Context: ...tures=["stage2", "stage3", "stage4"],             out_indices=[2, 3, 4],         )         return DetrConfig(  ...

[View in documentation](test_modeling_detr.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...h, encoder_key_length],             )             out_len = len(outputs)              if self.is_encoder_de...

[View in documentation](test_modeling_detr.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_detr.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_detr.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ...          correct_outlen += 3                 if "past_key_values" in outputs:                     correct_outlen +...

[View in documentation](test_modeling_detr.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "image-feature-extracti...

[View in documentation](test_modeling_detr.py_docs.md)

### `pixel_mask`

Occurrences: 21

Context: ...channels, self.min_size, self.max_size])          pixel_mask = torch.ones([self.batch_size, self.min_size, sel...

[View in documentation](test_modeling_detr.py_docs.md)

### `pixel_values`

Occurrences: 24

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_detr.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ... postprocessing         results = image_processor.post_process_object_detection(             outputs, threshold=0.3, target_sizes...

[View in documentation](test_modeling_detr.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 1

Context: ... postprocessing         results = image_processor.post_process_panoptic_segmentation(             outputs, threshold=0.3, target_sizes...

[View in documentation](test_modeling_detr.py_docs.md)

### `pred_boxes`

Occurrences: 8

Context: ...bels + 1))         self.parent.assertEqual(result.pred_boxes.shape, (self.batch_size, self.num_queries, 4))   ...

[View in documentation](test_modeling_detr.py_docs.md)

### `pred_logits`

Occurrences: 2

Context: ...                 # Object Detection model returns pred_logits and pred_boxes                 if model_class.__n...

[View in documentation](test_modeling_detr.py_docs.md)

### `pred_masks`

Occurrences: 3

Context: ...gmentation model returns pred_logits, pred_boxes, pred_masks                 if model_class.__name__ == "DetrF...

[View in documentation](test_modeling_detr.py_docs.md)

### `predicted_first_segment`

Occurrences: 5

Context: ...ts_info"]), expected_number_of_segments)          predicted_first_segment = results["segments_info"][0]         self.assert...

[View in documentation](test_modeling_detr.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...lf.decoder_seq_length = self.num_queries      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_detr.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 8

Context: ...use_pretrained_backbone=False,         )      def prepare_config_and_inputs_for_common(self):         config, pixel_values, pixel_mask, ...

[View in documentation](test_modeling_detr.py_docs.md)

### `prepare_img`

Occurrences: 5

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_detr.py_docs.md)

### `require_timm`

Occurrences: 2

Context: ...m transformers.testing_utils import Expectations, require_timm, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_detr.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ....testing_utils import Expectations, require_timm, require_torch, require_vision, slow, torch_device  from ...test...

[View in documentation](test_modeling_detr.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ...import Expectations, require_timm, require_torch, require_vision, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_detr.py_docs.md)

### `resnet_config`

Occurrences: 2

Context: ...l_mask, labels      def get_config(self):         resnet_config = ResNetConfig(             num_channels=3,      ...

[View in documentation](test_modeling_detr.py_docs.md)

### `retain_grad`

Occurrences: 5

Context: ...hidden_states_attentions(self):         # removed retain_grad and grad on decoder_hidden_states, as queries don...

[View in documentation](test_modeling_detr.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(encoder_hidde...

[View in documentation](test_modeling_detr.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          decoder_seq_length = self.model_t...

[View in documentation](test_modeling_detr.py_docs.md)

### `return_labels`

Occurrences: 5

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_detr.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...         encoding = image_processor(images=image, return_tensors="pt").to(torch_device)          with torch.no_gra...

[View in documentation](test_modeling_detr.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_detr_model(self):         config_...

[View in documentation](test_modeling_detr.py_docs.md)

### `segments_info`

Occurrences: 2

Context: ..., atol=1e-4)         self.assertTrue(len(results["segments_info"]), expected_number_of_segments)          predict...

[View in documentation](test_modeling_detr.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_detr.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...s"] = labels          return inputs_dict      def setUp(self):         self.model_tester = DetrModelTeste...

[View in documentation](test_modeling_detr.py_docs.md)

### `target_sizes`

Occurrences: 2

Context: ...ct_detection(             outputs, threshold=0.3, target_sizes=[image.size[::-1]]         )[0]         expected_...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ..._outputs_equivalence(self):         pass      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ass=DetrConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...orch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_detr_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_detr_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_detr_object_detection_head_model`

Occurrences: 1

Context: ...and_check_detr_model(*config_and_inputs)      def test_detr_object_detection_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_different_timm_backbone`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_different_timm_backbone(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_forward_auxiliary_loss`

Occurrences: 1

Context: ...f.assertIsNotNone(cross_attentions.grad)      def test_forward_auxiliary_loss(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...self.model_tester.num_hidden_layers - 1)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...(reason="DETR is not a generative model")     def test_generate_without_input_ids(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_greyscale_images`

Occurrences: 1

Context: ...3)              self.assertTrue(outputs)      def test_greyscale_images(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_hf_backbone`

Occurrences: 1

Context: ...3)              self.assertTrue(outputs)      def test_hf_backbone(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_inference_no_head`

Occurrences: 2

Context: ...-50") if is_vision_available() else None      def test_inference_no_head(self):         model = DetrModel.from_pretrained(...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_inference_object_detection_head`

Occurrences: 1

Context: ...], expected_slice, rtol=2e-4, atol=2e-4)      def test_inference_object_detection_head(self):         model = DetrForObjectDetection.fro...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_inference_panoptic_segmentation_head`

Occurrences: 1

Context: ...ected_slice_boxes, rtol=2e-4, atol=2e-4)      def test_inference_panoptic_segmentation_head(self):         model = DetrForSegmentation.from_p...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...reason="DETR does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...reason="DETR does not use inputs_embeds")     def test_inputs_embeds_matches_input_ids(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ... else {}     )     is_encoder_decoder = True      test_missing_keys = False     zero_init_hidden_state = True     tes...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ... not have a get_input_embeddings method")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...ittest.skip(reason="TODO Niels: fix me!")     def test_model_outputs_equivalence(self):         pass      def test_attention_outpu...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...misaligned address` with PyTorch 2.0.0.")     def test_multi_gpu_data_parallel_forward(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...son="DETR does not use token embeddings")     def test_resize_tokens_embeddings(self):         pass      @slow     @unittest.skip...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...ngth, encoder_key_length],             )      def test_retain_grad_hidden_states_attentions(self):         # removed retain_grad and grad on ...

[View in documentation](test_modeling_detr.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...eys = False     zero_init_hidden_state = True     test_torch_exportable = True      # special case for head models     de...

[View in documentation](test_modeling_detr.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import Expectations, require_timm, require_torch,...

[View in documentation](test_modeling_detr.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_detr.py_docs.md)

### `torch`

Occurrences: 51

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import DetrForObjectDetect...

[View in documentation](test_modeling_detr.py_docs.md)

### `torch_device`

Occurrences: 40

Context: ...equire_timm, require_torch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_detr.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ttest from functools import cached_property  from transformers import DetrConfig, ResNetConfig, is_torch_availab...

[View in documentation](test_modeling_detr.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.testing_utils import Expectations, require_timm, require_torch,...

[View in documentation](test_modeling_detr.py_docs.md)

### `unittest`

Occurrences: 11

Context: ...DETR model."""  import inspect import math import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_detr.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...  batch_size=8,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_detr.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 2

Context: ...et_config,             backbone=None,             use_pretrained_backbone=False,         )      def prepare_config_and_inpu...

[View in documentation](test_modeling_detr.py_docs.md)

### `use_timm_backbone`

Occurrences: 3

Context: ...          num_labels=self.num_labels,             use_timm_backbone=False,             backbone_config=resnet_config,...

[View in documentation](test_modeling_detr.py_docs.md)

### `was_fused`

Occurrences: 3

Context: ...pected_first_segment = {"id": 1, "label_id": 17, "was_fused": False, "score": 0.9941}          number_of_uniq...

[View in documentation](test_modeling_detr.py_docs.md)

### `zero_init_hidden_state`

Occurrences: 1

Context: ...decoder = True      test_missing_keys = False     zero_init_hidden_state = True     test_torch_exportable = True      # sp...

[View in documentation](test_modeling_detr.py_docs.md)

