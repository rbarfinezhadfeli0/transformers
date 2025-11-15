# Keywords: test_modeling_aimv2.py

**File**: `tests/models/aimv2/test_modeling_aimv2.py`
**Keywords extracted**: 142

---

## Keyword Index

### `Aimv2Config`

Occurrences: 5

Context: ...ed import parameterized  from transformers import Aimv2Config, Aimv2TextConfig, Aimv2VisionConfig from transfor...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `Aimv2ModelIntegrationTest`

Occurrences: 1

Context: ...         )   @require_vision @require_torch class Aimv2ModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `Aimv2ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Aimv2ModelTest(Aimv2ModelTesterMixin, PipelineTesterMixin, unitt...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `Aimv2ModelTester`

Occurrences: 2

Context: ...ef test_inputs_embeds(self):         pass   class Aimv2ModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `Aimv2ModelTesterMixin`

Occurrences: 4

Context: ...alues}         return config, inputs_dict   class Aimv2ModelTesterMixin(ModelTesterMixin):     """     Subclass of ModelT...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `Aimv2TextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Aimv2TextModelTest(Aimv2ModelTesterMixin, unittest.TestCase):     al...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `Aimv2TextModelTester`

Occurrences: 3

Context: ...reate_and_check_model(*config_and_inputs)   class Aimv2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `Aimv2VisionModelIntegrationTests`

Occurrences: 1

Context: ...rtol=1e-3)   @require_vision @require_torch class Aimv2VisionModelIntegrationTests(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `Aimv2VisionModelTest`

Occurrences: 1

Context: ...implementation == "eager")   @require_torch class Aimv2VisionModelTest(Aimv2ModelTesterMixin, unittest.TestCase):     ""...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `Aimv2VisionModelTester`

Occurrences: 3

Context: ... import AutoImageProcessor, AutoProcessor   class Aimv2VisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `AutoImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import AutoImageProcessor, AutoProcessor   class Aimv2VisionModelTester:   ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...     from transformers import AutoImageProcessor, AutoProcessor   class Aimv2VisionModelTester:     def __init__(...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `ConfigTester`

Occurrences: 4

Context: ...able, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EA...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `Image`

Occurrences: 4

Context: ...)   if is_vision_available():     from PIL import Image      from transformers import AutoImageProcessor,...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ...AGER_MATCHES_SDPA_INFERENCE_PARAMETERIZATION,     ModelTesterMixin,     _test_eager_matches_sdpa_inference,     floa...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch AIMv2 model."""  import inspect import tempfile i...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ...v2VisionModelTest(Aimv2ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...Processor   class Aimv2VisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `additional_model_inputs`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     additional_model_inputs = ["pixel_values"]     all_model_classes = (Aimv2...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `all_model_classes`

Occurrences: 6

Context: ...ite_models(self):         for model_class in self.all_model_classes:             config, inputs_dict = self.model_tes...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...26.4255]]).to(model.device)         torch.testing.assert_close(outputs.logits_per_image, expected_logits, atol=1...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,     ):         self.parent = parent         ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ... Aimv2 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...                  tmpdirname,                     attn_implementation="eager",                 )                 model_...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.is_training = is_training      ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...elf.model_tester = Aimv2ModelTester(self)         common_properties = ["projection_dim", "logit_scale_init_value"]   ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `config_and_inputs`

Occurrences: 13

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...f.config_tester = ConfigTester(             self, config_class=Aimv2VisionConfig, has_text_modality=False, hidde...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...ester = Aimv2VisionModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Ai...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ...ropout=self.attention_dropout,         )      def create_and_check_model(self, config, pixel_values):         model = Aimv...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...   model = Aimv2Model.from_pretrained(model_name, device_map=torch_device)         processor = AutoProcessor.f...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `enable_kernels`

Occurrences: 2

Context: ...ttention_mask,         output_attentions,         enable_kernels,     ):         "We need to relax a bit the `atol...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `expected_logits`

Occurrences: 6

Context: ...[0])),         )          # handle device         expected_logits = torch.tensor([[33.3550, 26.4255]]).to(model.dev...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...ixin,     _test_eager_matches_sdpa_inference,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...ith SDPA                 model_sdpa = model_class.from_pretrained(tmpdirname)                  # Load model with ea...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `get_config`

Occurrences: 8

Context: ...age_size, self.image_size])         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...            self, config_class=Aimv2VisionConfig, has_text_modality=False, hidden_size=37         )      def test_con...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...um_channels=3,         is_training=False,         hidden_size=32,         projection_dim=32,         num_hidden...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...er_matches_sdpa_inference,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...f,         parent,         batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ...of test_modeling_common.py, as Aimv2 does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `input_mask`

Occurrences: 11

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `inputs_dict`

