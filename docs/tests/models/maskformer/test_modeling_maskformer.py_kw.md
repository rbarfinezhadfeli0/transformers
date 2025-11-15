# Keywords: test_modeling_maskformer.py

**File**: `tests/models/maskformer/test_modeling_maskformer.py`
**Keywords extracted**: 178

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `DataParallel`

Occurrences: 1

Context: ...ing `add_module` which doesn't work well with `nn.DataParallel`"     )     def test_multi_gpu_data_parallel_forw...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `DetrConfig`

Occurrences: 2

Context: ...mon import floats_tensor from transformers import DetrConfig, MaskFormerConfig, SwinConfig, is_torch_available...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `Image`

Occurrences: 2

Context: ...or  if is_vision_available():     from PIL import Image   class MaskFormerModelTester:     def __init__( ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `MaskFormer`

Occurrences: 6

Context: ...der the License. """Testing suite for the PyTorch MaskFormer model."""  import copy import unittest from funct...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `MaskFormerConfig`

Occurrences: 4

Context: ...loats_tensor from transformers import DetrConfig, MaskFormerConfig, SwinConfig, is_torch_available, is_vision_availa...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `MaskFormerForInstanceSegmentation`

Occurrences: 11

Context: ....nn.functional as F      from transformers import MaskFormerForInstanceSegmentation, MaskFormerModel      if is_vision_available():  ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `MaskFormerForUniversalSegmentation`

Occurrences: 2

Context: ...3])             elif model.__class__.__name__ == "MaskFormerForUniversalSegmentation":                 self.assertEqual(model.model.pi...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `MaskFormerImageProcessor`

Occurrences: 2

Context: ...ion_available():         from transformers import MaskFormerImageProcessor  if is_vision_available():     from PIL import Im...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `MaskFormerModel`

Occurrences: 8

Context: ...formers import MaskFormerForInstanceSegmentation, MaskFormerModel      if is_vision_available():         from trans...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `MaskFormerModelIntegrationTest`

Occurrences: 1

Context: ...")     return image   @require_vision @slow class MaskFormerModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `MaskFormerModelTest`

Occurrences: 1

Context: ...oss.shape, torch.Size([]))   @require_torch class MaskFormerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `MaskFormerModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class MaskFormerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...delTesterMixin from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     i...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch MaskFormer model."""  import copy import unittest...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `SwinConfig`

Occurrences: 2

Context: ...transformers import DetrConfig, MaskFormerConfig, SwinConfig, is_torch_available, is_vision_available from tra...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MaskFormerModel, MaskF...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...port Image   class MaskFormerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `_prepare_for_class`

Occurrences: 6

Context: ...skFormerConfig, has_text_modality=False)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `add_module`

Occurrences: 1

Context: ...        reason="MaskFormer has some layers using `add_module` which doesn't work well with `nn.DataParallel`" ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ..._decoder_hidden_states, hidden_states             added_hidden_states = 4             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MaskFormerModel, MaskFormerForInstanceSegmenta...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...ctation()).to(torch_device)         torch.testing.assert_close(masks_queries_logits[0, 0, :3, :3], expected_slic...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `auxiliary_logits`

Occurrences: 2

Context: ...inputs)              self.assertIsNotNone(outputs.auxiliary_logits)             self.assertEqual(len(outputs.auxilia...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `backbone_config`

Occurrences: 4

Context: ...lf):         return MaskFormerConfig(             backbone_config=SwinConfig(                 depths=[1, 1, 1, 1], ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `backbone_kwargs`

Occurrences: 1

Context: ...     config.backbone_config = None         config.backbone_kwargs = {"out_indices": [1, 2, 3]}         config.use_p...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...f __init__(         self,         parent,         batch_size=2,         is_training=True,         use_auxiliar...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `batched_input`

Occurrences: 2

Context: ...            ),                 )          config, batched_input = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `batched_input_prepared`

Occurrences: 3

Context: ...    model_name = model_class.__name__             batched_input_prepared = self._prepare_for_class(batched_input, model_cl...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `batched_object`

Occurrences: 5

Context: ... dim=0, eps=0).max()          def recursive_check(batched_object, single_row_object, model_name, key):            ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `batched_object_value`

Occurrences: 2

Context: ...tched_object, (list, tuple)):                 for batched_object_value, single_row_object_value in zip(batched_object, s...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `batched_row`

Occurrences: 5

Context: ...         return             else:                 batched_row = batched_object[:1]                 self.assertF...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...import copy import unittest from functools import cached_property  import numpy as np  from tests.test_modeling_com...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `check_output_hidden_state`

Occurrences: 2

Context: ...mask}         return config, inputs_dict      def check_output_hidden_state(self, output, config):         encoder_hidden_sta...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `class_labels`

Occurrences: 12

Context: ...ice=torch_device) > 0.5         ).float()         class_labels = (torch.rand((self.batch_size, self.num_labels),...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `class_queries_logits`

Occurrences: 11

Context: ...  self.parent.assertEqual(                 result.class_queries_logits.shape, (self.batch_size, self.num_queries, self.n...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `comm_check_on_output`

Occurrences: 3

Context: ...o(torch_device)         model.eval()          def comm_check_on_output(result):             # let's still check that all...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...r_instance_segmentation_head_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=MaskFormerConfig, has_text_modality=False)      d...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...tester = MaskFormerModelTester(self)         self.config_tester = ConfigTester(self, config_class=MaskFormerConfi...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `cos_similarity`

Occurrences: 1

Context: ...the first zero-init queries to decoder, otherwise cos_similarity = `nan`                 # no need to check all hi...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `cosine_similarity`

Occurrences: 1

Context: ...nce(tensor1, tensor2):             return 1.0 - F.cosine_similarity(tensor1.float().flatten(), tensor2.float().flatte...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `create_and_check_maskformer_instance_segmentation_head_model`

Occurrences: 2

Context: ...heck_output_hidden_state(output, config)      def create_and_check_maskformer_instance_segmentation_head_model(         self, config, pixel_values, pixel_mask, ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `create_and_check_maskformer_model`

Occurrences: 3

Context: ...), config.decoder_config.decoder_layers)      def create_and_check_maskformer_model(self, config, pixel_values, pixel_mask, output_hi...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...    num_queries=self.num_queries,                 d_model=self.mask_feature_size,             ),           ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...er_layers=self.num_hidden_layers,                 decoder_attention_heads=self.num_attention_heads,                 encoder...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `decoder_config`

Occurrences: 6

Context: ...        ),             backbone=None,             decoder_config=DetrConfig(                 decoder_ffn_dim=64,  ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...       decoder_config=DetrConfig(                 decoder_ffn_dim=64,                 decoder_layers=self.num_hidde...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...              decoder_ffn_dim=64,                 decoder_layers=self.num_hidden_layers,                 decoder_a...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `default_image_processor`

Occurrences: 6

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return (             MaskFormerIma...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...             depths=[1, 1, 1, 1],                 embed_dim=16,                 hidden_size=32,              ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...er_layers=self.num_hidden_layers,                 encoder_attention_heads=self.num_attention_heads,                 num_que...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...n_heads=self.num_attention_heads,                 encoder_ffn_dim=64,                 encoder_layers=self.num_hidde...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 8

Context: ...utput_hidden_state(self, output, config):         encoder_hidden_states = output.encoder_hidden_states         pixel_deco...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...s not None)         self.parent.assertTrue(output.encoder_last_hidden_state is not None)          if output_hidden_states:   ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...              encoder_ffn_dim=64,                 encoder_layers=self.num_hidden_layers,                 encoder_a...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `equivalence`

Occurrences: 3

Context: ... def test_batching_equivalence(self):         def equivalence(tensor1, tensor2):             return 1.0 - F.cos...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `expected_slice`

Occurrences: 8

Context: ...               ],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `expected_slice_hidden_state`

Occurrences: 6

Context: ...):             outputs = model(**inputs)          expected_slice_hidden_state = torch.tensor(             [                 [-0...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `features_only`

Occurrences: 1

Context: ...heckpoint with timm backbone, as we can't specify features_only and out_indices         config.backbone = "resnet...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...mpy as np  from tests.test_modeling_common import floats_tensor from transformers import DetrConfig, MaskFormerCo...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `fpn_feature_size`

Occurrences: 1

Context: ..._feature_size=self.mask_feature_size,             fpn_feature_size=self.mask_feature_size,             num_channels=...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...small-coco"]:             model = MaskFormerModel.from_pretrained(model_name)             self.assertIsNotNone(mode...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ormer model."""  import copy import unittest from functools import cached_property  import numpy as np  from ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...orch_device) > 0.5).long()          config = self.get_config()         return config, pixel_values, pixel_mask...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `get_expectation`

Occurrences: 6

Context: ...ed_slice_hidden_state = torch.tensor(expectations.get_expectation()).to(torch_device)         torch.allclose(output...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...@unittest.skip(reason="MaskFormer does not have a get_input_embeddings method")     def test_model_get_set_embeddings(se...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ConfigTester(self, config_class=MaskFormerConfig, has_text_modality=False)      def _prepare_for_class(self, inputs_d...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...1],                 embed_dim=16,                 hidden_size=32,                 num_heads=[1, 1, 2, 2],      ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ...hidden_states, transformer_decoder_hidden_states, hidden_states             added_hidden_states = 4             s...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `image_processor`

Occurrences: 10

Context: ...former-swin-small-coco").to(torch_device)         image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `inputs_dict`

Occurrences: 19

Context: ..., _, _ = self.prepare_config_and_inputs()         inputs_dict = {"pixel_values": pixel_values, "pixel_mask": pi...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...   @unittest.skip(reason="MaskFormer does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `inputs_shape`

Occurrences: 16

Context: ...ge, return_tensors="pt").to(torch_device)         inputs_shape = inputs["pixel_values"].shape         # check si...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      is_encoder_decoder = False      test_missing_keys = False     zero_i...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ... import DetrConfig, MaskFormerConfig, SwinConfig, is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...lf,         parent,         batch_size=2,         is_training=True,         use_auxiliary_loss=False,         n...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `is_vision_available`

Occurrences: 4

Context: ...MaskFormerConfig, SwinConfig, is_torch_available, is_vision_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `mask_feature_size`

Occurrences: 8

Context: ...   max_size=32 * 6,         num_labels=4,         mask_feature_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `mask_labels`

Occurrences: 12

Context: ...ze, self.max_size], device=torch_device)          mask_labels = (             torch.rand([self.batch_size, self...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `masks_queries_logits`

Occurrences: 11

Context: ...  self.parent.assertEqual(                 result.masks_queries_logits.shape,                 (self.batch_size, self.num...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `max_size`

Occurrences: 8

Context: ... num_channels=3,         min_size=32 * 4,         max_size=32 * 6,         num_labels=4,         mask_featur...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `min_size`

Occurrences: 9

Context: ...  num_queries=10,         num_channels=3,         min_size=32 * 4,         max_size=32 * 6,         num_labe...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `model_batched_output`

Occurrences: 5

Context: ...            with torch.no_grad():                 model_batched_output = model(**batched_input_prepared)                ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `model_class`

Occurrences: 22

Context: ...e)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `model_name`

Occurrences: 11

Context: ...def test_model_from_pretrained(self):         for model_name in ["facebook/maskformer-swin-small-coco"]:      ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `model_row_output`

Occurrences: 4

Context: ...= model(**batched_input_prepared)                 model_row_output = model(**single_row_input)              for key ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `model_tester`

Occurrences: 24

Context: ...ortable = True      def setUp(self):         self.model_tester = MaskFormerModelTester(self)         self.config...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `no_grad`

Occurrences: 11

Context: ..., output_hidden_states=False):         with torch.no_grad():             model = MaskFormerModel(config=con...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...ure_size=32,         num_hidden_layers=2,         num_attention_heads=2,     ):         self.parent = parent         se...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...liary_loss=False,         num_queries=10,         num_channels=3,         min_size=32 * 4,         max_size=32 *...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...,                 hidden_size=32,                 num_heads=[1, 1, 2, 2],             ),             backbone...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...m_labels=4,         mask_feature_size=32,         num_hidden_layers=2,         num_attention_heads=2,     ):         ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `num_labels`

Occurrences: 12

Context: ...min_size=32 * 4,         max_size=32 * 6,         num_labels=4,         mask_feature_size=32,         num_hidd...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `num_queries`

Occurrences: 12

Context: ...g=True,         use_auxiliary_loss=False,         num_queries=10,         num_channels=3,         min_size=32 *...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...est from functools import cached_property  import numpy as np  from tests.test_modeling_common import flo...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ..._config = None         config.backbone_kwargs = {"out_indices": [1, 2, 3]}         config.use_pretrained_backbo...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `out_len`

Occurrences: 2

Context: ... self.model_tester.num_hidden_layers)             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `output_auxiliary_logits`

Occurrences: 1

Context: ...  config.use_auxiliary_loss = True         config.output_auxiliary_logits = True         config.output_hidden_states = True...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `output_hidden_states`

Occurrences: 10

Context: ...mer_model(self, config, pixel_values, pixel_mask, output_hidden_states=False):         with torch.no_grad():            ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...Segmentation) if is_torch_available() else ()     pipeline_model_mapping = (         {"image-feature-extraction": MaskForm...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `pixel_decoder_hidden_states`

Occurrences: 8

Context: ...den_states = output.encoder_hidden_states         pixel_decoder_hidden_states = output.pixel_decoder_hidden_states         tran...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `pixel_decoder_last_hidden_state`

Occurrences: 3

Context: ...tate exists         self.parent.assertTrue(output.pixel_decoder_last_hidden_state is not None)         self.parent.assertTrue(outpu...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `pixel_level_module`

Occurrences: 4

Context: ...merModel":                 self.assertEqual(model.pixel_level_module.encoder.out_indices, [1, 2, 3])             elif ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `pixel_mask`

Occurrences: 14

Context: ...).to(             torch_device         )          pixel_mask = torch.ones([self.batch_size, self.min_size, sel...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...um_attention_heads = num_attention_heads      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ...   num_labels=self.num_labels,         )      def prepare_config_and_inputs_for_common(self):         config, pixel_values, pixel_mask, ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `prepare_img`

Occurrences: 5

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `recursive_check`

Occurrences: 3

Context: ...oat().flatten(), dim=0, eps=0).max()          def recursive_check(batched_object, single_row_object, model_name, ke...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `require_timm`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     require_timm,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... import (     Expectations,     require_timm,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...tations,     require_timm,     require_torch,     require_torch_accelerator,     require_torch_fp16,     require_torch_multi_...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...re_torch_accelerator,     require_torch_fp16,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...uire_torch_fp16,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ..._decoder_hidden_states.retain_grad()         # we requires_grad=True in inputs_embeds (line 2152), the original i...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `retain_grad`

Occurrences: 4

Context: ...er_hidden_states[0]         encoder_hidden_states.retain_grad()          pixel_decoder_hidden_states = outputs....

[View in documentation](test_modeling_maskformer.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...ions.retain_grad()          outputs.loss.backward(retain_graph=True)          self.assertIsNotNone(encoder_hidde...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `return_labels`

Occurrences: 3

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...are_img()         inputs = image_processor(image, return_tensors="pt").to(torch_device)         inputs_shape = inp...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_maskformer_model(self):         c...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `segmentation_maps`

Occurrences: 1

Context: ...400, 333)), np.zeros((3, 400, 333))],             segmentation_maps=[np.zeros((384, 384)).astype(np.float32), np.zero...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `self_attentions`

Occurrences: 2

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions             self.assertEqual...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ... = True     test_torch_exportable = True      def setUp(self):         self.model_tester = MaskFormerMode...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `single_batch_shape`

Occurrences: 2

Context: ...n batched_input_prepared.items():                 single_batch_shape = value.shape[0] // batch_size                 si...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `single_row_input`

Occurrences: 3

Context: ..._size = self.model_tester.batch_size              single_row_input = {}             for key, value in batched_input_...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `single_row_object`

Occurrences: 6

Context: ...ax()          def recursive_check(batched_object, single_row_object, model_name, key):             if isinstance(batc...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `single_row_object_value`

Occurrences: 2

Context: ...uple)):                 for batched_object_value, single_row_object_value in zip(batched_object, single_row_object):       ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...ig, **inputs, output_hidden_states=True)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_backbone_selection`

