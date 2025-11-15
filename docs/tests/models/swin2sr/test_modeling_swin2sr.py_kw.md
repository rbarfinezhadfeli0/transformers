# Keywords: test_modeling_swin2sr.py

**File**: `tests/models/swin2sr/test_modeling_swin2sr.py`
**Keywords extracted**: 115

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `Expectations`

Occurrences: 2

Context: ...n2SRConfig from transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `Image`

Occurrences: 3

Context: ...el  if is_vision_available():     from PIL import Image      from transformers import Swin2SRImageProcess...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...tions under the License. """Testing suite for the PyTorch Swin2SR model."""  import unittest  from transfor...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `Swin2SRConfig`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import Swin2SRConfig from transformers.testing_utils import Expectatio...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `Swin2SRForImageSuperResolution`

Occurrences: 6

Context: ...rom torch import nn      from transformers import Swin2SRForImageSuperResolution, Swin2SRModel  if is_vision_available():     from...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `Swin2SRImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import Swin2SRImageProcessor   class Swin2SRModelTester:     def __init__(    ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `Swin2SRModelIntegrationTest`

Occurrences: 1

Context: ...   )   @require_vision @require_torch @slow class Swin2SRModelIntegrationTest(unittest.TestCase):     def test_inference_image_...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `Swin2SRModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Swin2SRModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `Swin2SRModelTester`

Occurrences: 2

