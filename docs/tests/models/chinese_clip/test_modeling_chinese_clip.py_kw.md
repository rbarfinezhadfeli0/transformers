# Keywords: test_modeling_chinese_clip.py

**File**: `tests/models/chinese_clip/test_modeling_chinese_clip.py`
**Keywords extracted**: 153

---

## Keyword Index

### `ChineseCLIPConfig`

Occurrences: 2

Context: ...ittest  import requests  from transformers import ChineseCLIPConfig, ChineseCLIPTextConfig, ChineseCLIPVisionConfig f...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `ChineseCLIPModelIntegrationTest`

Occurrences: 1

Context: ... return im   @require_vision @require_torch class ChineseCLIPModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `ChineseCLIPModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ChineseCLIPModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `ChineseCLIPModelTester`

Occurrences: 2

Context: ...name)         self.assertIsNotNone(model)   class ChineseCLIPModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `ChineseCLIPProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import ChineseCLIPProcessor   class ChineseCLIPTextModelTester:     def __ini...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `ChineseCLIPTextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ChineseCLIPTextModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `ChineseCLIPTextModelTester`

Occurrences: 3

Context: ... transformers import ChineseCLIPProcessor   class ChineseCLIPTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `ChineseCLIPVisionModelTest`

Occurrences: 1

Context: ..._false(self):         pass   @require_torch class ChineseCLIPVisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `ChineseCLIPVisionModelTester`

Occurrences: 3

Context: ..._mask}         return config, inputs_dict   class ChineseCLIPVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `ForPreTraining`

Occurrences: 1

Context: ...torch_available() else ()      # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dic...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `Image`

Occurrences: 3

Context: ...)   if is_vision_available():     from PIL import Image      from transformers import ChineseCLIPProcesso...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `ModelTesterMixin`

Occurrences: 4

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Chinese-CLIP model."""  import inspect import uni...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...ineseCLIPTextModelTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (ChineseCLIPTextModel,)...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...return value error         with self.assertRaises(ValueError, msg="doesn't match model"):             with tor...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...essor   class ChineseCLIPTextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...  # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...    encoder_attention_mask,     ):         config.add_cross_attention = True         model = ChineseCLIPTextModel(confi...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...delTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (ChineseCLIPTextModel,) if is_torch_available()...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...01]], device=torch_device)          torch.testing.assert_close(probs, expected_probs, rtol=5e-3, atol=5e-3)     ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `batch_size`

Occurrences: 31

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.is_training = is_training      ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `choice_labels`

Occurrences: 10

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=ChineseCLIPTextConfig, hidden_size=37)      def t...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...r = ChineseCLIPTextModelTester(self)         self.config_tester = ConfigTester(self, config_class=ChineseCLIPText...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ...       encoder_attention_mask,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `create_and_check_model_as_decoder`

Occurrences: 3

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_model_as_decoder(         self,         config,         input_ids,...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...  model_name, size={"height": 180, "width": 180}, crop_size={"height": 180, "width": 180}         )          ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `encoder_attention_mask`

Occurrences: 7

Context: ...size, self.seq_length, self.hidden_size])         encoder_attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `encoder_hidden_states`

Occurrences: 9

Context: ...nputs()          config.is_decoder = True         encoder_hidden_states = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `expected_probs`

Occurrences: 2

Context: ...= outputs.logits_per_image.softmax(dim=1)         expected_probs = torch.tensor([[1.2686e-03, 5.4499e-02, 6.7968e-...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...coding=True)          # verify the logits         expected_shape = torch.Size((1, 122, 768))          self.assertE...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...last_hidden_state.shape, expected_shape)          expected_slice = torch.tensor(             [[-0.3990, 0.2983, -0...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...ase-patch16"         model = ChineseCLIPTextModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `get_config`

Occurrences: 8

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...VisionConfig from transformers.models.auto import get_values from transformers.testing_utils import require_to...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...      self, config_class=ChineseCLIPVisionConfig, has_text_modality=False, hidden_size=37         )      def test_con...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `hidden_size`

Occurrences: 19

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ..._pretrained(model_name).to(torch_device)          image_processor = ChineseCLIPProcessor.from_pretrained(          ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...f,         parent,         batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `input_ids`

Occurrences: 27

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `input_mask`

Occurrences: 16

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `inputs_dict`

Occurrences: 12

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ommon.py, as CHINESE_CLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...te for the PyTorch Chinese-CLIP model."""  import inspect import unittest  import requests  from transforme...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 3

Context: ...pos_encoding(self):         # ViT models have an `interpolate_pos_encoding` argument in their forward method,         # allo...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `interpolate_pos_encodiung`

Occurrences: 1

Context: ... return_tensors="pt").to(torch_device)          # interpolate_pos_encodiung false should return value error         with self...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `is_training`

Occurrences: 9

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `logits_per_image`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.logits_per_image.shape, (self.vision_model_tester.batch_size, self...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `logits_per_text`

Occurrences: 2

Context: ...      self.parent.assertEqual(             result.logits_per_text.shape, (self.text_model_tester.batch_size, self.v...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `model_class`

Occurrences: 7

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `model_name`

Occurrences: 12

Context: ...    def test_model_from_pretrained(self):         model_name = "OFA-Sys/chinese-clip-vit-base-patch16"        ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `model_tester`

Occurrences: 18

Context: ...labels"] = torch.zeros(                     (self.model_tester.batch_size, self.model_tester.seq_length), dtype=...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `next_sentence_label`

Occurrences: 1

Context: ...ce                 )                 inputs_dict["next_sentence_label"] = torch.zeros(                     self.model_t...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...    batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...seCLIPModel,) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": ChineseCLIPModel} if is_...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `pooler_output`

Occurrences: 3

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 12

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...pe, (self.batch_size, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 3

Context: ..._range=self.initializer_range,         )      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...ill verify our results on an image of Pikachu def prepare_img():     url = "https://clip-cn-beijing.oss-cn-beij...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `projection_dim`

Occurrences: 6

Context: ...is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `requests`

Occurrences: 2

Context: ...model."""  import inspect import unittest  import requests  from transformers import ChineseCLIPConfig, Chin...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...get_values from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...       "pixel_values": pixel_values,             "return_loss": True,         }         return config, inputs_d...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...妙蛙种子", "小火龙", "皮卡丘"], images=image, padding=True, return_tensors="pt"         ).to(torch_device)          # forwar...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `seq_length`

Occurrences: 14

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `sequence_labels`

Occurrences: 10

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...            )         return inputs_dict      def setUp(self):         self.model_tester = ChineseCLIPTex...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...) else {}      test_resize_embeddings = False     test_attention_outputs = False      def setUp(self):         text_kwargs...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...s=ChineseCLIPTextConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...tes is tested in individual model tests")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         model_name = "OFA-Sys/chinese-clip...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ...d_probs, rtol=5e-3, atol=5e-3)      @slow     def test_inference_interpolate_pos_encoding(self):         # ViT models have an `interpolate_...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_inputs_embeds`

Occurrences: 2

Context: ...CHINESE_CLIP does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_model`

