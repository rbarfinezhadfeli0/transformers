# Keywords: test_modeling_pixtral.py

**File**: `tests/models/pixtral/test_modeling_pixtral.py`
**Keywords extracted**: 55

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_torch_available():     imp...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `PixtralVisionConfig`

Occurrences: 3

Context: ...  import unittest  from transformers import (     PixtralVisionConfig,     PixtralVisionModel,     is_torch_available, ...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `PixtralVisionModel`

Occurrences: 3

Context: ...ransformers import (     PixtralVisionConfig,     PixtralVisionModel,     is_torch_available, ) from transformers.test...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `PixtralVisionModelModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class PixtralVisionModelModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `PixtralVisionModelTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class PixtralVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Pixtral model."""  import unittest  from transfor...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...alVisionModelModelTest(ModelTesterMixin, unittest.TestCase):     """     Model tester for `PixtralVisionMode...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...t torch   class PixtralVisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `additional_model_inputs`

Occurrences: 1

Context: ...VisionModel,) if is_torch_available() else ()     additional_model_inputs = ["image_sizes"]      test_resize_embeddings = F...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...del tester for `PixtralVisionModel`.     """      all_model_classes = (PixtralVisionModel,) if is_torch_available() e...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=PixtralVisionConfig, has_text_modality=False)    ...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...ter = PixtralVisionModelTester(self)         self.config_tester = ConfigTester(self, config_class=PixtralVisionCo...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_torch_available():     import torch   cla...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...vice=torch_device         )         config = self.get_config()          return config, pixel_values, image_siz...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (torch.nn.Module))             x = model.get_o...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...dings(), (torch.nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...figTester(self, config_class=PixtralVisionConfig, has_text_modality=False)      def test_model_get_set_embeddings(sel...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...num_channels=3,         is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `image_size`

Occurrences: 10

Context: ...f,         parent,         batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `image_sizes`

Occurrences: 6

Context: ...nnels, self.image_size, self.image_size])         image_sizes = torch.tensor(             [[self.image_size, se...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...l_values, image_sizes = config_and_inputs         inputs_dict = {"pixel_values": pixel_values, "image_sizes": i...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ... PixtralVisionConfig,     PixtralVisionModel,     is_torch_available, ) from transformers.testing_utils import (     r...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         hidden_size=32,         projection_...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...ddings = False      def setUp(self):         self.model_tester = PixtralVisionModelTester(self)         self.con...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...tion_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...idden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...    batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...ge_size // patch_size) ** 2 * batch_size      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `projection_dim`

Occurrences: 5

Context: ...is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     require_torch,     torch_device, )  from ...test_configuration_...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...ze because the patches are flattened         self.seq_length = (image_size // patch_size) ** 2 * batch_size   ...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...es"]      test_resize_embeddings = False      def setUp(self):         self.model_tester = PixtralVisionM...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...(     require_torch,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...alVisionConfig, has_text_modality=False)      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_to...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...   additional_model_inputs = ["image_sizes"]      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...odel,     is_torch_available, ) from transformers.testing_utils import (     require_torch,     torch_device, )  ...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `torch`

Occurrences: 5

Context: ...oats_tensor   if is_torch_available():     import torch   class PixtralVisionModelTester:     def __init_...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `transformers`

Occurrences: 2

Context: ... PyTorch Pixtral model."""  import unittest  from transformers import (     PixtralVisionConfig,     PixtralVisi...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ixtralVisionModel,     is_torch_available, ) from transformers.testing_utils import (     require_torch,     torch_device, )  ...

[View in documentation](test_modeling_pixtral.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...g suite for the PyTorch Pixtral model."""  import unittest  from transformers import (     PixtralVisionConf...

[View in documentation](test_modeling_pixtral.py_docs.md)

