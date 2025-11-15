# Keywords: test_modeling_clip.py

**File**: `tests/models/clip/test_modeling_clip.py`
**Keywords extracted**: 165

---

## Keyword Index

### `CLIPConfig`

Occurrences: 5

Context: ...ed import parameterized  from transformers import CLIPConfig, CLIPTextConfig, CLIPVisionConfig from transforme...

[View in documentation](test_modeling_clip.py_docs.md)

### `CLIPForImageClassificationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class CLIPForImageClassificationModelTest(CLIPModelTesterMixin, PipelineTesterMixin, unitte...

[View in documentation](test_modeling_clip.py_docs.md)

### `CLIPForImageClassificationModelTester`

Occurrences: 2

Context: ...e compiled dynamic, error in clip_loss`")   class CLIPForImageClassificationModelTester(CLIPModelTester):     def __init__(self, parent):...

[View in documentation](test_modeling_clip.py_docs.md)

### `CLIPModelIntegrationTest`

Occurrences: 1

Context: ... return im   @require_vision @require_torch class CLIPModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_clip.py_docs.md)

### `CLIPModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class CLIPModelTest(CLIPModelTesterMixin, PipelineTesterMixin, unitte...

[View in documentation](test_modeling_clip.py_docs.md)

### `CLIPModelTester`

Occurrences: 3

Context: ...al_attention_mask` and `attention_mask`")   class CLIPModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_clip.py_docs.md)

### `CLIPModelTesterMixin`

Occurrences: 5

Context: ...lTesterMixin, self._testMethodName)(self)   class CLIPModelTesterMixin(ModelTesterMixin):     """     Subclass of ModelT...

[View in documentation](test_modeling_clip.py_docs.md)

### `CLIPProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import CLIPProcessor   class CLIPVisionModelTester:     def __init__( ...

[View in documentation](test_modeling_clip.py_docs.md)

### `CLIPTextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class CLIPTextModelTest(CLIPModelTesterMixin, unittest.TestCase):     all...

[View in documentation](test_modeling_clip.py_docs.md)

### `CLIPTextModelTester`

Occurrences: 3

Context: ...test_sdpa_can_dispatch_composite_models()   class CLIPTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_clip.py_docs.md)

### `CLIPVisionModelTest`

Occurrences: 1

Context: ...implementation == "eager")   @require_torch class CLIPVisionModelTest(CLIPModelTesterMixin, unittest.TestCase):     """...

[View in documentation](test_modeling_clip.py_docs.md)

### `CLIPVisionModelTester`

Occurrences: 3

Context: ...   from transformers import CLIPProcessor   class CLIPVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_clip.py_docs.md)

### `ConfigTester`

Occurrences: 4

Context: ...able, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EA...

[View in documentation](test_modeling_clip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_clip.py_docs.md)

### `Image`

Occurrences: 3

Context: ... )  if is_vision_available():     from PIL import Image      from transformers import CLIPProcessor   cla...

[View in documentation](test_modeling_clip.py_docs.md)

### `ModelTesterMixin`

Occurrences: 8

Context: ...AGER_MATCHES_SDPA_INFERENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     is_flaky,...

[View in documentation](test_modeling_clip.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_clip.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 3

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_clip.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch CLIP model."""  import inspect import tempfile im...

[View in documentation](test_modeling_clip.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_clip.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ...LIPVisionModelTest(CLIPModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_clip.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...return value error         with self.assertRaises(ValueError, msg="doesn't match model"):             with tor...

[View in documentation](test_modeling_clip.py_docs.md)

### `__init__`

Occurrences: 5

Context: ...PProcessor   class CLIPVisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_clip.py_docs.md)

### `additional_model_inputs`

Occurrences: 1

Context: ...nModel} if is_torch_available() else {}     )     additional_model_inputs = ["pixel_values"]      test_resize_embeddings = ...