Occurrences: 3

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_model_as_decoder`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_as_decoder(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_model_as_decoder_with_default_input_mask`

Occurrences: 1

Context: ...eck_model_as_decoder(*config_and_inputs)      def test_model_as_decoder_with_default_input_mask(self):         (             config,             ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 3

Context: ...oder_attention_mask,         )      @slow     def test_model_from_pretrained(self):         model_name = "OFA-Sys/chinese-clip...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...rad is tested in individual model tests")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_training`

Occurrences: 2

Context: ...ssertIsNotNone(model)      @unittest.skip     def test_training(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 2

Context: ...g(self):         pass      @unittest.skip     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass   @require_torch class Chines...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...  )          image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         inputs = image_pr...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...f):         return ChineseCLIPConfig(             text_config=self.text_model_tester.get_config().to_dict(),   ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `text_kwargs`

Occurrences: 6

Context: ...seCLIPModelTester:     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):     ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `text_model_tester`

Occurrences: 6

Context: ...s = {}          self.parent = parent         self.text_model_tester = ChineseCLIPTextModelTester(parent, **text_kwarg...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...  text_config=self.text_model_tester.get_config().to_dict(),             vision_config=self.vision_model_te...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `token_labels`

Occurrences: 10

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `token_type_ids`

Occurrences: 29

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `torch`

Occurrences: 18

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...rt inspect import unittest  import requests  from transformers import ChineseCLIPConfig, ChineseCLIPTextConfig, ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...ineseCLIPTextConfig, ChineseCLIPVisionConfig from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `unittest`

Occurrences: 18

Context: ...rch Chinese-CLIP model."""  import inspect import unittest  import requests  from transformers import Chines...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `use_labels`

Occurrences: 5

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, pixel_values = self.vision_model_tester.prepare_...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `vision_kwargs`

Occurrences: 6

Context: ...     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):         if text_kwargs i...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `vision_model_output`

Occurrences: 2

Context: ...((1, 122, 768))          self.assertEqual(outputs.vision_model_output.last_hidden_state.shape, expected_shape)         ...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `vision_model_tester`

Occurrences: 5

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = ChineseCLIPVisionModelTester(parent, **vision_k...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_chinese_clip.py_docs.md)

