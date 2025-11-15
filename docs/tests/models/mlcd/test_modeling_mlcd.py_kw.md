# Keywords: test_modeling_mlcd.py

**File**: `tests/models/mlcd/test_modeling_mlcd.py`
**Keywords extracted**: 69

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ... PIL import Image  from transformers import (     AutoProcessor,     MLCDVisionConfig,     MLCDVisionModel,     i...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `DeepGlint`

Occurrences: 1

Context: ...  def test_inference(self):         model_name = "DeepGlint-AI/mlcd-vit-bigG-patch14-448"         model = MLC...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `Image`

Occurrences: 2

Context: ... import unittest  import requests from PIL import Image  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `MLCDVisionModelIntegrationTest`

Occurrences: 1

Context: ...tance(x, torch.nn.Linear))   @require_torch class MLCDVisionModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `MLCDVisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MLCDVisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `MLCDVisionModelTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class MLCDVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_torch_available():     imp...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch MLCD model."""  import unittest  import requests ...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ss MLCDVisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Model tester for `MLCDVisionModel`....

[View in documentation](test_modeling_mlcd.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...port torch   class MLCDVisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ... Model tester for `MLCDVisionModel`.     """      all_model_classes = (MLCDVisionModel,) if is_torch_available() else...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ..._device)         # fmt: on          torch.testing.assert_close(             last_hidden_state[0, :5, :5], expect...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...del = MLCDVisionModel.from_pretrained(model_name, attn_implementation="eager").to(torch_device)         processor = Aut...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=MLCDVisionConfig, has_text_modality=False)      d...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...tester = MLCDVisionModelTester(self)         self.config_tester = ConfigTester(self, config_class=MLCDVisionConfi...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `create_and_check_model`

Occurrences: 1

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values):         model = MLCD...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_torch_available():     import torch   cla...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...bigG-patch14-448"         model = MLCDVisionModel.from_pretrained(model_name, attn_implementation="eager").to(torch...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...age_size, self.image_size])         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (torch.nn.Module))             x = model.get_o...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...dings(), (torch.nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ConfigTester(self, config_class=MLCDVisionConfig, has_text_modality=False)      def test_model_get_set_embeddings(sel...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...num_channels=3,         is_training=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...f,         parent,         batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...r,     MLCDVisionConfig,     MLCDVisionModel,     is_torch_available, ) from transformers.testing_utils import (     r...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `last_attention`

Occurrences: 5

Context: ..._hidden_state = outputs.last_hidden_state         last_attention = outputs.attentions[-1]          # verify the sh...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `last_hidden_state`

Occurrences: 7

Context: ...h_size[0])         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, num_patches + 1, self.hi...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...:     @slow     def test_inference(self):         model_name = "DeepGlint-AI/mlcd-vit-bigG-patch14-448"       ...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...ortable = True      def setUp(self):         self.model_tester = MLCDVisionModelTester(self)         self.config...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...is_training=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ....no_grad():             outputs = model(**inputs, output_attentions=True)          last_hidden_state = outputs.last_h...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...    batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...       self.seq_length = num_patches + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `requests`

Occurrences: 2

Context: ...e PyTorch MLCD model."""  import unittest  import requests from PIL import Image  from transformers import (...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...e, ) from transformers.testing_utils import (     require_torch,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ue).raw)         inputs = processor(images=image, return_tensors="pt")          # move inputs to the same device a...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def prepare_config_and_inp...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = MLCDVisionMode...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         model_name = "DeepGlint-AI/mlcd-vi...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...CDVisionConfig, has_text_modality=False)      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_to...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...odel,     is_torch_available, ) from transformers.testing_utils import (     require_torch,     slow,     torch_d...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `torch`

Occurrences: 11

Context: ...oats_tensor   if is_torch_available():     import torch   class MLCDVisionModelTester:     def __init__( ...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `torch_device`

Occurrences: 6

Context: ...g_utils import (     require_torch,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...test  import requests from PIL import Image  from transformers import (     AutoProcessor,     MLCDVisionConfig,...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...  MLCDVisionModel,     is_torch_available, ) from transformers.testing_utils import (     require_torch,     slow,     torch_d...

[View in documentation](test_modeling_mlcd.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ting suite for the PyTorch MLCD model."""  import unittest  import requests from PIL import Image  from tran...

[View in documentation](test_modeling_mlcd.py_docs.md)