[View in documentation](test_modeling_clip.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...ite_models(self):         for model_class in self.all_model_classes:             config, inputs_dict = self.model_tes...

[View in documentation](test_modeling_clip.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_clip.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...49]], device=torch_device)          torch.testing.assert_close(outputs.logits_per_image, expected_logits, rtol=1...

[View in documentation](test_modeling_clip.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_clip.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...s CLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_clip.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...el_sdpa = model_class.from_pretrained(tmpdirname, attn_implementation="sdpa")                 model_sdpa = model_sdpa.e...

[View in documentation](test_modeling_clip.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_clip.py_docs.md)

### `batch_size`

Occurrences: 27

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_clip.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.is_training = is_training      ...

[View in documentation](test_modeling_clip.py_docs.md)

### `causal_attention_mask`

Occurrences: 2

Context: ...t(reason="CLIPTextModel has two attention masks: `causal_attention_mask` and `attention_mask`")   class CLIPModelTester: ...

[View in documentation](test_modeling_clip.py_docs.md)

### `clip_loss`

Occurrences: 1

Context: ...n="CLIP model can't be compiled dynamic, error in clip_loss`")   class CLIPForImageClassificationModelTester(...

[View in documentation](test_modeling_clip.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...self.model_tester = CLIPModelTester(self)         common_properties = ["projection_dim", "logit_scale_init_value"]   ...

[View in documentation](test_modeling_clip.py_docs.md)

### `config_and_inputs`

Occurrences: 18

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_clip.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...)         self.config_tester = ConfigTester(self, config_class=CLIPVisionConfig, has_text_modality=False, hidden...

[View in documentation](test_modeling_clip.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...tester = CLIPVisionModelTester(self)         self.config_tester = ConfigTester(self, config_class=CLIPVisionConfi...

[View in documentation](test_modeling_clip.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values):         model = CLIP...

[View in documentation](test_modeling_clip.py_docs.md)

### `create_and_check_model_with_projection`

Occurrences: 4

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_model_with_projection(self, config, pixel_values):         model = CLIP...

[View in documentation](test_modeling_clip.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...ase-patch32", size={"height": 180, "width": 180}, crop_size={"height": 180, "width": 180}         )          ...

[View in documentation](test_modeling_clip.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_clip.py_docs.md)

### `expected_logits`

Occurrences: 2

Context: ...nputs.pixel_values.shape[0])),         )          expected_logits = torch.tensor([[24.5701, 19.3049]], device=torch...

[View in documentation](test_modeling_clip.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...coding=True)          # verify the logits         expected_shape = torch.Size((1, 26, 768))          self.assertEq...

[View in documentation](test_modeling_clip.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...last_hidden_state.shape, expected_shape)          expected_slice = torch.tensor(             [[-0.1538, 0.0322, -0...

[View in documentation](test_modeling_clip.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...RENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     is_flaky,     random_attenti...

[View in documentation](test_modeling_clip.py_docs.md)

### `from_pretrained`

Occurrences: 13

Context: ...clarity)                 model_sdpa = model_class.from_pretrained(tmpdirname, attn_implementation="sdpa")          ...

[View in documentation](test_modeling_clip.py_docs.md)

### `get_config`

Occurrences: 9

Context: ...age_size, self.image_size])         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_clip.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_clip.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_clip.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...ConfigTester(self, config_class=CLIPVisionConfig, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_clip.py_docs.md)

### `hidden_size`

Occurrences: 20

Context: ...num_channels=3,         is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden...

[View in documentation](test_modeling_clip.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     is_flaky,     random_attention_mask, ) from ...

[View in documentation](test_modeling_clip.py_docs.md)

### `image_embeds`

Occurrences: 1

Context: ...den_size))         self.parent.assertEqual(result.image_embeds.shape, (self.batch_size, self.projection_dim))   ...

[View in documentation](test_modeling_clip.py_docs.md)

### `image_size`

Occurrences: 18

Context: ...f,         parent,         batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_clip.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_clip.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ... of test_modeling_common.py, as CLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_clip.py_docs.md)

### `input_mask`

Occurrences: 13

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_clip.py_docs.md)

### `inputs_dict`

Occurrences: 10

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_clip.py_docs.md)

### `inputs_embeds`

Occurrences: 5