Occurrences: 1

Context: ...key], model_name, key)      @require_timm     def test_backbone_selection(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ...ts), self.model_tester.num_channels - 1)      def test_batching_equivalence(self):         def equivalence(tensor1, tensor2):...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...           )          return inputs_dict      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...re_vision,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_forward_auxiliary_loss`

Occurrences: 1

Context: ...   self.assertIsNotNone(attentions.grad)      def test_forward_auxiliary_loss(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...n="MaskFormer is not a generative model")     def test_generate_without_input_ids(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...elf.assertTrue(outputs.loss is not None)      def test_hidden_states_output(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_inference_fp16`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_inference_fp16(self):         model = (             MaskFormerFo...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_inference_instance_segmentation_head`

Occurrences: 1

Context: ...=TOLERANCE, rtol=TOLERANCE)  # fmt: skip      def test_inference_instance_segmentation_head(self):         model = (             MaskFormerFo...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_inference_instance_segmentation_head_resnet_backbone`

Occurrences: 1

Context: ...rtol=TOLERANCE, atol=TOLERANCE         )      def test_inference_instance_segmentation_head_resnet_backbone(self):         model = (             MaskFormerFo...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...ilable()             else None         )      def test_inference_no_head(self):         model = MaskFormerModel.from_pretr...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...="MaskFormer does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_maskformer_instance_segmentation_head_model`

