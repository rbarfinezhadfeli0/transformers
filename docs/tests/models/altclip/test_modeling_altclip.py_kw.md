# Keywords: test_modeling_altclip.py

**File**: `tests/models/altclip/test_modeling_altclip.py`
**Keywords extracted**: 148

---

## Keyword Index

### `AltCLIPConfig`

Occurrences: 3

Context: ...y as np import requests  from transformers import AltCLIPConfig, AltCLIPProcessor, AltCLIPTextConfig, AltCLIPVisi...

[View in documentation](test_modeling_altclip.py_docs.md)

### `AltCLIPModel`

Occurrences: 7

Context: ...port torch.nn as nn      from transformers import AltCLIPModel, AltCLIPTextModel, AltCLIPVisionModel  if is_visi...

[View in documentation](test_modeling_altclip.py_docs.md)

### `AltCLIPModelIntegrationTest`

Occurrences: 1

Context: ...one(model)   @require_vision @require_torch class AltCLIPModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_altclip.py_docs.md)

### `AltCLIPModelTest`

Occurrences: 1

Context: ...m=True).raw)     return im   @require_torch class AltCLIPModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_altclip.py_docs.md)

### `AltCLIPModelTester`

Occurrences: 2

Context: ...name)         self.assertIsNotNone(model)   class AltCLIPModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_altclip.py_docs.md)

### `AltCLIPTextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class AltCLIPTextModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_altclip.py_docs.md)

### `AltCLIPTextModelTester`

Occurrences: 3

