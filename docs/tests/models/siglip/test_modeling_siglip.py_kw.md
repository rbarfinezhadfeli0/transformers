# Keywords: test_modeling_siglip.py

**File**: `tests/models/siglip/test_modeling_siglip.py`
**Keywords extracted**: 175

---

## Keyword Index

### `ConfigTester`

Occurrences: 4

Context: ...able, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EA...

[View in documentation](test_modeling_siglip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_siglip.py_docs.md)

### `Image`

Occurrences: 3

Context: ...el  if is_vision_available():     from PIL import Image      from transformers import SiglipProcessor   c...

[View in documentation](test_modeling_siglip.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ...AGER_MATCHES_SDPA_INFERENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_siglip.py_docs.md)

### `MultiheadAttention`

Occurrences: 3

Context: ...     # MP works but offload doesn't work when the MultiheadAttention is offloaded     # TODO: One potential solution w...

[View in documentation](test_modeling_siglip.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 3

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_siglip.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch SigLIP model."""  import inspect import tempfile ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipConfig`

Occurrences: 5

Context: ...ed import parameterized  from transformers import SiglipConfig, SiglipTextConfig, SiglipVisionConfig from transf...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipForImageClassification`

Occurrences: 8

Context: ...rom torch import nn      from transformers import SiglipForImageClassification, SiglipModel, SiglipTextModel, SiglipVisionModel ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipForImageClassificationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SiglipForImageClassificationModelTest(SiglipModelTesterMixin, PipelineTesterMixin, unit...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipForImageClassificationModelTester`

Occurrences: 2

Context: ...name)         self.assertIsNotNone(model)   class SiglipForImageClassificationModelTester(SiglipModelTester):     def __init__(self, parent...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipModel`

Occurrences: 8

Context: ...transformers import SiglipForImageClassification, SiglipModel, SiglipTextModel, SiglipVisionModel  if is_vision...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_vision @require_torch class SiglipModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SiglipModelTest(SiglipModelTesterMixin, PipelineTesterMixin, unit...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipModelTester`

Occurrences: 3

Context: ...name)         self.assertIsNotNone(model)   class SiglipModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipModelTesterMixin`

Occurrences: 5

Context: ... from transformers import SiglipProcessor   class SiglipModelTesterMixin(ModelTesterMixin):     def test_sdpa_can_dispatch...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipMultiheadAttentionPoolingHead`

Occurrences: 3

Context: ...would be to add to set preload_module_classes = ["SiglipMultiheadAttentionPoolingHead"]     # in the dispatch_model function     test_c...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import SiglipProcessor   class SiglipModelTesterMixin(ModelTesterMixin):...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipTextConfig`

Occurrences: 5

Context: ...meterized  from transformers import SiglipConfig, SiglipTextConfig, SiglipVisionConfig from transformers.testing_uti...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipTextModel`

Occurrences: 8

Context: ...import SiglipForImageClassification, SiglipModel, SiglipTextModel, SiglipVisionModel  if is_vision_available():    ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipTextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SiglipTextModelTest(SiglipModelTesterMixin, unittest.TestCase):     a...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipTextModelTester`

Occurrences: 3

Context: ...lTesterMixin, self._testMethodName)(self)   class SiglipTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 5

Context: ...ansformers import SiglipConfig, SiglipTextConfig, SiglipVisionConfig from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipVisionModel`

Occurrences: 8

Context: ...mageClassification, SiglipModel, SiglipTextModel, SiglipVisionModel  if is_vision_available():     from PIL import Im...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipVisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SiglipVisionModelTest(SiglipModelTesterMixin, unittest.TestCase):     "...

[View in documentation](test_modeling_siglip.py_docs.md)

### `SiglipVisionModelTester`

Occurrences: 3

Context: ...r.config._attn_implementation == "eager")   class SiglipVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_siglip.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ...pVisionModelTest(SiglipModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `__init__`

Occurrences: 5

Context: ..."eager")   class SiglipVisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_siglip.py_docs.md)

### `additional_model_inputs`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     additional_model_inputs = ["pixel_values"]     all_model_classes = (Sigli...

[View in documentation](test_modeling_siglip.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...ite_models(self):         for model_class in self.all_model_classes:             config, inputs_dict = self.model_tes...

[View in documentation](test_modeling_siglip.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_siglip.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...54]], device=torch_device)          torch.testing.assert_close(outputs.logits_per_image, expected_logits, rtol=1...

[View in documentation](test_modeling_siglip.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_siglip.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...SIGLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...                  tmpdirname,                     attn_implementation="eager",                 )              if hasatt...

[View in documentation](test_modeling_siglip.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `batch_size`

Occurrences: 23

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=4,         patch_size=2,  ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.is_training = is_training      ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_siglip.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...f.config_tester = ConfigTester(             self, config_class=SiglipVisionConfig, has_text_modality=False, hidd...

[View in documentation](test_modeling_siglip.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...ster = SiglipVisionModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Si...

[View in documentation](test_modeling_siglip.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values):         model = Sigl...

[View in documentation](test_modeling_siglip.py_docs.md)

### `dispatch_model`

Occurrences: 3

Context: ...iglipMultiheadAttentionPoolingHead"]     # in the dispatch_model function     test_cpu_offload = False     test_di...

[View in documentation](test_modeling_siglip.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...sor = SiglipProcessor.from_pretrained(model_name, do_resize=False, size={"height": 480, "width": 640})       ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_siglip.py_docs.md)

### `expected_logits`

Occurrences: 2

Context: ...nputs.pixel_values.shape[0])),         )          expected_logits = torch.tensor([[-0.7567, -10.3354]], device=torc...

[View in documentation](test_modeling_siglip.py_docs.md)

### `expected_probs`

Occurrences: 2

Context: ...per_image)  # these are the probabilities         expected_probs = torch.tensor([[3.1937e-01, 3.2463e-05]], device...

[View in documentation](test_modeling_siglip.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ... (480/16) = 1200 patches, 768 hidden size         expected_shape = torch.Size((1, 1200, 768))          self.assert...

[View in documentation](test_modeling_siglip.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...RENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_siglip.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...ith SDPA                 model_sdpa = model_class.from_pretrained(tmpdirname)                  # Load model with ea...

[View in documentation](test_modeling_siglip.py_docs.md)

### `get_config`

Occurrences: 9

Context: ...age_size, self.image_size])         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_siglip.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_siglip.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_siglip.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...           self, config_class=SiglipVisionConfig, has_text_modality=False, hidden_size=37         )      def test_con...

[View in documentation](test_modeling_siglip.py_docs.md)

### `hidden_size`

Occurrences: 18

Context: ...num_channels=3,         is_training=True,         hidden_size=64,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_siglip.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_siglip.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...f,         parent,         batch_size=12,         image_size=4,         patch_size=2,         num_channels=3, ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_siglip.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ...f test_modeling_common.py, as SIGLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_siglip.py_docs.md)

### `input_mask`

Occurrences: 11

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `inputs_dict`

Occurrences: 10

Context: ...ss in self.all_model_classes:             config, inputs_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_siglip.py_docs.md)

### `inputs_embeds`

Occurrences: 5

Context: ...ling_common.py, as SIGLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ng suite for the PyTorch SigLIP model."""  import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ..._layers=2,         num_attention_heads=2,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_siglip.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 1

Context: ....no_grad():             outputs = model(**inputs, interpolate_pos_encoding=True)          # verify the shape         # patch...

[View in documentation](test_modeling_siglip.py_docs.md)

### `is_torch_available`

Occurrences: 8

Context: ...ch_device, ) from transformers.utils import (     is_torch_available,     is_vision_available, )  from ...test_configu...

