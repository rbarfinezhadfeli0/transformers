# Keywords: test_modeling_data2vec_vision.py

**File**: `tests/models/data2vec/test_modeling_data2vec_vision.py`
**Keywords extracted**: 127

---

## Keyword Index

### `BeitImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import BeitImageProcessor   class Data2VecVisionModelTester:     def __init...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...able, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `Data2VecVisionConfig`

Occurrences: 3

Context: ...property  import pytest  from transformers import Data2VecVisionConfig from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `Data2VecVisionModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class Data2VecVisionModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `Data2VecVisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Data2VecVisionModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `Data2VecVisionModelTester`

Occurrences: 2

Context: ...om transformers import BeitImageProcessor   class Data2VecVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `DataParallel`

Occurrences: 1

Context: ...ing `add_module` which doesn't work well with `nn.DataParallel`"     )     def test_multi_gpu_data_parallel_forw...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `Image`

Occurrences: 3

Context: ...S   if is_vision_available():     from PIL import Image      from transformers import BeitImageProcessor ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `IndexError`

Occurrences: 1

Context: ...with `torch._dynamo.exc.InternalTorchDynamoError: IndexError: list index out of range`. Without compile, the t...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `InternalTorchDynamoError`

Occurrences: 1

Context: ...y the community: it fails with `torch._dynamo.exc.InternalTorchDynamoError: IndexError: list index out of range`. Without co...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `MODEL_MAPPING_NAMES`

Occurrences: 3

Context: ...rom transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Data2VecVision model."""  import unittest from fu...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...cessor   class Data2VecVisionModelTester:     def __init__(         self,         parent,         vocab_size...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `add_module`

Occurrences: 1

Context: ...    reason="Data2VecVision has some layers using `add_module` which doesn't work well with `nn.DataParallel`" ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (         (Data2VecVisionModel, Data2VecVisionF...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ... 0.0911]).to(torch_device)          torch.testing.assert_close(logits[0, :3], expected_slice, rtol=1e-4, atol=1e...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...Vision does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,        ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `attn_implementation`

Occurrences: 5

Context: ...e=None,         out_indices=[0, 1, 2, 3],         attn_implementation="eager",         mask_ratio=0.5,     ):         s...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...,         parent,         vocab_size=100,         batch_size=13,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  import pytest  from transformers import Data2Vec...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=Data2VecVisionConfig, has_text_modality=False, hi...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...er = Data2VecVisionModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Da...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ...ize, num_patches + 1, self.hidden_size))      def create_and_check_for_image_classification(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `create_and_check_for_image_segmentation`

Occurrences: 2

Context: ...ch_size, self.type_sequence_label_size))      def create_and_check_for_image_segmentation(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...tion=self.attn_implementation,         )      def create_and_check_model(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return (             BeitImageProc...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...tputs.logits          # verify the logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...ssertEqual(logits.shape, expected_shape)          expected_slice = torch.tensor([0.3277, -0.1395, 0.0911]).to(torc...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...on-base-ft1k"         model = Data2VecVisionModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ch Data2VecVision model."""  import unittest from functools import cached_property  import pytest  from trans...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ge_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels, p...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...    model = model_class(config)             model.gradient_checkpointing_enable()             model.to(torch_device)             ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...         self, config_class=Data2VecVisionConfig, has_text_modality=False, hidden_size=37         )      def test_con...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...).to(             torch_device         )          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...   vocab_size=100,         batch_size=13,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_labels=3,         scope=None,  ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...odeling_common.py, as Data2VecVision does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `inputs_dict`

Occurrences: 8

Context: ... labels, pixel_labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...mon.py, as Data2VecVision does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 2

Context: ...uts.pixel_values.to(torch_device)          # with interpolate_pos_encoding being True the model should process the higher re...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ch_device, ) from transformers.utils import (     is_torch_available,     is_vision_available, )  from ...test_configu...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `is_training`

Occurrences: 7

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ormers.utils import (     is_torch_available,     is_vision_available, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...size) ** 2         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, num_patches + 1, self.hi...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `mask_length`

Occurrences: 1

