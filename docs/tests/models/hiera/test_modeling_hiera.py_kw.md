# Keywords: test_modeling_hiera.py

**File**: `tests/models/hiera/test_modeling_hiera.py`
**Keywords extracted**: 174

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import AutoImageProcessor   class HieraModelTester:     def __init__(      ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `BackboneTesterMixin`

Occurrences: 2

Context: ...available, )  from ...test_backbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_hiera.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_hiera.py_docs.md)

### `HieraBackbone`

Occurrences: 7

Context: ...rom torch import nn      from transformers import HieraBackbone, HieraForImageClassification, HieraForPreTraining...

[View in documentation](test_modeling_hiera.py_docs.md)

### `HieraBackboneTest`

Occurrences: 1

Context: ...ce), rtol=1e-4, atol=1e-4)   @require_torch class HieraBackboneTest(unittest.TestCase, BackboneTesterMixin):     all_...

[View in documentation](test_modeling_hiera.py_docs.md)

### `HieraConfig`

Occurrences: 4

Context: ... import cached_property  from transformers import HieraConfig from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `HieraForImageClassification`

Occurrences: 6

Context: ...t nn      from transformers import HieraBackbone, HieraForImageClassification, HieraForPreTraining, HieraModel  if is_vision_av...

[View in documentation](test_modeling_hiera.py_docs.md)

### `HieraForPreTraining`

Occurrences: 8

Context: ...mport HieraBackbone, HieraForImageClassification, HieraForPreTraining, HieraModel  if is_vision_available():     from P...

[View in documentation](test_modeling_hiera.py_docs.md)

### `HieraModel`

Occurrences: 6

Context: ...HieraForImageClassification, HieraForPreTraining, HieraModel  if is_vision_available():     from PIL import Im...

[View in documentation](test_modeling_hiera.py_docs.md)

### `HieraModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class HieraModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `HieraModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class HieraModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_hiera.py_docs.md)

### `HieraModelTester`

Occurrences: 3

Context: ...om transformers import AutoImageProcessor   class HieraModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `HieraPatchEmbeddings`

Occurrences: 1

Context: ...verriding as Hiera `get_input_embeddings` returns HieraPatchEmbeddings     def test_model_get_set_embeddings(self):     ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_hiera.py_docs.md)

### `Image`

Occurrences: 2

