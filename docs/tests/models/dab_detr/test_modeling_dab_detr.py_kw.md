# Keywords: test_modeling_dab_detr.py

**File**: `tests/models/dab_detr/test_modeling_dab_detr.py`
**Keywords extracted**: 213

---

## Keyword Index

### `ConditionalDetrImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import ConditionalDetrImageProcessor   class DabDetrModelTester:     def __init__(    ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `DabDetrConfig`

Occurrences: 3

Context: ... import cached_property  from transformers import DabDetrConfig, ResNetConfig, is_torch_available, is_vision_avai...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `DabDetrForObjectDetection`

Occurrences: 7

Context: ...onal as F      from transformers import (         DabDetrForObjectDetection,         DabDetrModel,     )   if is_vision_avail...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `DabDetrModel`

Occurrences: 5

Context: ...port (         DabDetrForObjectDetection,         DabDetrModel,     )   if is_vision_available():     from PIL i...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `DabDetrModelIntegrationTests`

Occurrences: 1

Context: ...image   @require_timm @require_vision @slow class DabDetrModelIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `DabDetrModelTest`

Occurrences: 1

Context: ...ize, self.num_queries, 4))   @require_torch class DabDetrModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `DabDetrModelTester`

Occurrences: 2

Context: ...mers import ConditionalDetrImageProcessor   class DabDetrModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `Image`

Occurrences: 2

Context: ...)   if is_vision_available():     from PIL import Image      from transformers import ConditionalDetrImag...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `ModelTester`

Occurrences: 1

Context: ...er.is_training:             self.skipTest(reason="ModelTester is not configured to run training tests")        ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `ObjectDetection`

Occurrences: 1

Context: ...raining tests")          # We only have loss with ObjectDetection         model_class = self.all_model_classes[-1] ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     i...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...tions under the License. """Testing suite for the PyTorch DAB-DETR model."""  import inspect import math im...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `ResNetConfig`

Occurrences: 2

Context: ...property  from transformers import DabDetrConfig, ResNetConfig, is_torch_available, is_vision_available from tra...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (DabDetrModel, DabDetrF...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...mageProcessor   class DabDetrModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `_prepare_for_class`

Occurrences: 25

Context: ... True      # special case for head models     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `added_hidden_states`

Occurrences: 4

Context: ...ster, "num_hidden_states_types"):                 added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `all_model_classes`

Occurrences: 10

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (DabDetrModel, DabDetrForObjectDetection) if is...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `arg_names`

Occurrences: 4

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ...      else:                         torch.testing.assert_close(                             set_nan_tensor_to_ze...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             nu...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         num_queries=12,         num_channels...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `auxiliary_loss`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.auxiliary_loss = True          # only test for object detection ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `auxiliary_outputs`

Occurrences: 2

Context: ...inputs)              self.assertIsNotNone(outputs.auxiliary_outputs)             self.assertEqual(len(outputs.auxilia...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `backbone_config`

Occurrences: 2

Context: ...             use_timm_backbone=False,             backbone_config=resnet_config,             backbone=None,        ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `backbone_kwargs`

Occurrences: 1

Context: ...   config.use_timm_backbone = True         config.backbone_kwargs = {"out_indices": [2, 3, 4]}          for model_c...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...f __init__(         self,         parent,         batch_size=8,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `batched_input`

Occurrences: 6

Context: ... """          def get_tensor_equivalence_function(batched_input):             # models operating on continuous sp...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `batched_input_prepared`

Occurrences: 3

Context: ...d_inputs_for_model_class(model_class)             batched_input_prepared = self._prepare_for_class(batched_input, model_cl...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `batched_object`

Occurrences: 9

Context: ...(tensor1 - tensor2))          def recursive_check(batched_object, single_row_object, model_name, key):            ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `batched_object_value`

Occurrences: 4

Context: ...tched_object, (list, tuple)):                 for batched_object_value, single_row_object_value in zip(batched_object, s...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `batched_row`

Occurrences: 5

Context: ...index in single_row_object.shape]                 batched_row = batched_object[slice_ids]                 self....

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...import math import unittest from functools import cached_property  from transformers import DabDetrConfig, ResNetCo...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `check_equivalence`

Occurrences: 8

Context: ...  t[t != t] = 0             return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `chunk_length`

Occurrences: 3

