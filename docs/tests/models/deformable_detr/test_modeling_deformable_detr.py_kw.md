# Keywords: test_modeling_deformable_detr.py

**File**: `tests/models/deformable_detr/test_modeling_deformable_detr.py`
**Keywords extracted**: 188

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoImageProcessor   class DeformableDetrModelTester:     def __init...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `DeformableDetrConfig`

Occurrences: 3

Context: ... import cached_property  from transformers import DeformableDetrConfig, ResNetConfig, is_torch_available, is_vision_avai...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `DeformableDetrForObjectDetection`

Occurrences: 14

Context: ...):     import torch      from transformers import DeformableDetrForObjectDetection, DeformableDetrModel   if is_vision_available(): ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `DeformableDetrModel`

Occurrences: 4

Context: ...sformers import DeformableDetrForObjectDetection, DeformableDetrModel   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `DeformableDetrModelIntegrationTests`

Occurrences: 1

Context: ...image   @require_timm @require_vision @slow class DeformableDetrModelIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `DeformableDetrModelTest`

Occurrences: 1

Context: ...ize, self.num_queries, 4))   @require_torch class DeformableDetrModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `DeformableDetrModelTester`

Occurrences: 2

Context: ...om transformers import AutoImageProcessor   class DeformableDetrModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import AutoImageProcessor ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Deformable DETR model."""  import inspect import ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `ResNetConfig`

Occurrences: 2

Context: ...y  from transformers import DeformableDetrConfig, ResNetConfig, is_torch_available, is_vision_available from tra...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `SenseTime`

Occurrences: 4

Context: ...       return AutoImageProcessor.from_pretrained("SenseTime/deformable-detr") if is_vision_available() else N...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (DeformableDetrModel, D...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...cessor   class DeformableDetrModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `_prepare_for_class`

Occurrences: 26

Context: ... True      # special case for head models     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `added_hidden_states`

Occurrences: 4

Context: ...ster, "num_hidden_states_types"):                 added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `all_model_classes`

Occurrences: 8

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (DeformableDetrModel, DeformableDetrForObjectDe...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `arg_names`

Occurrences: 4

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `assert_close`

Occurrences: 7

Context: ...        ).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3, :3], expected_logits, rtol=...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             nu...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         num_queries=12,         num_channels...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `auxiliary_loss`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.auxiliary_loss = True          # only test for object detection ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `auxiliary_outputs`

Occurrences: 2

Context: ...inputs)              self.assertIsNotNone(outputs.auxiliary_outputs)             self.assertEqual(len(outputs.auxilia...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `backbone_config`

Occurrences: 3

Context: ...one=False,             backbone=None,             backbone_config=resnet_config,             use_pretrained_backbon...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `backbone_kwargs`

Occurrences: 2

Context: ...   config.use_timm_backbone = True         config.backbone_kwargs = {"out_indices": [1, 2, 3, 4]}          for mode...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...f __init__(         self,         parent,         batch_size=8,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...import math import unittest from functools import cached_property  from transformers import DeformableDetrConfig, R...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `check_equivalence`

Occurrences: 8

Context: ...  t[t != t] = 0             return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `class_labels`

Occurrences: 2

Context: ...              target = {}                 target["class_labels"] = torch.randint(                     high=self....

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...             has_text_modality=False,             common_properties=["num_channels", "d_model", "encoder_attention_he...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...    def test_deformable_detr_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=DeformableDetrConfig,             has_text_modali...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...er = DeformableDetrModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `conv_encoder`

Occurrences: 4

Context: ...        self.assertEqual(len(model.model.backbone.conv_encoder.intermediate_channel_sizes), 4)             else:...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `correct_outlen`

Occurrences: 4

Context: ...)             out_len = len(outputs)              correct_outlen = 8              # loss is at first position     ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `cpu_outputs`

Occurrences: 4

Context: ...cale")          with torch.no_grad():             cpu_outputs = model(pixel_values, pixel_mask)          # 2. r...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `create_and_check_deformable_detr_model`

Occurrences: 2

Context: ...mask}         return config, inputs_dict      def create_and_check_deformable_detr_model(self, config, pixel_values, pixel_mask, labels): ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `create_and_check_deformable_detr_object_detection_head_model`

Occurrences: 2

Context: ...ze, self.num_queries, self.hidden_size))      def create_and_check_deformable_detr_object_detection_head_model(self, config, pixel_values, pixel_mask, labels): ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `create_and_check_model_bf16_forward`

Occurrences: 1

Context: ...t).any().item())      @require_torch_bf16     def create_and_check_model_bf16_forward(self):         model_class = DeformableDetrForObj...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `create_and_check_model_fp16_forward`

Occurrences: 1

Context: ...l(**inputs).loss         loss.backward()      def create_and_check_model_fp16_forward(self):         model_class = DeformableDetrForObj...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `cross_attentions`

Occurrences: 9

Context: ...    )              # cross attentions             cross_attentions = outputs.cross_attentions             self.asser...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `d_model`

Occurrences: 2

Context: ...         return DeformableDetrConfig(             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...ected_arg_names = ["pixel_values", "pixel_mask", "decoder_attention_mask"]                 self.assertListEqual(arg_names[...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `decoder_attentions`

Occurrences: 9

Context: ...en)              # decoder attentions             decoder_attentions = outputs.decoder_attentions             self.ass...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ...(self):         # removed retain_grad and grad on decoder_hidden_states, as queries don't require grad          config, i...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `decoder_n_points`

Occurrences: 6

Context: ...ure_levels=4,         encoder_n_points=2,         decoder_n_points=6,     ):         self.parent = parent         se...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `decoder_seq_length`

Occurrences: 1

Context: ...self.image_size / 64) ** 2         )         self.decoder_seq_length = self.num_queries      def prepare_config_and_in...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `default_image_processor`

Occurrences: 4

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return AutoImageProcessor.from_pre...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `dict_inputs`

Occurrences: 16

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `dict_iterable_value`

Occurrences: 4

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `dict_object`

Occurrences: 7

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `embeddings_size`

Occurrences: 1

Context: ...etConfig(             num_channels=3,             embeddings_size=10,             hidden_sizes=[10, 20, 30, 40],   ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `encoder_attention_heads`

Occurrences: 2

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `encoder_attentions`

Occurrences: 7

Context: ...t, model_class))             attentions = outputs.encoder_attentions             self.assertEqual(len(attentions), sel...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `encoder_hidden_states`

Occurrences: 4

Context: ... second item         output = outputs[1]          encoder_hidden_states = outputs.encoder_hidden_states[0]         encode...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `encoder_n_points`

Occurrences: 7

Context: ..._labels=91,         num_feature_levels=4,         encoder_n_points=2,         decoder_n_points=6,     ):         sel...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ... length for both encoder and decoder         self.encoder_seq_length = (             math.ceil(self.image_size / 8) **...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `expected_arg_names`

Occurrences: 5

Context: ... model.config.is_encoder_decoder:                 expected_arg_names = ["pixel_values", "pixel_mask", "decoder_attenti...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `expected_boxes`

Occurrences: 4

Context: ...             ]         ).to(torch_device)         expected_boxes = torch.tensor(             [                 [0....

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `expected_labels`

Occurrences: 2

Context: ...0.6332, 0.4719, 0.4382]).to(torch_device)         expected_labels = [17, 17, 75, 75, 63]         expected_slice_box...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `expected_logits`

Occurrences: 6

Context: ...uts.logits.shape, expected_shape_logits)          expected_logits = torch.tensor(             [                 [-9...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `expected_scores`

Occurrences: 2

Context: ...get_sizes=[image.size[::-1]]         )[0]         expected_scores = torch.tensor([0.7999, 0.7895, 0.6332, 0.4719, 0...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...eformableDetrForObjectDetection":                 expected_shape = (                     self.model_tester.batch_s...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `expected_shape_boxes`

Occurrences: 4

Context: ..., expected_logits, rtol=2e-4, atol=2e-4)          expected_shape_boxes = torch.Size((1, model.config.num_queries, 4))   ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `expected_shape_logits`

Occurrences: 4

Context: ...utputs = model(pixel_values, pixel_mask)          expected_shape_logits = torch.Size((1, model.config.num_queries, model....

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `expected_slice_boxes`

Occurrences: 2

Context: ...   expected_labels = [17, 17, 75, 75, 63]         expected_slice_boxes = torch.tensor([16.5028, 52.8391, 318.2544, 470.7...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...rocessor(self):         return AutoImageProcessor.from_pretrained("SenseTime/deformable-detr") if is_vision_availab...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `functools`

Occurrences: 1

Context: ...  import inspect import math import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...     labels.append(target)          config = self.get_config()         return config, pixel_values, pixel_mask...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...test.skip(reason="Deformable DETR does not have a get_input_embeddings method")     def test_model_get_set_embeddings(se...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `gpu_outputs`

Occurrences: 2

Context: ...evice)          with torch.no_grad():             gpu_outputs = model(pixel_values.to(torch_device), pixel_mask...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...   config_class=DeformableDetrConfig,             has_text_modality=False,             common_properties=["num_channe...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ion_heads=8,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `hidden_sizes`

Occurrences: 1

Context: ...ls=3,             embeddings_size=10,             hidden_sizes=[10, 20, 30, 40],             depths=[1, 1, 2, 1]...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `image_processor`

Occurrences: 7

Context: ...eTime/deformable-detr").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...  num_queries=12,         num_channels=3,         image_size=196,         n_targets=8,         num_labels=91, ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `inputs_dict`

Occurrences: 46

Context: ...labels = self.prepare_config_and_inputs()         inputs_dict = {"pixel_values": pixel_values, "pixel_mask": pi...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...nittest.skip(reason="Deformable DETR does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...for the PyTorch Deformable DETR model."""  import inspect import math import unittest from functools import...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `intermediate_channel_sizes`

