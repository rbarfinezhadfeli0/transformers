# Keywords: test_modeling_maskformer_swin.py

**File**: `tests/models/maskformer/test_modeling_maskformer_swin.py`
**Keywords extracted**: 140

---

## Keyword Index

### `BackboneTesterMixin`

Occurrences: 2

Context: ...ch_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `DataParallel`

Occurrences: 1

Context: ...` which doesn't work well with"             " `nn.DataParallel`"         )     )     def test_multi_gpu_data_par...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...der the License. """Testing suite for the PyTorch MaskFormer Swin model."""  import collections import unittes...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwin`

Occurrences: 3

Context: ...stance(x, nn.Linear))      @unittest.skip(reason="MaskFormerSwin is only used as backbone and doesn't support outp...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinBackbone`

Occurrences: 5

Context: ...rom torch import nn      from transformers import MaskFormerSwinBackbone     from transformers.models.maskformer import Ma...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinBackboneTest`

Occurrences: 1

Context: ...put_hidden_states": True})   @require_torch class MaskFormerSwinBackboneTest(unittest.TestCase, BackboneTesterMixin):     all_...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinConfig`

Occurrences: 4

Context: ...ections import unittest  from transformers import MaskFormerSwinConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinModel`

Occurrences: 5

Context: ...ne     from transformers.models.maskformer import MaskFormerSwinModel   class MaskFormerSwinModelTester:     def __init...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MaskFormerSwinModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `MaskFormerSwinModelTester`

Occurrences: 3

Context: ...els.maskformer import MaskFormerSwinModel   class MaskFormerSwinModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch MaskFormer Swin model."""  import collections imp...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...l(model.channels, [16, 32, 64])          # verify ValueError         with self.parent.assertRaises(ValueError)...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...nModel   class MaskFormerSwinModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             MaskFormerSwinModel,   ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...as=True,         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,         drop_path_rate=0.1,         hidden_a...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `backbone_class`

Occurrences: 2

Context: ...inputs_dict["pixel_values"].shape[0]          for backbone_class in self.all_model_classes:             backbone =...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=32,         patch_size=2, ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `check_equivalence`

Occurrences: 5

Context: ...  t[t != t] = 0             return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `check_hidden_states_output`

Occurrences: 5

Context: ...st_attention_outputs(self):         pass      def check_hidden_states_output(self, inputs_dict, config, model_class, image_siz...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `collections`

Occurrences: 5

Context: ...for the PyTorch MaskFormer Swin model."""  import collections import unittest  from transformers import MaskFor...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...lity=False,             embed_dim=37,             common_properties=["image_size", "patch_size", "num_channels"],    ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...ter = ConfigTester(             self,             config_class=MaskFormerSwinConfig,             has_text_modali...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...er = MaskFormerSwinModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `create_and_check_backbone`

Occurrences: 2

Context: ...h_size, expected_seq_len, expected_dim))      def create_and_check_backbone(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ... out_indices=self.out_indices,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `dict_inputs`

Occurrences: 10

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `dict_iterable_value`

Occurrences: 4

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `dict_object`

Occurrences: 7

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.0,         drop_path_rate=0.1,         hidden_act="gelu",         use_absol...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `embed_dim`

Occurrences: 8

Context: ...    patch_size=2,         num_channels=3,         embed_dim=16,         depths=[1, 2, 1],         num_heads=[...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `encoder_stride`

Occurrences: 5

Context: ...rue,         type_sequence_label_size=10,         encoder_stride=8,         out_features=["stage1", "stage2", "sta...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `expected_dim`

Occurrences: 2

Context: ... ** 2) // (4 ** (len(config.depths) - 1))         expected_dim = int(config.embed_dim * 2 ** (len(config.depths)...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...layers = getattr(             self.model_tester, "expected_num_hidden_layers", len(self.model_tester.depths) + 1         )    ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...   hidden_states = outputs.hidden_states          expected_num_layers = getattr(             self.model_tester, "expect...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `expected_seq_len`

Occurrences: 2

Context: ...l()         result = model(pixel_values)          expected_seq_len = ((config.image_size // config.patch_size) ** 2)...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `feature_map`

Occurrences: 2

Context: ..._maps) == len(backbone.channels))             for feature_map, n_channels in zip(outputs.feature_maps, backbone...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `feature_maps`

Occurrences: 5

Context: ...e maps         self.parent.assertEqual(len(result.feature_maps), len(config.out_features))         self.parent.a...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `h_batch_size`

Occurrences: 2

Context: ...(height * width), n_channels)                     h_batch_size, _, h_n_channels = hidden_state.shape            ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `h_n_channels`

Occurrences: 2

Context: ... n_channels)                     h_batch_size, _, h_n_channels = hidden_state.shape                     self.ass...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...# Test output_attentions=True             if self.has_attentions:                 outputs = backbone(**inputs_dict...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...   config_class=MaskFormerSwinConfig,             has_text_modality=False,             embed_dim=37,             comm...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...out_prob=0.0,         drop_path_rate=0.1,         hidden_act="gelu",         use_absolute_embeddings=False,   ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...    mlp_ratio=2.0,         qkv_bias=True,         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,   ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `hidden_state`

Occurrences: 2

Context: ...ates[1:], backbone.channels):                 for hidden_state in hidden_states:                     # Hidden st...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `hidden_states`

Occurrences: 10

Context: ...are_for_class(inputs_dict, model_class))          hidden_states = outputs.hidden_states          expected_num_lay...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `hidden_states_spatial_dimensions`

Occurrences: 1

Context: ...son=(             "`MaskFormerSwinModel` outputs `hidden_states_spatial_dimensions` which doesn't work well with"             " `nn....

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `image_size`

Occurrences: 28

Context: ...f,         parent,         batch_size=13,         image_size=32,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...mbeddings=False,         patch_norm=True,         initializer_range=0.02,         layer_norm_eps=1e-5,         is_tra...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `inputs_dict`

Occurrences: 28

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...ts)      @unittest.skip(reason="Swin does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ..._gpu, torch_device from transformers.utils import is_torch_available  from ...test_backbone_common import BackboneTest...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `is_training`

Occurrences: 3

Context: ..._range=0.02,         layer_norm_eps=1e-5,         is_training=True,         scope=None,         use_labels=True...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...hs) - 1))          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, expected_seq_len, expect...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...orm=True,         initializer_range=0.02,         layer_norm_eps=1e-5,         is_training=True,         scope=Non...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `mlp_ratio`

