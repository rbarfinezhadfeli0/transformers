# Keywords: test_modeling_pix2struct.py

**File**: `tests/models/pix2struct/test_modeling_pix2struct.py`
**Keywords extracted**: 170

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...n_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `Image`

Occurrences: 6

Context: ...)   if is_vision_available():     from PIL import Image   class Pix2StructVisionModelTester:     def __in...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `ModelTesterMixin`

Occurrences: 4

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `Pix2StructConfig`

Occurrences: 6

Context: ...y as np import requests  from transformers import Pix2StructConfig, Pix2StructTextConfig, Pix2StructVisionConfig fro...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `Pix2StructIntegrationTest`

Occurrences: 1

Context: ...n im   @require_vision @require_torch @slow class Pix2StructIntegrationTest(unittest.TestCase):     def test_inference_image_...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `Pix2StructModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Pix2StructModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `Pix2StructModelTester`

Occurrences: 2

Context: ...name)         self.assertIsNotNone(model)   class Pix2StructModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `Pix2StructTextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Pix2StructTextModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `Pix2StructTextModelTester`

Occurrences: 3

Context: ...name)         self.assertIsNotNone(model)   class Pix2StructTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `Pix2StructVisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Pix2StructVisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `Pix2StructVisionModelTester`

Occurrences: 3

Context: ...on_available():     from PIL import Image   class Pix2StructVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Pix2Struct model."""  import copy import inspect ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...2StructVisionConfig from it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretra...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...2StructVisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...mage   class Pix2StructVisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `_check_encoder_attention_for_generate`

Occurrences: 1

Context: ...config.to_dict(), text_config.to_dict())      def _check_encoder_attention_for_generate(self, attentions, batch_size, config, prompt_leng...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `_check_encoder_hidden_states_for_generate`

Occurrences: 1

Context: ...cted_shape] * len(attentions),         )      def _check_encoder_hidden_states_for_generate(self, hidden_states, batch_size, config, prompt_l...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...age_1, image_2], text=texts, return_tensors="pt", add_special_tokens=False).to(             torch_device         )    ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...puts_for_common()         for model_class in self.all_generative_model_classes:             model = model_class(config).eval().t...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `all_model_classes`

Occurrences: 11

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (Pix2StructVisionModel,) if is_torch_available(...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `arg_names`

Occurrences: 6

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...10, max_new_tokens=10)              torch.testing.assert_close(output, output_use_cache)      @unittest.skip(rea...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=1e-10,         sco...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...attened_patches": flattened_patches,             "attention_mask": torch.randint(0, 2, (self.batch_size, self.max_...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.seq_length = self.text_model_te...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...ings=512,         initializer_range=0.02,         bos_token_id=0,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `cloned_embeddings`

Occurrences: 4

Context: ...ze_token_embeddings(model_vocab_size)             cloned_embeddings = model_embed.weight.clone()              # Check...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...f.config_tester = ConfigTester(             self, config_class=Pix2StructVisionConfig, has_text_modality=False, ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ... = Pix2StructVisionModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Pi...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `create_and_check_model`

Occurrences: 4

Context: ...=self.patch_embed_hidden_size,         )      def create_and_check_model(self, config, flattened_patches):         model =...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `d_kv`

Occurrences: 3

Context: ...        self.use_labels = use_labels         self.d_kv = hidden_size // num_attention_heads         self...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `decoder_attention_mask`

Occurrences: 4

Context: ...re_config_and_inputs()         config, input_ids, decoder_attention_mask, flattened_patches = config_and_inputs          a...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `decoder_input_ids`

Occurrences: 6

Context: ... 0).float()          inputs_dict = {             "decoder_input_ids": input_ids,             "labels": input_ids,    ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ...lues",                 "labels",                 "decoder_inputs_embeds",                 "use_cache",             ]     ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `encoder_expected_shape`

Occurrences: 4

Context: ...pt_length = self.model_tester.max_patches         encoder_expected_shape = (batch_size, config.num_attention_heads, prompt...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `encoder_outputs`

Occurrences: 1

Context: ...       "decoder_attention_mask",                 "encoder_outputs",                 "past_key_values",             ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `expected_arg_names`

Occurrences: 5

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["flattened_patches"]             self.assertLi...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `flattened_patches`

Occurrences: 15

Context: ...     def prepare_config_and_inputs(self):         flattened_patches = floats_tensor([self.batch_size, self.max_patche...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `from_pretrained`

Occurrences: 14

Context: ...tcaps-base"         model = Pix2StructVisionModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `get_config`

Occurrences: 8

Context: ...ches, self.patch_proj_dim])         config = self.get_config()          return config, flattened_patches      ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `get_output_embeddings`

Occurrences: 4

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...         model.to(torch_device)             model.gradient_checkpointing_enable()             model.train()             inputs = ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...       self, config_class=Pix2StructVisionConfig, has_text_modality=False, hidden_size=37         )      def test_con...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...num_channels=3,         is_training=True,         hidden_size=12,         patch_embed_hidden_size=12,         p...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...f _check_encoder_hidden_states_for_generate(self, hidden_states, batch_size, config, prompt_length):         # ov...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...f,         parent,         batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `image_url`

Occurrences: 4

Context: ...model_id = "google/pix2struct-ai2d-base"          image_url = "https://huggingface.co/datasets/huggingface/do...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `image_urls`

Occurrences: 2

Context: ...model_id = "google/pix2struct-ai2d-base"          image_urls = [             "https://huggingface.co/datasets/...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=1e-10,         scope=None,     ):         self.pa...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `input_dict`

Occurrences: 5

Context: ...(self)      def test_model(self):         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ...st_modeling_common.py, as Pix2Struct does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `input_mask`

Occurrences: 11

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `inputs_dict`

Occurrences: 21

Context: ...ig, flattened_patches = config_and_inputs         inputs_dict = {             "flattened_patches": flattened_pa...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ..._common.py, as Pix2Struct does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `inspect`

Occurrences: 3

Context: ... PyTorch Pix2Struct model."""  import copy import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...generation.test_uti...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `is_training`

Occurrences: 14

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         hidden_size=12,         patch_embed...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...d_patches)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `layer_attentions`

Occurrences: 2

Context: ...tuple)         self.assertListEqual(             [layer_attentions.shape for layer_attentions in attentions],       ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `layer_hidden_states`

Occurrences: 2

Context: ...tuple)         self.assertListEqual(             [layer_hidden_states.shape for layer_hidden_states in hidden_states], ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...**input_dict, use_cache=False, min_new_tokens=10, max_new_tokens=10)             output_use_cache = model.generate...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `max_patches`

Occurrences: 10

Context: ...idden_size=12,         projection_dim=32,         max_patches=64,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         initializer_range=0.02,         bos_...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `min_new_tokens`

Occurrences: 2

Context: ...t = model.generate(**input_dict, use_cache=False, min_new_tokens=10, max_new_tokens=10)             output_use_cac...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `model_class`

Occurrences: 24

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `model_embed`

Occurrences: 7

Context: ...trieve the embeddings and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `model_id`

Occurrences: 6

Context: ...         )      def test_vqa_model(self):         model_id = "google/pix2struct-ai2d-base"          image_ur...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...    def test_model_from_pretrained(self):         model_name = "google/pix2struct-textcaps-base"         model...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `model_tester`

Occurrences: 27

Context: ...ddings = False      def setUp(self):         self.model_tester = Pix2StructVisionModelTester(self)         self....

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `model_vocab_size`

Occurrences: 17

Context: ... False:                 model.eval()              model_vocab_size = config.text_config.vocab_size             # Ret...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `models_equal`

Occurrences: 3

Context: ...e first part of the embedding matrix.             models_equal = True             for p1, p2 in zip(cloned_embed...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(flattened_patches) ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ..._patches=64,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...rojection_dim=32,         max_patches=64,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np import requests  from transformers import P...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `original_config`

Occurrences: 6

Context: ... def test_resize_tokens_embeddings(self):         original_config, inputs_dict = self.model_tester.prepare_config_a...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `output_embeds`

Occurrences: 8

Context: ...ig.vocab_size, model_vocab_size + 10)             output_embeds = model.get_output_embeddings()             self....

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `output_use_cache`

Occurrences: 2

Context: ...min_new_tokens=10, max_new_tokens=10)             output_use_cache = model.generate(**input_dict, use_cache=True, mi...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...              "encoder_outputs",                 "past_key_values",                 "labels",                 "deco...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `patch_embed_hidden_size`

Occurrences: 5

Context: ...is_training=True,         hidden_size=12,         patch_embed_hidden_size=12,         projection_dim=32,         max_patche...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `patch_proj_dim`

Occurrences: 2

Context: ...  self.seq_length = self.max_patches         self.patch_proj_dim = ((patch_size**2) * num_channels) + 2          s...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...    batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...lGeneration,) if is_torch_available() else ()     pipeline_model_mapping = (         {"image-to-text": Pix2StructForCondit...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ...ializer_range         self.scope = scope      def prepare_config_and_inputs(self):         flattened_patches = floats_tensor(...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 13

Context: ...ize, self.seq_length, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...verify our results on an image of a stop sign def prepare_img():     url = "https://huggingface.co/datasets/hug...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `projection_dim`

Occurrences: 11

Context: ...e=12,         patch_embed_hidden_size=12,         projection_dim=32,         max_patches=64,         num_hidden_la...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `prompt_length`

Occurrences: 7

Context: ...or_generate(self, attentions, batch_size, config, prompt_length):         # overwrite because # pix2struct seq le...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `requests`

Occurrences: 6

Context: ...mpfile import unittest  import numpy as np import requests  from transformers import Pix2StructConfig, Pix2S...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...sionConfig from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `resize_token_embeddings`

Occurrences: 5

Context: ...s and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)             cloned_embeddings =...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...config_and_inputs_for_common()             config.return_dict = True              model = model_class(config)  ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)              # hardcode labels to be the sa...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...age only         inputs = processor(images=image, return_tensors="pt").to(torch_device)          predictions = mod...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="Pix2StructVision do...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)             vision_config = Pix2Str...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `second_url`

Occurrences: 4

Context: ...s-base")         image_1 = prepare_img()          second_url = (             "https://www.connollycove.com/wp-...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `seq_length`

Occurrences: 15

Context: ...      self.max_patches = max_patches         self.seq_length = self.max_patches         self.patch_proj_dim = ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...e ()      test_resize_embeddings = False      def setUp(self):         self.model_tester = Pix2StructVisi...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `skip_special_tokens`

Occurrences: 8

Context: ...ual(             processor.decode(predictions[0], skip_special_tokens=True), "A stop sign is on a street corner."      ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...ruct model."""  import copy import inspect import tempfile import unittest  import numpy as np import reques...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...e {}     )      test_resize_embeddings = True     test_attention_outputs = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_batched_inference_image_captioning`

