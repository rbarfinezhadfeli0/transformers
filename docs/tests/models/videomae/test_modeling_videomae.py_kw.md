# Keywords: test_modeling_videomae.py

**File**: `tests/models/videomae/test_modeling_videomae.py`
**Keywords extracted**: 157

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_videomae.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_videomae.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_videomae.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_videomae.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch VideoMAE model."""  import copy import tempfile i...

[View in documentation](test_modeling_videomae.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_videomae.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `VideoMAEConfig`

Occurrences: 3

Context: ...from pytest import mark  from transformers import VideoMAEConfig from transformers.models.auto import get_values f...

[View in documentation](test_modeling_videomae.py_docs.md)

### `VideoMAEImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import VideoMAEImageProcessor   class VideoMAEModelTester:     def __init__(   ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `VideoMAEModelIntegrationTest`

Occurrences: 1

Context: ...ist(video)   @require_torch @require_vision class VideoMAEModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `VideoMAEModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class VideoMAEModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_videomae.py_docs.md)

### `VideoMAEModelTester`

Occurrences: 2

Context: ...ransformers import VideoMAEImageProcessor   class VideoMAEModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ageProcessor   class VideoMAEModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_videomae.py_docs.md)

### `_prepare_for_class`

Occurrences: 6

Context: ...has_text_modality=False, hidden_size=37)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_videomae.py_docs.md)

### `additional_model_inputs`

Occurrences: 1

Context: ...pulate and create new input dict from scratch     additional_model_inputs = ["bool_masked_pos"]      test_resize_embeddings...

[View in documentation](test_modeling_videomae.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (         (VideoMAEModel, VideoMAEForPreTrainin...

[View in documentation](test_modeling_videomae.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...ctation()).to(torch_device)         torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=2e-4,...

[View in documentation](test_modeling_videomae.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...deoMAE does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,        ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `attn_implementation`

Occurrences: 6

Context: ...      mask_ratio=0.9,         scope=None,         attn_implementation="eager",     ):         self.parent = parent     ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=10,         num_channels=3...

[View in documentation](test_modeling_videomae.py_docs.md)

### `bool_masked_pos`

Occurrences: 9

Context: ..._per_frame          # use this variable to define bool_masked_pos         self.num_masks = int(mask_ratio * self.se...

[View in documentation](test_modeling_videomae.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...rt tempfile import unittest from functools import cached_property  import numpy as np from huggingface_hub import h...

[View in documentation](test_modeling_videomae.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_videomae.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import check_torch_load_is_safe, is_torch_available, is_vision_available  from .....

[View in documentation](test_modeling_videomae.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_videomae.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=VideoMAEConfig, has_text_modality=False, hidden_s...

[View in documentation](test_modeling_videomae.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = VideoMAEModelTester(self)         self.config_tester = ConfigTester(self, config_class=VideoMAEConfig,...

[View in documentation](test_modeling_videomae.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_videomae.py_docs.md)

### `create_and_check_for_pretraining`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_pretraining(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_videomae.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...tion=self.attn_implementation,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_videomae.py_docs.md)

### `decoder_hidden_size`

Occurrences: 1

Context: ...ializer_range=self.initializer_range,             decoder_hidden_size=self.hidden_size,             decoder_intermediat...

[View in documentation](test_modeling_videomae.py_docs.md)

### `decoder_hidden_states`

Occurrences: 2

Context: ..._encoder_decoder                     else outputs.decoder_hidden_states[-1]                 )                 logits_fa =...

[View in documentation](test_modeling_videomae.py_docs.md)

### `decoder_intermediate_size`

Occurrences: 1

Context: ...decoder_hidden_size=self.hidden_size,             decoder_intermediate_size=self.intermediate_size,             decoder_num_a...

[View in documentation](test_modeling_videomae.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 1

Context: ...rmediate_size=self.intermediate_size,             decoder_num_attention_heads=self.num_attention_heads,             decoder_num...

[View in documentation](test_modeling_videomae.py_docs.md)

### `decoder_num_hidden_layers`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             decoder_num_hidden_layers=self.num_hidden_layers,             attn_implemen...

[View in documentation](test_modeling_videomae.py_docs.md)

### `decoder_num_labels`

Occurrences: 2

Context: ...   num_masked_patches = mask.sum().item()         decoder_num_labels = 3 * self.tubelet_size * self.patch_size**2     ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `default_image_processor`

Occurrences: 3

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         # logits were tested with a differ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `eating_spaghetti`

Occurrences: 1

Context: ...="hf-internal-testing/spaghetti-video", filename="eating_spaghetti.npy", repo_type="dataset"     )     video = np.lo...

[View in documentation](test_modeling_videomae.py_docs.md)

### `expected_loss`

Occurrences: 4

Context: ...he loss (`config.norm_pix_loss` = `True`)         expected_loss = torch.tensor([0.5142], device=torch_device)    ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...hidden_states = outputs.hidden_states             expected_num_layers = self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 400))         self.assertEqual(o...

[View in documentation](test_modeling_videomae.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...0.0690, -0.2421],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_videomae.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...quire_flash_attn     @require_torch_gpu     @mark.flash_attn_test     @slow     @is_flaky()     def test_flash_attn...

[View in documentation](test_modeling_videomae.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_videomae.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...-NJU/videomae-base"         model = VideoMAEModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import copy import tempfile import unittest from functools import cached_property  import numpy as np from h...

[View in documentation](test_modeling_videomae.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)         torch.testing.assert_...

[View in documentation](test_modeling_videomae.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_videomae.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_videomae.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...deoMAEConfig from transformers.models.auto import get_values from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_videomae.py_docs.md)

### `has_attentions`

Occurrences: 2

Context: ...test_attention_outputs(self):         if not self.has_attentions:             self.skipTest(reason="Model does not...

[View in documentation](test_modeling_videomae.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...= ConfigTester(self, config_class=VideoMAEConfig, has_text_modality=False, hidden_size=37)      def _prepare_for_clas...

[View in documentation](test_modeling_videomae.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...y  import numpy as np from huggingface_hub import hf_hub_download from pytest import mark  from transformers import...

[View in documentation](test_modeling_videomae.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_videomae.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states             expected_num_...

[View in documentation](test_modeling_videomae.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...s import cached_property  import numpy as np from huggingface_hub import hf_hub_download from pytest import mark  f...

[View in documentation](test_modeling_videomae.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_videomae.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...      return (             VideoMAEImageProcessor(image_mean=[0.5, 0.5, 0.5], image_std=[0.5, 0.5, 0.5])      ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...).to(             torch_device         )          image_processor = self.default_image_processor         video = pr...

[View in documentation](test_modeling_videomae.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...f,         parent,         batch_size=13,         image_size=10,         num_channels=3,         patch_size=2,...

[View in documentation](test_modeling_videomae.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ideoMAEImageProcessor(image_mean=[0.5, 0.5, 0.5], image_std=[0.5, 0.5, 0.5])             if is_vision_availab...

[View in documentation](test_modeling_videomae.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...0.1,         type_sequence_label_size=10,         initializer_range=0.02,         mask_ratio=0.9,         scope=None,...

[View in documentation](test_modeling_videomae.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...test_modeling_common.py, as VideoMAE does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_videomae.py_docs.md)

### `inputs_dict`

Occurrences: 33

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_videomae.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ng_common.py, as VideoMAE does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_videomae.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_videomae.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...tates[-1]                     if not model.config.is_encoder_decoder                     else outputs.decoder_hidden_s...

[View in documentation](test_modeling_videomae.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     is_flaky,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_videomae.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ansformers.utils import check_torch_load_is_safe, is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_videomae.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    tubelet_size=2,         num_frames=2,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_videomae.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort check_torch_load_is_safe, is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_videomae.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...el_values)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_videomae.py_docs.md)

### `local_path`

Occurrences: 2

Context: ...an mask, indicating which patches to mask         local_path = hf_hub_download(repo_id="hf-internal-testing/bo...

[View in documentation](test_modeling_videomae.py_docs.md)

### `logits_fa`

Occurrences: 2

Context: ...dden_states[-1]                 )                 logits_fa = (                     outputs_fa.hidden_states[...

[View in documentation](test_modeling_videomae.py_docs.md)

### `mark`

Occurrences: 2

Context: ...ace_hub import hf_hub_download from pytest import mark  from transformers import VideoMAEConfig from tra...

[View in documentation](test_modeling_videomae.py_docs.md)

### `mask_ratio`

Occurrences: 4

Context: ..._size=10,         initializer_range=0.02,         mask_ratio=0.9,         scope=None,         attn_implementat...

[View in documentation](test_modeling_videomae.py_docs.md)

### `model_class`

Occurrences: 27

Context: ...7)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy...

[View in documentation](test_modeling_videomae.py_docs.md)

### `model_fa`

Occurrences: 4

Context: ...model.save_pretrained(tmpdirname)                 model_fa = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "MCG-NJU/videomae-base"         model = VideoMA...

[View in documentation](test_modeling_videomae.py_docs.md)

### `model_tester`

Occurrences: 25

Context: ...ortable = True      def setUp(self):         self.model_tester = VideoMAEModelTester(self)         self.config_t...

[View in documentation](test_modeling_videomae.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ...          model.eval()                 with torch.no_grad():                     outputs = model(**self._pr...

[View in documentation](test_modeling_videomae.py_docs.md)

### `norm_pix_loss`

Occurrences: 3

Context: ...4, atol=1e-4)          # verify the loss (`config.norm_pix_loss` = `True`)         expected_loss = torch.tensor([...

[View in documentation](test_modeling_videomae.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_videomae.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...    batch_size=13,         image_size=10,         num_channels=3,         patch_size=2,         tubelet_size=2, ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `num_frames`

Occurrences: 8

Context: ...    patch_size=2,         tubelet_size=2,         num_frames=2,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_videomae.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_videomae.py_docs.md)

### `num_masked_patches`

Occurrences: 2

Context: ...ly returns predictions for masked patches         num_masked_patches = mask.sum().item()         decoder_num_labels = ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `num_masks`

Occurrences: 5

Context: ...s variable to define bool_masked_pos         self.num_masks = int(mask_ratio * self.seq_length)      def prep...

[View in documentation](test_modeling_videomae.py_docs.md)

### `num_patches`

Occurrences: 1

Context: ...number of tokens equals num_frames/tubelet_size * num_patches per frame         self.num_patches_per_frame = (i...

[View in documentation](test_modeling_videomae.py_docs.md)

### `num_patches_per_frame`

Occurrences: 2

Context: ...tubelet_size * num_patches per frame         self.num_patches_per_frame = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_videomae.py_docs.md)

### `num_visible_patches`

Occurrences: 4

Context: ..._class in self.all_model_classes:                 num_visible_patches = self.model_tester.seq_length - self.model_teste...

[View in documentation](test_modeling_videomae.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...est from functools import cached_property  import numpy as np from huggingface_hub import hf_hub_download...

[View in documentation](test_modeling_videomae.py_docs.md)

### `out_len`

Occurrences: 2

Context: ..._len, seq_len],                 )                 out_len = len(outputs)                  # Check attention...

[View in documentation](test_modeling_videomae.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ...h                 )                  inputs_dict["output_attentions"] = True                 inputs_dict["output_hidd...

[View in documentation](test_modeling_videomae.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ..._attentions"] = True                 inputs_dict["output_hidden_states"] = False                 config.return_dict = Tr...

[View in documentation](test_modeling_videomae.py_docs.md)

### `outputs_fa`

Occurrences: 3

Context: ..._dict, output_hidden_states=True)                 outputs_fa = model_fa(**inputs_dict, output_hidden_states=Tr...

[View in documentation](test_modeling_videomae.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...   image_size=10,         num_channels=3,         patch_size=2,         tubelet_size=2,         num_frames=2, ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...cation) if is_torch_available() else ()     )     pipeline_model_mapping = (         {"feature-extraction": VideoMAEModel,...

[View in documentation](test_modeling_videomae.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [self.batch_size, se...

[View in documentation](test_modeling_videomae.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...asks = int(mask_ratio * self.seq_length)      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...num_masked_patches, decoder_num_labels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_videomae.py_docs.md)

### `prepare_video`

Occurrences: 3

Context: ... 185 189 193 198 202 206 210 215 219 223 227] def prepare_video():     file = hf_hub_download(         repo_id="h...

[View in documentation](test_modeling_videomae.py_docs.md)

### `pytest`

Occurrences: 1

Context: ... from huggingface_hub import hf_hub_download from pytest import mark  from transformers import VideoMAECon...

[View in documentation](test_modeling_videomae.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...pare_video():     file = hf_hub_download(         repo_id="hf-internal-testing/spaghetti-video", filename="...

[View in documentation](test_modeling_videomae.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...paghetti-video", filename="eating_spaghetti.npy", repo_type="dataset"     )     video = np.load(file)     ret...

[View in documentation](test_modeling_videomae.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...tils import (     Expectations,     is_flaky,     require_flash_attn,     require_torch,     require_torch_gpu,     re...

[View in documentation](test_modeling_videomae.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...ations,     is_flaky,     require_flash_attn,     require_torch,     require_torch_gpu,     require_vision,     s...

[View in documentation](test_modeling_videomae.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...y,     require_flash_attn,     require_torch,     require_torch_gpu,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...tn,     require_torch,     require_torch_gpu,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_videomae.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...config_and_inputs_for_common()             config.return_dict = True              for model_class in self.all_m...

[View in documentation](test_modeling_videomae.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_videomae.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...e_video()         inputs = image_processor(video, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="VideoMAE does not u...

[View in documentation](test_modeling_videomae.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_fa = model_clas...

[View in documentation](test_modeling_videomae.py_docs.md)

### `scratch`

Occurrences: 1

Context: ...here we manipulate and create new input dict from scratch     additional_model_inputs = ["bool_masked_pos"]...

[View in documentation](test_modeling_videomae.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...Equal(out_len + 1, len(outputs))                  self_attentions = outputs.attentions                  self.assert...

[View in documentation](test_modeling_videomae.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...gth - self.model_tester.num_masks                 seq_len = (                     num_visible_patches if mo...

[View in documentation](test_modeling_videomae.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...me = (image_size // patch_size) ** 2         self.seq_length = (num_frames // tubelet_size) * self.num_patches...

[View in documentation](test_modeling_videomae.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = VideoMAEModelT...

[View in documentation](test_modeling_videomae.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...he PyTorch VideoMAE model."""  import copy import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_attention_outputs(self):         if not self.has_attentions:       ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...           )          return inputs_dict      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_flash_attn_2_inference_equivalence`

Occurrences: 1

Context: ...flash_attn_test     @slow     @is_flaky()     def test_flash_attn_2_inference_equivalence(self):         if not self.has_attentions:       ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...ttest.skip("Not applicable for VideoMAE")     def test_flash_attn_2_inference_equivalence_right_padding(self):         pass   # We will verify our result...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_for_pretraining`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_pretraining(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...ds, seq_len, seq_len],                 )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_inference_for_pretraining`

Occurrences: 1

Context: ...d_slice, rtol=2e-4, atol=2e-4)      @slow     def test_inference_for_pretraining(self):         model = VideoMAEForPreTraining.fro...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_inference_for_video_classification`

