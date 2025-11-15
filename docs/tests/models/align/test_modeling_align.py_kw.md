# Keywords: test_modeling_align.py

**File**: `tests/models/align/test_modeling_align.py`
**Keywords extracted**: 148

---

## Keyword Index

### `AlignConfig`

Occurrences: 5

Context: ...ittest  import requests  from transformers import AlignConfig, AlignProcessor, AlignTextConfig, AlignVisionConf...

[View in documentation](test_modeling_align.py_docs.md)

### `AlignModel`

Occurrences: 7

Context: ...ort torch      from transformers import (         AlignModel,         AlignTextModel,         AlignVisionModel...

[View in documentation](test_modeling_align.py_docs.md)

### `AlignModelIntegrationTest`

Occurrences: 1

Context: ... return im   @require_vision @require_torch class AlignModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_align.py_docs.md)

### `AlignModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class AlignModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_align.py_docs.md)

### `AlignModelTester`

Occurrences: 2

Context: ...name)         self.assertIsNotNone(model)   class AlignModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_align.py_docs.md)

### `AlignProcessor`

Occurrences: 2

Context: ...t requests  from transformers import AlignConfig, AlignProcessor, AlignTextConfig, AlignVisionConfig from transfor...

[View in documentation](test_modeling_align.py_docs.md)

### `AlignTextConfig`

Occurrences: 5

Context: ... transformers import AlignConfig, AlignProcessor, AlignTextConfig, AlignVisionConfig from transformers.testing_util...

[View in documentation](test_modeling_align.py_docs.md)

### `AlignTextModel`

Occurrences: 4

Context: ...transformers import (         AlignModel,         AlignTextModel,         AlignVisionModel,     )   if is_vision_a...

[View in documentation](test_modeling_align.py_docs.md)

### `AlignTextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class AlignTextModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_align.py_docs.md)

### `AlignTextModelTester`

Occurrences: 3

Context: ...name)         self.assertIsNotNone(model)   class AlignTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_align.py_docs.md)

### `AlignVisionConfig`

Occurrences: 5

Context: ...ort AlignConfig, AlignProcessor, AlignTextConfig, AlignVisionConfig from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_align.py_docs.md)

### `AlignVisionModel`

Occurrences: 7

Context: ...      AlignModel,         AlignTextModel,         AlignVisionModel,     )   if is_vision_available():     from PIL i...

[View in documentation](test_modeling_align.py_docs.md)

### `AlignVisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class AlignVisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_align.py_docs.md)

### `AlignVisionModelTester`

Occurrences: 3

Context: ...on_available():     from PIL import Image   class AlignVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_align.py_docs.md)

### `ConfigTester`

Occurrences: 4

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_align.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_align.py_docs.md)

### `Image`

Occurrences: 2

Context: ...)   if is_vision_available():     from PIL import Image   class AlignVisionModelTester:     def __init__(...

[View in documentation](test_modeling_align.py_docs.md)

### `ModelTesterMixin`

Occurrences: 4

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_align.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_align.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_align.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch ALIGN model."""  import inspect import tempfile i...

[View in documentation](test_modeling_align.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...d AlignVisionConfig from it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretra...

[View in documentation](test_modeling_align.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...s AlignVisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_align.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...ort Image   class AlignVisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_align.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (AlignVisionModel,) if is_torch_available() els...

[View in documentation](test_modeling_align.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_align.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...679]], device=torch_device)         torch.testing.assert_close(outputs.logits_per_image, expected_logits, rtol=1...

[View in documentation](test_modeling_align.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ... ALIGN does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_align.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_align.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=32,         num_channels=3...

[View in documentation](test_modeling_align.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.is_training = is_training      ...

[View in documentation](test_modeling_align.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_align.py_docs.md)

### `common_properties`

Occurrences: 2

Context: ...ty=False,             hidden_size=37,             common_properties=["num_channels", "image_size"],         )      de...

[View in documentation](test_modeling_align.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_align.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...ter = ConfigTester(             self,             config_class=AlignVisionConfig,             has_text_modality=...

[View in documentation](test_modeling_align.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...ester = AlignVisionModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_align.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ...   hidden_act=self.hidden_act,         )      def create_and_check_model(self, config, pixel_values):         model = Alig...

[View in documentation](test_modeling_align.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_align.py_docs.md)

### `expand_ratios`

Occurrences: 5

Context: ... 2],         num_block_repeats=[1, 1, 2],         expand_ratios=[1, 6, 6],         is_training=True,         hidd...

[View in documentation](test_modeling_align.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_align.py_docs.md)

### `expected_logits`

Occurrences: 2

Context: ...inputs.pixel_values.shape[0])),         )         expected_logits = torch.tensor([[9.7093, 3.4679]], device=torch_d...

[View in documentation](test_modeling_align.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_align.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...rain/align-base"         model = AlignVisionModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_align.py_docs.md)

### `get_config`

Occurrences: 8

Context: ...age_size, self.image_size])         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_align.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     has_attentions = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_align.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...      config_class=AlignVisionConfig,             has_text_modality=False,             hidden_size=37,             co...

[View in documentation](test_modeling_align.py_docs.md)

### `hidden_act`

Occurrences: 10

Context: ...tios=[1, 6, 6],         is_training=True,         hidden_act="gelu",     ):         self.parent = parent      ...

[View in documentation](test_modeling_align.py_docs.md)

### `hidden_dim`

Occurrences: 7

Context: ..., 24],         out_channels=[16, 24, 30],         hidden_dim=64,         strides=[1, 1, 2],         num_block_...

[View in documentation](test_modeling_align.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_align.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...             has_text_modality=False,             hidden_size=37,             common_properties=["num_channels"...

[View in documentation](test_modeling_align.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_align.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_align.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...f,         parent,         batch_size=12,         image_size=32,         num_channels=3,         kernel_sizes=...

[View in documentation](test_modeling_align.py_docs.md)

### `in_channels`

Occurrences: 5

Context: ...annels=3,         kernel_sizes=[3, 3, 5],         in_channels=[32, 16, 24],         out_channels=[16, 24, 30], ...

[View in documentation](test_modeling_align.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_align.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ...of test_modeling_common.py, as ALIGN does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_align.py_docs.md)

### `input_mask`

Occurrences: 11

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_align.py_docs.md)

### `inputs_dict`

Occurrences: 14

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_align.py_docs.md)

### `inputs_embeds`

Occurrences: 6

Context: ...eling_common.py, as ALIGN does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_align.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ing suite for the PyTorch ALIGN model."""  import inspect import tempfile import unittest  import requests ...

[View in documentation](test_modeling_align.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_align.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_align.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ..._states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_states             num_blocks...

[View in documentation](test_modeling_align.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_align.py_docs.md)

### `is_training`

Occurrences: 9

Context: ..., 1, 2],         expand_ratios=[1, 6, 6],         is_training=True,         hidden_act="gelu",     ):         s...