Context: ...el  if is_vision_available():     from PIL import Image      from transformers import AutoImageProcessor ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_hiera.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_hiera.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Hiera model."""  import math import unittest from...

[View in documentation](test_modeling_hiera.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...oImageProcessor   class HieraModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_hiera.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...another +1 for reshaped_hidden_states             added_hidden_states = 1 if model_class.__name__ == "HieraBackbone" el...

[View in documentation](test_modeling_hiera.py_docs.md)

### `additional_kwargs`

Occurrences: 15

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (         (             HieraModel,            ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...        ).to(torch_device)          torch.testing.assert_close(inputs.pixel_values[0, :3, :3, :3], expected_pixe...

[View in documentation](test_modeling_hiera.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ... Hiera does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=[64, 64],         mlp_rati...

[View in documentation](test_modeling_hiera.py_docs.md)

### `bool_masked_pos`

Occurrences: 1

Context: ...   # Overriding since HieraForPreTraining outputs bool_masked_pos which has to be converted to float in the msg    ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...import math import unittest from functools import cached_property  from transformers import HieraConfig from transf...

[View in documentation](test_modeling_hiera.py_docs.md)

### `check_config_arguments_init`

Occurrences: 1

Context: ..._init_without_params()         self.config_tester.check_config_arguments_init()      def test_batching_equivalence(self, atol=3...

[View in documentation](test_modeling_hiera.py_docs.md)

### `check_config_can_be_init_without_params`

Occurrences: 1

Context: ...nfig_with_num_labels()         self.config_tester.check_config_can_be_init_without_params()         self.config_tester.check_config_argumen...

[View in documentation](test_modeling_hiera.py_docs.md)

### `check_equivalence`

Occurrences: 8

Context: ...  t[t != t] = 0             return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_hiera.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class, image_size):   ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=HieraConfig, has_text_modality=False)      def te...

[View in documentation](test_modeling_hiera.py_docs.md)

### `config_tester`

Occurrences: 7

Context: ...odel_tester = HieraModelTester(self)         self.config_tester = ConfigTester(self, config_class=HieraConfig, ha...

[View in documentation](test_modeling_hiera.py_docs.md)

### `create_and_check_backbone`

Occurrences: 2

Context: ...h_size, expected_seq_len, expected_dim))      def create_and_check_backbone(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_hiera.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ...h_size, num_patches**2, pred_stride**2))      def create_and_check_for_image_classification(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_hiera.py_docs.md)

### `create_and_check_for_pretraining`

Occurrences: 2

Context: ...rent.assertEqual(len(model.channels), 1)      def create_and_check_for_pretraining(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_hiera.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_hiera.py_docs.md)

### `create_and_test_config_from_and_save_pretrained`

Occurrences: 1

Context: ..._config_to_json_file()         self.config_tester.create_and_test_config_from_and_save_pretrained()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_hiera.py_docs.md)

### `create_and_test_config_to_json_file`

Occurrences: 1

Context: ...onfig_to_json_string()         self.config_tester.create_and_test_config_to_json_file()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_hiera.py_docs.md)

### `create_and_test_config_to_json_string`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.create_and_test_config_to_json_string()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_hiera.py_docs.md)

### `create_and_test_config_with_num_labels`

Occurrences: 1

Context: ..._and_save_pretrained()         self.config_tester.create_and_test_config_with_num_labels()         self.config_tester.check_config_can_be_...

[View in documentation](test_modeling_hiera.py_docs.md)

### `crop_size`

Occurrences: 1

Context: .../hiera-tiny-224-hf", size={"shortest_edge": 448}, crop_size={"height": 448, "width": 448}         )         i...

[View in documentation](test_modeling_hiera.py_docs.md)

### `decoder_depth`

Occurrences: 5

Context: ...ct="gelu",         decoder_hidden_size=2,         decoder_depth=1,         decoder_num_heads=1,         initializ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `decoder_hidden_size`

Occurrences: 5

Context: ...  embed_dim=8,         hidden_act="gelu",         decoder_hidden_size=2,         decoder_depth=1,         decoder_num_h...

[View in documentation](test_modeling_hiera.py_docs.md)

### `decoder_num_heads`

Occurrences: 5

Context: ...r_hidden_size=2,         decoder_depth=1,         decoder_num_heads=1,         initializer_range=0.02,         scope=...

[View in documentation](test_modeling_hiera.py_docs.md)

### `default_image_processor`

Occurrences: 3

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return AutoImageProcessor.from_pre...

[View in documentation](test_modeling_hiera.py_docs.md)

### `dict_inputs`

Occurrences: 16

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_hiera.py_docs.md)

### `dict_iterable_value`

Occurrences: 4

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `dict_object`

Occurrences: 7

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_hiera.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_hiera.py_docs.md)

### `embed_dim`

Occurrences: 8

Context: ...s_training=True,         use_labels=True,         embed_dim=8,         hidden_act="gelu",         decoder_hid...

[View in documentation](test_modeling_hiera.py_docs.md)

### `embed_dim_multiplier`

Occurrences: 6

Context: ...e=[8, 8],         num_heads=[1, 1, 1, 1],         embed_dim_multiplier=2.0,         is_training=True,         use_labels...

[View in documentation](test_modeling_hiera.py_docs.md)

### `expected_dim`

Occurrences: 2

Context: ....query_stride) ** (config.num_query_pool)         expected_dim = int(config.embed_dim * config.embed_dim_multipl...

[View in documentation](test_modeling_hiera.py_docs.md)

### `expected_num_attentions`

Occurrences: 4

Context: ...      attentions = outputs.attentions             expected_num_attentions = len(self.model_tester.depths)             self....

[View in documentation](test_modeling_hiera.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", len(self.model_tester.depths) + 1             )...

[View in documentation](test_modeling_hiera.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...idden_states = outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_hiera.py_docs.md)

### `expected_pixel_values`

Occurrences: 2

Context: ...e, return_tensors="pt").to(torch_device)          expected_pixel_values = torch.tensor(             [                 [[0...

[View in documentation](test_modeling_hiera.py_docs.md)

### `expected_seq_len`

Occurrences: 2

Context: ...ip(self.image_size, config.patch_stride)]         expected_seq_len = math.prod(tokens_spatial_shape) // math.prod(co...

[View in documentation](test_modeling_hiera.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_hiera.py_docs.md)

### `expected_slice`

Occurrences: 6

Context: ...al(outputs.logits.shape, expected_shape)          expected_slice = torch.tensor([[0.8028, 0.2409, -0.2254, -0.3712...

[View in documentation](test_modeling_hiera.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...states         self.parent.assertEqual(len(result.feature_maps), len(config.out_features))         num_patches =...

[View in documentation](test_modeling_hiera.py_docs.md)

### `floats_tensor`

Occurrences: 4

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_hiera.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...era-tiny-224-hf"]:             model = HieraModel.from_pretrained(model_name)             self.assertIsNotNone(mode...

[View in documentation](test_modeling_hiera.py_docs.md)

### `functools`

Occurrences: 1

Context: ...Hiera model."""  import math import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...atol=atol, rtol=rtol)      # Overriding as Hiera `get_input_embeddings` returns HieraPatchEmbeddings     def test_model_...

