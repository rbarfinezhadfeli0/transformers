# Keywords: test_modeling_clipseg.py

**File**: `tests/models/clipseg/test_modeling_clipseg.py`
**Keywords extracted**: 151

---

## Keyword Index

### `CLIPSegConfig`

Occurrences: 5

Context: ...y as np import requests  from transformers import CLIPSegConfig, CLIPSegProcessor, CLIPSegTextConfig, CLIPSegVisi...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `CLIPSegForImageSegmentation`

Occurrences: 6

Context: ...rom torch import nn      from transformers import CLIPSegForImageSegmentation, CLIPSegModel, CLIPSegTextModel, CLIPSegVisionMod...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `CLIPSegModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_vision @require_torch class CLIPSegModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `CLIPSegModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class CLIPSegModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `CLIPSegModelTester`

Occurrences: 2

Context: ...name)         self.assertIsNotNone(model)   class CLIPSegModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `CLIPSegTextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class CLIPSegTextModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `CLIPSegTextModelTester`

Occurrences: 3

Context: ...name)         self.assertIsNotNone(model)   class CLIPSegTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `CLIPSegVisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class CLIPSegVisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `CLIPSegVisionModelTester`

Occurrences: 4

Context: ...on_available():     from PIL import Image   class CLIPSegVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `ConfigTester`

Occurrences: 4

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `Image`

Occurrences: 3

Context: ...S   if is_vision_available():     from PIL import Image   class CLIPSegVisionModelTester:     def __init_...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `MODEL_MAPPING_NAMES`

Occurrences: 2

Context: ...rom transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `ModelTesterMixin`

Occurrences: 4

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch CLIPSeg model."""  import inspect import tempfile...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...CLIPSegVisionConfig from it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretra...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...CLIPSegVisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...return value error         with self.assertRaises(ValueError, msg="doesn't match model"):             with tor...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...t Image   class CLIPSegVisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...False     test_attention_outputs = False      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `all_model_classes`

Occurrences: 6

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (CLIPSegVisionModel,) if is_torch_available() e...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...        ).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3, :3], expected_masks_slice, ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...LIPSeg does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `batch_size`

Occurrences: 25

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.is_training = is_training      ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...f.model_tester = CLIPSegModelTester(self)         common_properties = ["projection_dim", "logit_scale_init_value"]   ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `conditional_embeddings`

Occurrences: 2

Context: ...      self.parent.assertEqual(             result.conditional_embeddings.shape, (self.text_model_tester.batch_size, config...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...f.config_tester = ConfigTester(             self, config_class=CLIPSegVisionConfig, has_text_modality=False, hid...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...ter = CLIPSegVisionModelTester(self)         self.config_tester = ConfigTester(             self, config_class=CL...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values):         model = CLIP...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `create_and_check_model_for_image_segmentation`

Occurrences: 2

Context: ...ision_model_tester.batch_size)         )      def create_and_check_model_for_image_segmentation(self, config, input_ids, attention_mask, pixel_va...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...ase-patch32", size={"height": 180, "width": 180}, crop_size={"height": 180, "width": 180}         )          ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `expected_conditional`

Occurrences: 2

Context: ...   # verify conditional and pooled output         expected_conditional = torch.tensor([0.5601, -0.0314, 0.1980]).to(torc...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `expected_masks_slice`

Occurrences: 2

Context: ...     torch.Size((3, 352, 352)),         )         expected_masks_slice = torch.tensor(             [[-7.4613, -7.4785, -...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `expected_pooled_output`

Occurrences: 2

Context: ....5601, -0.0314, 0.1980]).to(torch_device)         expected_pooled_output = torch.tensor([0.5036, -0.2681, -0.2644]).to(tor...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...coding=True)          # verify the logits         expected_shape = torch.Size((1, 26, 768))          self.assertEq...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...last_hidden_state.shape, expected_shape)          expected_slice = torch.tensor(             [[-0.1538, 0.0322, -0...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `extract_layers`

Occurrences: 5

Context: ...den_layers` in `CLIPSegVisionModelTester`         extract_layers=(1,),     ):         if text_kwargs is None:     ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...-rd64-refined"         model = CLIPSegVisionModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `get_config`

Occurrences: 8

Context: ...age_size, self.image_size])         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...          self, config_class=CLIPSegVisionConfig, has_text_modality=False, hidden_size=37         )      def test_con...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ...num_channels=3,         is_training=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...f,         parent,         batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ... test_modeling_common.py, as CLIPSeg does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `input_mask`

Occurrences: 11

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `inputs_dict`

Occurrences: 13

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...ing_common.py, as CLIPSeg does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...g suite for the PyTorch CLIPSeg model."""  import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 3

Context: ...pos_encoding(self):         # ViT models have an `interpolate_pos_encoding` argument in their forward method,         # allo...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `interpolate_pos_encodiung`

Occurrences: 1

Context: ... return_tensors="pt").to(torch_device)          # interpolate_pos_encodiung false should return value error         with self...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `is_training`