[View in documentation](test_modeling_align.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_align.py_docs.md)

### `kernel_sizes`

Occurrences: 5

Context: ...   image_size=32,         num_channels=3,         kernel_sizes=[3, 3, 5],         in_channels=[32, 16, 24],     ...

[View in documentation](test_modeling_align.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, config.hidden_dim, patch...

[View in documentation](test_modeling_align.py_docs.md)

### `logits_per_image`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.logits_per_image.shape, (self.vision_model_tester.batch_size, self...

[View in documentation](test_modeling_align.py_docs.md)

### `logits_per_text`

Occurrences: 2

Context: ...      self.parent.assertEqual(             result.logits_per_text.shape, (self.text_model_tester.batch_size, self.v...

[View in documentation](test_modeling_align.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_align.py_docs.md)

### `model_class`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_align.py_docs.md)

### `model_name`

Occurrences: 9

Context: ...    def test_model_from_pretrained(self):         model_name = "kakaobrain/align-base"         model = AlignVi...

[View in documentation](test_modeling_align.py_docs.md)

### `model_tester`

Occurrences: 14

Context: ...ntions = False      def setUp(self):         self.model_tester = AlignVisionModelTester(self)         self.confi...

[View in documentation](test_modeling_align.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_align.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_align.py_docs.md)

### `num_block_repeats`

Occurrences: 6

Context: ...hidden_dim=64,         strides=[1, 1, 2],         num_block_repeats=[1, 1, 2],         expand_ratios=[1, 6, 6],      ...

[View in documentation](test_modeling_align.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...er_decoder else outputs.hidden_states             num_blocks = sum(config.num_block_repeats) * 4             s...

[View in documentation](test_modeling_align.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...    batch_size=12,         image_size=32,         num_channels=3,         kernel_sizes=[3, 3, 5],         in_cha...

[View in documentation](test_modeling_align.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_align.py_docs.md)

### `out_channels`

Occurrences: 5

Context: ... 3, 5],         in_channels=[32, 16, 24],         out_channels=[16, 24, 30],         hidden_dim=64,         stri...

[View in documentation](test_modeling_align.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_align.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...            result = model(pixel_values)          patch_size = self.image_size // 4         self.parent.assert...

[View in documentation](test_modeling_align.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...(AlignModel,) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": AlignModel} if is_torch_...

[View in documentation](test_modeling_align.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_align.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...         )         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, config.hidden_dim))     ...

[View in documentation](test_modeling_align.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 11

Context: ...ing         self.hidden_act = hidden_act      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_align.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ...e, (self.batch_size, config.hidden_dim))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_align.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](test_modeling_align.py_docs.md)

### `projection_dim`

Occurrences: 2

Context: ..._model_tester.get_config().to_dict(),             projection_dim=64,         )      def create_and_check_model(sel...

[View in documentation](test_modeling_align.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_align.py_docs.md)

### `requests`

Occurrences: 2

Context: ...t inspect import tempfile import unittest  import requests  from transformers import AlignConfig, AlignProce...

[View in documentation](test_modeling_align.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...nfig from transformers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_align.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_align.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...       "pixel_values": pixel_values,             "return_loss": True,         }         return config, inputs_d...

[View in documentation](test_modeling_align.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     inputs = processor(images=image, text=texts, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_align.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="AlignVisionModel do...

[View in documentation](test_modeling_align.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)             vision_config = AlignVi...

[View in documentation](test_modeling_align.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (AlignVisionMod...

[View in documentation](test_modeling_align.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...dings = False     has_attentions = False      def setUp(self):         self.model_tester = AlignVisionMod...

[View in documentation](test_modeling_align.py_docs.md)

### `temperature_init_value`

Occurrences: 1

Context: ...            common_properties=["projection_dim", "temperature_init_value"],         )      def test_model(self):         c...

[View in documentation](test_modeling_align.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...he PyTorch ALIGN model."""  import inspect import tempfile import unittest  import requests  from transforme...

[View in documentation](test_modeling_align.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...) else {}      test_resize_embeddings = False     test_attention_outputs = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_align.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...   self.config_tester.run_common_tests()      def test_batching_equivalence(self, atol=3e-4, rtol=3e-4):         super().test...

[View in documentation](test_modeling_align.py_docs.md)

### `test_config`

Occurrences: 4

Context: ..."num_channels", "image_size"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_align.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_align.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_align.py_docs.md)

### `test_hidden_states_output`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_align.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         model_name = "kakaobrain/align-bas...

[View in documentation](test_modeling_align.py_docs.md)

### `test_inputs_embeds`

Occurrences: 3

Context: ...nVisionModel does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="A...

[View in documentation](test_modeling_align.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 3

Context: ...nVisionModel does not use inputs_embeds")     def test_inputs_embeds_matches_input_ids(self):         pass      @unittest.skip(reason="A...

[View in documentation](test_modeling_align.py_docs.md)

### `test_load_vision_text_config`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_load_vision_text_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_align.py_docs.md)

### `test_model`

Occurrences: 3

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_align.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 3

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "kakaobrain/align-bas...

[View in documentation](test_modeling_align.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      def test_forward_signatu...

[View in documentation](test_modeling_align.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_align.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...tart to fail after using torch `cu118`.")     def test_multi_gpu_data_parallel_forward(self):         pass      @unittest.skip(reason="H...

[View in documentation](test_modeling_align.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_align.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False     has_attentions = False      def setUp...

[View in documentation](test_modeling_align.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...rad is tested in individual model tests")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="A...

[View in documentation](test_modeling_align.py_docs.md)

### `test_training`

Occurrences: 2

Context: ... config, model_class)      @unittest.skip     def test_training(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_align.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 2

Context: ...g(self):         pass      @unittest.skip     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_align.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_align.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_align.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...gnTextConfig, AlignVisionConfig from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_align.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...ig(self):         return AlignConfig(             text_config=self.text_model_tester.get_config().to_dict(),   ...

[View in documentation](test_modeling_align.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ... AlignModelTester:     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):     ...

[View in documentation](test_modeling_align.py_docs.md)

### `text_model_tester`

Occurrences: 6

Context: ...s = {}          self.parent = parent         self.text_model_tester = AlignTextModelTester(parent, **text_kwargs)    ...

[View in documentation](test_modeling_align.py_docs.md)

### `tmp_dir_name`

Occurrences: 6

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_align.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...  text_config=self.text_model_tester.get_config().to_dict(),             vision_config=self.vision_model_te...

[View in documentation](test_modeling_align.py_docs.md)

### `token_type_ids`

Occurrences: 18

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_align.py_docs.md)

### `torch`

Occurrences: 11

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         AlignMode...

[View in documentation](test_modeling_align.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ... require_torch,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_align.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...t tempfile import unittest  import requests  from transformers import AlignConfig, AlignProcessor, AlignTextConf...

[View in documentation](test_modeling_align.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rocessor, AlignTextConfig, AlignVisionConfig from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_align.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_align.py_docs.md)

### `type_sequence_label_size`

Occurrences: 3

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         scope=...

[View in documentation](test_modeling_align.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_align.py_docs.md)

### `unittest`

Occurrences: 24

Context: ... model."""  import inspect import tempfile import unittest  import requests  from transformers import AlignC...

[View in documentation](test_modeling_align.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         vo...

[View in documentation](test_modeling_align.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_align.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, pixel_values = self.vision_model_tester.prepare_...

[View in documentation](test_modeling_align.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):         if text_kwargs i...

[View in documentation](test_modeling_align.py_docs.md)

### `vision_model_tester`

Occurrences: 5

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = AlignVisionModelTester(parent, **vision_kwargs)...

[View in documentation](test_modeling_align.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...sk=True,         use_token_type_ids=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_align.py_docs.md)