[View in documentation](test_modeling_hiera.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_hiera.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...t_inputs, additional_kwargs)              if self.has_attentions:                 # Removing "output_hidden_states...

[View in documentation](test_modeling_hiera.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...er = ConfigTester(self, config_class=HieraConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_hiera.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...    use_labels=True,         embed_dim=8,         hidden_act="gelu",         decoder_hidden_size=2,         de...

[View in documentation](test_modeling_hiera.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_hiera.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_hiera.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...iera-tiny-224-in1k-hf").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_hiera.py_docs.md)

### `image_size`

Occurrences: 23

Context: ...f,         parent,         batch_size=13,         image_size=[64, 64],         mlp_ratio=1.0,         num_chan...

[View in documentation](test_modeling_hiera.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...der_depth=1,         decoder_num_heads=1,         initializer_range=0.02,         scope=None,         type_sequence_l...

[View in documentation](test_modeling_hiera.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...of test_modeling_common.py, as Hiera does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_hiera.py_docs.md)

### `inputs_dict`

Occurrences: 33

Context: ...    labels,         ) = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_hiera.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...eling_common.py, as Hiera does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 1

Context: ...grad():             outputs = model(pixel_values, interpolate_pos_encoding=True)          # verify the logits         expect...

[View in documentation](test_modeling_hiera.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...ch_device, ) from transformers.utils import (     is_torch_available,     is_vision_available, )  from ...test_backbon...

[View in documentation](test_modeling_hiera.py_docs.md)

### `is_training`

Occurrences: 3

Context: ... 1, 1],         embed_dim_multiplier=2.0,         is_training=True,         use_labels=True,         embed_dim=...

[View in documentation](test_modeling_hiera.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ormers.utils import (     is_torch_available,     is_vision_available, )  from ...test_backbone_common import BackboneT...

[View in documentation](test_modeling_hiera.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...hs) - 1))          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, expected_seq_len, expect...

[View in documentation](test_modeling_hiera.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...    # make random mask reproducible         torch.manual_seed(2)          model = HieraForPreTraining.from_pret...

[View in documentation](test_modeling_hiera.py_docs.md)

### `mask_ratio`

Occurrences: 2

Context: ...      num_windows = int(num_windows * (1 - config.mask_ratio))                 seq_len = int(num_windows * mas...

[View in documentation](test_modeling_hiera.py_docs.md)

### `mask_spatial_shape`

Occurrences: 2

Context: ...ch_device)          config = model.config         mask_spatial_shape = [             i // s // ms for i, s, ms in zip(...

[View in documentation](test_modeling_hiera.py_docs.md)

### `mask_unit_area`

Occurrences: 8

Context: ...ig.image_size, config.patch_stride)])             mask_unit_area = math.prod(config.masked_unit_size)             ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `mask_unit_size`

Occurrences: 2

Context: ...ng as attention shape depends on patch_stride and mask_unit_size     def test_attention_outputs(self):         con...

[View in documentation](test_modeling_hiera.py_docs.md)

### `masked_unit_size`

Occurrences: 9

