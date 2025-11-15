# Keywords: test_modeling_groupvit.py

**File**: `tests/models/groupvit/test_modeling_groupvit.py`
**Keywords extracted**: 159

---

## Keyword Index

### `CLIPProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import CLIPProcessor   class GroupViTVisionModelTester:     def __init...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `ConfigTester`

Occurrences: 4

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `GroupViT`

Occurrences: 7

Context: ...der the License. """Testing suite for the PyTorch GroupViT model."""  import inspect import random import te...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `GroupViTConfig`

Occurrences: 5

Context: ...y as np import requests  from transformers import GroupViTConfig, GroupViTTextConfig, GroupViTVisionConfig from tr...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `GroupViTModel`

Occurrences: 7

Context: ...rom torch import nn      from transformers import GroupViTModel, GroupViTTextModel, GroupViTVisionModel   if is_v...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `GroupViTModelIntegrationTest`

Occurrences: 1

Context: ... return im   @require_vision @require_torch class GroupViTModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `GroupViTModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class GroupViTModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `GroupViTModelTester`

Occurrences: 2

Context: ...name)         self.assertIsNotNone(model)   class GroupViTModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `GroupViTTextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class GroupViTTextModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `GroupViTTextModelTester`

Occurrences: 3

Context: ...name)         self.assertIsNotNone(model)   class GroupViTTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `GroupViTVisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class GroupViTVisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `GroupViTVisionModelTester`

Occurrences: 3

Context: ...   from transformers import CLIPProcessor   class GroupViTVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import CLIPProcessor   cla...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `ModelTesterMixin`

Occurrences: 4

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch GroupViT model."""  import inspect import random ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...roupViTVisionConfig from it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretra...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...roupViTVisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...cessor   class GroupViTVisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...for_class(inputs_dict, model_class))              added_hidden_states = 1             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (GroupViTVisionModel,) if is_torch_available() ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...ensor([[13.3523, 6.3629]])          torch.testing.assert_close(outputs.logits_per_image, expected_logits, rtol=1...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...OUPVIT does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.is_training = is_training      ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ....model_tester = GroupViTModelTester(self)         common_properties = ["projection_dim", "projection_intermediate_dim...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...f.config_tester = ConfigTester(             self, config_class=GroupViTVisionConfig, has_text_modality=False, hi...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...er = GroupViTVisionModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Gr...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values):         model = Grou...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...decoder_attentions.retain_grad()                  cross_attentions = outputs.cross_attentions[0]                 cro...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `decoder_attentions`

Occurrences: 4

Context: ...encoder_attentions.retain_grad()                  decoder_attentions = outputs.decoder_attentions[0]                 d...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `decoder_hidden_states`

Occurrences: 4

Context: ... encoder_hidden_states.retain_grad()              decoder_hidden_states = outputs.decoder_hidden_states[0]             de...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `encoder_attentions`

Occurrences: 4

Context: ...          if self.has_attentions:                 encoder_attentions = outputs.encoder_attentions[0]                 e...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `encoder_hidden_states`

Occurrences: 4

Context: ...decoder:             # Seq2Seq models             encoder_hidden_states = outputs.encoder_hidden_states[0]             en...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `expected_logits`

Occurrences: 2

Context: ...nputs.pixel_values.shape[0])),         )          expected_logits = torch.tensor([[13.3523, 6.3629]])          torc...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `expected_num_attention_outputs`

Occurrences: 3

Context: ...r(self.model_tester, "seq_length", None)          expected_num_attention_outputs = sum(g > 0 for g in self.model_tester.num_group_...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...self.num_hidden_layers = sum(depths)         self.expected_num_hidden_layers = len(depths) + 1         self.num_group_tokens =...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...vit-gcc-yfcc"         model = GroupViTVisionModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `get_config`

Occurrences: 8

Context: ... self.image_size], rng=rng)         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `hard_softmax`

Occurrences: 2

Context: ...escription="The `index` computed with `max()` in `hard_softmax` is not stable.")     def test_batching_equivalen...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `has_attentions`

Occurrences: 5

Context: ...es = True         config.output_attentions = self.has_attentions          # no need to test all models as differen...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...         self, config_class=GroupViTVisionConfig, has_text_modality=False, hidden_size=37         )      def test_con...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ...num_channels=3,         is_training=True,         hidden_size=32,         depths=[6, 3, 3],         num_group_t...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ...       # Encoder-/Decoder-only models             hidden_states = outputs.hidden_states[0]             hidden_sta...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...f,         parent,         batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...t(self):         pass      @unittest.skip(reason="input_embeds are tested in individual model tests")     def te...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ...test_modeling_common.py, as GROUPVIT does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `input_mask`

Occurrences: 11

Context: ...f.seq_length], self.vocab_size, rng=rng)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `inputs_dict`

Occurrences: 18

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...ng_common.py, as GROUPVIT does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `inspect`

Occurrences: 2

Context: ... suite for the PyTorch GroupViT model."""  import inspect import random import tempfile import unittest  im...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ...64, 8, 8],         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...)          output = outputs[0]          if config.is_encoder_decoder:             # Seq2Seq models             encoder...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `is_flaky`

Occurrences: 3

Context: ...sionConfig from transformers.testing_utils import is_flaky, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `is_training`

Occurrences: 9

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         hidden_size=32,         depths=[6, ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.num_output_groups[-...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ..."projection_dim", "projection_intermediate_dim", "logit_scale_init_value"]         self.config_tester = ConfigTester(     ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `logits_per_image`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.logits_per_image.shape, (self.vision_model_tester.batch_size, self...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `logits_per_text`

Occurrences: 2

Context: ...      self.parent.assertEqual(             result.logits_per_text.shape, (self.text_model_tester.batch_size, self.v...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `model_class`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `model_name`

Occurrences: 9

Context: ...    def test_model_from_pretrained(self):         model_name = "nvidia/groupvit-gcc-yfcc"         model = Grou...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `model_tester`

Occurrences: 19

Context: ...ddings = False      def setUp(self):         self.model_tester = GroupViTVisionModelTester(self)         self.co...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...0],         num_output_groups=[64, 8, 8],         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `num_group_tokens`

Occurrences: 7

Context: ...hidden_size=32,         depths=[6, 3, 3],         num_group_tokens=[64, 8, 0],         num_output_groups=[64, 8, 8],...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...en_size         self.depths = depths         self.num_hidden_layers = sum(depths)         self.expected_num_hidden_la...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `num_output_groups`

Occurrences: 8

Context: ... 3],         num_group_tokens=[64, 8, 0],         num_output_groups=[64, 8, 8],         num_attention_heads=4,       ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...ializer_range         self.scope = scope          num_patches = (image_size // patch_size) ** 2         # no [C...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt random import tempfile import unittest  import numpy as np import requests  from transformers import G...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...ns), expected_num_attention_outputs)              out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...    batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...oupViTModel,) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": GroupViTModel} if is_tor...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...uts(self):         rng = random.Random(0)         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...         )         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 11

Context: ...iT         self.seq_length = num_patches      def prepare_config_and_inputs(self):         rng = random.Random(0)         pix...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 8

Context: ...pe, (self.batch_size, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `projection_dim`

Occurrences: 2

Context: ..._model_tester.get_config().to_dict(),             projection_dim=64,         )      def create_and_check_model(sel...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `projection_intermediate_dim`

Occurrences: 1

Context: ...)         common_properties = ["projection_dim", "projection_intermediate_dim", "logit_scale_init_value"]         self.config_t...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `random`

Occurrences: 4

Context: ...PyTorch GroupViT model."""  import inspect import random import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `requests`

Occurrences: 2

Context: ...mpfile import unittest  import numpy as np import requests  from transformers import GroupViTConfig, GroupVi...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ... from transformers.testing_utils import is_flaky, require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ers.testing_utils import is_flaky, require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `retain_grad`

Occurrences: 7

Context: ...idden_states[0]             encoder_hidden_states.retain_grad()              decoder_hidden_states = outputs.de...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `retain_graph`

Occurrences: 2

Context: ..._grad()              output.flatten()[0].backward(retain_graph=True)              self.assertIsNotNone(encoder_h...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_len = getattr(self.model_test...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...       "pixel_values": pixel_values,             "return_loss": True,         }         return config, inputs_d...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... "a photo of a dog"], images=image, padding=True, return_tensors="pt"         )          # forward pass         wi...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="GroupViT does not u...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)             vision_config = GroupVi...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions              # GroupViT retu...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ...xpected_num_attention_outputs)             for i, self_attn in enumerate(self_attentions):                 if...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...mmon()         config.return_dict = True          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...       # no [CLS] token for GroupViT         self.seq_length = num_patches      def prepare_config_and_inputs(...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...e ()      test_resize_embeddings = False      def setUp(self):         self.model_tester = GroupViTVision...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...iT model."""  import inspect import random import tempfile import unittest  import numpy as np import reques...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_batching_equivalence`

