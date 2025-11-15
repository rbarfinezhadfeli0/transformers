# Keywords: test_modeling_siglip2.py

**File**: `tests/models/siglip2/test_modeling_siglip2.py`
**Keywords extracted**: 167

---

## Keyword Index

### `ConfigTester`

Occurrences: 4

Context: ...able, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EA...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...el  if is_vision_available():     from PIL import Image, ImageDraw      from transformers import Siglip2P...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `ImageDraw`

Occurrences: 2

Context: ...is_vision_available():     from PIL import Image, ImageDraw      from transformers import Siglip2Processor   ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ...AGER_MATCHES_SDPA_INFERENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `MultiheadAttention`

Occurrences: 3

Context: ...     # MP works but offload doesn't work when the MultiheadAttention is offloaded     # TODO: One potential solution w...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 3

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Siglip2 model."""  import inspect import tempfile...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `Siglip2Config`

Occurrences: 5

Context: ...from pytest import mark  from transformers import Siglip2Config, Siglip2TextConfig, Siglip2VisionConfig from tran...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `Siglip2ForImageClassification`

Occurrences: 8

Context: ...rom torch import nn      from transformers import Siglip2ForImageClassification, Siglip2Model, Siglip2TextModel, Siglip2VisionMod...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `Siglip2ForImageClassificationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Siglip2ForImageClassificationModelTest(Siglip2ModelTesterMixin, PipelineTesterMixin, uni...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `Siglip2ForImageClassificationModelTester`

Occurrences: 2

Context: ..."Siglip2 does not support right padding")   class Siglip2ForImageClassificationModelTester(Siglip2ModelTester):     def __init__(self, paren...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `Siglip2ModelIntegrationTest`

Occurrences: 1

Context: ...urn images   @require_vision @require_torch class Siglip2ModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `Siglip2ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Siglip2ModelTest(Siglip2ModelTesterMixin, PipelineTesterMixin, uni...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `Siglip2ModelTester`

Occurrences: 3

Context: ...name)         self.assertIsNotNone(model)   class Siglip2ModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `Siglip2ModelTesterMixin`

Occurrences: 5

Context: ...from transformers import Siglip2Processor   class Siglip2ModelTesterMixin(ModelTesterMixin):     def test_sdpa_can_dispatch...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `Siglip2Processor`

Occurrences: 2

Context: ...rt Image, ImageDraw      from transformers import Siglip2Processor   class Siglip2ModelTesterMixin(ModelTesterMixin)...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `Siglip2TextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Siglip2TextModelTest(Siglip2ModelTesterMixin, unittest.TestCase):     ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `Siglip2TextModelTester`

Occurrences: 3

Context: ...lTesterMixin, self._testMethodName)(self)   class Siglip2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `Siglip2VisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Siglip2VisionModelTest(Siglip2ModelTesterMixin, unittest.TestCase):     ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `Siglip2VisionModelTester`

Occurrences: 3

Context: ...can_dispatch_on_flash(self):         pass   class Siglip2VisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `TemporaryDirectory`

Occurrences: 4

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ...VisionModelTest(Siglip2ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `__init__`

Occurrences: 5

Context: ...   pass   class Siglip2VisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `additional_model_inputs`

Occurrences: 3

Context: ...VisionModel,) if is_torch_available() else ()     additional_model_inputs = ["pixel_attention_mask", "spatial_shapes"]     ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `all_model_classes`

Occurrences: 8

Context: ...ite_models(self):         for model_class in self.all_model_classes:             config, inputs_dict = self.model_tes...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ..."] if k in outputs][0]              torch.testing.assert_close(outputs[key], outputs_fa[key], atol=4e-2, rtol=4e...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `attention_mask`

Occurrences: 18

Context: ...             attention_masks = {}             if "attention_mask" in inputs_dict:                 # attention_mask...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `attention_masks`

Occurrences: 4

Context: ...(dtype)              # Separate masks             attention_masks = {}             if "attention_mask" in inputs_di...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...                  tmpdirname,                     attn_implementation="eager",                 )              if hasatt...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `batch_size`

Occurrences: 26

Context: ...f __init__(         self,         parent,         batch_size=12,         num_patches=16,         image_num_pat...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.is_training = is_training      ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `center_x`

Occurrences: 4

Context: ...ed")         draw = ImageDraw.Draw(image)         center_x = image.width // 2         center_y = image.heigh...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `center_y`

Occurrences: 4

Context: ...mage)         center_x = image.width // 2         center_y = image.height // 2         radius = min(center_x...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...ted_arg_names)      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...f.config_tester = ConfigTester(             self, config_class=Siglip2VisionConfig, has_text_modality=False, hid...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...ter = Siglip2VisionModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Si...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values, pixel_attention_mask,...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `dispatch_model`

Occurrences: 3

Context: ...glip2MultiheadAttentionPoolingHead"]     # in the dispatch_model function     test_cpu_offload = False     test_di...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `expected_logits_per_texts`

Occurrences: 2

Context: ...rify the logits values         # fmt: off         expected_logits_per_texts = Expectations({             ("cuda", None): [   ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `flash_attn_test`

Occurrences: 2

Context: ...quire_flash_attn     @require_torch_gpu     @mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...RENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...ith SDPA                 model_sdpa = model_class.from_pretrained(tmpdirname)                  # Load model with ea...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `get_config`

Occurrences: 9

Context: ...k[i, : height * width] = 1          config = self.get_config()          return config, pixel_values, pixel_att...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...PER_TEXT = torch.tensor(expected_logits_per_texts.get_expectation()).to(torch_device)         # fmt: on          to...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...          self, config_class=Siglip2VisionConfig, has_text_modality=False, hidden_size=37         )      def test_con...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `hidden_size`

Occurrences: 18

Context: ...num_channels=3,         is_training=True,         hidden_size=64,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `image_num_patches`

Occurrences: 2

Context: ...   batch_size=12,         num_patches=16,         image_num_patches=24,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ... test_modeling_common.py, as SIGLIP2 does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `input_mask`

Occurrences: 11

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `inputs_dict`

Occurrences: 31

Context: ...ss in self.all_model_classes:             config, inputs_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `inputs_embeds`

Occurrences: 5

Context: ...ing_common.py, as SIGLIP2 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...g suite for the PyTorch Siglip2 model."""  import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     is_flaky,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `is_torch_available`

