# Keywords: test_modeling_donut_swin.py

**File**: `tests/models/donut/test_modeling_donut_swin.py`
**Keywords extracted**: 110

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `DonutSwin`

Occurrences: 2

Context: ...n(*config_and_inputs)      @unittest.skip(reason="DonutSwin does not use inputs_embeds")     def test_inputs_...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `DonutSwinConfig`

Occurrences: 3

Context: ...ections import unittest  from transformers import DonutSwinConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `DonutSwinForImageClassification`

Occurrences: 5

Context: ...rom torch import nn      from transformers import DonutSwinForImageClassification, DonutSwinModel   class DonutSwinModelTester:    ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `DonutSwinModel`

Occurrences: 5

Context: ...nsformers import DonutSwinForImageClassification, DonutSwinModel   class DonutSwinModelTester:     def __init__(  ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `DonutSwinModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class DonutSwinModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `DonutSwinModelTester`

Occurrences: 2

Context: ...winForImageClassification, DonutSwinModel   class DonutSwinModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Donut Swin model."""  import collections import u...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (DonutSwinModel, DonutS...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...utSwinModel   class DonutSwinModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `added_hidden_states`

Occurrences: 3

Context: ...ster, "num_hidden_states_types"):                 added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (DonutSwinModel, DonutSwinForImageClassificatio...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...as=True,         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,         drop_path_rate=0.1,         hidden_a...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=32,         patch_size=2, ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `check_hidden_states_output`

Occurrences: 5

Context: ...red, window_size_squared],             )      def check_hidden_states_output(self, inputs_dict, config, model_class, image_siz...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `collections`

Occurrences: 5

Context: ...uite for the PyTorch Donut Swin model."""  import collections import unittest  from transformers import DonutSw...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...lity=False,             embed_dim=37,             common_properties=["image_size", "patch_size", "num_channels"],    ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=DonutSwinConfig,             has_text_modality=Fa...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._tester = DonutSwinModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ...h_size, expected_seq_len, expected_dim))      def create_and_check_for_image_classification(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...er_stride=self.encoder_stride,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.0,         drop_path_rate=0.1,         hidden_act="gelu",         use_absol...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `embed_dim`

Occurrences: 9

Context: ...    patch_size=2,         num_channels=3,         embed_dim=16,         depths=[1, 2, 1],         num_heads=[...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `encoder_stride`

Occurrences: 5

Context: ...rue,         type_sequence_label_size=10,         encoder_stride=8,     ):         self.parent = parent         se...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `expected_dim`

Occurrences: 2

Context: ... ** 2) // (4 ** (len(config.depths) - 1))         expected_dim = int(config.embed_dim * 2 ** (len(config.depths)...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `expected_num_attentions`

Occurrences: 4

Context: ...      attentions = outputs.attentions             expected_num_attentions = len(self.model_tester.depths)             self....

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...layers = getattr(             self.model_tester, "expected_num_hidden_layers", len(self.model_tester.depths) + 1         )    ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...   hidden_states = outputs.hidden_states          expected_num_layers = getattr(             self.model_tester, "expect...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `expected_seq_len`

Occurrences: 2

Context: ...l()         result = model(pixel_values)          expected_seq_len = ((config.image_size // config.patch_size) ** 2)...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ova-ix/donut-base"         model = DonutSwinModel.from_pretrained(model_name)         self.assertIsNotNone(model) ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...        config_class=DonutSwinConfig,             has_text_modality=False,             embed_dim=37,             comm...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...out_prob=0.0,         drop_path_rate=0.1,         hidden_act="gelu",         use_absolute_embeddings=False,   ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...    mlp_ratio=2.0,         qkv_bias=True,         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,   ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...are_for_class(inputs_dict, model_class))          hidden_states = outputs.hidden_states          expected_num_lay...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `image_size`

Occurrences: 30

Context: ...f,         parent,         batch_size=13,         image_size=32,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...mbeddings=False,         patch_norm=True,         initializer_range=0.02,         layer_norm_eps=1e-5,         is_tra...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `inputs_dict`

Occurrences: 23

Context: ...    labels,         ) = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...    @unittest.skip(reason="DonutSwin does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `is_training`

Occurrences: 3

Context: ..._range=0.02,         layer_norm_eps=1e-5,         is_training=True,         scope=None,         use_labels=True...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...hs) - 1))          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, expected_seq_len, expect...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...orm=True,         initializer_range=0.02,         layer_norm_eps=1e-5,         is_training=True,         scope=Non...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `mlp_ratio`

Occurrences: 5

Context: ...m_heads=[2, 2, 4],         window_size=2,         mlp_ratio=2.0,         qkv_bias=True,         hidden_dropou...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `model_class`

Occurrences: 18

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "naver-clova-ix/donut-base"         model = Don...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `model_tester`

Occurrences: 26

Context: ...ddings = False      def setUp(self):         self.model_tester = DonutSwinModelTester(self)         self.config_...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...     image_size=32,         patch_size=2,         num_channels=3,         embed_dim=16,         depths=[1, 2, 1]...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `num_heads`

Occurrences: 7

Context: ...  embed_dim=16,         depths=[1, 2, 1],         num_heads=[2, 2, 4],         window_size=2,         mlp_rat...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `num_hidden_states_types`

Occurrences: 2

Context: ...ass))              if hasattr(self.model_tester, "num_hidden_states_types"):                 added_hidden_states = self.mod...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...lf, config, pixel_values, labels):         config.num_labels = self.type_sequence_label_size         model = D...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...patch_size, config.patch_size)         )          num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `out_len`

Occurrences: 2

Context: ..., window_size_squared],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `output_hidden_states`

Occurrences: 10

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `padded_height`

Occurrences: 3

Context: ...patch_size, config.patch_size)         )          padded_height = image_size[0] + patch_size[0] - (image_size[0] ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `padded_width`

Occurrences: 3

Context: ...size[0] - (image_size[0] % patch_size[0])         padded_width = image_size[1] + patch_size[1] - (image_size[1] ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `patch_norm`

Occurrences: 4

Context: ...",         use_absolute_embeddings=False,         patch_norm=True,         initializer_range=0.02,         lay...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `patch_size`

Occurrences: 24

Context: ...    batch_size=13,         image_size=32,         patch_size=2,         num_channels=3,         embed_dim=16, ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `path_norm`

Occurrences: 1

Context: ...eddings=self.use_absolute_embeddings,             path_norm=self.patch_norm,             layer_norm_eps=self....

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...assification) if is_torch_available() else ()     pipeline_model_mapping = (         {"image-feature-extraction": DonutSwi...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...    self.encoder_stride = encoder_stride      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...ch_size, self.type_sequence_label_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `qkv_bias`

Occurrences: 5

Context: ...    window_size=2,         mlp_ratio=2.0,         qkv_bias=True,         hidden_dropout_prob=0.0,         at...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...SwinConfig from transformers.testing_utils import require_torch, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `reshaped_hidden_states`

Occurrences: 8

Context: ...      else:                 # also another +1 for reshaped_hidden_states                 added_hidden_states = 2          ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ..._num_layers)          # DonutSwin has a different seq_length         patch_size = (             config.patch_s...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...   )      test_resize_embeddings = False      def setUp(self):         self.model_tester = DonutSwinModel...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `test_config`

Occurrences: 1

Context: ..."patch_size", "num_channels"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...sformers.utils import is_torch_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ... self.model_tester.embed_dim],         )      def test_hidden_states_output(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `test_hidden_states_output_with_padding`

Occurrences: 1

Context: ...s_dict, config, model_class, image_size)      def test_hidden_states_output_with_padding(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...n="DonutSwin does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...(padded_height, padded_width))      @slow     def test_model_from_pretrained(self):         model_name = "naver-clova-ix/donut...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...sformers import DonutSwinConfig from transformers.testing_utils import require_torch, slow, torch_device from tra...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `torch`

Occurrences: 6

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...formers.testing_utils import require_torch, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...del."""  import collections import unittest  from transformers import DonutSwinConfig from transformers.testing_...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...st  from transformers import DonutSwinConfig from transformers.testing_utils import require_torch, slow, torch_device from tra...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ils import require_torch, slow, torch_device from transformers.utils import is_torch_available  from ...test_configura...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `type_sequence_label_size`

Occurrences: 7

Context: ...     scope=None,         use_labels=True,         type_sequence_label_size=10,         encoder_stride=8,     ):         self...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...h Donut Swin model."""  import collections import unittest  from transformers import DonutSwinConfig from tr...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 5

Context: ...path_rate=0.1,         hidden_act="gelu",         use_absolute_embeddings=False,         patch_norm=True,         initializ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...    is_training=True,         scope=None,         use_labels=True,         type_sequence_label_size=10,       ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `window_size`

Occurrences: 6

Context: ...s=[1, 2, 1],         num_heads=[2, 2, 4],         window_size=2,         mlp_ratio=2.0,         qkv_bias=True, ...

[View in documentation](test_modeling_donut_swin.py_docs.md)

### `window_size_squared`

Occurrences: 5

Context: ...      config.output_attentions = True             window_size_squared = config.window_size**2             model = model...

[View in documentation](test_modeling_donut_swin.py_docs.md)

