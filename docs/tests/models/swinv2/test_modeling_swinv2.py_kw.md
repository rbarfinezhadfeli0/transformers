# Keywords: test_modeling_swinv2.py

**File**: `tests/models/swinv2/test_modeling_swinv2.py`
**Keywords extracted**: 144

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoImageProcessor   class Swinv2ModelTester:     def __init__(     ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `BackboneTesterMixin`

Occurrences: 2

Context: ...on_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `Image`

Occurrences: 4

Context: ...el  if is_vision_available():     from PIL import Image      from transformers import AutoImageProcessor ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...tions under the License. """Testing suite for the PyTorch Swinv2 model."""  import collections import inspe...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `Swinv2Backbone`

Occurrences: 7

Context: ...rom torch import nn      from transformers import Swinv2Backbone, Swinv2ForImageClassification, Swinv2ForMaskedIma...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `Swinv2BackboneTest`

Occurrences: 1

Context: ...ate.shape, expected_shape)   @require_torch class Swinv2BackboneTest(unittest.TestCase, BackboneTesterMixin):     all_...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `Swinv2Config`

Occurrences: 4

Context: ... import cached_property  from transformers import Swinv2Config from transformers.testing_utils import require_to...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `Swinv2ModelIntegrationTest`

Occurrences: 1

Context: ...      pass   @require_vision @require_torch class Swinv2ModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `Swinv2ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Swinv2ModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `Swinv2ModelTester`

Occurrences: 3

Context: ...om transformers import AutoImageProcessor   class Swinv2ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ImageProcessor   class Swinv2ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...another +1 for reshaped_hidden_states             added_hidden_states = 1 if model_class.__name__ == "Swinv2Backbone" e...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             Swinv2Model,           ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ..., 0.0026]).to(torch_device)         torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=1e-4,...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...as=True,         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,         drop_path_rate=0.1,         hidden_a...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=32,         patch_size=2, ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...ort inspect import unittest from functools import cached_property  from transformers import Swinv2Config from trans...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `check_hidden_states_output`

Occurrences: 5

Context: ...red, window_size_squared],             )      def check_hidden_states_output(self, inputs_dict, config, model_class, image_siz...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `collections`

Occurrences: 5

Context: ...ng suite for the PyTorch Swinv2 model."""  import collections import inspect import unittest from functools imp...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...             has_text_modality=False,             common_properties=["image_size", "patch_size", "num_channels"],    ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...ter = ConfigTester(             self,             config_class=Swinv2Config,             embed_dim=37,          ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = Swinv2ModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `create_and_check_backbone`

Occurrences: 2

Context: ...h_size, expected_seq_len, expected_dim))      def create_and_check_backbone(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ...e, 1, self.image_size, self.image_size))      def create_and_check_for_image_classification(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `create_and_check_for_masked_image_modeling`

Occurrences: 2

Context: ...rent.assertEqual(len(model.channels), 1)      def create_and_check_for_masked_image_modeling(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ... out_indices=self.out_indices,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `default_image_processor`

Occurrences: 4

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return (             AutoImageProc...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.0,         drop_path_rate=0.1,         hidden_act="gelu",         use_absol...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `embed_dim`

Occurrences: 9

Context: ...    patch_size=2,         num_channels=3,         embed_dim=16,         depths=[1, 2, 1],         num_heads=[...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `encoder_stride`

Occurrences: 5

Context: ...rue,         type_sequence_label_size=10,         encoder_stride=8,         out_features=["stage1", "stage2"],    ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `expected_dim`

Occurrences: 2

Context: ... ** 2) // (4 ** (len(config.depths) - 1))         expected_dim = int(config.embed_dim * 2 ** (len(config.depths)...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `expected_num_attentions`

Occurrences: 4

Context: ...      attentions = outputs.attentions             expected_num_attentions = len(self.model_tester.depths)             self....

[View in documentation](test_modeling_swinv2.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...layers = getattr(             self.model_tester, "expected_num_hidden_layers", len(self.model_tester.depths) + 1         )    ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...   hidden_states = outputs.hidden_states          expected_num_layers = getattr(             self.model_tester, "expect...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `expected_seq_len`

Occurrences: 2

Context: ...l()         result = model(pixel_values)          expected_seq_len = ((config.image_size // config.patch_size) ** 2)...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...ual(outputs.logits.shape, expected_shape)         expected_slice = torch.tensor([-0.3947, -0.4306, 0.0026]).to(tor...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...states         self.parent.assertEqual(len(result.feature_maps), len(config.out_features))         self.parent.a...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...y-patch4-window8-256"         model = Swinv2Model.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `functools`

Occurrences: 1

Context: ...t collections import inspect import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...inv2Config,             embed_dim=37,             has_text_modality=False,             common_properties=["image_size...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...out_prob=0.0,         drop_path_rate=0.1,         hidden_act="gelu",         use_absolute_embeddings=False,   ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...    mlp_ratio=2.0,         qkv_bias=True,         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,   ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...are_for_class(inputs_dict, model_class))          hidden_states = outputs.hidden_states          expected_num_lay...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...").to(             torch_device         )         image_processor = self.default_image_processor          image = I...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `image_size`

Occurrences: 34

Context: ...f,         parent,         batch_size=13,         image_size=32,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...mbeddings=False,         patch_norm=True,         initializer_range=0.02,         layer_norm_eps=1e-5,         is_tra...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `inputs_dict`

Occurrences: 23

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...s      @unittest.skip(reason="Swinv2 does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...Torch Swinv2 model."""  import collections import inspect import unittest from functools import cached_prop...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 2

Context: ..._encoding(self):         # Swinv2 models have an `interpolate_pos_encoding` argument in their forward method,         # allo...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_backbone_commo...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `is_training`

Occurrences: 3

Context: ..._range=0.02,         layer_norm_eps=1e-5,         is_training=True,         scope=None,         use_labels=True...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_backbone_common import BackboneTest...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...hs) - 1))          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, expected_seq_len, expect...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...orm=True,         initializer_range=0.02,         layer_norm_eps=1e-5,         is_training=True,         scope=Non...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `mlp_ratio`

Occurrences: 5

Context: ...m_heads=[2, 2, 4],         window_size=2,         mlp_ratio=2.0,         qkv_bias=True,         hidden_dropou...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `model_class`

Occurrences: 22

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "microsoft/swinv2-tiny-patch4-window8-256"     ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `model_tester`

Occurrences: 30

Context: ...ortable = True      def setUp(self):         self.model_tester = Swinv2ModelTester(self)         self.config_tes...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `num_channels`

Occurrences: 11

Context: ...     image_size=32,         patch_size=2,         num_channels=3,         embed_dim=16,         depths=[1, 2, 1]...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `num_heads`

Occurrences: 7

Context: ...  embed_dim=16,         depths=[1, 2, 1],         num_heads=[2, 2, 4],         window_size=2,         mlp_rat...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...lf, config, pixel_values, labels):         config.num_labels = self.type_sequence_label_size         model = S...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...patch_size, config.patch_size)         )          num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `out_features`

Occurrences: 9

Context: ..._label_size=10,         encoder_stride=8,         out_features=["stage1", "stage2"],         out_indices=[1, 2],...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ...       out_features=["stage1", "stage2"],         out_indices=[1, 2],     ):         self.parent = parent      ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `out_len`

Occurrences: 2

Context: ..., window_size_squared],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `output_hidden_states`

Occurrences: 10

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `padded_height`

Occurrences: 3

Context: ...patch_size, config.patch_size)         )          padded_height = image_size[0] + patch_size[0] - (image_size[0] ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `padded_width`

Occurrences: 3

Context: ...size[0] - (image_size[0] % patch_size[0])         padded_width = image_size[1] + patch_size[1] - (image_size[1] ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `patch_norm`

Occurrences: 4

Context: ...",         use_absolute_embeddings=False,         patch_norm=True,         initializer_range=0.02,         lay...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `patch_size`

Occurrences: 24

Context: ...    batch_size=13,         image_size=32,         patch_size=2,         num_channels=3,         embed_dim=16, ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `path_norm`

Occurrences: 1

Context: ...eddings=self.use_absolute_embeddings,             path_norm=self.patch_norm,             layer_norm_eps=self....

[View in documentation](test_modeling_swinv2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"image-feature-extraction": Swinv2Mo...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `pixel_values`

Occurrences: 20

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ...s         self.out_indices = out_indices      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ...ch_size, self.type_sequence_label_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `qkv_bias`

Occurrences: 5

Context: ...    window_size=2,         mlp_ratio=2.0,         qkv_bias=True,         hidden_dropout_prob=0.0,         at...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...inv2Config from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `reshaped_hidden_states`

Occurrences: 8

Context: ... model_class))              # also another +1 for reshaped_hidden_states             added_hidden_states = 1 if model_clas...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...")         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...ted_num_layers)          # Swinv2 has a different seq_length         patch_size = (             config.patch_s...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = Swinv2ModelTes...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_backbone`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_backbone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configura...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_config`

Occurrences: 1

Context: ..."patch_size", "num_channels"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ackbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...es not support feedforward chunking yet")     def test_feed_forward_chunking(self):         pass   @require_vision @require_to...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...asked_image_modeling(*config_and_inputs)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_for_masked_image_modeling`