Context: ...th                 if hasattr(self.model_tester, "chunk_length") and self.model_tester.chunk_length > 1:        ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `class_labels`

Occurrences: 2

Context: ...              target = {}                 target["class_labels"] = torch.randint(                     high=self....

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...sts()      def test_dab_detr_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=DabDetrConfig, has_text_modality=False)      def ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...el_tester = DabDetrModelTester(self)         self.config_tester = ConfigTester(self, config_class=DabDetrConfig, ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `conv_encoder`

Occurrences: 2

Context: ...        self.assertEqual(len(model.model.backbone.conv_encoder.intermediate_channel_sizes), 3)             else:...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `correct_outlen`

Occurrences: 4

Context: ...      if self.is_encoder_decoder:                 correct_outlen = 6                  # loss is at first position ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `cos_similarity`

Occurrences: 1

Context: ...rts from zero-init queries to decoder, leading to cos_similarity = `nan`                 if hasattr(self, "zero_in...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `cosine_similarity`

Occurrences: 1

Context: ...a tensor1, tensor2: (                     1.0 - F.cosine_similarity(tensor1.float().flatten(), tensor2.float().flatte...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `create_and_check_dab_detr_model`

Occurrences: 2

Context: ...mask}         return config, inputs_dict      def create_and_check_dab_detr_model(self, config, pixel_values, pixel_mask, labels): ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `create_and_check_dab_detr_object_detection_head_model`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def create_and_check_dab_detr_object_detection_head_model(self, config, pixel_values, pixel_mask, labels): ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `cross_attentions`

Occurrences: 9

Context: ...               # cross attentions                 cross_attentions = outputs.cross_attentions                 self.a...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...ected_arg_names = ["pixel_values", "pixel_mask", "decoder_attention_mask"]                 self.assertListEqual(arg_names[...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `decoder_attentions`

Occurrences: 9

Context: ...             # decoder attentions                 decoder_attentions = outputs.decoder_attentions                 self...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `decoder_hidden_states`

Occurrences: 4

Context: ..._decoder:                 hidden_states = outputs.decoder_hidden_states                  self.assertIsInstance(hidden_sta...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `decoder_key_length`

Occurrences: 2

Context: ...th = self.model_tester.encoder_seq_length         decoder_key_length = self.model_tester.decoder_seq_length         en...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `decoder_seq_length`

Occurrences: 10

Context: ... 32) * math.ceil(self.max_size / 32)         self.decoder_seq_length = self.num_queries      def prepare_config_and_in...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `default_image_processor`

Occurrences: 3

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return ConditionalDetrImageProcess...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `dict_inputs`

Occurrences: 16

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `dict_iterable_value`

Occurrences: 4

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `dict_object`

Occurrences: 7

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `embeddings_size`

Occurrences: 1

Context: ...etConfig(             num_channels=3,             embeddings_size=10,             hidden_sizes=[10, 20, 30, 40],   ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `encoder_attentions`

Occurrences: 7

Context: ...t, model_class))             attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `encoder_hidden_states`

Occurrences: 6

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `encoder_key_length`

Occurrences: 4

Context: ...th = self.model_tester.decoder_seq_length         encoder_key_length = self.model_tester.encoder_seq_length          f...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...decoder:                 # decoder_hidden_states, encoder_last_hidden_state, encoder_hidden_states                 added_hidd...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...        hidden_size=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `encoder_seq_length`

Occurrences: 8

Context: ... length for both encoder and decoder         self.encoder_seq_length = math.ceil(self.min_size / 32) * math.ceil(self....

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `expected_arg_names`

Occurrences: 5

Context: ... model.config.is_encoder_decoder:                 expected_arg_names = ["pixel_values", "pixel_mask", "decoder_attenti...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `expected_boxes`

Occurrences: 2

Context: ...   expected_labels = [17, 75, 17, 75, 63]         expected_boxes = torch.tensor([14.6931, 49.3886, 320.5176, 469.2...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `expected_labels`

Occurrences: 2

Context: ...0.8554, 0.6080, 0.5895]).to(torch_device)         expected_labels = [17, 75, 17, 75, 63]         expected_boxes = t...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `expected_scores`

Occurrences: 2

Context: ...get_sizes=[image.size[::-1]]         )[0]         expected_scores = torch.tensor([0.8732, 0.8563, 0.8554, 0.6080, 0...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ..._ == "DabDetrForObjectDetection":                 expected_shape = (                     self.model_tester.batch_s...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `expected_shape_boxes`

Occurrences: 2

Context: ...cted_slice_logits, atol=3e-4, rtol=3e-4)          expected_shape_boxes = torch.Size((1, model.config.num_queries, 4))   ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `expected_shape_logits`

Occurrences: 2

Context: ...        # verify logits + box predictions         expected_shape_logits = torch.Size((1, model.config.num_queries, model....

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ....last_hidden_state.shape, expected_shape)         expected_slice = torch.tensor(             [                 [-0...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `expected_slice_boxes`

Occurrences: 2

Context: ...s.pred_boxes.shape, expected_shape_boxes)         expected_slice_boxes = torch.tensor(             [                 [0....

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `expected_slice_logits`

Occurrences: 2

Context: ...puts.logits.shape, expected_shape_logits)         expected_slice_logits = torch.tensor(             [                 [-1...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...lf):         return ConditionalDetrImageProcessor.from_pretrained(CHECKPOINT) if is_vision_available() else None   ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `functools`

Occurrences: 1

Context: ...  import inspect import math import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...     labels.append(target)          config = self.get_config()         return config, pixel_values, pixel_mask...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...      @unittest.skip(reason="DETR does not have a get_input_embeddings method")     def test_model_common_attributes(sel...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `get_tensor_equivalence_function`

Occurrences: 2

Context: ...issuecomment-1775317535)         """          def get_tensor_equivalence_function(batched_input):             # models operating on...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...utput_hidden_states": True})              if self.has_attentions:                 tuple_inputs = self._prepare_for...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... = ConfigTester(self, config_class=DabDetrConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ion_heads=8,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `hidden_sizes`

Occurrences: 1

Context: ...ls=3,             embeddings_size=10,             hidden_sizes=[10, 20, 30, 40],             depths=[1, 1, 2, 1]...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `hidden_states`

Occurrences: 10

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ..._pretrained(CHECKPOINT).to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ch models, similar to `diffusers`             if "input_ids" not in batched_input:                 return lam...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `inputs_dict`

Occurrences: 48

Context: ...labels = self.prepare_config_and_inputs()         inputs_dict = {"pixel_values": pixel_values, "pixel_mask": pi...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...ass      @unittest.skip(reason="DETR does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `inspect`

Occurrences: 2

Context: ... suite for the PyTorch DAB-DETR model."""  import inspect import math import unittest from functools import...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `intermediate_channel_sizes`

Occurrences: 2

Context: ...assertEqual(len(model.model.backbone.conv_encoder.intermediate_channel_sizes), 3)             else:                 # Confirm ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=8,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `is_encoder_decoder`

Occurrences: 9

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True      test_missing_keys = False     zero_in...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ... transformers import DabDetrConfig, ResNetConfig, is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...lf,         parent,         batch_size=8,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ... DabDetrConfig, ResNetConfig, is_torch_available, is_vision_available from transformers.testing_utils import require_ti...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.decoder_seq_length,...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `math`

Occurrences: 3

Context: ...PyTorch DAB-DETR model."""  import inspect import math import unittest from functools import cached_prop...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `max_size`

Occurrences: 8

Context: ...    num_channels=3,         min_size=200,         max_size=200,         n_targets=8,         num_labels=91, ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `min_size`

Occurrences: 8

Context: ...  num_queries=12,         num_channels=3,         min_size=200,         max_size=200,         n_targets=8,  ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `model_batched_output`

Occurrences: 8

Context: ...            with torch.no_grad():                 model_batched_output = model(**batched_input_prepared)                ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `model_class`

Occurrences: 52

Context: ...els     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `model_name`

Occurrences: 10

Context: ...ecursive_check(batched_object, single_row_object, model_name, key):             if isinstance(batched_object, ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `model_output`

Occurrences: 2

Context: ...Tensor):                 model_batched_output = {"model_output": model_batched_output}                 model_row...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `model_row_output`

Occurrences: 6

Context: ...= model(**batched_input_prepared)                 model_row_output = model(**single_row_input)              if isins...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `model_tester`

Occurrences: 55

Context: ...  labels = []                 for i in range(self.model_tester.batch_size):                     target = {}     ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `n_targets`

Occurrences: 9

Context: ...      min_size=200,         max_size=200,         n_targets=8,         num_labels=91,     ):         self.par...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `no_grad`

Occurrences: 9

Context: ...ts, additional_kwargs={}):             with torch.no_grad():                 tuple_output = model(**tuple_i...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=8,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...dropout_prob=0.1,         num_queries=12,         num_channels=3,         min_size=200,         max_size=200,   ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=8,         interme...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `num_hidden_states_types`

Occurrences: 2

Context: ...ass))              if hasattr(self.model_tester, "num_hidden_states_types"):                 added_hidden_states = self.mod...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `num_labels`

Occurrences: 11

Context: ...       max_size=200,         n_targets=8,         num_labels=91,     ):         self.parent = parent         s...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `num_queries`

Occurrences: 13

Context: ...        attention_probs_dropout_prob=0.1,         num_queries=12,         num_channels=3,         min_size=200,...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...act="relu",             num_labels=3,             out_features=["stage2", "stage3", "stage4"],             out_i...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `out_indices`

Occurrences: 4

Context: ...tures=["stage2", "stage3", "stage4"],             out_indices=[2, 3, 4],         )         return DabDetrConfig...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...h, encoder_key_length],             )             out_len = len(outputs)             if self.is_encoder_dec...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `output_attentions`

Occurrences: 9

Context: ...k_equivalence(model, tuple_inputs, dict_inputs, {"output_attentions": True})                  tuple_inputs = self._pr...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `output_hidden_states`

Occurrences: 13

Context: ...k_equivalence(model, tuple_inputs, dict_inputs, {"output_hidden_states": True})              tuple_inputs = self._prepar...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ... # loss is added to beginning                 if "past_key_values" in outputs:                     correct_outlen +...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ectDetection) if is_torch_available() else ()     pipeline_model_mapping = (         {             "image-feature-extracti...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `pixel_mask`

Occurrences: 13

Context: ...channels, self.min_size, self.max_size])          pixel_mask = torch.ones([self.batch_size, self.min_size, sel...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `pixel_values`

Occurrences: 22

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ... postprocessing         results = image_processor.post_process_object_detection(             outputs, threshold=0.3, target_sizes...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `pred_boxes`

Occurrences: 4

Context: ...m_labels))         self.parent.assertEqual(result.pred_boxes.shape, (self.batch_size, self.num_queries, 4))   ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...lf.decoder_seq_length = self.num_queries      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 10

Context: ...use_pretrained_backbone=False,         )      def prepare_config_and_inputs_for_common(self):         config, pixel_values, pixel_mask, ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `prepare_config_and_inputs_for_model_class`

Occurrences: 2

Context: ...name__             if hasattr(self.model_tester, "prepare_config_and_inputs_for_model_class"):                 config, batched_input = self.m...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `prepare_img`

Occurrences: 3

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `recursive_check`

Occurrences: 8

Context: ...dditional_kwargs).to_tuple()                  def recursive_check(tuple_object, dict_object):                     i...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `require_timm`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_timm, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...m transformers.testing_utils import require_timm, require_torch, require_vision, slow, torch_device  from ...test...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...testing_utils import require_timm, require_torch, require_vision, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `resnet_config`

Occurrences: 2

Context: ...l_mask, labels      def get_config(self):         resnet_config = ResNetConfig(             num_channels=3,      ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `retain_grad`

Occurrences: 5

Context: ...hidden_states_attentions(self):         # removed retain_grad and grad on decoder_hidden_states, as queries don...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(encoder_hidde...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...             tuple_output = model(**tuple_inputs, return_dict=False, **additional_kwargs)                 dict_...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `return_labels`

Occurrences: 14

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...         encoding = image_processor(images=image, return_tensors="pt").to(torch_device)          with torch.no_gra...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_dab_detr_model(self):         con...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...den_states), expected_num_layers)                 seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...el_tester, "encoder_seq_length"):                 seq_length = self.model_tester.encoder_seq_length           ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...s"] = labels          return inputs_dict      def setUp(self):         self.model_tester = DabDetrModelTe...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `set_nan_tensor_to_zero`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def set_nan_tensor_to_zero(t):             print(t)             t[t != t] = ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `single_batch_shape`

Occurrences: 2

Context: ... value.shape[0] == batch_size                     single_batch_shape = value.shape[0] // batch_size                   ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `single_row_input`

Occurrences: 4

Context: ...h_size = self.model_tester.batch_size             single_row_input = {}             for key, value in batched_input_...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `single_row_object`

Occurrences: 8

Context: ...r2))          def recursive_check(batched_object, single_row_object, model_name, key):             if isinstance(batc...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `single_row_object_value`

Occurrences: 4

Context: ...uple)):                 for batched_object_value, single_row_object_value in zip(batched_object, single_row_object):       ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `slice_ids`

Occurrences: 2

Context: ...(N, M) would need to index [0, 0]                 slice_ids = [slice(0, index) for index in single_row_object...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...ct_detection(             outputs, threshold=0.3, target_sizes=[image.size[::-1]]         )[0]         expected_...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ... model_row_output[key], model_name, key)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ... of 3 because sometimes it threw an error     def test_batching_equivalence(self):         """         Tests that the model s...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...=DabDetrConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...orch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_dab_detr_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_dab_detr_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_dab_detr_object_detection_head_model`

Occurrences: 1

Context: ...check_dab_detr_model(*config_and_inputs)      def test_dab_detr_object_detection_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_different_timm_backbone`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_different_timm_backbone(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_forward_auxiliary_loss`

Occurrences: 1

Context: ...f.assertIsNotNone(cross_attentions.grad)      def test_forward_auxiliary_loss(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...l(**inputs).loss         loss.backward()      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...(reason="DETR is not a generative model")     def test_generate_without_input_ids(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...put_attentions": True}                 )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...OINT) if is_vision_available() else None      def test_inference_no_head(self):         model = DabDetrModel.from_pretrain...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_inference_object_detection_head`

Occurrences: 1

Context: ...], expected_slice, atol=2e-4, rtol=2e-4)      def test_inference_object_detection_head(self):         model = DabDetrForObjectDetection....

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...reason="DETR does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...reason="DETR does not use inputs_embeds")     def test_inputs_embeds_matches_input_ids(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ... else {}     )     is_encoder_decoder = True      test_missing_keys = False     zero_init_hidden_state = True     tes...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_model_common_attributes`

Occurrences: 1

Context: ... not have a get_input_embeddings method")     def test_model_common_attributes(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...reason="DETR does not use inputs_embeds")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...embeddings(self):         pass      @slow     def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...misaligned address` with PyTorch 2.0.0.")     def test_multi_gpu_data_parallel_forward(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...son="DETR does not use token embeddings")     def test_resize_tokens_embeddings(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...ngth, encoder_key_length],             )      def test_retain_grad_hidden_states_attentions(self):         # removed retain_grad and grad on ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...eys = False     zero_init_hidden_state = True     test_torch_exportable = True      # special case for head models     de...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...self.model_tester.num_hidden_layers - 1)      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import require_timm, require_torch, require_visio...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ct_inputs, return_dict=True, **additional_kwargs).to_tuple()                  def recursive_check(tuple_obje...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `torch`

Occurrences: 50

Context: ...TesterMixin   if is_torch_available():     import torch     import torch.nn.functional as F      from tra...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...is_torch_available():     import torch     import torch.nn.functional as F      from transformers import (         DabD...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `torch_device`

Occurrences: 30

Context: ...equire_timm, require_torch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers import DabDetrConfig, ResNetConfig, is_torch_avai...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.testing_utils import require_timm, require_torch, require_visio...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `tuple_inputs`

Occurrences: 16

Context: ...   return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `tuple_iterable_value`

Occurrences: 4

Context: ...ject, (list, tuple)):                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `tuple_object`

Occurrences: 10

Context: ...).to_tuple()                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...DETR model."""  import inspect import math import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...  batch_size=8,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ...et_config,             backbone=None,             use_pretrained_backbone=False,         )      def prepare_config_and_inpu...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `use_timm_backbone`

Occurrences: 2

Context: ...          num_labels=self.num_labels,             use_timm_backbone=False,             backbone_config=resnet_config,...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `zero`

Occurrences: 1

Context: ...atched_output:                 # DETR starts from zero-init queries to decoder, leading to cos_similarit...

[View in documentation](test_modeling_dab_detr.py_docs.md)

### `zero_init_hidden_state`

Occurrences: 2

Context: ...decoder = True      test_missing_keys = False     zero_init_hidden_state = True     test_torch_exportable = True      # sp...

[View in documentation](test_modeling_dab_detr.py_docs.md)