Occurrences: 1

Context: ...p sign is on a street corner."         )      def test_batched_inference_image_captioning(self):         model = Pix2StructForConditionalGe...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_batched_inference_image_captioning_conditioned`

Occurrences: 1

Context: ... The Temple Bar and Guiness.",         )      def test_batched_inference_image_captioning_conditioned(self):         model = Pix2StructForConditionalGe...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...modality=False, hidden_size=37         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_forward_signature`

Occurrences: 2

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_generative_model`

Occurrences: 1

Context: ...b_size,                 ),             )      def test_generative_model(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...tes is tested in individual model tests")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_inference_image_captioning`

Occurrences: 1

Context: ...StructIntegrationTest(unittest.TestCase):     def test_inference_image_captioning(self):         model = Pix2StructForConditionalGe...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_inputs_embeds`

Occurrences: 3

Context: ...StructVision does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_load_vision_text_config`

Occurrences: 1

Context: ...are_for_class(inputs_dict, model_class))      def test_load_vision_text_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_model`

Occurrences: 3

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 2

Context: ...attentions(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "google/pix2struct-te...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_resize_embeddings`

Occurrences: 6

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 1

Context: ...Config` but rather `Pix2StructTextConfig`     def test_resize_embeddings_untied(self):         original_config, inputs_dict = sel...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...Config` but rather `Pix2StructTextConfig`     def test_resize_tokens_embeddings(self):         original_config, inputs_dict = sel...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...ectly on `Pix2StructTextImageModelTest`")     def test_retain_grad_hidden_states_attentions(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_training`