Occurrences: 4

Context: ...assertEqual(len(model.model.backbone.conv_encoder.intermediate_channel_sizes), 4)             else:                 # Confirm ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=8,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True      test_missing_keys = False     test_to...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ormers import DeformableDetrConfig, ResNetConfig, is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...lf,         parent,         batch_size=8,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ableDetrConfig, ResNetConfig, is_torch_available, is_vision_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...l_values)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.num_queries, self.h...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `math`

Occurrences: 5

Context: ... Deformable DETR model."""  import inspect import math import unittest from functools import cached_prop...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `model_class`

Occurrences: 53

Context: ...els     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `model_tester`

Occurrences: 47

Context: ...  labels = []                 for i in range(self.model_tester.batch_size):                     target = {}     ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `n_targets`

Occurrences: 9

Context: ...  num_channels=3,         image_size=196,         n_targets=8,         num_labels=91,         num_feature_lev...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `no_grad`

Occurrences: 10

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=8,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...dropout_prob=0.1,         num_queries=12,         num_channels=3,         image_size=196,         n_targets=8,  ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `num_feature_levels`

Occurrences: 8

Context: ...      n_targets=8,         num_labels=91,         num_feature_levels=4,         encoder_n_points=2,         decoder_n_...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `num_hidden_layers`

Occurrences: 11

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=8,         interme...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `num_hidden_states_types`

Occurrences: 2

Context: ...ass))              if hasattr(self.model_tester, "num_hidden_states_types"):                 added_hidden_states = self.mod...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `num_labels`

Occurrences: 13

Context: ...     image_size=196,         n_targets=8,         num_labels=91,         num_feature_levels=4,         encoder...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `num_queries`

Occurrences: 19

Context: ...        attention_probs_dropout_prob=0.1,         num_queries=12,         num_channels=3,         image_size=19...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...act="relu",             num_labels=3,             out_features=["stage2", "stage3", "stage4"],             out_i...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `out_indices`

Occurrences: 7

Context: ...tures=["stage2", "stage3", "stage4"],             out_indices=[2, 3, 4],         )         return DeformableDet...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...nts,                 ],             )             out_len = len(outputs)              correct_outlen = 8   ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `output_attentions`

Occurrences: 9

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ectDetection) if is_torch_available() else ()     pipeline_model_mapping = (         {"image-feature-extraction": Deformab...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `pixel_mask`

Occurrences: 25

Context: ...nels, self.image_size, self.image_size])          pixel_mask = torch.ones([self.batch_size, self.image_size, s...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `pixel_values`

Occurrences: 27

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ... postprocessing         results = image_processor.post_process_object_detection(             outputs, threshold=0.3, target_sizes...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `pred_boxes`

Occurrences: 7

Context: ...m_labels))         self.parent.assertEqual(result.pred_boxes.shape, (self.batch_size, self.num_queries, 4))   ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `pred_logits`

Occurrences: 1

Context: ...ning             # Object Detection model returns pred_logits and pred_boxes             if model_class.__name_...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...lf.decoder_seq_length = self.num_queries      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 11

Context: ...use_pretrained_backbone=False,         )      def prepare_config_and_inputs_for_common(self):         config, pixel_values, pixel_mask, ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `recursive_check`

Occurrences: 4

Context: ...dditional_kwargs).to_tuple()                  def recursive_check(tuple_object, dict_object):                     i...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `require_timm`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_timm,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mers.testing_utils import (     require_timm,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...import (     require_timm,     require_torch,     require_torch_accelerator,     require_torch_bf16,     require_vision,     ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...re_torch_accelerator,     require_torch_bf16,     require_vision,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `resnet_config`

Occurrences: 2

Context: ...l_mask, labels      def get_config(self):         resnet_config = ResNetConfig(             num_channels=3,      ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `retain_grad`

Occurrences: 5

Context: ...hidden_states_attentions(self):         # removed retain_grad and grad on decoder_hidden_states, as queries don...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(encoder_hidde...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `return_labels`

Occurrences: 16

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...         encoding = image_processor(images=image, return_tensors="pt").to(torch_device)         pixel_values = enc...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_deformable_detr_model(self):     ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions              self.as...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...s"] = labels          return inputs_dict      def setUp(self):         self.model_tester = DeformableDetr...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `set_nan_tensor_to_zero`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def set_nan_tensor_to_zero(t):             t[t != t] = 0             return ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...ct_detection(             outputs, threshold=0.3, target_sizes=[image.size[::-1]]         )[0]         expected_...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...eed_forward_chunking(self):         pass      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...", "decoder_attention_heads"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...re_vision,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_deformable_detr_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_deformable_detr_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_deformable_detr_object_detection_head_model`

Occurrences: 1

Context: ...eformable_detr_model(*config_and_inputs)      def test_deformable_detr_object_detection_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_different_timm_backbone`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_different_timm_backbone(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...eed forward chunking is not implemented")     def test_feed_forward_chunking(self):         pass      def test_attention_outpu...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_forward_auxiliary_loss`

Occurrences: 1

Context: ...f.assertIsNotNone(cross_attentions.grad)      def test_forward_auxiliary_loss(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...self.model_tester.num_hidden_layers - 1)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...formable DETR is not a generative model")     def test_generate_without_input_ids(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_hf_backbone`

Occurrences: 1

Context: ...4)              self.assertTrue(outputs)      def test_hf_backbone(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_inference_object_detection_head`

Occurrences: 1

Context: ...etr") if is_vision_available() else None      def test_inference_object_detection_head(self):         model = DeformableDetrForObjectDet...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_inference_object_detection_head_equivalence_cpu_accelerator`

Occurrences: 1

Context: ...tol=2e-4)      @require_torch_accelerator     def test_inference_object_detection_head_equivalence_cpu_accelerator(self):         image_processor = self.default_ima...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_inference_object_detection_head_with_box_refine_two_stage`

Occurrences: 1

Context: ...ected_slice_boxes, rtol=2e-4, atol=2e-4)      def test_inference_object_detection_head_with_box_refine_two_stage(self):         model = DeformableDetrForObjectDet...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ormable DETR does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...ormable DETR does not use inputs_embeds")     def test_inputs_embeds_matches_input_ids(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ... else {}     )     is_encoder_decoder = True      test_missing_keys = False     test_torch_exportable = True      # s...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ... not have a get_input_embeddings method")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...points,                 ],             )      def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...able DETR does not use token embeddings")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip(reason="F...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ..."output_attentions": True}             )      def test_retain_grad_hidden_states_attentions(self):         # removed retain_grad and grad on ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...decoder = True      test_missing_keys = False     test_torch_exportable = True      # special case for head models     de...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `test_two_stage_training`

Occurrences: 1

Context: ...4)              self.assertTrue(outputs)      def test_two_stage_training(self):         model_class = DeformableDetrForObj...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import (     require_timm,     require_torch,    ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ct_inputs, return_dict=True, **additional_kwargs).to_tuple()                  def recursive_check(tuple_obje...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `torch`

Occurrences: 50

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import DeformableDetrForOb...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `torch_device`

Occurrences: 38

Context: ...ire_torch_bf16,     require_vision,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ttest from functools import cached_property  from transformers import DeformableDetrConfig, ResNetConfig, is_tor...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.testing_utils import (     require_timm,     require_torch,    ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `tuple_inputs`

Occurrences: 16

Context: ...   return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `tuple_iterable_value`

Occurrences: 4

Context: ...ject, (list, tuple)):                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `tuple_object`

Occurrences: 10

Context: ...).to_tuple()                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `two_stage`

Occurrences: 1

Context: ...         config.return_dict = True         config.two_stage = True         config.auxiliary_loss = True      ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...DETR model."""  import inspect import math import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...  batch_size=8,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 2

Context: ...       backbone_config=resnet_config,             use_pretrained_backbone=False,         )      def prepare_config_and_inpu...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `use_timm_backbone`

Occurrences: 3

Context: ...coder_n_points=self.decoder_n_points,             use_timm_backbone=False,             backbone=None,             bac...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

### `with_box_refine`

Occurrences: 1

Context: ...      config.auxiliary_loss = True         config.with_box_refine = True          model = model_class(config)      ...

[View in documentation](test_modeling_deformable_detr.py_docs.md)