Occurrences: 10

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...h_size[0])         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, num_patches + 1, self.hi...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...)         common_properties = ["projection_dim", "logit_scale_init_value"]         self.config_tester = ConfigTester(     ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `logits_per_image`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.logits_per_image.shape, (self.vision_model_tester.batch_size, self...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `logits_per_text`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.logits_per_text.shape, (self.text_model_tester.batch_size, self.v...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `model_class`

Occurrences: 11

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `model_name`

Occurrences: 9

Context: ...    def test_model_from_pretrained(self):         model_name = "CIDAS/clipseg-rd64-refined"         model = CL...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...gTextModel,) if is_torch_available() else ()      model_split_percents = [0.5, 0.8, 0.9]      def setUp(self):         s...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `model_tester`

Occurrences: 16

Context: ...ddings = False      def setUp(self):         self.model_tester = CLIPSegVisionModelTester(self)         self.con...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...PSegVisionModel     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `num_hidden_layers`

Occurrences: 11

Context: ...is_training=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np import requests  from transformers import C...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...    batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...Segmentation) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": CLIPSegModel} if is_torc...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `pixel_values`

Occurrences: 18

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `pooled_output`

Occurrences: 1

Context: ...=1e-3)         torch.testing.assert_close(outputs.pooled_output[0, :3], expected_pooled_output, rtol=1e-3, atol=1...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 12

Context: ...       self.seq_length = num_patches + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ...pe, (self.batch_size, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `projection_dim`

Occurrences: 3

Context: ..._model_tester.get_config().to_dict(),             projection_dim=64,             reduce_dim=32,             extrac...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `reduce_dim`

Occurrences: 1

Context: ...ict(),             projection_dim=64,             reduce_dim=32,             extract_layers=self.extract_layer...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `requests`

Occurrences: 2

Context: ...mpfile import unittest  import numpy as np import requests  from transformers import CLIPSegConfig, CLIPSegP...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...nfig from transformers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_clipseg.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...config_and_inputs_for_common()             config.return_dict = True              if model_class.__name__ in MO...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `return_labels`

Occurrences: 3

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         # CLIPSegForImageSegmentation req...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...texts, images=[image] * len(texts), padding=True, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="CLIPSeg does not us...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)             vision_config = CLIPSeg...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def prepare_config_and_inp...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...e ()      test_resize_embeddings = False      def setUp(self):         self.model_tester = CLIPSegVisionM...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ... PyTorch CLIPSeg model."""  import inspect import tempfile import unittest  import numpy as np import reques...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...) else {}      test_resize_embeddings = False     test_attention_outputs = False      def _prepare_for_class(self, inputs_...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_config`

Occurrences: 3

Context: ...modality=False, hidden_size=37         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...tes is tested in individual model tests")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_inference_image_segmentation`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_image_segmentation(self):         model_name = "CIDAS/clipseg-rd64-r...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ..._output, rtol=1e-3, atol=1e-3)      @slow     def test_inference_interpolate_pos_encoding(self):         # ViT models have an `interpolate_...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_inputs_embeds`

Occurrences: 3

Context: ...son="CLIPSeg does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_load_vision_text_config`

Occurrences: 1

Context: ..._use_reentrant_false(self):         pass      def test_load_vision_text_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_model`

Occurrences: 3

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_model_for_image_segmentation`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model_for_image_segmentation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 3

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "CIDAS/clipseg-rd64-r...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...rad is tested in individual model tests")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_training`

Occurrences: 3

Context: ...l(*config_and_inputs)      @unittest.skip     def test_training(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 3

Context: ...g(self):         pass      @unittest.skip     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 3

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 3

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...TextConfig, CLIPSegVisionConfig from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...  )          image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         inputs = processo...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(self):         text_config, input_ids, attention_mask = self.text_model_test...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...f __init__(         self,         parent,         text_kwargs=None,         vision_kwargs=None,         is_trai...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `text_model_tester`

Occurrences: 7

Context: ...s = {}          self.parent = parent         self.text_model_tester = CLIPSegTextModelTester(parent, **text_kwargs)  ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `tmp_dir_name`

Occurrences: 6

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...  text_config=self.text_model_tester.get_config().to_dict(),             vision_config=self.vision_model_te...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `torch`

Occurrences: 21

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `torch_device`

Occurrences: 15

Context: ... require_torch,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...nittest  import numpy as np import requests  from transformers import CLIPSegConfig, CLIPSegProcessor, CLIPSegTe...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...el, CLIPSegTextModel, CLIPSegVisionModel     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ssor, CLIPSegTextConfig, CLIPSegVisionConfig from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `unittest`

Occurrences: 22

Context: ... model."""  import inspect import tempfile import unittest  import numpy as np import requests  from transfo...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, pixel_values = self.vision_model_tester.prepare_...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...        parent,         text_kwargs=None,         vision_kwargs=None,         is_training=True,         # This sh...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `vision_model_output`

Occurrences: 2

Context: ...e((1, 26, 768))          self.assertEqual(outputs.vision_model_output.last_hidden_state.shape, expected_shape)         ...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `vision_model_tester`

Occurrences: 8

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = CLIPSegVisionModelTester(parent, **vision_kwarg...

[View in documentation](test_modeling_clipseg.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_clipseg.py_docs.md)