Context: ...   self.seq_length = num_patches + 1         self.mask_length = self.seq_length - 1         self.num_masks = in...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `mask_ratio`

Occurrences: 2

Context: ... 3],         attn_implementation="eager",         mask_ratio=0.5,     ):         self.parent = parent         ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `model_class`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...    def test_model_from_pretrained(self):         model_name = "facebook/data2vec-vision-base-ft1k"         mo...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `model_tester`

Occurrences: 15

Context: ...ddings = False      def setUp(self):         self.model_tester = Data2VecVisionModelTester(self)         self.co...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...ionModel,     )     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...evice)          # forward pass         with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `num_cls_tokens`

Occurrences: 1

Context: ...values, interpolate_pos_encoding=True)          # num_cls_tokens + (height / patch_size) * (width / patch_size)   ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ..._size=10,         initializer_range=0.02,         num_labels=3,         scope=None,         out_indices=[0, 1,...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `num_masks`

Occurrences: 1

Context: ...lf.mask_length = self.seq_length - 1         self.num_masks = int(mask_ratio * self.seq_length)         self....

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ...        num_labels=3,         scope=None,         out_indices=[0, 1, 2, 3],         attn_implementation="eager"...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ...    batch_size=13,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "image-feature-extracti...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `pixel_labels`

Occurrences: 8

Context: ... self.image_size])          labels = None         pixel_labels = None         if self.use_labels:             la...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `pixel_values`

Occurrences: 16

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...ttn_implementation = attn_implementation      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...size * 2, self.image_size * 2)         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...est from functools import cached_property  import pytest  from transformers import Data2VecVisionConfig fr...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...nfig from transformers.testing_utils import (     require_torch,     require_torch_multi_gpu,     require_vision,...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...  require_torch,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             loss = model(**inputs).loss    ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(         reason="Will fix o...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1         self.mask_length = self...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...   )      test_resize_embeddings = False      def setUp(self):         self.model_tester = Data2VecVision...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...n MODEL_MAPPING_NAMES.values() or not model_class.supports_gradient_checkpointing:                 continue             # TODO: rem...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...modality=False, hidden_size=37         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ch_available,     is_vision_available, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_for_image_segmentation`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_image_segmentation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_inference_image_classification_head_imagenet_1k`

Occurrences: 1

Context: ...vailable() else None         )      @slow     def test_inference_image_classification_head_imagenet_1k(self):         model = Data2VecVisionForImageClas...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ...dices.tolist(), expected_top2)      @slow     def test_inference_interpolate_pos_encoding(self):         model_name = "facebook/data2vec-vi...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ta2VecVision does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @require_torch_multi_gpu...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "facebook/data2vec-vi...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...ata_parallel_forward(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_modeling_common`

Occurrences: 3

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...t work well with `nn.DataParallel`"     )     def test_multi_gpu_data_parallel_forward(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...    )     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...r_image_segmentation(*config_and_inputs)      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_training_gradient_checkpointing(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ers import Data2VecVisionConfig from transformers.testing_utils import (     require_torch,     require_torch_mul...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `tests_samples`

Occurrences: 2

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `torch`

Occurrences: 10

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...t compile, the test pass."     )     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...orch_multi_gpu,     require_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...tools import cached_property  import pytest  from transformers import Data2VecVisionConfig from transformers.tes...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...tion,         Data2VecVisionModel,     )     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rom transformers import Data2VecVisionConfig from transformers.testing_utils import (     require_torch,     require_torch_mul...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_available,     is_vision_av...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `type_sequence_label_size`

Occurrences: 6

Context: ...        attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_l...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `unittest`

Occurrences: 6

Context: ... for the PyTorch Data2VecVision model."""  import unittest from functools import cached_property  import pyt...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `use_absolute_position_embeddings`

Occurrences: 1

Context: ...ta2VecVisionModel.from_pretrained(model_name, **{"use_absolute_position_embeddings": True}).to(             torch_device         )  ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...ter.is_training is set to False")          config.use_cache = False         config.return_dict = True        ...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...num_channels=3,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...f __init__(         self,         parent,         vocab_size=100,         batch_size=13,         image_size=30...

[View in documentation](test_modeling_data2vec_vision.py_docs.md)