Occurrences: 4

Context: ...max()` in `hard_softmax` is not stable.")     def test_batching_equivalence(self):         super().test_batching_equivalence(...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_config`

Occurrences: 3

Context: ...modality=False, hidden_size=37         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...es are tested in individual model tests")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="i...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         model_name = "nvidia/groupvit-gcc-...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_inputs_embeds`

Occurrences: 3

Context: ...on="GroupViT does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @is_flaky(description="T...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_load_vision_text_config`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_load_vision_text_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_model`

Occurrences: 3

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 3

Context: ....assertIsNone(attentions.grad)      @slow     def test_model_from_pretrained(self):         model_name = "nvidia/groupvit-gcc-...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...     super().test_batching_equivalence()      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...is not used to compute loss, thus no grad     def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_training`

Occurrences: 2

Context: ... ],                 )      @unittest.skip     def test_training(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 2

Context: ...g(self):         pass      @unittest.skip     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      # override since the att...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...extConfig, GroupViTVisionConfig from transformers.testing_utils import is_flaky, require_torch, require_vision, s...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(self):         text_config, input_ids, attention_mask = self.text_model_test...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...oupViTModelTester:     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):     ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `text_model_tester`

Occurrences: 6

Context: ...s = {}          self.parent = parent         self.text_model_tester = GroupViTTextModelTester(parent, **text_kwargs) ...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `tmp_dir_name`

Occurrences: 6

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...  text_config=self.text_model_tester.get_config().to_dict(),             vision_config=self.vision_model_te...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `torch`

Occurrences: 13

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...rt is_flaky, require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...nittest  import numpy as np import requests  from transformers import GroupViTConfig, GroupViTTextConfig, GroupV...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ig, GroupViTTextConfig, GroupViTVisionConfig from transformers.testing_utils import is_flaky, require_torch, require_vision, s...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `unittest`

Occurrences: 19

Context: ...port inspect import random import tempfile import unittest  import numpy as np import requests  from transfo...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, pixel_values = self.vision_model_tester.prepare_...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):         if text_kwargs i...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `vision_model_tester`

Occurrences: 5

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = GroupViTVisionModelTester(parent, **vision_kwar...

[View in documentation](test_modeling_groupvit.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_groupvit.py_docs.md)