Context: ...model_from_pretrained(self):         pass   class AltCLIPTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `AltCLIPVisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class AltCLIPVisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `AltCLIPVisionModelTester`

Occurrences: 3

Context: ...on_available():     from PIL import Image   class AltCLIPVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `ConfigTester`

Occurrences: 4

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_altclip.py_docs.md)

### `FeatureExtractionPipelineTests`

Occurrences: 1

Context: ...me,     ):         if pipeline_test_case_name == "FeatureExtractionPipelineTests":             return True          return False  ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_altclip.py_docs.md)

### `Image`

Occurrences: 3

Context: ...el  if is_vision_available():     from PIL import Image   class AltCLIPVisionModelTester:     def __init_...

[View in documentation](test_modeling_altclip.py_docs.md)

### `ModelTesterMixin`

Occurrences: 4

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_altclip.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     i...

[View in documentation](test_modeling_altclip.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch AltCLIP model."""  import inspect import unittest...

[View in documentation](test_modeling_altclip.py_docs.md)

### `SunMarc`

Occurrences: 1

Context: ...l,) if is_torch_available() else ()      # TODO (@SunMarc): Fix me     @unittest.skip(reason="It's broken."...

[View in documentation](test_modeling_altclip.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...AltCLIPVisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...return value error         with self.assertRaises(ValueError, msg="doesn't match model"):             with tor...

[View in documentation](test_modeling_altclip.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...t Image   class AltCLIPVisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_altclip.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (AltCLIPVisionModel,) if is_torch_available() e...

[View in documentation](test_modeling_altclip.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_altclip.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...04]], device=torch_device)          torch.testing.assert_close(probs, expected_probs, rtol=5e-3, atol=5e-3)     ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_altclip.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...s CLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.is_training = is_training      ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...             has_text_modality=False,             common_properties=["projection_dim", "logit_scale_init_value"],    ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_altclip.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...f.config_tester = ConfigTester(             self, config_class=AltCLIPVisionConfig, has_text_modality=False, hid...

[View in documentation](test_modeling_altclip.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...ter = AltCLIPVisionModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Al...

[View in documentation](test_modeling_altclip.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values):         model = AltC...

[View in documentation](test_modeling_altclip.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...         model_name, size={"shortest_edge": 180}, crop_size={"height": 180, "width": 180}         )          ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_altclip.py_docs.md)

### `expected_probs`

Occurrences: 2

Context: ...= outputs.logits_per_image.softmax(dim=1)         expected_probs = torch.tensor([[9.9942e-01, 5.7805e-04]], device...

[View in documentation](test_modeling_altclip.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...coding=True)          # verify the logits         expected_shape = torch.Size((1, 145, 1024))         print("niles...

[View in documentation](test_modeling_altclip.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...last_hidden_state.shape, expected_shape)          expected_slice = torch.tensor(             [[-0.3589, -0.5939, 0...

[View in documentation](test_modeling_altclip.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_altclip.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_altclip.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...= "BAAI/AltCLIP"         model = AltCLIPTextModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `get_config`

Occurrences: 8

Context: ...age_size, self.image_size])         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_altclip.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_altclip.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_altclip.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...          self, config_class=AltCLIPVisionConfig, has_text_modality=False, hidden_size=37         )      def test_con...

[View in documentation](test_modeling_altclip.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...num_channels=3,         is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden...

[View in documentation](test_modeling_altclip.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_altclip.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ..._pretrained(model_name).to(torch_device)          image_processor = AltCLIPProcessor.from_pretrained(             m...

[View in documentation](test_modeling_altclip.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_altclip.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...f,         parent,         batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_altclip.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_altclip.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ... of test_modeling_common.py, as CLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_altclip.py_docs.md)

### `input_mask`

Occurrences: 11

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_altclip.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...deling_common.py, as CLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...g suite for the PyTorch AltCLIP model."""  import inspect import unittest  import numpy as np import reques...

[View in documentation](test_modeling_altclip.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_altclip.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 3

Context: ...pos_encoding(self):         # ViT models have an `interpolate_pos_encoding` argument in their forward method,         # allo...

[View in documentation](test_modeling_altclip.py_docs.md)

### `interpolate_pos_encodiung`

Occurrences: 1

Context: ... return_tensors="pt").to(torch_device)          # interpolate_pos_encodiung false should return value error         with self...

[View in documentation](test_modeling_altclip.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...led tests when this model gets more usage     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_altclip.py_docs.md)

### `is_training`

Occurrences: 9

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         hidden_size=32,         projection_...

[View in documentation](test_modeling_altclip.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_altclip.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...h_size[0])         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, num_patches + 1, self.hi...

[View in documentation](test_modeling_altclip.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...            common_properties=["projection_dim", "logit_scale_init_value"],         )      def test_model(self):         c...

[View in documentation](test_modeling_altclip.py_docs.md)

### `logits_per_image`

Occurrences: 2

Context: ...its         self.assertEqual(             outputs.logits_per_image.shape,             torch.Size((inputs.pixel_value...

[View in documentation](test_modeling_altclip.py_docs.md)

### `logits_per_text`

Occurrences: 1

Context: ...  )         self.assertEqual(             outputs.logits_per_text.shape,             torch.Size((inputs.input_ids.s...

[View in documentation](test_modeling_altclip.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_altclip.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_altclip.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_altclip.py_docs.md)

### `model_name`

Occurrences: 10

Context: ...    def test_model_from_pretrained(self):         model_name = "BAAI/AltCLIP"         model = AltCLIPTextModel...

[View in documentation](test_modeling_altclip.py_docs.md)

### `model_tester`

Occurrences: 11

Context: ...ddings = False      def setUp(self):         self.model_tester = AltCLIPVisionModelTester(self)         self.con...

[View in documentation](test_modeling_altclip.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...tion_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_altclip.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_altclip.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...idden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_altclip.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_altclip.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...model."""  import inspect import unittest  import numpy as np import requests  from transformers import A...

[View in documentation](test_modeling_altclip.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ializer_range=self.initializer_range,             pad_token_id=1,         )      def create_and_check_model(self...

[View in documentation](test_modeling_altclip.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...    batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_altclip.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ltCLIPModel,) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": AltCLIPModel} if is_torc...

[View in documentation](test_modeling_altclip.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_altclip.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_altclip.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 11

Context: ...       self.seq_length = num_patches + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_altclip.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...pe, (self.batch_size, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_altclip.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](test_modeling_altclip.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "Fe...

[View in documentation](test_modeling_altclip.py_docs.md)

### `project_dim`

Occurrences: 5

Context: ...idden_size=32,         projection_dim=32,         project_dim=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_altclip.py_docs.md)

### `projection_dim`

Occurrences: 13

Context: ...is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_altclip.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_altclip.py_docs.md)

### `requests`

Occurrences: 2

Context: ...nspect import unittest  import numpy as np import requests  from transformers import AltCLIPConfig, AltCLIPP...

[View in documentation](test_modeling_altclip.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...sionConfig from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_altclip.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_altclip.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...       "pixel_values": pixel_values,             "return_loss": True,         }         return config, inputs_d...

[View in documentation](test_modeling_altclip.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...["一张猫的照片", "一张狗的照片"], images=image, padding=True, return_tensors="pt").to(torch_device)  # fmt: skip          # fo...

[View in documentation](test_modeling_altclip.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_altclip.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="CLIP does not use i...

[View in documentation](test_modeling_altclip.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def prepare_config_and_inp...

[View in documentation](test_modeling_altclip.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...e ()      test_resize_embeddings = False      def setUp(self):         self.model_tester = AltCLIPVisionM...

[View in documentation](test_modeling_altclip.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...r.from_pretrained(             model_name, size={"shortest_edge": 180}, crop_size={"height": 180, "width": 180}  ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...) else {}      test_resize_embeddings = False     test_attention_outputs = False      # TODO: Fix the failed tests when th...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_config`