Occurrences: 1

Context: ...g, **inputs, output_hidden_states=False)      def test_maskformer_instance_segmentation_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_maskformer_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_maskformer_model(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...lse {}     )      is_encoder_decoder = False      test_missing_keys = False     zero_init_hidden_state = True     tes...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...el_forward(self):         pass      @slow     def test_model_from_pretrained(self):         for model_name in ["facebook/maskf...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ... not have a get_input_embeddings method")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_model_with_labels`

Occurrences: 1

Context: ...             self.assertIsNotNone(model)      def test_model_with_labels(self):         size = (self.model_tester.min_size...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ...t cached_property  import numpy as np  from tests.test_modeling_common import floats_tensor from transformers import Det...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...t work well with `nn.DataParallel`"     )     def test_multi_gpu_data_parallel_forward(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...t_modeling_common import ModelTesterMixin from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...askFormer does not use token embeddings")     def test_resize_tokens_embeddings(self):         pass      @require_torch_multi_gpu...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...s), self.model_tester.num_hidden_layers)      def test_retain_grad_hidden_states_attentions(self):         # only MaskFormerForInstanceSegmen...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...eys = False     zero_init_hidden_state = True     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `test_with_segmentation_maps_and_loss`

Occurrences: 1

Context: ..._grad():             _ = model(**inputs)      def test_with_segmentation_maps_and_loss(self):         model = (             MaskFormerFo...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import (     Expectations,     require_timm,     ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `tests.test_modeling_common`

Occurrences: 1

Context: ... import cached_property  import numpy as np  from tests.test_modeling_common import floats_tensor from transformers import Det...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `torch`

Occurrences: 44

Context: ...TesterMixin   if is_torch_available():     import torch     import torch.nn.functional as F      from tra...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...is_torch_available():     import torch     import torch.nn.functional as F      from transformers import MaskFormerForI...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `torch_device`

Occurrences: 40

Context: ...orch_multi_gpu,     require_vision,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `transformer_decoder_hidden_states`

Occurrences: 10

Context: ...ates = output.pixel_decoder_hidden_states         transformer_decoder_hidden_states = output.transformer_decoder_hidden_states       ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `transformer_decoder_last_hidden_state`

Occurrences: 3

Context: ...      self.parent.assertEqual(             output.transformer_decoder_last_hidden_state.shape,             (self.batch_size, self.num_que...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ts.test_modeling_common import floats_tensor from transformers import DetrConfig, MaskFormerConfig, SwinConfig, ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.testing_utils import (     Expectations,     require_timm,     ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `unittest`

Occurrences: 8

Context: ... PyTorch MaskFormer model."""  import copy import unittest from functools import cached_property  import num...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `use_auxiliary_loss`

Occurrences: 4

Context: ...  batch_size=2,         is_training=True,         use_auxiliary_loss=False,         num_queries=10,         num_channe...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ...wargs = {"out_indices": [1, 2, 3]}         config.use_pretrained_backbone = True          # Load a timm backbone         # ...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `use_timm_backbone`

Occurrences: 2

Context: ...      config.backbone = "resnet18"         config.use_timm_backbone = True          for model_class in self.all_model...

[View in documentation](test_modeling_maskformer.py_docs.md)

### `zero_init_hidden_state`

Occurrences: 1

Context: ...ecoder = False      test_missing_keys = False     zero_init_hidden_state = True     test_torch_exportable = True      def ...

[View in documentation](test_modeling_maskformer.py_docs.md)

