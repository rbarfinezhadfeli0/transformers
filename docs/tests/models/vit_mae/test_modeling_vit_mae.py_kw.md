# Keywords: test_modeling_vit_mae.py

**File**: `tests/models/vit_mae/test_modeling_vit_mae.py`
**Keywords extracted**: 143

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `ForPretraining`

Occurrences: 1

Context: ...        model.to(torch_device)                  # ForPretraining model has random `noise` -> need to set seed     ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import ViTImageProcessor  ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch ViTMAE model."""  import math import tempfile imp...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...2[np.isnan(out_2)] = 0              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `ViTImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import ViTImageProcessor   class ViTMAEModelTester:     def __init__(     ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `ViTMAEConfig`

Occurrences: 5

Context: ...from pytest import mark  from transformers import ViTMAEConfig from transformers.testing_utils import (     is_f...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `ViTMAEForPreTraining`

Occurrences: 5

Context: ...rom torch import nn      from transformers import ViTMAEForPreTraining, ViTMAEModel   if is_vision_available():     from...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `ViTMAEModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class ViTMAEModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `ViTMAEModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ViTMAEModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `ViTMAEModelTester`

Occurrences: 2

Context: ...rom transformers import ViTImageProcessor   class ViTMAEModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ImageProcessor   class ViTMAEModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `after_outputs`

Occurrences: 2

Context: ...        with torch.no_grad():                     after_outputs = model(**self._prepare_for_class(inputs_dict, mo...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (ViTMAEModel, ViTMAEForPreTraining) if is_torch...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ....3878, -0.3524]]         )          torch.testing.assert_close(outputs.logits[0, :3, :3], expected_slice.to(torc...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ViTMAE does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,        ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `attn_implementation`

Occurrences: 6

Context: ...      scope=None,         mask_ratio=0.5,         attn_implementation="eager",     ):         self.parent = parent     ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...rt tempfile import unittest from functools import cached_property  import numpy as np from pytest import mark  from...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=ViTMAEConfig, has_text_modality=False, hidden_siz...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = ViTMAEModelTester(self)         self.config_tester = ConfigTester(self, config_class=ViTMAEConfig, h...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `create_and_check_for_pretraining`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_pretraining(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...tion=self.attn_implementation,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `decoder_hidden_size`

Occurrences: 1

Context: ...          mask_ratio=self.mask_ratio,             decoder_hidden_size=self.hidden_size,             decoder_intermediat...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `decoder_hidden_states`

Occurrences: 2

Context: ..._encoder_decoder                     else outputs.decoder_hidden_states[-1]                 )                 logits_fa =...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `decoder_intermediate_size`

Occurrences: 1

Context: ...decoder_hidden_size=self.hidden_size,             decoder_intermediate_size=self.intermediate_size,             decoder_num_a...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 1

Context: ...rmediate_size=self.intermediate_size,             decoder_num_attention_heads=self.num_attention_heads,             decoder_num...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `decoder_num_hidden_layers`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             decoder_num_hidden_layers=self.num_hidden_layers,             attn_implemen...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `default_image_processor`

Occurrences: 4

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return ViTImageProcessor.from_pret...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `default_model`

Occurrences: 4

Context: ...book/vit-mae-base")      @cached_property     def default_model(self):         return ViTMAEForPreTraining.from_p...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...mage_processor(images=image, return_tensors="pt", do_resize=False).to(torch_device)          vit_mae_config =...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `expected_num_channels`

Occurrences: 4

Context: ...(self.image_size // self.patch_size) ** 2         expected_num_channels = self.patch_size**2 * self.num_channels         ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...noise=noise)          # verify the logits         expected_shape = torch.Size((1, 196, 768))         self.assertEq...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...al(outputs.logits.shape, expected_shape)          expected_slice = torch.tensor(             [[-0.0548, -1.7023, -...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...quire_flash_attn     @require_torch_gpu     @mark.flash_attn_test     @slow     @is_flaky()     def test_flash_attn...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...ae_config.patch_size) ** 2)         noise = torch.from_numpy(np.random.uniform(size=(1, num_patches))).to(devi...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...d(tmpdirname)                 model = model_class.from_pretrained(tmpdirname)                 model.to(torch_device...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import math import tempfile import unittest from functools import cached_property  import numpy as np from p...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ..._inference_equivalence(self):         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...r = ConfigTester(self, config_class=ViTMAEConfig, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...           logits = (                     outputs.hidden_states[-1]                     if not model.config.is_en...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `ids_restore`

Occurrences: 3

Context: ...         reason="""ViTMAE returns a random mask + ids_restore in each forward pass. See test_save_load     to g...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...d(2)          model = self.default_model          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `image_size`

Occurrences: 12

Context: ...f,         parent,         batch_size=13,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_labels=3,         scope=None,  ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...f test_modeling_common.py, as ViTMAE does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `inputs_dict`

Occurrences: 13

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ling_common.py, as ViTMAE does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 3

Context: ..._encoding(self):         # ViTMAE models have an `interpolate_pos_encoding` argument in their forward method,         # allo...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...tates[-1]                     if not model.config.is_encoder_decoder                     else outputs.decoder_hidden_s...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...nfig from transformers.testing_utils import (     is_flaky,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...el_values)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `logits_fa`

Occurrences: 2

Context: ...dden_states[-1]                 )                 logits_fa = (                     outputs_fa.hidden_states[...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `manual_seed`

Occurrences: 4

Context: ...# make random mask reproducible             torch.manual_seed(2)             with torch.no_grad():             ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `mark`

Occurrences: 2

Context: ...d_property  import numpy as np from pytest import mark  from transformers import ViTMAEConfig from trans...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `mask_length`

Occurrences: 1

Context: ... = int(mask_ratio * self.seq_length)         self.mask_length = num_patches      def prepare_config_and_inputs(...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `mask_ratio`

Occurrences: 10

Context: ...        num_labels=3,         scope=None,         mask_ratio=0.5,         attn_implementation="eager",     ): ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `math`

Occurrences: 2

Context: ...ng suite for the PyTorch ViTMAE model."""  import math import tempfile import unittest from functools im...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `max_diff`

Occurrences: 2

Context: ...       out_1[np.isnan(out_1)] = 0                 max_diff = np.amax(np.abs(out_1 - out_2))                 ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `model_class`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `model_fa`

Occurrences: 4

Context: ...model.save_pretrained(tmpdirname)                 model_fa = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "google/vit-base-patch16-224"         model = V...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `model_tester`

Occurrences: 8

Context: ...ortable = True      def setUp(self):         self.model_tester = ViTMAEModelTester(self)         self.config_tes...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...      torch.manual_seed(2)             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ..._size=10,         initializer_range=0.02,         num_labels=3,         scope=None,         mask_ratio=0.5,   ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `num_masks`

Occurrences: 1

Context: ...        self.mask_ratio = mask_ratio         self.num_masks = int(mask_ratio * self.seq_length)         self....

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `num_patches`

Occurrences: 11

Context: ...     # in ViTMAE, the expected sequence length = (num_patches + 1) * (1 - config.mask_ratio), rounded above    ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...est from functools import cached_property  import numpy as np from pytest import mark  from transformers ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...5)                 outputs = model(**inputs_dict, output_hidden_states=True)                 torch.manual_seed(12345)   ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `outputs_fa`

Occurrences: 3

Context: ...         torch.manual_seed(12345)                 outputs_fa = model_fa(**inputs_dict, output_hidden_states=Tr...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `patch_size`

Occurrences: 12

Context: ...    batch_size=13,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...rPreTraining) if is_torch_available() else ()     pipeline_model_mapping = {"image-feature-extraction": ViTMAEModel} if is...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...)         self.mask_length = num_patches      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...ze, num_patches, expected_num_channels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `pytest`

Occurrences: 1

Context: ...s import cached_property  import numpy as np from pytest import mark  from transformers import ViTMAEConfi...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...sformers.testing_utils import (     is_flaky,     require_flash_attn,     require_torch,     require_torch_gpu,     re...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...mport (     is_flaky,     require_flash_attn,     require_torch,     require_torch_gpu,     require_vision,     s...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...y,     require_flash_attn,     require_torch,     require_torch_gpu,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...tn,     require_torch,     require_torch_gpu,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          vit_mae_config = ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="ViTMAE does not use...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model = model_class.f...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = int(math.ceil((1 - mask_ratio) * (num_patches +...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = ViTMAEModelTes...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ... the PyTorch ViTMAE model."""  import math import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ...mask + ids_restore in each forward pass")     def test_batching_equivalence(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_determinism`

Occurrences: 1

Context: ...   to get deterministic results."""     )     def test_determinism(self):         pass      @unittest.skip(reason=""...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_flash_attn_2_inference_equivalence`

Occurrences: 1

Context: ...flash_attn_test     @slow     @is_flaky()     def test_flash_attn_2_inference_equivalence(self):         if not self.has_attentions:       ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...ttest.skip("Not applicable for VideoMAE")     def test_flash_attn_2_inference_equivalence_right_padding(self):         pass   # We will verify our result...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_for_pretraining`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_pretraining(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_inference_for_pretraining`

Occurrences: 1

Context: ...it-mae-base").to(torch_device)      @slow     def test_inference_for_pretraining(self):         np.random.seed(2)          model =...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ...device), rtol=1e-4, atol=1e-4)      @slow     def test_inference_interpolate_pos_encoding(self):         # ViTMAE models have an `interpola...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_inference_interpolate_pos_encoding_custom_sizes`

Occurrences: 1

Context: ....logits.shape, expected_shape)      @slow     def test_inference_interpolate_pos_encoding_custom_sizes(self):         # Ensure custom sizes are correctl...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ason="ViTMAE does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...quivalence(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "google/vit-base-patc...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...each forward pass. See test_save_load""")     def test_model_outputs_equivalence(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...ViTMAEModel} if is_torch_available() else {}      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_save_load`

Occurrences: 3

Context: ...heck_for_pretraining(*config_and_inputs)      def test_save_load(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...) else {}      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ransformers import ViTMAEConfig from transformers.testing_utils import (     is_flaky,     require_flash_attn,   ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `torch`

Occurrences: 22

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `torch_device`

Occurrences: 15

Context: ...uire_torch_gpu,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... import numpy as np from pytest import mark  from transformers import ViTMAEConfig from transformers.testing_uti...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... mark  from transformers import ViTMAEConfig from transformers.testing_utils import (     is_flaky,     require_flash_attn,   ...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...        attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_l...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...MAE model."""  import math import tempfile import unittest from functools import cached_property  import num...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...num_channels=3,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_vit_mae.py_docs.md)

### `vit_mae_config`

Occurrences: 6

Context: ...e, return_tensors="pt").to(torch_device)          vit_mae_config = ViTMAEConfig()         num_patches = int((vit_m...

[View in documentation](test_modeling_vit_mae.py_docs.md)