Occurrences: 8

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...eling_common.py, as Aimv2 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ing suite for the PyTorch AIMv2 model."""  import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...nfig from transformers.testing_utils import (     is_flaky,     require_torch,     require_vision,     slow,...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...ch_device, ) from transformers.utils import (     is_torch_available,     is_vision_available, )  from ...test_configu...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `is_training`

Occurrences: 9

Context: ...    patch_size=2,         num_channels=3,         is_training=False,         hidden_size=32,         projection...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ormers.utils import (     is_torch_available,     is_vision_available, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...l_values)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...)         common_properties = ["projection_dim", "logit_scale_init_value"]         self.config_tester = ConfigTester(     ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `logits_per_image`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.logits_per_image.shape, (self.vision_model_tester.batch_size, self...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `logits_per_text`

Occurrences: 2

Context: ...      self.parent.assertEqual(             result.logits_per_text.shape, (self.text_model_tester.batch_size, self.v...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `max_attempts`

Occurrences: 1

Context: ...NFERENCE_PARAMETERIZATION)     @is_flaky(         max_attempts=2,         description="sdpa gets nan values in s...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=25,     ):         self.parent = parent         s...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `model_class`

Occurrences: 8

Context: ..._can_dispatch_composite_models(self):         for model_class in self.all_model_classes:             config, in...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `model_eager`

Occurrences: 6

Context: ...# Load model with eager attention                 model_eager = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `model_name`

Occurrences: 9

Context: ...:     @slow     def test_inference(self):         model_name = "apple/aimv2-large-patch14-224-lit"         mod...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `model_sdpa`

Occurrences: 6

Context: ...       # Load the model with SDPA                 model_sdpa = model_class.from_pretrained(tmpdirname)        ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `model_tester`

Occurrences: 13

Context: ...l_classes:             config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()           ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...tion_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=False,         hidden_size...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...idden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...lf.attention_dropout = attention_dropout          num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np import requests from parameterized import p...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...padding_side,         use_attention_mask,         output_attentions,         enable_kernels,     ):         "We need ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `output_slice`

Occurrences: 4

Context: ...14]]).to(model.device)         # fmt: on          output_slice = output.last_hidden_state.squeeze(0)[0:7, 0:4]  ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `padding_side`

Occurrences: 3

Context: ...s, and are not supposed to be used or tested with padding_side="left".     """      def test_sdpa_can_dispatch_c...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...unittest  import numpy as np import requests from parameterized import parameterized  from transformers import Ai...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...    batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Fa...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...(Aimv2Model,) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": Aimv2Model, "i...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `pixel_values`

Occurrences: 18

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 11

Context: ... 2         self.seq_length = num_patches      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ...ize, self.seq_length, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `projection_dim`

Occurrences: 12

Context: ...s_training=False,         hidden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...inference,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `requests`

Occurrences: 4

Context: ...mpfile import unittest  import numpy as np import requests from parameterized import parameterized  from tra...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...sformers.testing_utils import (     is_flaky,     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ...ils import (     is_flaky,     require_torch,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_aimv2.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ... "a photo of a dog"], images=image, padding=True, return_tensors="pt"         ).to(model.device)          # Forwar...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="Aimv2 does not use ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # Load the model wit...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches      def prepare_config_and_inputs(...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...e ()      test_resize_embeddings = False      def setUp(self):         self.model_tester = Aimv2VisionMod...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...he PyTorch AIMv2 model."""  import inspect import tempfile import unittest  import numpy as np import reques...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_attention_outputs = False     _is_composite = True      def setUp(s...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_config`

Occurrences: 3

Context: ...modality=False, hidden_size=37         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ch_available,     is_vision_available, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 1

Context: ...hose places, the values are close",     )     def test_eager_matches_sdpa_inference(         self,         name,         dtype,      ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...tes is tested in individual model tests")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="R...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_inference`

Occurrences: 2

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         model_name = "apple/aimv2-large-pa...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_inference_for_native_resolution`

Occurrences: 1

Context: ..., expected_logits, atol=1e-3))      @slow     def test_inference_for_native_resolution(self):         model_name = "apple/aimv2-large-pa...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 2

Context: ...eason="Aimv2 does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_load_vision_text_config`

Occurrences: 1

Context: ...ata_parallel_forward(self):         pass      def test_load_vision_text_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_model`

Occurrences: 3

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...  @unittest.skip("Size mismatch on CUDA")     def test_multi_gpu_data_parallel_forward(self):         pass      def test_load_vision_tex...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_resize_embeddings`

Occurrences: 3

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...rad is tested in individual model tests")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="A...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...tested with padding_side="left".     """      def test_sdpa_can_dispatch_composite_models(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...v2TextConfig, Aimv2VisionConfig from transformers.testing_utils import (     is_flaky,     require_torch,     req...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(self):         text_config, input_ids, attention_mask = self.text_model_test...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ... Aimv2ModelTester:     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=False):    ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `text_model`

Occurrences: 3

Context: ... == "eager")              if hasattr(model_sdpa, "text_model"):                 self.assertTrue(model_sdpa.tex...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `text_model_tester`

Occurrences: 6

Context: ...s = {}          self.parent = parent         self.text_model_tester = Aimv2TextModelTester(parent, **text_kwargs)    ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `tmp_dir_name`

Occurrences: 6

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...        self.assertDictEqual(config.vision_config.to_dict(), vision_config.to_dict())          # Save Aimv2...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `torch`

Occurrences: 30

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ... require_torch,     require_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...sts from parameterized import parameterized  from transformers import Aimv2Config, Aimv2TextConfig, Aimv2VisionC...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...v2Config, Aimv2TextConfig, Aimv2VisionConfig from transformers.testing_utils import (     is_flaky,     require_torch,     req...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_available,     is_vision_av...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `unittest`

Occurrences: 12

Context: ... model."""  import inspect import tempfile import unittest  import numpy as np import requests from paramete...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `use_attention_mask`

Occurrences: 2

Context: ...ame,         dtype,         padding_side,         use_attention_mask,         output_attentions,         enable_kernel...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ... seq_length=7,         is_training=False,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...ining=False,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, pixel_values = self.vision_model_tester.prepare_...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=False):         if text_kwargs ...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `vision_model`

Occurrences: 3

Context: ...orch_device)              if hasattr(model_sdpa, "vision_model"):                 self.assertTrue(model_sdpa.vis...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `vision_model_tester`

Occurrences: 5

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = Aimv2VisionModelTester(parent, **vision_kwargs)...

[View in documentation](test_modeling_aimv2.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         projection_di...

[View in documentation](test_modeling_aimv2.py_docs.md)

