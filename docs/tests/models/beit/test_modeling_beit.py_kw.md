# Keywords: test_modeling_beit.py

**File**: `tests/models/beit/test_modeling_beit.py`
**Keywords extracted**: 158

---

## Keyword Index

### `BackboneTesterMixin`

Occurrences: 2

Context: ...available, )  from ...test_backbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_beit.py_docs.md)

### `BeitBackbone`

Occurrences: 5

Context: ...import nn      from transformers import (         BeitBackbone,         BeitForImageClassification,         Beit...

[View in documentation](test_modeling_beit.py_docs.md)

### `BeitBackboneTest`

Occurrences: 1

Context: ...ate.shape, expected_shape)   @require_torch class BeitBackboneTest(unittest.TestCase, BackboneTesterMixin):     all_...

[View in documentation](test_modeling_beit.py_docs.md)

### `BeitConfig`

Occurrences: 4

Context: ...ets import load_dataset  from transformers import BeitConfig from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_beit.py_docs.md)

### `BeitForImageClassification`

Occurrences: 7

Context: ...ansformers import (         BeitBackbone,         BeitForImageClassification,         BeitForMaskedImageModeling,         Beit...

[View in documentation](test_modeling_beit.py_docs.md)

### `BeitForMaskedImageModeling`

Occurrences: 8

Context: ...bone,         BeitForImageClassification,         BeitForMaskedImageModeling,         BeitForSemanticSegmentation,         Bei...

[View in documentation](test_modeling_beit.py_docs.md)

### `BeitForSemanticSegmentation`

Occurrences: 6

Context: ...tion,         BeitForMaskedImageModeling,         BeitForSemanticSegmentation,         BeitModel,     )     from transformers.m...

[View in documentation](test_modeling_beit.py_docs.md)

### `BeitImageProcessor`

Occurrences: 5

Context: ...om PIL import Image      from transformers import BeitImageProcessor   class BeitModelTester:     def __init__(       ...

[View in documentation](test_modeling_beit.py_docs.md)

### `BeitModel`

Occurrences: 6

Context: ...ing,         BeitForSemanticSegmentation,         BeitModel,     )     from transformers.models.auto.modeling...

[View in documentation](test_modeling_beit.py_docs.md)

### `BeitModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class BeitModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_beit.py_docs.md)

### `BeitModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BeitModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_beit.py_docs.md)

### `BeitModelTester`

Occurrences: 3

Context: ...om transformers import BeitImageProcessor   class BeitModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_beit.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_beit.py_docs.md)

### `DataParallel`

Occurrences: 1

Context: ...ing `add_module` which doesn't work well with `nn.DataParallel`")     def test_multi_gpu_data_parallel_forward(s...

[View in documentation](test_modeling_beit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_beit.py_docs.md)

### `Image`

Occurrences: 3

Context: ...S   if is_vision_available():     from PIL import Image      from transformers import BeitImageProcessor ...

[View in documentation](test_modeling_beit.py_docs.md)

### `MODEL_FOR_BACKBONE_MAPPING_NAMES`

Occurrences: 3

Context: ...rom transformers.models.auto.modeling_auto import MODEL_FOR_BACKBONE_MAPPING_NAMES, MODEL_MAPPING_NAMES   if is_vision_available(): ...