Occurrences: 5

Context: ...m_heads=[2, 2, 4],         window_size=2,         mlp_ratio=2.0,         qkv_bias=True,         hidden_dropou...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `model_class`

Occurrences: 21

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `model_tester`

Occurrences: 22

Context: ...ortable = True      def setUp(self):         self.model_tester = MaskFormerSwinModelTester(self)         self.co...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `n_channels`

Occurrences: 5

Context: ...(backbone.channels))             for feature_map, n_channels in zip(outputs.feature_maps, backbone.channels): ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ..._device)         model.eval()          with torch.no_grad():             outputs = model(**self._prepare_fo...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...     image_size=32,         patch_size=2,         num_channels=3,         embed_dim=16,         depths=[1, 2, 1]...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...  embed_dim=16,         depths=[1, 2, 1],         num_heads=[2, 2, 4],         window_size=2,         mlp_rat...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...patch_size, config.patch_size)         )          num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `out_features`

Occurrences: 8

Context: ..._label_size=10,         encoder_stride=8,         out_features=["stage1", "stage2", "stage3"],         out_indic...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ..._features=["stage1", "stage2", "stage3"],         out_indices=[1, 2, 3],     ):         self.parent = parent   ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `output_attentions`

Occurrences: 3

Context: ...Swin is only used as backbone and doesn't support output_attentions")     def test_attention_outputs(self):         p...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `output_hidden_states`

Occurrences: 12

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             self.check_hidden_states_out...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `padded_height`

Occurrences: 3