Context: ...deling_common.py, as CLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_clip.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ting suite for the PyTorch CLIP model."""  import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_clip.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_clip.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 3

Context: ...os_encoding(self):         # CLIP models have an `interpolate_pos_encoding` argument in their forward method,         # allo...

[View in documentation](test_modeling_clip.py_docs.md)

### `interpolate_pos_encodiung`

Occurrences: 1

Context: ... return_tensors="pt").to(torch_device)          # interpolate_pos_encodiung false should return value error         with self...

[View in documentation](test_modeling_clip.py_docs.md)

### `is_flaky`

Occurrences: 5

Context: ...sterMixin,     floats_tensor,     ids_tensor,     is_flaky,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_clip.py_docs.md)

### `is_torch_available`

Occurrences: 8

Context: ...ch_device, ) from transformers.utils import (     is_torch_available,     is_vision_available, )  from ...test_configu...

[View in documentation](test_modeling_clip.py_docs.md)

### `is_training`

Occurrences: 9

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         hidden_size=32,         projection_...

[View in documentation](test_modeling_clip.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ormers.utils import (     is_torch_available,     is_vision_available, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_clip.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...h_size[0])         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, num_patches + 1, self.hi...

[View in documentation](test_modeling_clip.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...)         common_properties = ["projection_dim", "logit_scale_init_value"]         self.config_tester = ConfigTester(     ...

[View in documentation](test_modeling_clip.py_docs.md)

### `logits_per_image`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.logits_per_image.shape, (self.vision_model_tester.batch_size, self...

[View in documentation](test_modeling_clip.py_docs.md)

### `logits_per_text`

Occurrences: 2

Context: ...      self.parent.assertEqual(             result.logits_per_text.shape, (self.text_model_tester.batch_size, self.v...

[View in documentation](test_modeling_clip.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_clip.py_docs.md)

### `model_class`

Occurrences: 8

Context: ..._can_dispatch_composite_models(self):         for model_class in self.all_model_classes:             config, in...

[View in documentation](test_modeling_clip.py_docs.md)

### `model_eager`

Occurrences: 6

Context: ...# Load model with eager attention                 model_eager = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_clip.py_docs.md)

### `model_name`

Occurrences: 13

Context: ...    def test_model_from_pretrained(self):         model_name = "openai/clip-vit-base-patch32"         model = ...

[View in documentation](test_modeling_clip.py_docs.md)

### `model_sdpa`

Occurrences: 8

Context: ..., but we explicit it for clarity)                 model_sdpa = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_clip.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...hProjection) if is_torch_available() else ()      model_split_percents = [0.5, 0.8, 0.9]      def setUp(self):         s...

[View in documentation](test_modeling_clip.py_docs.md)

### `model_tester`

Occurrences: 18

Context: ...l_classes:             config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()           ...

[View in documentation](test_modeling_clip.py_docs.md)

### `no_grad`

Occurrences: 8

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_clip.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...tion_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_clip.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_clip.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ...idden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_clip.py_docs.md)

### `num_patches`

Occurrences: 8

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_clip.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np import pytest import requests from paramete...

[View in documentation](test_modeling_clip.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...s, and are not supposed to be used or tested with padding_side="left".     """      def test_sdpa_can_dispatch_c...

[View in documentation](test_modeling_clip.py_docs.md)

### `parameterized`

Occurrences: 7

Context: ...rt numpy as np import pytest import requests from parameterized import parameterized  from transformers import CL...

[View in documentation](test_modeling_clip.py_docs.md)

### `patch_size`

Occurrences: 16

Context: ...    batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_clip.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 2

Context: ... (CLIPModel,) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": CLIPModel, "im...

[View in documentation](test_modeling_clip.py_docs.md)

### `pixel_values`

Occurrences: 25

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_clip.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_clip.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 16

Context: ...       self.seq_length = num_patches + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_clip.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 8

Context: ... (self.batch_size, self.projection_dim))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_clip.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](test_modeling_clip.py_docs.md)

### `projection_dim`

Occurrences: 14

Context: ...is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_clip.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...mpfile import unittest  import numpy as np import pytest import requests from parameterized import paramet...

[View in documentation](test_modeling_clip.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ... floats_tensor,     ids_tensor,     is_flaky,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_clip.py_docs.md)

### `requests`

Occurrences: 2

Context: ...unittest  import numpy as np import pytest import requests from parameterized import parameterized  from tra...

[View in documentation](test_modeling_clip.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...nfig from transformers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_clip.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_clip.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...       "pixel_values": pixel_values,             "return_loss": True,         }         return config, inputs_d...

[View in documentation](test_modeling_clip.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... "a photo of a dog"], images=image, padding=True, return_tensors="pt"         ).to(torch_device)          # forwar...

