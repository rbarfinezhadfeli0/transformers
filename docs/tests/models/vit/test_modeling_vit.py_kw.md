# Keywords: test_modeling_vit.py

**File**: `tests/models/vit/test_modeling_vit.py`
**Keywords extracted**: 111

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_vit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_vit.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import ViTImageProcessor  ...

[View in documentation](test_modeling_vit.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_vit.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_vit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch ViT model."""  import unittest from functools imp...

[View in documentation](test_modeling_vit.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_vit.py_docs.md)

### `ViTConfig`

Occurrences: 3

Context: ... import cached_property  from transformers import ViTConfig from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_vit.py_docs.md)

### `ViTForImageClassification`

Occurrences: 6

Context: ...rom torch import nn      from transformers import ViTForImageClassification, ViTForMaskedImageModeling, ViTModel   if is_visi...

[View in documentation](test_modeling_vit.py_docs.md)

### `ViTImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import ViTImageProcessor   class ViTModelTester:     def __init__(        ...

[View in documentation](test_modeling_vit.py_docs.md)

### `ViTModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class ViTModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_vit.py_docs.md)

### `ViTModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ViTModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_vit.py_docs.md)

### `ViTModelTester`

Occurrences: 2

Context: ...rom transformers import ViTImageProcessor   class ViTModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_vit.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ViTImageProcessor   class ViTModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_vit.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (         (             ViTModel,             V...

[View in documentation](test_modeling_vit.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...-0.0836]).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=1e-4,...

[View in documentation](test_modeling_vit.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...as ViT does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_vit.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,        ...

[View in documentation](test_modeling_vit.py_docs.md)

### `attn_implementation`

Occurrences: 5

Context: ...encoder_stride=2,         mask_ratio=0.5,         attn_implementation="eager",     ):         self.parent = parent     ...

[View in documentation](test_modeling_vit.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_vit.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  from transformers import ViTConfig from transfor...

[View in documentation](test_modeling_vit.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_vit.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=ViTConfig, has_text_modality=False, hidden_size=3...

[View in documentation](test_modeling_vit.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = ViTModelTester(self)         self.config_tester = ConfigTester(self, config_class=ViTConfig, has_...

[View in documentation](test_modeling_vit.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ...e, 1, self.image_size, self.image_size))      def create_and_check_for_image_classification(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_vit.py_docs.md)

### `create_and_check_for_masked_image_modeling`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_masked_image_modeling(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_vit.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...tion=self.attn_implementation,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_vit.py_docs.md)

### `default_image_processor`

Occurrences: 3

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return ViTImageProcessor.from_pret...

[View in documentation](test_modeling_vit.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ained("facebook/dino-vits8", dtype=torch.float16, device_map="auto")         image_processor = self.default_im...

[View in documentation](test_modeling_vit.py_docs.md)

### `encoder_stride`

Occurrences: 5

Context: ...itializer_range=0.02,         scope=None,         encoder_stride=2,         mask_ratio=0.5,         attn_implement...

[View in documentation](test_modeling_vit.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_vit.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...al(outputs.logits.shape, expected_shape)          expected_slice = torch.tensor([-0.2744, 0.8215, -0.0836]).to(tor...

[View in documentation](test_modeling_vit.py_docs.md)

### `floats_tensor`

Occurrences: 4

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_vit.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...le/vit-base-patch16-224"         model = ViTModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_vit.py_docs.md)

### `functools`

Occurrences: 1

Context: ...r the PyTorch ViT model."""  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_vit.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_vit.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_vit.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_vit.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ster = ConfigTester(self, config_class=ViTConfig, has_text_modality=False, hidden_size=37)      @unittest.skip(      ...

[View in documentation](test_modeling_vit.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_vit.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_vit.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_vit.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_vit.py_docs.md)

### `image_processor`

Occurrences: 6

Context: .../vit-base-patch16-224").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_vit.py_docs.md)

### `image_size`

Occurrences: 16

Context: ...f,         parent,         batch_size=13,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_vit.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...0.1,         type_sequence_label_size=10,         initializer_range=0.02,         scope=None,         encoder_stride=...

[View in documentation](test_modeling_vit.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...s of test_modeling_common.py, as ViT does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_vit.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...    labels,         ) = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_vit.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...odeling_common.py, as ViT does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_vit.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_vit.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 2

Context: ...pos_encoding(self):         # ViT models have an `interpolate_pos_encoding` argument in their forward method,         # allo...

[View in documentation](test_modeling_vit.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_vit.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_vit.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_vit.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_vit.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...el_values)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_vit.py_docs.md)

### `mask_length`

Occurrences: 1

Context: ... = int(mask_ratio * self.seq_length)         self.mask_length = num_patches      def prepare_config_and_inputs(...

[View in documentation](test_modeling_vit.py_docs.md)

### `mask_ratio`

Occurrences: 4

Context: ...    scope=None,         encoder_stride=2,         mask_ratio=0.5,         attn_implementation="eager",     ): ...

[View in documentation](test_modeling_vit.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_vit.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "google/vit-base-patch16-224"         model = V...

[View in documentation](test_modeling_vit.py_docs.md)

### `model_tester`

Occurrences: 8

Context: ...ortable = True      def setUp(self):         self.model_tester = ViTModelTester(self)         self.config_tester...

[View in documentation](test_modeling_vit.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...evice)          # forward pass         with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](test_modeling_vit.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_vit.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_vit.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_vit.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...lf, config, pixel_values, labels):         config.num_labels = self.type_sequence_label_size         model = V...

[View in documentation](test_modeling_vit.py_docs.md)

### `num_masks`

Occurrences: 1

Context: ...        self.mask_ratio = mask_ratio         self.num_masks = int(mask_ratio * self.seq_length)         self....

[View in documentation](test_modeling_vit.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_vit.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...    batch_size=13,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_vit.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"image-feature-extraction": ViTModel...

[View in documentation](test_modeling_vit.py_docs.md)

### `pixel_values`

Occurrences: 21

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_vit.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...)         self.mask_length = num_patches      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_vit.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ch_size, self.type_sequence_label_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_vit.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_vit.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...nfig from transformers.testing_utils import (     require_accelerate,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_vit.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...esting_utils import (     require_accelerate,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_vit.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ... (     require_accelerate,     require_torch,     require_torch_accelerator,     require_torch_fp16,     require_vision,     ...

[View in documentation](test_modeling_vit.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...re_torch_accelerator,     require_torch_fp16,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_vit.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_vit.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="ViT does not use in...

[View in documentation](test_modeling_vit.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1         self.mask_ratio = mask_...

[View in documentation](test_modeling_vit.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = ViTModelTester...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...).test_multi_gpu_data_parallel_forward()      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...asked_image_modeling(*config_and_inputs)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_for_masked_image_modeling`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_masked_image_modeling(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_inference_fp16`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_inference_fp16(self):         r"""         A small test to make ...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_image_classification_head(self):         model = ViTForImageClassification....

[View in documentation](test_modeling_vit.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_interpolate_pos_encoding(self):         # ViT models have an `interpolate_...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...(reason="ViT does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "google/vit-base-patc...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 2

Context: ...re (even with `torch==2.3+cu121`)."     )     def test_multi_gpu_data_parallel_forward(self):         super().test_multi_gpu_data_parall...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_vit.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_vit.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...m transformers import ViTConfig from transformers.testing_utils import (     require_accelerate,     require_torc...

[View in documentation](test_modeling_vit.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_vit.py_docs.md)

### `torch`

Occurrences: 14

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_vit.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...ire_torch_fp16,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_vit.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers import ViTConfig from transformers.testing_utils ...

[View in documentation](test_modeling_vit.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...property  from transformers import ViTConfig from transformers.testing_utils import (     require_accelerate,     require_torc...

[View in documentation](test_modeling_vit.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_vit.py_docs.md)

### `type_sequence_label_size`

Occurrences: 7

Context: ...        attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,         initializer_range=0.02,         scope...

[View in documentation](test_modeling_vit.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...sting suite for the PyTorch ViT model."""  import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_vit.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...num_channels=3,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_vit.py_docs.md)