[View in documentation](test_modeling_siglip.py_docs.md)

### `is_training`

Occurrences: 9

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         hidden_size=64,         num_hidden_...

[View in documentation](test_modeling_siglip.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ormers.utils import (     is_torch_available,     is_vision_available, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_siglip.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...h_size[0])         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, num_patches, self.hidden...

[View in documentation](test_modeling_siglip.py_docs.md)

### `logits_per_image`

Occurrences: 6

Context: ...      self.parent.assertEqual(             result.logits_per_image.shape, (self.vision_model_tester.batch_size, self...

[View in documentation](test_modeling_siglip.py_docs.md)

### `logits_per_text`

Occurrences: 4

Context: ...      self.parent.assertEqual(             result.logits_per_text.shape, (self.text_model_tester.batch_size, self.v...

[View in documentation](test_modeling_siglip.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...ts", "a photo of 2 dogs"], images=image, padding="max_length", return_tensors="pt"         ).to(torch_device) ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_siglip.py_docs.md)

### `model_class`

Occurrences: 8

Context: ..._can_dispatch_composite_models(self):         for model_class in self.all_model_classes:             config, in...

[View in documentation](test_modeling_siglip.py_docs.md)

### `model_eager`

Occurrences: 4

Context: ...# Load model with eager attention                 model_eager = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `model_name`

Occurrences: 12

Context: ...    def test_model_from_pretrained(self):         model_name = "google/siglip-base-patch16-224"         model ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `model_sdpa`

Occurrences: 6

Context: ...       # Load the model with SDPA                 model_sdpa = model_class.from_pretrained(tmpdirname)        ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...pTextModel,) if is_torch_available() else ()      model_split_percents = [0.5, 0.8, 0.9]      # Copied from tests.models...

[View in documentation](test_modeling_siglip.py_docs.md)

### `model_tester`

Occurrences: 14

Context: ...l_classes:             config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()           ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...den_size=64,         num_hidden_layers=2,         num_attention_heads=2,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_siglip.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...      image_size=4,         patch_size=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_siglip.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ...is_training=True,         hidden_size=64,         num_hidden_layers=2,         num_attention_heads=2,         interme...

[View in documentation](test_modeling_siglip.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...e seq length equals the number of patches         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_siglip.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np import requests from parameterized import p...

[View in documentation](test_modeling_siglip.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...unittest  import numpy as np import requests from parameterized import parameterized  from transformers import Si...

[View in documentation](test_modeling_siglip.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...     batch_size=12,         image_size=4,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_siglip.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 2

Context: ...SiglipModel,) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": SiglipModel} if is_torch...

[View in documentation](test_modeling_siglip.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_siglip.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `preload_module_classes`

Occurrences: 3

Context: ...DO: One potential solution would be to add to set preload_module_classes = ["SiglipMultiheadAttentionPoolingHead"]     # i...

[View in documentation](test_modeling_siglip.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 17

Context: ...els.clip.test_modeling_clip.CLIPVisionModelTester.prepare_config_and_inputs     def prepare_config_and_inputs(self):         ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 10

Context: ...          config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()             model = model_class(config)        ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](test_modeling_siglip.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_siglip.py_docs.md)

### `requests`

Occurrences: 2

Context: ...mpfile import unittest  import numpy as np import requests from parameterized import parameterized  from tra...

[View in documentation](test_modeling_siglip.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...nfig from transformers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_siglip.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...       "pixel_values": pixel_values,             "return_loss": False,         }         return config, inputs_...

[View in documentation](test_modeling_siglip.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... of 2 dogs"], images=image, padding="max_length", return_tensors="pt"         ).to(torch_device)          # forwar...

[View in documentation](test_modeling_siglip.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_siglip.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="SIGLIP does not use...

[View in documentation](test_modeling_siglip.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # Load the model wit...

[View in documentation](test_modeling_siglip.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches      # Copied from tests.models.cli...

[View in documentation](test_modeling_siglip.py_docs.md)

### `setUp`

Occurrences: 5

Context: ... False     test_disk_offload_bin = False      def setUp(self):         self.model_tester = SiglipVisionMo...

[View in documentation](test_modeling_siglip.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...e PyTorch SigLIP model."""  import inspect import tempfile import unittest  import numpy as np import reques...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ...) else {}      test_resize_embeddings = False     test_attention_outputs = False     # MP works but offload doesn't work w...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_config`

Occurrences: 4

Context: ...modality=False, hidden_size=37         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ch_available,     is_vision_available, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_cpu_offload`

Occurrences: 3

Context: ...ngHead"]     # in the dispatch_model function     test_cpu_offload = False     test_disk_offload_safetensors = False...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 3

Context: ...lse     test_disk_offload_safetensors = False     test_disk_offload_bin = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 3

Context: ...h_model function     test_cpu_offload = False     test_disk_offload_safetensors = False     test_disk_offload_bin = False      de...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 1

Context: ..._MATCHES_SDPA_INFERENCE_PARAMETERIZATION)     def test_eager_matches_sdpa_inference(self, *args):         # adding only flaky decorat...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_hidden_states_output`

Occurrences: 2

Context: ...ests.models.clip.test_modeling_clip.CLIPModelTest.test_hidden_states_output     def test_hidden_states_output(self):         ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         model_name = "google/siglip-base-p...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ...d_probs, rtol=1e-3, atol=1e-3)      @slow     def test_inference_interpolate_pos_encoding(self):         model_name = "google/siglip-base-p...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_inputs_embeds`

Occurrences: 6

Context: ...ason="SIGLIP does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_load_vision_text_config`

Occurrences: 2

Context: ...ests.models.clip.test_modeling_clip.CLIPModelTest.test_load_vision_text_config with CLIP->Siglip     def test_load_vision_text_c...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_model`

Occurrences: 5

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 3

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "google/siglip-base-p...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 4

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_modeling_clip`

Occurrences: 15

Context: ... num_patches      # Copied from tests.models.clip.test_modeling_clip.CLIPVisionModelTester.prepare_config_and_inputs  ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_resize_embeddings`

Occurrences: 3

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False     # MP works but offload doesn't work w...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...ests.models.clip.test_modeling_clip.CLIPModelTest.test_retain_grad_hidden_states_attentions     def test_retain_grad_hidden_states_attentions...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...SiglipModelTesterMixin(ModelTesterMixin):     def test_sdpa_can_dispatch_composite_models(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_training`

Occurrences: 2

Context: ...el does not support standalone training")     def test_training(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 3

Context: ...el does not support standalone training")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 3

Context: ...el does not support standalone training")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_siglip.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 3

Context: ...el does not support standalone training")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_siglip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...pTextConfig, SiglipVisionConfig from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPModelTest.test_hidden_states_output`

Occurrences: 1

Context: ...ted in individual model tests")     # Copied from tests.models.clip.test_modeling_clip.CLIPModelTest.test_hidden_states_output     def test_hidden_states_output(self):         ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPModelTest.test_inputs_embeds`

Occurrences: 1

Context: ...ted in individual model tests")     # Copied from tests.models.clip.test_modeling_clip.CLIPModelTest.test_inputs_embeds     def test_inputs_embeds(self):         pass   ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPModelTest.test_load_vision_text_config`

Occurrences: 1

Context: ...embeddings(self):         pass      # Copied from tests.models.clip.test_modeling_clip.CLIPModelTest.test_load_vision_text_config with CLIP->Siglip     def test_load_vision_text_c...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPModelTest.test_model`

Occurrences: 1

Context: ...nfig_tester.run_common_tests()      # Copied from tests.models.clip.test_modeling_clip.CLIPModelTest.test_model     def test_model(self):         config_and_inpu...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPModelTest.test_model_get_set_embeddings`

Occurrences: 1

Context: ... have input/output embeddings")     # Copied from tests.models.clip.test_modeling_clip.CLIPModelTest.test_model_get_set_embeddings     def test_model_get_set_embeddings(self):     ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPModelTest.test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...ted in individual model tests")     # Copied from tests.models.clip.test_modeling_clip.CLIPModelTest.test_retain_grad_hidden_states_attentions     def test_retain_grad_hidden_states_attentions...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPModelTester.prepare_config_and_inputs`

Occurrences: 1

Context: ...self.is_training = is_training      # Copied from tests.models.clip.test_modeling_clip.CLIPModelTester.prepare_config_and_inputs     def prepare_config_and_inputs(self):         ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPTextModelTest.setUp`

Occurrences: 1

Context: ...lit_percents = [0.5, 0.8, 0.9]      # Copied from tests.models.clip.test_modeling_clip.CLIPTextModelTest.setUp with CLIP->Siglip     def setUp(self):         se...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPTextModelTest.test_config`

Occurrences: 1

Context: ...lipTextConfig, hidden_size=37)      # Copied from tests.models.clip.test_modeling_clip.CLIPTextModelTest.test_config     def test_config(self):         self.config_te...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPTextModelTest.test_inputs_embeds`

Occurrences: 1

Context: ...ip does not use inputs_embeds")     # Copied from tests.models.clip.test_modeling_clip.CLIPTextModelTest.test_inputs_embeds     def test_inputs_embeds(self):         pass   ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPTextModelTest.test_model`

Occurrences: 1

Context: ...nfig_tester.run_common_tests()      # Copied from tests.models.clip.test_modeling_clip.CLIPTextModelTest.test_model     def test_model(self):         config_and_inpu...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPTextModelTester.prepare_config_and_inputs`

Occurrences: 1

Context: ...nge         self.scope = scope      # Copied from tests.models.clip.test_modeling_clip.CLIPTextModelTester.prepare_config_and_inputs     def prepare_config_and_inputs(self):         ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPTextModelTester.prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...batch_size, self.hidden_size))      # Copied from tests.models.clip.test_modeling_clip.CLIPTextModelTester.prepare_config_and_inputs_for_common     def prepare_config_and_inputs_for_common(self...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPVisionModelTester.prepare_config_and_inputs`

Occurrences: 1

Context: ... self.seq_length = num_patches      # Copied from tests.models.clip.test_modeling_clip.CLIPVisionModelTester.prepare_config_and_inputs     def prepare_config_and_inputs(self):         ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests.models.clip.test_modeling_clip.CLIPVisionModelTester.prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...batch_size, self.hidden_size))      # Copied from tests.models.clip.test_modeling_clip.CLIPVisionModelTester.prepare_config_and_inputs_for_common     def prepare_config_and_inputs_for_common(self...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...mage         image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         processor = Sigli...

[View in documentation](test_modeling_siglip.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(self):         text_config, input_ids, attention_mask = self.text_model_test...

[View in documentation](test_modeling_siglip.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...SiglipModelTester:     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):     ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `text_model`

Occurrences: 3

Context: ... == "eager")              if hasattr(model_sdpa, "text_model"):                 self.assertTrue(model_sdpa.tex...

[View in documentation](test_modeling_siglip.py_docs.md)

### `text_model_tester`

Occurrences: 6

Context: ...s = {}          self.parent = parent         self.text_model_tester = SiglipTextModelTester(parent, **text_kwargs)   ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `tmp_dir_name`

Occurrences: 6

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_siglip.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...  text_config=self.text_model_tester.get_config().to_dict(),             vision_config=self.vision_model_te...

[View in documentation](test_modeling_siglip.py_docs.md)

### `torch`

Occurrences: 15

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_siglip.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ... require_torch,     require_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_...

[View in documentation](test_modeling_siglip.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...sts from parameterized import parameterized  from transformers import SiglipConfig, SiglipTextConfig, SiglipVisi...

[View in documentation](test_modeling_siglip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...Config, SiglipTextConfig, SiglipVisionConfig from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_available,     is_vision_av...

[View in documentation](test_modeling_siglip.py_docs.md)

### `unittest`

Occurrences: 25

Context: ... model."""  import inspect import tempfile import unittest  import numpy as np import requests from paramete...

[View in documentation](test_modeling_siglip.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_siglip.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_siglip.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, pixel_values = self.vision_model_tester.prepare_...

[View in documentation](test_modeling_siglip.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):         if text_kwargs i...

[View in documentation](test_modeling_siglip.py_docs.md)

### `vision_model`

Occurrences: 3

Context: ...           )              if hasattr(model_sdpa, "vision_model"):                 self.assertTrue(model_sdpa.vis...

[View in documentation](test_modeling_siglip.py_docs.md)

### `vision_model_output`

Occurrences: 1

Context: ...(1, 1200, 768))          self.assertEqual(outputs.vision_model_output.last_hidden_state.shape, expected_shape) ...

[View in documentation](test_modeling_siglip.py_docs.md)

### `vision_model_tester`

Occurrences: 10

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = SiglipVisionModelTester(parent, **vision_kwargs...

[View in documentation](test_modeling_siglip.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=64,         num_hidden_la...

[View in documentation](test_modeling_siglip.py_docs.md)