[View in documentation](test_modeling_beit.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_beit.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_beit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch BEiT model."""  import unittest from functools im...

[View in documentation](test_modeling_beit.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_beit.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...itImageProcessor   class BeitModelTester:     def __init__(         self,         parent,         vocab_size...

[View in documentation](test_modeling_beit.py_docs.md)

### `add_module`

Occurrences: 1

Context: ...unittest.skip(reason="BEiT has some layers using `add_module` which doesn't work well with `nn.DataParallel`")...

[View in documentation](test_modeling_beit.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (         (             BeitModel,             ...

[View in documentation](test_modeling_beit.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...        ).to(torch_device)          torch.testing.assert_close(logits[bool_masked_pos][:3, :3], expected_slice, ...

[View in documentation](test_modeling_beit.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...s BEiT does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_beit.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,        ...

[View in documentation](test_modeling_beit.py_docs.md)

### `attn_implementation`

Occurrences: 5

Context: ...["stage1", "stage2", "stage3", "stage4"],         attn_implementation="eager",         mask_ratio=0.5,     ):         s...

[View in documentation](test_modeling_beit.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...,         parent,         vocab_size=100,         batch_size=13,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_beit.py_docs.md)

### `bool_masked_pos`

Occurrences: 5

Context: ....pixel_values.to(torch_device)          # prepare bool_masked_pos         bool_masked_pos = torch.ones((1, 196), dt...

[View in documentation](test_modeling_beit.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  import pytest from datasets import load_dataset ...

[View in documentation](test_modeling_beit.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_beit.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=BeitConfig, has_text_modality=False, hidden_size=...

[View in documentation](test_modeling_beit.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = BeitModelTester(self)         self.config_tester = ConfigTester(self, config_class=BeitConfig, has...

[View in documentation](test_modeling_beit.py_docs.md)

### `create_and_check_backbone`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_backbone(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_beit.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ..., self.seq_length - 1, self.vocab_size))      def create_and_check_for_image_classification(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_beit.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...rent.assertEqual(len(model.channels), 1)      def create_and_check_for_masked_lm(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_beit.py_docs.md)

### `create_and_check_for_semantic_segmentation`

Occurrences: 2

Context: ...ch_size, self.type_sequence_label_size))      def create_and_check_for_semantic_segmentation(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_beit.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...tion=self.attn_implementation,         )      def create_and_check_model(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_beit.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ctools import cached_property  import pytest from datasets import load_dataset  from transformers import Bei...

[View in documentation](test_modeling_beit.py_docs.md)

### `default_image_processor`

Occurrences: 4

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return BeitImageProcessor.from_pre...

[View in documentation](test_modeling_beit.py_docs.md)

### `do_center_crop`

Occurrences: 2

Context: ...or = BeitImageProcessor(do_resize=True, size=640, do_center_crop=False)          ds = load_dataset("hf-internal-te...

[View in documentation](test_modeling_beit.py_docs.md)

### `do_resize`

Occurrences: 2

Context: ...ce)          image_processor = BeitImageProcessor(do_resize=True, size=640, do_center_crop=False)          ds...

[View in documentation](test_modeling_beit.py_docs.md)

### `expected_class_idx`

Occurrences: 4

Context: ...], expected_slice, rtol=1e-4, atol=1e-4)          expected_class_idx = 281         self.assertEqual(logits.argmax(-1)....

[View in documentation](test_modeling_beit.py_docs.md)

### `expected_height`

Occurrences: 3

Context: ....feature_maps), len(config.out_features))         expected_height = expected_width = self.image_size // config.patc...

[View in documentation](test_modeling_beit.py_docs.md)

### `expected_shape`

Occurrences: 14

Context: ...tputs.logits          # verify the logits         expected_shape = torch.Size((1, 196, 8192))         self.assertE...

[View in documentation](test_modeling_beit.py_docs.md)

### `expected_slice`

Occurrences: 8

Context: ...ssertEqual(logits.shape, expected_shape)          expected_slice = torch.tensor(             [[-3.2437, 0.5072, -1...

[View in documentation](test_modeling_beit.py_docs.md)

### `expected_width`

Occurrences: 3

Context: ...n(config.out_features))         expected_height = expected_width = self.image_size // config.patch_size         se...

[View in documentation](test_modeling_beit.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...states         self.parent.assertEqual(len(result.feature_maps), len(config.out_features))         expected_heig...

[View in documentation](test_modeling_beit.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_beit.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: .../beit-base-patch16-224"         model = BeitModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_beit.py_docs.md)

### `functools`

Occurrences: 1

Context: ... the PyTorch BEiT model."""  import unittest from functools import cached_property  import pytest from datase...

[View in documentation](test_modeling_beit.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ge_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels, p...

[View in documentation](test_modeling_beit.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_beit.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_beit.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...    model = model_class(config)             model.gradient_checkpointing_enable()             model.to(torch_device)             ...

[View in documentation](test_modeling_beit.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ter = ConfigTester(self, config_class=BeitConfig, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_beit.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_beit.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_beit.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=4,         num_atte...

[View in documentation](test_modeling_beit.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_beit.py_docs.md)

### `image_processor`

Occurrences: 12

Context: ...ase-patch16-224-pt22k").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_beit.py_docs.md)

### `image_size`

Occurrences: 17

Context: ...   vocab_size=100,         batch_size=13,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_beit.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_labels=3,         scope=None,  ...

[View in documentation](test_modeling_beit.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ... of test_modeling_common.py, as BEiT does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_beit.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ... labels, pixel_labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_beit.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...deling_common.py, as BEiT does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_beit.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=4,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_beit.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 2

Context: ...uts.pixel_values.to(torch_device)          # with interpolate_pos_encoding being True the model should process the higher re...

[View in documentation](test_modeling_beit.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_beit.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...ch_device, ) from transformers.utils import (     is_torch_available,     is_vision_available, )  from ...test_backbon...

[View in documentation](test_modeling_beit.py_docs.md)

### `is_training`

Occurrences: 7

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_beit.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ormers.utils import (     is_torch_available,     is_vision_available, )  from ...test_backbone_common import BackboneT...

[View in documentation](test_modeling_beit.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...el_values)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_beit.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...ched_property  import pytest from datasets import load_dataset  from transformers import BeitConfig from transfo...

[View in documentation](test_modeling_beit.py_docs.md)

### `mask_length`

Occurrences: 1

Context: ...   self.seq_length = num_patches + 1         self.mask_length = self.seq_length - 1         self.num_masks = in...

[View in documentation](test_modeling_beit.py_docs.md)

### `mask_ratio`

Occurrences: 2

Context: ...4"],         attn_implementation="eager",         mask_ratio=0.5,     ):         self.parent = parent         ...

[View in documentation](test_modeling_beit.py_docs.md)

### `model_class`

Occurrences: 11

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_beit.py_docs.md)

### `model_name`

Occurrences: 5

Context: ...    def test_model_from_pretrained(self):         model_name = "microsoft/beit-base-patch16-224"         model...

[View in documentation](test_modeling_beit.py_docs.md)

### `model_tester`

Occurrences: 19

Context: ...ortable = True      def setUp(self):         self.model_tester = BeitModelTester(self)         self.config_teste...

[View in documentation](test_modeling_beit.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...eitModel,     )     from transformers.models.auto.modeling_auto import MODEL_FOR_BACKBONE_MAPPING_NAMES, MODEL_MA...

[View in documentation](test_modeling_beit.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...evice)          # forward pass         with torch.no_grad():             outputs = model(pixel_values=pixel...

[View in documentation](test_modeling_beit.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=4,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_beit.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_beit.py_docs.md)

### `num_cls_tokens`

Occurrences: 1

Context: ...values, interpolate_pos_encoding=True)          # num_cls_tokens + (height / patch_size) * (width / patch_size)   ...

[View in documentation](test_modeling_beit.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=4,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_beit.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ..._size=10,         initializer_range=0.02,         num_labels=3,         scope=None,         out_indices=[1, 2,...

[View in documentation](test_modeling_beit.py_docs.md)

### `num_masks`

Occurrences: 1

Context: ...lf.mask_length = self.seq_length - 1         self.num_masks = int(mask_ratio * self.seq_length)         self....

[View in documentation](test_modeling_beit.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_beit.py_docs.md)

### `out_features`

Occurrences: 9

Context: ...e=None,         out_indices=[1, 2, 3, 4],         out_features=["stage1", "stage2", "stage3", "stage4"],        ...

[View in documentation](test_modeling_beit.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ...        num_labels=3,         scope=None,         out_indices=[1, 2, 3, 4],         out_features=["stage1", "st...

[View in documentation](test_modeling_beit.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ...    batch_size=13,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_beit.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "image-feature-extracti...

[View in documentation](test_modeling_beit.py_docs.md)

### `pixel_labels`

Occurrences: 10

Context: ... self.image_size])          labels = None         pixel_labels = None         if self.use_labels:             la...

[View in documentation](test_modeling_beit.py_docs.md)

### `pixel_values`

Occurrences: 26

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_beit.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...h().cpu()          segmentation = image_processor.post_process_semantic_segmentation(outputs=outputs, target_sizes=[(500, 300)])      ...

[View in documentation](test_modeling_beit.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 7

Context: ...ttn_implementation = attn_implementation      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_beit.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...size * 2, self.image_size * 2)         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_beit.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_beit.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...est from functools import cached_property  import pytest from datasets import load_dataset  from transform...

[View in documentation](test_modeling_beit.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...nfig from transformers.testing_utils import (     require_torch,     require_torch_multi_gpu,     require_vision,...

[View in documentation](test_modeling_beit.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_beit.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...  require_torch,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_beit.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_beit.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             loss = model(**inputs).loss    ...

[View in documentation](test_modeling_beit.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...     pixel_values = image_processor(images=image, return_tensors="pt").pixel_values.to(torch_device)          # pr...

[View in documentation](test_modeling_beit.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="BEiT does not use i...

[View in documentation](test_modeling_beit.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1         self.mask_length = self...

[View in documentation](test_modeling_beit.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = BeitModelTeste...

[View in documentation](test_modeling_beit.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...             ]                 or not model_class.supports_gradient_checkpointing             ):                 continue          ...

[View in documentation](test_modeling_beit.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...st_process_semantic_segmentation(outputs=outputs, target_sizes=[(500, 300)])         expected_shape = torch.Size...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_backbone`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_backbone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ...ch_available,     is_vision_available, )  from ...test_backbone_common import BackboneTesterMixin from ...test_configura...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ackbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...es not support feedforward chunking yet")     def test_feed_forward_chunking(self):         pass      @unittest.skip(reason="B...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...e_and_check_backbone(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_for_semantic_segmentation`

Occurrences: 1

Context: ...image_classification(*config_and_inputs)      def test_for_semantic_segmentation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_inference_image_classification_head_imagenet_1k`

Occurrences: 1

Context: ...d_slice, rtol=1e-2, atol=1e-2)      @slow     def test_inference_image_classification_head_imagenet_1k(self):         model = BeitForImageClassification...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_inference_image_classification_head_imagenet_22k`

Occurrences: 1

Context: ...1).item(), expected_class_idx)      @slow     def test_inference_image_classification_head_imagenet_22k(self):         model = BeitForImageClassification...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ...tion[0].shape, expected_shape)      @slow     def test_inference_interpolate_pos_encoding(self):         model_name = "microsoft/beit-base-...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_inference_masked_image_modeling_head`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_masked_image_modeling_head(self):         model = BeitForMaskedImageModeling...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_inference_semantic_segmentation`

Occurrences: 1

Context: ...1).item(), expected_class_idx)      @slow     def test_inference_semantic_segmentation(self):         model = BeitForSemanticSegmentatio...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...reason="BEiT does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @require_torch_multi_gpu...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "microsoft/beit-base-...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ..._can_compile_dynamic(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...oesn't work well with `nn.DataParallel`")     def test_multi_gpu_data_parallel_forward(self):         pass      @unittest.skip(reason="B...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_post_processing_semantic_segmentation`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_post_processing_semantic_segmentation(self):         model = BeitForSemanticSegmentatio...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...mic")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...emantic_segmentation(*config_and_inputs)      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_training_gradient_checkpointing(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_beit.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_beit.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... transformers import BeitConfig from transformers.testing_utils import (     require_torch,     require_torch_mul...

[View in documentation](test_modeling_beit.py_docs.md)

### `tests_samples`

Occurrences: 2

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_beit.py_docs.md)

### `torch`

Occurrences: 25

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_beit.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...on="BEiT can't compile dynamic")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_beit.py_docs.md)

### `torch_device`

Occurrences: 27

Context: ...orch_multi_gpu,     require_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_...

[View in documentation](test_modeling_beit.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...rt pytest from datasets import load_dataset  from transformers import BeitConfig from transformers.testing_utils...

[View in documentation](test_modeling_beit.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...icSegmentation,         BeitModel,     )     from transformers.models.auto.modeling_auto import MODEL_FOR_BACKBONE_MAPPING_NAMES, MODEL_MA...

[View in documentation](test_modeling_beit.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...dataset  from transformers import BeitConfig from transformers.testing_utils import (     require_torch,     require_torch_mul...

[View in documentation](test_modeling_beit.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_available,     is_vision_av...

[View in documentation](test_modeling_beit.py_docs.md)

### `type_sequence_label_size`

Occurrences: 7

Context: ...        attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_l...

[View in documentation](test_modeling_beit.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...ting suite for the PyTorch BEiT model."""  import unittest from functools import cached_property  import pyt...

[View in documentation](test_modeling_beit.py_docs.md)

### `use_absolute_position_embeddings`

Occurrences: 1

Context: ...model = BeitModel.from_pretrained(model_name, **{"use_absolute_position_embeddings": True}).to(torch_device)          image = Image....

[View in documentation](test_modeling_beit.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...ter.is_training is set to False")          config.use_cache = False         config.return_dict = True        ...

[View in documentation](test_modeling_beit.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...num_channels=3,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_beit.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         vocab_size=100,         batch_size=13,         image_size=30...

[View in documentation](test_modeling_beit.py_docs.md)