Context: ...ize=[7, 7],         patch_padding=[3, 3],         masked_unit_size=[8, 8],         num_heads=[1, 1, 1, 1],         e...

[View in documentation](test_modeling_hiera.py_docs.md)

### `math`

Occurrences: 7

Context: ...ing suite for the PyTorch Hiera model."""  import math import unittest from functools import cached_prop...

[View in documentation](test_modeling_hiera.py_docs.md)

### `mlp_ratio`

Occurrences: 5

Context: ...tch_size=13,         image_size=[64, 64],         mlp_ratio=1.0,         num_channels=3,         depths=[1, 1...

[View in documentation](test_modeling_hiera.py_docs.md)

### `model_class`

Occurrences: 37

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_hiera.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...def test_model_from_pretrained(self):         for model_name in ["facebook/hiera-tiny-224-hf"]:             mo...

[View in documentation](test_modeling_hiera.py_docs.md)

### `model_tester`

Occurrences: 23

Context: ...ortable = True      def setUp(self):         self.model_tester = HieraModelTester(self)         self.config_test...

[View in documentation](test_modeling_hiera.py_docs.md)

### `no_grad`

Occurrences: 8

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_hiera.py_docs.md)

### `num_channels`

Occurrences: 11

Context: ...age_size=[64, 64],         mlp_ratio=1.0,         num_channels=3,         depths=[1, 1, 1, 1],         patch_str...

[View in documentation](test_modeling_hiera.py_docs.md)

### `num_heads`

Occurrences: 7

Context: ...=[3, 3],         masked_unit_size=[8, 8],         num_heads=[1, 1, 1, 1],         embed_dim_multiplier=2.0,  ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...lf, config, pixel_values, labels):         config.num_labels = self.type_sequence_label_size         model = H...

[View in documentation](test_modeling_hiera.py_docs.md)

### `num_patches`

Occurrences: 13

Context: ....feature_maps), len(config.out_features))         num_patches = config.image_size[0] // config.patch_stride[0] ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `num_query_pool`

Occurrences: 2

Context: ...ape) // math.prod(config.query_stride) ** (config.num_query_pool)         expected_dim = int(config.embed_dim * co...

[View in documentation](test_modeling_hiera.py_docs.md)

### `num_windows`

Occurrences: 14

Context: ... = math.prod(config.masked_unit_size)             num_windows = seq_len // mask_unit_area             if model_...

[View in documentation](test_modeling_hiera.py_docs.md)

### `out_features`

Occurrences: 4

Context: ....assertEqual(len(result.feature_maps), len(config.out_features))         num_patches = config.image_size[0] // c...

[View in documentation](test_modeling_hiera.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...eq_len // num_windows],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_hiera.py_docs.md)

### `output_hidden_states`

Occurrences: 10

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `patch_padding`

Occurrences: 5

Context: ...stride=[4, 4],         patch_size=[7, 7],         patch_padding=[3, 3],         masked_unit_size=[8, 8],         ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...1, 1, 1, 1],         patch_stride=[4, 4],         patch_size=[7, 7],         patch_padding=[3, 3],         mas...

[View in documentation](test_modeling_hiera.py_docs.md)

### `patch_stride`

Occurrences: 13

Context: ..._channels=3,         depths=[1, 1, 1, 1],         patch_stride=[4, 4],         patch_size=[7, 7],         patch_...

[View in documentation](test_modeling_hiera.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"image-feature-extraction": HieraMod...

[View in documentation](test_modeling_hiera.py_docs.md)

### `pixel_values`

Occurrences: 22

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_hiera.py_docs.md)

### `pred_stride`

Occurrences: 4

Context: ...al()         result = model(pixel_values)         pred_stride = config.patch_stride[-1] * (config.query_stride[...

[View in documentation](test_modeling_hiera.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ...ce_label_size = type_sequence_label_size      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_hiera.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ...ch_size, self.type_sequence_label_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_hiera.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_hiera.py_docs.md)

### `query_stride`

Occurrences: 2

Context: ...th.prod(tokens_spatial_shape) // math.prod(config.query_stride) ** (config.num_query_pool)         expected_dim ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `recursive_check`

Occurrences: 4

Context: ...dditional_kwargs).to_tuple()                  def recursive_check(tuple_object, dict_object):                     i...

[View in documentation](test_modeling_hiera.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...nfig from transformers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_hiera.py_docs.md)

### `reshaped_hidden_states`

Occurrences: 9

Context: ... model_class))              # also another +1 for reshaped_hidden_states             added_hidden_states = 1 if model_clas...

[View in documentation](test_modeling_hiera.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_hiera.py_docs.md)

### `return_labels`

Occurrences: 8

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             dict_inputs = self._prepare_for...

[View in documentation](test_modeling_hiera.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          expected_pixel_va...

[View in documentation](test_modeling_hiera.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_hiera.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...      config.output_attentions = True             seq_len = math.prod([i // s for i, s in zip(config.image_...

[View in documentation](test_modeling_hiera.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (         (    ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = HieraModelTest...

[View in documentation](test_modeling_hiera.py_docs.md)

### `set_nan_tensor_to_zero`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def set_nan_tensor_to_zero(t):             t[t != t] = 0             return ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...             "facebook/hiera-tiny-224-hf", size={"shortest_edge": 448}, crop_size={"height": 448, "width": 448}  ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...epends on patch_stride and mask_unit_size     def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_backbone`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_backbone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ...ch_available,     is_vision_available, )  from ...test_backbone_common import BackboneTesterMixin from ...test_configura...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...fig_tester.check_config_arguments_init()      def test_batching_equivalence(self, atol=3e-4, rtol=3e-4):         super().test...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ss=HieraConfig, has_text_modality=False)      def test_config(self):         self.config_tester.create_and_test...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ackbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...ormer does not use feedforward chunking")     def test_feed_forward_chunking(self):         pass      @unittest.skip(reason="H...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...heck_for_pretraining(*config_and_inputs)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_for_pretraining`

Occurrences: 1

Context: ...e_and_check_backbone(*config_and_inputs)      def test_for_pretraining(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...epends on patch_stride and mask_unit_size     def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_inference_for_pretraining`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_for_pretraining(self):         # make random mask reproducible   ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_image_classification_head(self):         model = HieraForImageClassificatio...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ...], expected_slice, rtol=1e-4, atol=1e-4)      def test_inference_interpolate_pos_encoding(self):         model = HieraModel.from_pretrained...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...eason="Hiera does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_common_at...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_model_common_attributes`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_common_attributes(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         for model_name in ["facebook/hiera...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ..._embeddings` returns HieraPatchEmbeddings     def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...h has to be converted to float in the msg     def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_hiera.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_hiera.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...transformers import HieraConfig from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_hiera.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ct_inputs, return_dict=True, **additional_kwargs).to_tuple()                  def recursive_check(tuple_obje...

[View in documentation](test_modeling_hiera.py_docs.md)

### `tokens_spatial_shape`

Occurrences: 2

Context: ...l()         result = model(pixel_values)          tokens_spatial_shape = [i // s for i, s in zip(self.image_size, config...

[View in documentation](test_modeling_hiera.py_docs.md)

### `torch`

Occurrences: 30

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_hiera.py_docs.md)

### `torch_device`

Occurrences: 24

Context: ... require_torch,     require_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_...

[View in documentation](test_modeling_hiera.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers import HieraConfig from transformers.testing_util...

[View in documentation](test_modeling_hiera.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...operty  from transformers import HieraConfig from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_available,     is_vision_av...

[View in documentation](test_modeling_hiera.py_docs.md)

### `tuple_inputs`

Occurrences: 16

Context: ...   return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_hiera.py_docs.md)

### `tuple_iterable_value`

Occurrences: 4

Context: ...ject, (list, tuple)):                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_hiera.py_docs.md)

### `tuple_object`

Occurrences: 10

Context: ...).to_tuple()                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_hiera.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_hiera.py_docs.md)

### `type_sequence_label_size`

Occurrences: 7

Context: ...itializer_range=0.02,         scope=None,         type_sequence_label_size=10,     ):         self.parent = parent         s...

[View in documentation](test_modeling_hiera.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...r the PyTorch Hiera model."""  import math import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_hiera.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...multiplier=2.0,         is_training=True,         use_labels=True,         embed_dim=8,         hidden_act="ge...

[View in documentation](test_modeling_hiera.py_docs.md)