Occurrences: 3

Context: ...ectly on `Pix2StructTextImageModelTest`")     def test_training(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 3

Context: ...ectly on `Pix2StructTextImageModelTest`")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...vailable, is_vision_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_vqa_model`

Occurrences: 1

Context: ...nd other places in the city.",         )      def test_vqa_model(self):         model_id = "google/pix2struct-ai2d...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `test_vqa_model_batched`

Occurrences: 1

Context: ... skip_special_tokens=True), "ash cloud")      def test_vqa_model_batched(self):         model_id = "google/pix2struct-ai2d...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...tConfig, Pix2StructVisionConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `text_config`

Occurrences: 13

Context: ...     def prepare_config_and_inputs(self):         text_config, input_ids, attention_mask = self.text_model_test...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...StructModelTester:     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):     ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `text_model_tester`

Occurrences: 7

Context: ...s = {}          self.parent = parent         self.text_model_tester = Pix2StructTextModelTester(parent, **text_kwargs...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...ddings is set to False")          original_config.tie_word_embeddings = False          # if model cannot untied embeddi...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `tmp_dir_name`

Occurrences: 6

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...  text_config=self.text_model_tester.get_config().to_dict(),             vision_config=self.vision_model_te...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `torch`

Occurrences: 10

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `transformers`

Occurrences: 13

Context: ...nittest  import numpy as np import requests  from transformers import Pix2StructConfig, Pix2StructTextConfig, Pi...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...Pix2StructTextConfig, Pix2StructVisionConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `unittest`

Occurrences: 20

Context: ...import copy import inspect import tempfile import unittest  import numpy as np import requests  from transfo...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...            output = model.generate(**input_dict, use_cache=False, min_new_tokens=10, max_new_tokens=10)     ...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `vision_config`

Occurrences: 7

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, flattened_patches = self.vision_model_tester.pre...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):         if text_kwargs i...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `vision_model_tester`

Occurrences: 5

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = Pix2StructVisionModelTester(parent, **vision_kw...

[View in documentation](test_modeling_pix2struct.py_docs.md)

### `vocab_size`

Occurrences: 16

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=12,         projection_di...

[View in documentation](test_modeling_pix2struct.py_docs.md)