Context: ...transformers import Swin2SRImageProcessor   class Swin2SRModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Swin2SRModel, Swin2SRF...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...mageProcessor   class Swin2SRModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Swin2SRModel, Swin2SRForImageSuperResolution) ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...         ).to(torch_device)         torch.testing.assert_close(outputs.reconstruction[0, 0, :3, :3], expected_sl...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...as=True,         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,         drop_path_rate=0.1,         hidden_a...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=32,         patch_size=1, ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...             has_text_modality=False,             common_properties=["image_size", "patch_size", "num_channels"],    ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=Swin2SRConfig,             embed_dim=37,         ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...el_tester = Swin2SRModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `create_and_check_for_image_super_resolution`

Occurrences: 2

Context: ...f.image_size, self.image_size)         )      def create_and_check_for_image_super_resolution(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...         upscale=self.upscale,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.0,         drop_path_rate=0.1,         hidden_act="gelu",         use_absol...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `embed_dim`

Occurrences: 8

Context: ...m_channels=3,         num_channels_out=1,         embed_dim=16,         depths=[1, 2, 1],         num_heads=[...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `expected_image_size`

Occurrences: 3

Context: ...l()         result = model(pixel_values)          expected_image_size = self.image_size * self.upscale         self.par...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `expected_num_attentions`

Occurrences: 4

Context: ...      attentions = outputs.attentions             expected_num_attentions = len(self.model_tester.depths)             self....

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size([1, 3, 976, 1296])         self.asse...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...uts.reconstruction.shape, expected_shape)         expected_slice = torch.tensor(             [[0.5458, 0.5546, 0.5...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...-classical-sr-x2-64"         model = Swin2SRModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device, dtype=model.dtype)         to...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...n2SRConfig,             embed_dim=37,             has_text_modality=False,             common_properties=["image_size...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...out_prob=0.0,         drop_path_rate=0.1,         hidden_act="gelu",         use_absolute_embeddings=False,   ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...    mlp_ratio=2.0,         qkv_bias=True,         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,   ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...self.num_hidden_layers = len(depths)         self.hidden_size = embed_dim         self.seq_length = (image_size...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `image_size`

Occurrences: 12

Context: ...f,         parent,         batch_size=13,         image_size=32,         patch_size=1,         num_channels=3,...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...mbeddings=False,         patch_norm=True,         initializer_range=0.02,         layer_norm_eps=1e-5,         is_tra...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `inputs_dict`

Occurrences: 11

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...      @unittest.skip(reason="Swin2SR does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `is_training`

Occurrences: 3

Context: ..._range=0.02,         layer_norm_eps=1e-5,         is_training=True,         scope=None,         use_labels=Fals...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.embed_dim, self.ima...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...orm=True,         initializer_range=0.02,         layer_norm_eps=1e-5,         is_training=True,         scope=Non...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `mlp_ratio`

Occurrences: 5

Context: ...m_heads=[2, 2, 4],         window_size=2,         mlp_ratio=2.0,         qkv_bias=True,         hidden_dropou...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `model_class`

Occurrences: 9

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "caidas/swin2SR-classical-sr-x2-64"         mod...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `model_tester`

Occurrences: 10

Context: ...ortable = True      def setUp(self):         self.model_tester = Swin2SRModelTester(self)         self.config_te...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...     image_size=32,         patch_size=1,         num_channels=3,         num_channels_out=1,         embed_dim=...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `num_channels_out`

Occurrences: 6

Context: ...    patch_size=1,         num_channels=3,         num_channels_out=1,         embed_dim=16,         depths=[1, 2, 1]...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `num_heads`

Occurrences: 7

Context: ...  embed_dim=16,         depths=[1, 2, 1],         num_heads=[2, 2, 4],         window_size=2,         mlp_rat...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...t some attributes to make tests pass         self.num_hidden_layers = len(depths)         self.hidden_size = embed_di...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `out_len`

Occurrences: 2

Context: ..., window_size_squared],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `patch_norm`

Occurrences: 4

Context: ...",         use_absolute_embeddings=False,         patch_norm=True,         initializer_range=0.02,         lay...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...    batch_size=13,         image_size=32,         patch_size=1,         num_channels=3,         num_channels_o...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `path_norm`

Occurrences: 1

Context: ...eddings=self.use_absolute_embeddings,             path_norm=self.patch_norm,             layer_norm_eps=self....

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...erResolution) if is_torch_available() else ()     pipeline_model_mapping = (         {"image-feature-extraction": Swin2SRM...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...length = (image_size // patch_size) ** 2      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...ge_size, expected_image_size),         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `qkv_bias`

Occurrences: 5

Context: ...    window_size=2,         mlp_ratio=2.0,         qkv_bias=True,         hidden_dropout_prob=0.0,         at...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...m transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...testing_utils import Expectations, require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...69.png")         inputs = processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...sertEqual(out_len + 1, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...        self.hidden_size = embed_dim         self.seq_length = (image_size // patch_size) ** 2      def prepar...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = Swin2SRModelTe...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_config`

Occurrences: 1

Context: ..."patch_size", "num_channels"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_inference_fp16`

Occurrences: 1

Context: ...], expected_slice, rtol=1e-4, atol=1e-4)      def test_inference_fp16(self):         processor = Swin2SRImageProcessor(...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_inference_image_super_resolution_head`

Occurrences: 1

Context: ...RModelIntegrationTest(unittest.TestCase):     def test_inference_image_super_resolution_head(self):         processor = Swin2SRImageProcessor(...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...son="Swin2SR does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_model_for_image_super_resolution`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_for_image_super_resolution(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...e or isinstance(x, nn.Linear))      @slow     def test_model_from_pretrained(self):         model_name = "caidas/swin2SR-class...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ..._use_reentrant_false(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...misaligned address` with PyTorch 2.0.0.")     def test_multi_gpu_data_parallel_forward(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...="Swin2SR does not support training yet")     def test_training(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...="Swin2SR does not support training yet")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ansformers import Swin2SRConfig from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `tests_samples`

Occurrences: 2

Context: ...ce)          image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         inputs = processo...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `torch`

Occurrences: 14

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...xpectations, require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `transformers`

Occurrences: 7

Context: ... PyTorch Swin2SR model."""  import unittest  from transformers import Swin2SRConfig from transformers.testing_ut...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...test  from transformers import Swin2SRConfig from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `type_sequence_label_size`

Occurrences: 1

Context: ...      labels = ids_tensor([self.batch_size], self.type_sequence_label_size)          config = self.get_config()          ret...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...g suite for the PyTorch Swin2SR model."""  import unittest  from transformers import Swin2SRConfig from tran...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 5

Context: ...path_rate=0.1,         hidden_act="gelu",         use_absolute_embeddings=False,         patch_norm=True,         initializ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...    is_training=True,         scope=None,         use_labels=False,         upscale=2,     ):         self.par...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `window_size`

Occurrences: 6

Context: ...s=[1, 2, 1],         num_heads=[2, 2, 4],         window_size=2,         mlp_ratio=2.0,         qkv_bias=True, ...

[View in documentation](test_modeling_swin2sr.py_docs.md)

### `window_size_squared`

Occurrences: 5

Context: ...      config.output_attentions = True             window_size_squared = config.window_size**2             model = model...

[View in documentation](test_modeling_swin2sr.py_docs.md)

