# Keywords: test_modeling_dinat.py

**File**: `tests/models/dinat/test_modeling_dinat.py`
**Keywords extracted**: 120

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoImageProcessor   class DinatModelTester:     def __init__(      ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `BackboneTesterMixin`

Occurrences: 2

Context: ...on_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_dinat.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_dinat.py_docs.md)

### `DinatBackbone`

Occurrences: 6

Context: ...rom torch import nn      from transformers import DinatBackbone, DinatForImageClassification, DinatModel  if is_v...

[View in documentation](test_modeling_dinat.py_docs.md)

### `DinatBackboneTest`

Occurrences: 1

Context: ...atol=1e-4)   @require_torch @require_natten class DinatBackboneTest(unittest.TestCase, BackboneTesterMixin):     all_...

[View in documentation](test_modeling_dinat.py_docs.md)

### `DinatConfig`

Occurrences: 4

Context: ... import cached_property  from transformers import DinatConfig from transformers.testing_utils import require_na...

[View in documentation](test_modeling_dinat.py_docs.md)

### `DinatForImageClassification`

Occurrences: 6

Context: ...t nn      from transformers import DinatBackbone, DinatForImageClassification, DinatModel  if is_vision_available():     from P...

[View in documentation](test_modeling_dinat.py_docs.md)

### `DinatModel`

Occurrences: 5

Context: ...mport DinatBackbone, DinatForImageClassification, DinatModel  if is_vision_available():     from PIL import Im...

[View in documentation](test_modeling_dinat.py_docs.md)

### `DinatModelIntegrationTest`

Occurrences: 1

Context: ...quire_natten @require_vision @require_torch class DinatModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `DinatModelTest`

Occurrences: 1

Context: ...nputs_dict   @require_natten @require_torch class DinatModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_dinat.py_docs.md)

### `DinatModelTester`

Occurrences: 3

Context: ...om transformers import AutoImageProcessor   class DinatModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_dinat.py_docs.md)

### `Image`

Occurrences: 2

Context: ...el  if is_vision_available():     from PIL import Image      from transformers import AutoImageProcessor ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_dinat.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_dinat.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Dinat model."""  import collections import unitte...

[View in documentation](test_modeling_dinat.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...oImageProcessor   class DinatModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_dinat.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             DinatModel,            ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ..., 0.4642]).to(torch_device)         torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=1e-4,...

[View in documentation](test_modeling_dinat.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...as=True,         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,         drop_path_rate=0.1,         hidden_a...

[View in documentation](test_modeling_dinat.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=64,         patch_size=4, ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...collections import unittest from functools import cached_property  from transformers import DinatConfig from transf...

[View in documentation](test_modeling_dinat.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ...eration is handled entirely by NATTEN.")      def check_hidden_states_output(self, inputs_dict, config, model_class, image_siz...

[View in documentation](test_modeling_dinat.py_docs.md)

### `collections`

Occurrences: 3

Context: ...ing suite for the PyTorch Dinat model."""  import collections import unittest from functools import cached_prop...

[View in documentation](test_modeling_dinat.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...    self, config_class=DinatConfig, embed_dim=37, common_properties=["patch_size", "num_channels"]         )      def...