Occurrences: 8

Context: ...ch_device, ) from transformers.utils import (     is_torch_available,     is_vision_available, )  from ...test_configu...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `is_training`

Occurrences: 9

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         hidden_size=64,         num_hidden_...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ormers.utils import (     is_torch_available,     is_vision_available, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...key = [k for k in ["logits", "logits_per_image", "last_hidden_state"] if k in outputs][0]              torch.testing....

[View in documentation](test_modeling_siglip2.py_docs.md)

### `logits_per_image`

Occurrences: 5

Context: ...compare             key = [k for k in ["logits", "logits_per_image", "last_hidden_state"] if k in outputs][0]       ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `logits_per_text`

Occurrences: 5

Context: ...      self.parent.assertEqual(             result.logits_per_text.shape, (self.text_model_tester.batch_size, self.v...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `mark`

Occurrences: 3

Context: ...meterized import parameterized from pytest import mark  from transformers import Siglip2Config, Siglip2T...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `model_class`

Occurrences: 14

Context: ..._can_dispatch_composite_models(self):         for model_class in self.all_model_classes:             config, in...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `model_eager`

Occurrences: 4

Context: ...# Load model with eager attention                 model_eager = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `model_fa`

Occurrences: 5

Context: ..._pretrained(tmp_dir, dtype=dtype)                 model_fa = model_class.from_pretrained(tmp_dir, dtype=dtyp...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `model_name`

Occurrences: 9

Context: ...    def test_model_from_pretrained(self):         model_name = "google/siglip2-base-patch16-naflex"         mo...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `model_sdpa`

Occurrences: 6

Context: ...       # Load the model with SDPA                 model_sdpa = model_class.from_pretrained(tmpdirname)        ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...) else ()     test_resize_embeddings = False      model_split_percents = [0.5, 0.8, 0.9]      def setUp(self):         s...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `model_tester`

Occurrences: 15

Context: ...l_classes:             config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()           ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...ss without attention masks             with torch.no_grad():                 outputs = model(**inputs_dict,...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...den_size=64,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...age_num_patches=24,         patch_size=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ...is_training=True,         hidden_size=64,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...f,         parent,         batch_size=12,         num_patches=16,         image_num_patches=24,         patch_s...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np from parameterized import parameterized fro...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `output_hidden_states`

Occurrences: 5

Context: ...):                 outputs = model(**inputs_dict, output_hidden_states=True)                 outputs_fa = model_fa(**inp...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `output_tensor`

Occurrences: 6

Context: ...uts_dict, output_hidden_states=True)              output_tensor = outputs[key]             output_tensor_fa = out...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `output_tensor_fa`

Occurrences: 6

Context: ...         output_tensor = outputs[key]             output_tensor_fa = outputs_fa[key]              # Mask out padded ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `outputs_fa`

Occurrences: 4

Context: ..._dict, output_hidden_states=True)                 outputs_fa = model_fa(**inputs_dict, output_hidden_states=Tr...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...tempfile import unittest  import numpy as np from parameterized import parameterized from pytest import mark  fro...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...patches=16,         image_num_patches=24,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 2

Context: ...iglip2Model,) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": Siglip2Model} if is_torc...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `pixel_attention_mask`

Occurrences: 30

Context: ...uts_dict["attention_mask"] = None             if "pixel_attention_mask" in inputs_dict:                 attention_masks[...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `pixel_values`

Occurrences: 27

Context: ...re_config_and_inputs_for_common()             if "pixel_values" in inputs_dict:                 inputs_dict["pix...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ...   "attention_mask": attention_mask,             "position_ids": None,             "return_loss": False,        ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `preload_module_classes`

Occurrences: 3

Context: ...DO: One potential solution would be to add to set preload_module_classes = ["Siglip2MultiheadAttentionPoolingHead"]     # ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 14

Context: ...     self.seq_length = image_num_patches      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 9

Context: ...          config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()             model = model_class(config)        ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `prepare_images`

Occurrences: 2

Context: ...cle on an images with different aspect ratios def prepare_images():     shapes = [(224, 224), (1024, 1024), (224, ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `pytest`

Occurrences: 1

Context: ...s np from parameterized import parameterized from pytest import mark  from transformers import Siglip2Conf...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `require_flash_attn`

Occurrences: 3

Context: ...tils import (     Expectations,     is_flaky,     require_flash_attn,     require_torch,     require_torch_gpu,     re...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...ations,     is_flaky,     require_flash_attn,     require_torch,     require_torch_gpu,     require_vision,     s...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `require_torch_gpu`

Occurrences: 3

Context: ...y,     require_flash_attn,     require_torch,     require_torch_gpu,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...tn,     require_torch,     require_torch_gpu,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_siglip2.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...k,             "position_ids": None,             "return_loss": False,         }         return config, inputs_...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     inputs = processor(text=text, images=images, return_tensors="pt")         inputs = inputs.to(torch_device)   ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="SIGLIP2 does not us...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # Load the model wit...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `seq_length`

Occurrences: 18

Context: ...zer_range         self.scope = scope         self.seq_length = image_num_patches      def prepare_config_and_i...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `setUp`

Occurrences: 4

Context: ... False     test_disk_offload_bin = False      def setUp(self):         self.model_tester = Siglip2VisionM...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `spatial_shapes`

Occurrences: 27

Context: ..., device=torch_device, dtype=torch.long)          spatial_shapes = [             (height, width)             for h...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ... PyTorch Siglip2 model."""  import inspect import tempfile import unittest  import numpy as np from paramete...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ...s",     ]      test_resize_embeddings = False     test_attention_outputs = False     # MP works but offload doesn't work w...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_config`

Occurrences: 3

Context: ...modality=False, hidden_size=37         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ch_available,     is_vision_available, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_cpu_offload`

Occurrences: 3

Context: ...ngHead"]     # in the dispatch_model function     test_cpu_offload = False     test_disk_offload_safetensors = False...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 3

Context: ...lse     test_disk_offload_safetensors = False     test_disk_offload_bin = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 3

Context: ...h_model function     test_cpu_offload = False     test_disk_offload_safetensors = False     test_disk_offload_bin = False      de...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 1

Context: ...FERENCE_PARAMETERIZATION)     @is_flaky()     def test_eager_matches_sdpa_inference(self, *args):         # adding only flaky decorat...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_flash_attn_2_inference_equivalence`

Occurrences: 2

Context: ...h_gpu     @mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equivalence(self):         dtype = torch.float16          for...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 2

Context: ...est_flash_attn_2_inference_equivalence)")     def test_flash_attn_2_inference_equivalence_right_padding(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...tes is tested in individual model tests")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         model_name = "google/siglip2-base-...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 4

Context: ...son="SIGLIP2 does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_load_vision_text_config`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_load_vision_text_config(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_model`

Occurrences: 3

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 3

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "google/siglip2-base-...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 3

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_resize_embeddings`

Occurrences: 4

Context: ...= ["pixel_attention_mask", "spatial_shapes"]      test_resize_embeddings = False     # MP works but offload doesn't work w...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...rad is tested in individual model tests")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...iglip2ModelTesterMixin(ModelTesterMixin):     def test_sdpa_can_dispatch_composite_models(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...on flash with not None `attention_mask`")     def test_sdpa_can_dispatch_on_flash(self):         pass   class Siglip2VisionModelTes...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_training`

Occurrences: 2

Context: ...el does not support standalone training")     def test_training(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 3

Context: ...el does not support standalone training")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 3

Context: ...el does not support standalone training")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 3

Context: ...el does not support standalone training")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...TextConfig, Siglip2VisionConfig from transformers.testing_utils import (     Expectations,     is_flaky,     requ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(self):         text_config, input_ids, attention_mask = self.text_model_test...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...iglip2ModelTester:     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):     ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `text_model`

Occurrences: 3

Context: ... == "eager")              if hasattr(model_sdpa, "text_model"):                 self.assertTrue(model_sdpa.tex...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `text_model_tester`

Occurrences: 6

Context: ...s = {}          self.parent = parent         self.text_model_tester = Siglip2TextModelTester(parent, **text_kwargs)  ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `tmp_dir`

Occurrences: 4

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 model = model_class(config)     ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `tmp_dir_name`

Occurrences: 6

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...  text_config=self.text_model_tester.get_config().to_dict(),             vision_config=self.vision_model_te...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `torch`

Occurrences: 19

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ...uire_torch_gpu,     require_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...mport parameterized from pytest import mark  from transformers import Siglip2Config, Siglip2TextConfig, Siglip2V...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nfig, Siglip2TextConfig, Siglip2VisionConfig from transformers.testing_utils import (     Expectations,     is_flaky,     requ...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_available,     is_vision_av...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `unittest`

Occurrences: 27

Context: ... model."""  import inspect import tempfile import unittest  import numpy as np from parameterized import par...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, pixel_values, pixel_attention_mask, spatial_shap...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):         if text_kwargs i...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `vision_model`

Occurrences: 3

Context: ...           )              if hasattr(model_sdpa, "vision_model"):                 self.assertTrue(model_sdpa.vis...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `vision_model_tester`

Occurrences: 10

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = Siglip2VisionModelTester(parent, **vision_kwarg...

[View in documentation](test_modeling_siglip2.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=64,         num_hidden_la...

[View in documentation](test_modeling_siglip2.py_docs.md)