Context: ...patch_size, config.patch_size)         )          padded_height = image_size[0] + patch_size[0] - (image_size[0] ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `padded_width`

Occurrences: 3

Context: ...size[0] - (image_size[0] % patch_size[0])         padded_width = image_size[1] + patch_size[1] - (image_size[1] ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `patch_norm`

Occurrences: 4

Context: ...",         use_absolute_embeddings=False,         patch_norm=True,         initializer_range=0.02,         lay...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `patch_size`

Occurrences: 24

Context: ...    batch_size=13,         image_size=32,         patch_size=2,         num_channels=3,         embed_dim=16, ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `path_norm`

Occurrences: 1

Context: ...eddings=self.use_absolute_embeddings,             path_norm=self.patch_norm,             layer_norm_eps=self....

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = {"feature-extraction": MaskFormerSwinModel} if ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...s         self.out_indices = out_indices      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ... = MaskFormerSwinBackbone(config=config)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `qkv_bias`

Occurrences: 5

Context: ...    window_size=2,         mlp_ratio=2.0,         qkv_bias=True,         hidden_dropout_prob=0.0,         at...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `recursive_check`

Occurrences: 4

Context: ...dditional_kwargs).to_tuple()                  def recursive_check(tuple_object, dict_object):                     i...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...SwinConfig from transformers.testing_utils import require_torch, require_torch_multi_gpu, torch_device from trans...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torch_multi_gpu, torch_device from transformers.utils import is_t...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...             tuple_output = model(**tuple_inputs, return_dict=False, **additional_kwargs)                 dict_...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             dict_inputs = self._prepare_for...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...ected_num_layers)          # Swin has a different seq_length         patch_size = (             config.patch_s...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = MaskFormerSwin...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `set_nan_tensor_to_zero`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def set_nan_tensor_to_zero(t):             t[t != t] = 0             return ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ...sertTrue(len(outputs.hidden_states), len(backbone.stage_names))             # We skip the stem layer           ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...e and doesn't support output_attentions")     def test_attention_outputs(self):         pass      def check_hidden_states_...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_backbone`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_backbone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ...sformers.utils import is_torch_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configura...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_backbone_outputs`

Occurrences: 1

Context: ...les of tensors instead of a single tensor     def test_backbone_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ata_parallel_forward(self):         pass      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ackbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...n does not support feedforward chunking")     def test_feed_forward_chunking(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_gradient_checkpointing_backward_compatibility`

Occurrences: 1

Context: ...skFormerSwin is replaced by native Swin")     def test_gradient_checkpointing_backward_compatibility(self):         pass      def test_model_outputs_e...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ... self.model_tester.embed_dim],         )      def test_hidden_states_output(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_hidden_states_output_with_padding`

Occurrences: 1

Context: ...s_dict, config, model_class, image_size)      def test_hidden_states_output_with_padding(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...reason="Swin does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...win doesn't have pretrained checkpoints")     def test_model_from_pretrained(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...eed_forward_chunking(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...ckward_compatibility(self):         pass      def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...     " `nn.DataParallel`"         )     )     def test_multi_gpu_data_parallel_forward(self):         pass      def test_config(self):  ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...erSwinModel} if is_torch_available() else {}      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...) else {}      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ers import MaskFormerSwinConfig from transformers.testing_utils import require_torch, require_torch_multi_gpu, to...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ct_inputs, return_dict=True, **additional_kwargs).to_tuple()                  def recursive_check(tuple_obje...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `torch`

Occurrences: 11

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `torch_device`

Occurrences: 6

Context: ...ls import require_torch, require_torch_multi_gpu, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...del."""  import collections import unittest  from transformers import MaskFormerSwinConfig from transformers.tes...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `transformers.models.maskformer`

Occurrences: 1

Context: ...ansformers import MaskFormerSwinBackbone     from transformers.models.maskformer import MaskFormerSwinModel   class MaskFormerSwin...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rom transformers import MaskFormerSwinConfig from transformers.testing_utils import require_torch, require_torch_multi_gpu, to...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...torch, require_torch_multi_gpu, torch_device from transformers.utils import is_torch_available  from ...test_backbone_...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `tuple_inputs`

Occurrences: 10

Context: ...   return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `tuple_iterable_value`

Occurrences: 4

Context: ...ject, (list, tuple)):                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `tuple_object`

Occurrences: 10

Context: ...).to_tuple()                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...     scope=None,         use_labels=True,         type_sequence_label_size=10,         encoder_stride=8,         out_feature...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...kFormer Swin model."""  import collections import unittest  from transformers import MaskFormerSwinConfig fr...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 5

Context: ...path_rate=0.1,         hidden_act="gelu",         use_absolute_embeddings=False,         patch_norm=True,         initializ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...    is_training=True,         scope=None,         use_labels=True,         type_sequence_label_size=10,       ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

### `window_size`

Occurrences: 5

Context: ...s=[1, 2, 1],         num_heads=[2, 2, 4],         window_size=2,         mlp_ratio=2.0,         qkv_bias=True, ...

[View in documentation](test_modeling_maskformer_swin.py_docs.md)