Occurrences: 1

Context: ...           else None         )      @slow     def test_inference_for_video_classification(self):         model = VideoMAEForVideoClassifica...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...on="VideoMAE does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...retraining(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "MCG-NJU/videomae-bas...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...dditional_model_inputs = ["bool_masked_pos"]      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_videomae.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...ked_pos"]      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_videomae.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import (     Expectations,     is_flaky,     requ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `torch`

Occurrences: 33

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_videomae.py_docs.md)

### `torch_device`

Occurrences: 20

Context: ...uire_torch_gpu,     require_vision,     slow,     torch_device, ) from transformers.utils import check_torch_loa...

[View in documentation](test_modeling_videomae.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ort hf_hub_download from pytest import mark  from transformers import VideoMAEConfig from transformers.models.au...

[View in documentation](test_modeling_videomae.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...ark  from transformers import VideoMAEConfig from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_videomae.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import (     Expectations,     is_flaky,     requ...

[View in documentation](test_modeling_videomae.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import check_torch_load_is_safe, is_torch_availab...

[View in documentation](test_modeling_videomae.py_docs.md)

### `tubelet_size`

Occurrences: 8

Context: ...    num_channels=3,         patch_size=2,         tubelet_size=2,         num_frames=2,         is_training=True...

[View in documentation](test_modeling_videomae.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...        attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,         initializer_range=0.02,         mask_...

[View in documentation](test_modeling_videomae.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...MAE model."""  import copy import tempfile import unittest from functools import cached_property  import num...

[View in documentation](test_modeling_videomae.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...  num_frames=2,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_videomae.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...nputs["bool_masked_pos"] = torch.load(local_path, weights_only=True)          # forward pass         with torch....

[View in documentation](test_modeling_videomae.py_docs.md)