[View in documentation](test_modeling_clip.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_clip.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="CLIP does not use i...

[View in documentation](test_modeling_clip.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # Load the model wit...

[View in documentation](test_modeling_clip.py_docs.md)

### `seq_length`

Occurrences: 13

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def prepare_config_and_inp...

[View in documentation](test_modeling_clip.py_docs.md)

### `setUp`

Occurrences: 4

Context: ...e ()      test_resize_embeddings = False      def setUp(self):         self.model_tester = CLIPVisionMode...

[View in documentation](test_modeling_clip.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_clip.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...the PyTorch CLIP model."""  import inspect import tempfile import unittest  import numpy as np import pytest...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ..._values"]      test_resize_embeddings = False     test_attention_outputs = False     _is_composite = True      def setUp(s...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_config`

Occurrences: 3

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ch_available,     is_vision_available, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 5

Context: ..._MATCHES_SDPA_INFERENCE_PARAMETERIZATION)     def test_eager_matches_sdpa_inference(self, *args):         return getattr(ModelTesterM...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...tes is tested in individual model tests")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         model_name = "openai/clip-vit-base...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ..._logits, rtol=1e-3, atol=1e-3)      @slow     def test_inference_interpolate_pos_encoding(self):         # CLIP models have an `interpolate...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_inputs_embeds`

Occurrences: 4

Context: ...reason="CLIP does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_load_vision_text_config`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_load_vision_text_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_model`

Occurrences: 3

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 3

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "openai/clip-vit-base...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 3

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_model_with_projection`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_with_projection(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_model_with_projection_from_pretrained`

Occurrences: 2

Context: ...   self.assertIsNotNone(model)      @slow     def test_model_with_projection_from_pretrained(self):         model_name = "openai/clip-vit-base...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...   is_flaky,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_resize_embeddings`

Occurrences: 3

Context: ...hProjection) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...rad is tested in individual model tests")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...k`")      @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         self.skipTest(reason="CLIP model c...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 9

Context: ...tested with padding_side="left".     """      def test_sdpa_can_dispatch_composite_models(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 2

Context: ...est_sdpa_can_dispatch_composite_models()      def test_sdpa_can_dispatch_on_flash(self):         self.skipTest(reason="CLIPTextMode...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_training`

Occurrences: 2

Context: ...n(*config_and_inputs)      @unittest.skip     def test_training(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 3

Context: ...g(self):         pass      @unittest.skip     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 3

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_clip.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 3

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_clip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...LIPTextConfig, CLIPVisionConfig from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_clip.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...  )          image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         inputs = processo...

[View in documentation](test_modeling_clip.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(self):         text_config, input_ids, attention_mask = self.text_model_test...

[View in documentation](test_modeling_clip.py_docs.md)

### `text_embeds`

Occurrences: 1

Context: ...den_size))         self.parent.assertEqual(result.text_embeds.shape, (self.batch_size, self.projection_dim))   ...

[View in documentation](test_modeling_clip.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...s CLIPModelTester:     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):     ...

[View in documentation](test_modeling_clip.py_docs.md)

### `text_model`

Occurrences: 3

Context: ... == "eager")              if hasattr(model_sdpa, "text_model"):                 self.assertTrue(model_sdpa.tex...

[View in documentation](test_modeling_clip.py_docs.md)

### `text_model_tester`

Occurrences: 6

Context: ...s = {}          self.parent = parent         self.text_model_tester = CLIPTextModelTester(parent, **text_kwargs)     ...

[View in documentation](test_modeling_clip.py_docs.md)

### `text_projection`

Occurrences: 1

Context: ...ne(model)         self.assertTrue(hasattr(model, "text_projection"))      @parameterized.expand(TEST_EAGER_MATCHES_...

[View in documentation](test_modeling_clip.py_docs.md)

### `tmp_dir_name`

Occurrences: 6

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_clip.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...  text_config=self.text_model_tester.get_config().to_dict(),             vision_config=self.vision_model_te...

[View in documentation](test_modeling_clip.py_docs.md)

### `torch`

Occurrences: 17

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_clip.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...on_mask` and `attention_mask`")      @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_clip.py_docs.md)

### `torch_device`

Occurrences: 14

Context: ... require_torch,     require_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_...

[View in documentation](test_modeling_clip.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...sts from parameterized import parameterized  from transformers import CLIPConfig, CLIPTextConfig, CLIPVisionConf...

[View in documentation](test_modeling_clip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...CLIPConfig, CLIPTextConfig, CLIPVisionConfig from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_clip.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_available,     is_vision_av...

[View in documentation](test_modeling_clip.py_docs.md)

### `unittest`

Occurrences: 25

Context: ... model."""  import inspect import tempfile import unittest  import numpy as np import pytest import requests...

[View in documentation](test_modeling_clip.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_clip.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_clip.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, pixel_values = self.vision_model_tester.prepare_...

[View in documentation](test_modeling_clip.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):         if text_kwargs i...

[View in documentation](test_modeling_clip.py_docs.md)

### `vision_model`

Occurrences: 3

Context: ...orch_device)              if hasattr(model_sdpa, "vision_model"):                 self.assertTrue(model_sdpa.vis...

[View in documentation](test_modeling_clip.py_docs.md)

### `vision_model_output`

Occurrences: 2

Context: ...e((1, 26, 768))          self.assertEqual(outputs.vision_model_output.last_hidden_state.shape, expected_shape)         ...

[View in documentation](test_modeling_clip.py_docs.md)

### `vision_model_tester`

Occurrences: 10

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = CLIPVisionModelTester(parent, **vision_kwargs) ...

[View in documentation](test_modeling_clip.py_docs.md)

### `visual_projection`

Occurrences: 1

Context: ...ne(model)         self.assertTrue(hasattr(model, "visual_projection"))      @parameterized.expand(TEST_EAGER_MATCHES_...

[View in documentation](test_modeling_clip.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         projection_di...

[View in documentation](test_modeling_clip.py_docs.md)