Occurrences: 3

Context: ...modality=False, hidden_size=37         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_hidden_states_output`

Occurrences: 2

Context: ...p(reason="Result of the model is a dict")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="A...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         model_name = "BAAI/AltCLIP"       ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ...d_probs, rtol=5e-3, atol=5e-3)      @slow     def test_inference_interpolate_pos_encoding(self):         # ViT models have an `interpolate_...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_inputs_embeds`

Occurrences: 3

Context: ...reason="CLIP does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_model`

Occurrences: 3

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 3

Context: ...e the same cv backbone with CLIP model.")     def test_model_from_pretrained(self):         pass   class AltCLIPTextModelTeste...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ..._use_reentrant_false(self):         pass      def test_model_outputs_equivalence(self):         pass      @unittest.skip(reason="R...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 2

Context: ...    @unittest.skip(reason="It's broken.")     def test_resize_tokens_embeddings(self):         super().test_resize_tokens_embeddi...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...rad is tested in individual model tests")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_training`

Occurrences: 2

Context: ...l(*config_and_inputs)      @unittest.skip     def test_training(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 2

Context: ...g(self):         pass      @unittest.skip     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="A...

[View in documentation](test_modeling_altclip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...TextConfig, AltCLIPVisionConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_altclip.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...  )          image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         inputs = image_pr...

[View in documentation](test_modeling_altclip.py_docs.md)

### `text_config`

Occurrences: 2

Context: ...     def prepare_config_and_inputs(self):         text_config, input_ids, attention_mask = self.text_model_test...

[View in documentation](test_modeling_altclip.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...ltCLIPModelTester:     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):     ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `text_model_tester`

Occurrences: 4

Context: ...s = {}          self.parent = parent         self.text_model_tester = AltCLIPTextModelTester(parent, **text_kwargs)  ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...  text_config=self.text_model_tester.get_config().to_dict(),             vision_config=self.vision_model_te...

[View in documentation](test_modeling_altclip.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_altclip.py_docs.md)

### `torch`

Occurrences: 15

Context: ...TesterMixin   if is_torch_available():     import torch     import torch.nn as nn      from transformers ...

[View in documentation](test_modeling_altclip.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...is_torch_available():     import torch     import torch.nn as nn      from transformers import AltCLIPModel,...

[View in documentation](test_modeling_altclip.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_altclip.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...nittest  import numpy as np import requests  from transformers import AltCLIPConfig, AltCLIPProcessor, AltCLIPTe...

[View in documentation](test_modeling_altclip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ssor, AltCLIPTextConfig, AltCLIPVisionConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_altclip.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_altclip.py_docs.md)

### `unittest`

Occurrences: 22

Context: ... PyTorch AltCLIP model."""  import inspect import unittest  import numpy as np import requests  from transfo...

[View in documentation](test_modeling_altclip.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_altclip.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_altclip.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, pixel_values = self.vision_model_tester.prepare_...

[View in documentation](test_modeling_altclip.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):         if text_kwargs i...

[View in documentation](test_modeling_altclip.py_docs.md)

### `vision_model_output`

Occurrences: 4

Context: ...))         print("nilesh ")         print(outputs.vision_model_output.last_hidden_state.shape)         print(outputs.vi...

[View in documentation](test_modeling_altclip.py_docs.md)

### `vision_model_tester`

Occurrences: 3

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = AltCLIPVisionModelTester(parent, **vision_kwarg...

[View in documentation](test_modeling_altclip.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         projection_di...

[View in documentation](test_modeling_altclip.py_docs.md)