[View in documentation](test_modeling_dinat.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_dinat.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...f.config_tester = ConfigTester(             self, config_class=DinatConfig, embed_dim=37, common_properties=["pa...

[View in documentation](test_modeling_dinat.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...odel_tester = DinatModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Di...

[View in documentation](test_modeling_dinat.py_docs.md)

### `create_and_check_backbone`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_backbone(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_dinat.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ... expected_width, expected_dim)         )      def create_and_check_for_image_classification(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_dinat.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ... out_indices=self.out_indices,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_dinat.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return AutoImageProcessor.from_pre...

[View in documentation](test_modeling_dinat.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.0,         drop_path_rate=0.1,         hidden_act="gelu",         patch_nor...

[View in documentation](test_modeling_dinat.py_docs.md)

### `embed_dim`

Occurrences: 9

Context: ...    patch_size=4,         num_channels=3,         embed_dim=16,         depths=[1, 2, 1],         num_heads=[...

[View in documentation](test_modeling_dinat.py_docs.md)

### `expected_dim`

Occurrences: 2

Context: ..._size) // (2 ** (len(config.depths) - 1))         expected_dim = int(config.embed_dim * 2 ** (len(config.depths)...

[View in documentation](test_modeling_dinat.py_docs.md)

### `expected_height`

Occurrences: 2

Context: ...l()         result = model(pixel_values)          expected_height = expected_width = (config.image_size // config.p...

[View in documentation](test_modeling_dinat.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...layers = getattr(             self.model_tester, "expected_num_hidden_layers", len(self.model_tester.depths) + 1         )    ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...   hidden_states = outputs.hidden_states          expected_num_layers = getattr(             self.model_tester, "expect...

[View in documentation](test_modeling_dinat.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_dinat.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...ual(outputs.logits.shape, expected_shape)         expected_slice = torch.tensor([-0.1545, -0.7667, 0.4642]).to(tor...

[View in documentation](test_modeling_dinat.py_docs.md)

### `expected_width`

Occurrences: 2

Context: ... = model(pixel_values)          expected_height = expected_width = (config.image_size // config.patch_size) // (2 ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...states         self.parent.assertEqual(len(result.feature_maps), len(config.out_features))         self.parent.a...

[View in documentation](test_modeling_dinat.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_dinat.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...s/dinat-mini-in1k-224"         model = DinatModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `functools`

Occurrences: 1

Context: ...odel."""  import collections import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_dinat.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_dinat.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...out_prob=0.0,         drop_path_rate=0.1,         hidden_act="gelu",         patch_norm=True,         initiali...

[View in documentation](test_modeling_dinat.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...    mlp_ratio=2.0,         qkv_bias=True,         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,   ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...are_for_class(inputs_dict, model_class))          hidden_states = outputs.hidden_states          expected_num_lay...

[View in documentation](test_modeling_dinat.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_dinat.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...bs/dinat-mini-in1k-224").to(torch_device)         image_processor = self.default_image_processor          image = I...

[View in documentation](test_modeling_dinat.py_docs.md)

### `image_size`

Occurrences: 20

Context: ...f,         parent,         batch_size=13,         image_size=64,         patch_size=4,         num_channels=3,...

[View in documentation](test_modeling_dinat.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...dden_act="gelu",         patch_norm=True,         initializer_range=0.02,         layer_norm_eps=1e-5,         is_tra...

[View in documentation](test_modeling_dinat.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_dinat.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...s)      @unittest.skip(reason="Dinat does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_backbone_commo...

[View in documentation](test_modeling_dinat.py_docs.md)

### `is_training`

Occurrences: 3

Context: ..._range=0.02,         layer_norm_eps=1e-5,         is_training=True,         scope=None,         use_labels=True...

[View in documentation](test_modeling_dinat.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_backbone_common import BackboneTest...

[View in documentation](test_modeling_dinat.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ...s=[1, 2, 1],         num_heads=[2, 4, 8],         kernel_size=3,         dilations=[[3], [1, 2], [1]],         ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, expected_height, expecte...

[View in documentation](test_modeling_dinat.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...orm=True,         initializer_range=0.02,         layer_norm_eps=1e-5,         is_training=True,         scope=Non...

[View in documentation](test_modeling_dinat.py_docs.md)

### `mlp_ratio`

Occurrences: 5

Context: ...=3,         dilations=[[3], [1, 2], [1]],         mlp_ratio=2.0,         qkv_bias=True,         hidden_dropou...

[View in documentation](test_modeling_dinat.py_docs.md)

### `model_class`

Occurrences: 9

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_dinat.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "shi-labs/dinat-mini-in1k-224"         model = ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `model_tester`

Occurrences: 18

Context: ...ortable = True      def setUp(self):         self.model_tester = DinatModelTester(self)         self.config_test...

[View in documentation](test_modeling_dinat.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ..._device)         model.eval()          with torch.no_grad():             outputs = model(**self._prepare_fo...

[View in documentation](test_modeling_dinat.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...     image_size=64,         patch_size=4,         num_channels=3,         embed_dim=16,         depths=[1, 2, 1]...

[View in documentation](test_modeling_dinat.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...  embed_dim=16,         depths=[1, 2, 1],         num_heads=[2, 4, 8],         kernel_size=3,         dilatio...

[View in documentation](test_modeling_dinat.py_docs.md)

### `num_labels`

Occurrences: 8

Context: ...     scope=None,         use_labels=True,         num_labels=10,         out_features=["stage1", "stage2"],   ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `out_features`

Occurrences: 9

Context: ...  use_labels=True,         num_labels=10,         out_features=["stage1", "stage2"],         out_indices=[1, 2],...

[View in documentation](test_modeling_dinat.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ...       out_features=["stage1", "stage2"],         out_indices=[1, 2],     ):         self.parent = parent      ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             self.check_hidden_states_out...

[View in documentation](test_modeling_dinat.py_docs.md)

### `patch_norm`

Occurrences: 5

Context: ...path_rate=0.1,         hidden_act="gelu",         patch_norm=True,         initializer_range=0.02,         lay...

[View in documentation](test_modeling_dinat.py_docs.md)

### `patch_size`

Occurrences: 14

Context: ...    batch_size=13,         image_size=64,         patch_size=4,         num_channels=3,         embed_dim=16, ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"image-feature-extraction": DinatMod...

[View in documentation](test_modeling_dinat.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_dinat.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...s         self.out_indices = out_indices      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_dinat.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...rent.assertEqual(len(model.channels), 1)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_dinat.py_docs.md)

### `qkv_bias`

Occurrences: 5

Context: ...[3], [1, 2], [1]],         mlp_ratio=2.0,         qkv_bias=True,         hidden_dropout_prob=0.0,         at...

[View in documentation](test_modeling_dinat.py_docs.md)

### `require_natten`

Occurrences: 4

Context: ...inatConfig from transformers.testing_utils import require_natten, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_dinat.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...transformers.testing_utils import require_natten, require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_dinat.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...sting_utils import require_natten, require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_dinat.py_docs.md)

### `reshaped_hidden_states`

Occurrences: 7

Context: ...el_class.__name__ != "DinatBackbone":             reshaped_hidden_states = outputs.reshaped_hidden_states             self...

[View in documentation](test_modeling_dinat.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...")         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_dinat.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...cted_num_layers)          # Dinat has a different seq_length         patch_size = (             config.patch_s...

[View in documentation](test_modeling_dinat.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = DinatModelTest...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_attention_outputs(self):         self.skipTest(reason="Dinat's atte...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_backbone`

Occurrences: 1

Context: ...image_classification(*config_and_inputs)      def test_backbone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configura...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...["patch_size", "num_channels"]         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ackbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...Dinat does not use feedforward chunking")     def test_feed_forward_chunking(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...f.model_tester.embed_dim],             )      def test_hidden_states_output(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_image_classification_head(self):         model = DinatForImageClassificatio...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...eason="Dinat does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...nfig, model_class, image_size)      @slow     def test_model_from_pretrained(self):         model_name = "shi-labs/dinat-mini-...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...eed_forward_chunking(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_dinat.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_dinat.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...transformers import DinatConfig from transformers.testing_utils import require_natten, require_torch, require_vis...

[View in documentation](test_modeling_dinat.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...sor          image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         inputs = image_pr...

[View in documentation](test_modeling_dinat.py_docs.md)

### `torch`

Occurrences: 7

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_dinat.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...uire_natten, require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_dinat.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers import DinatConfig from transformers.testing_util...

[View in documentation](test_modeling_dinat.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...operty  from transformers import DinatConfig from transformers.testing_utils import require_natten, require_torch, require_vis...

[View in documentation](test_modeling_dinat.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_dinat.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...yTorch Dinat model."""  import collections import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_dinat.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...    is_training=True,         scope=None,         use_labels=True,         num_labels=10,         out_features...

[View in documentation](test_modeling_dinat.py_docs.md)