Occurrences: 1

Context: ...el_class, (padded_height, padded_width))      def test_for_masked_image_modeling(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...f.model_tester.embed_dim],             )      def test_hidden_states_output(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_hidden_states_output_with_padding`

Occurrences: 1

Context: ...s_dict, config, model_class, image_size)      def test_hidden_states_output_with_padding(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_inference_fp16`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_fp16(self):         model = Swinv2ForImageClassificati...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ...           else None         )      @slow     def test_inference_image_classification_head(self):         model = Swinv2ForImageClassificati...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_interpolate_pos_encoding(self):         # Swinv2 models have an `interpola...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ason="Swinv2 does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "microsoft/swinv2-tin...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...misaligned address` with PyTorch 2.0.0.")     def test_multi_gpu_data_parallel_forward(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ransformers import Swinv2Config from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `tests_samples`

Occurrences: 3

Context: ...sor          image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         inputs = image_pr...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `torch`

Occurrences: 17

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers import Swinv2Config from transformers.testing_uti...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...perty  from transformers import Swinv2Config from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `type_sequence_label_size`

Occurrences: 6

Context: ...     scope=None,         use_labels=True,         type_sequence_label_size=10,         encoder_stride=8,         out_feature...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...del."""  import collections import inspect import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 5

Context: ...path_rate=0.1,         hidden_act="gelu",         use_absolute_embeddings=False,         patch_norm=True,         initializ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...    is_training=True,         scope=None,         use_labels=True,         type_sequence_label_size=10,       ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `window_size`

Occurrences: 6

Context: ...s=[1, 2, 1],         num_heads=[2, 2, 4],         window_size=2,         mlp_ratio=2.0,         qkv_bias=True, ...

[View in documentation](test_modeling_swinv2.py_docs.md)

### `window_size_squared`

Occurrences: 5

Context: ...      config.output_attentions = True             window_size_squared = config.window_size**2             model = model...

[View in documentation](test_modeling_swinv2.py_docs.md)

