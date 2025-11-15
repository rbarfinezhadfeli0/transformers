# Keywords: test_modeling_glpn.py

**File**: `tests/models/glpn/test_modeling_glpn.py`
**Keywords extracted**: 111

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_glpn.py_docs.md)

### `GLPNConfig`

Occurrences: 3

Context: ...):     import torch      from transformers import GLPNConfig, GLPNForDepthEstimation, GLPNModel     from trans...

[View in documentation](test_modeling_glpn.py_docs.md)

### `GLPNConfigTester`

Occurrences: 2

Context: ...om transformers import GLPNImageProcessor   class GLPNConfigTester(ConfigTester):     def create_and_test_config_com...

[View in documentation](test_modeling_glpn.py_docs.md)

### `GLPNImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import GLPNImageProcessor   class GLPNConfigTester(ConfigTester):     def c...

[View in documentation](test_modeling_glpn.py_docs.md)

### `GLPNModelIntegrationTest`

Occurrences: 1

Context: ...mage   @require_torch @require_vision @slow class GLPNModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_glpn.py_docs.md)

### `GLPNModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class GLPNModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_glpn.py_docs.md)

### `GLPNModelTester`

Occurrences: 2

Context: ...ue(hasattr(config, "num_encoder_blocks"))   class GLPNModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_glpn.py_docs.md)

### `Image`

Occurrences: 2

Context: ...S   if is_vision_available():     from PIL import Image      from transformers import GLPNImageProcessor ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `MODEL_MAPPING_NAMES`

Occurrences: 2

Context: ...rom transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_glpn.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_glpn.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch GLPN model."""  import unittest  from transformer...

[View in documentation](test_modeling_glpn.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (GLPNModel, GLPNForDept...

[View in documentation](test_modeling_glpn.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ncoder_blocks"))   class GLPNModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_glpn.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (GLPNModel, GLPNForDepthEstimation) if is_torch...

[View in documentation](test_modeling_glpn.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...        ).to(torch_device)          torch.testing.assert_close(outputs.predicted_depth[0, :3, :3], expected_slic...

[View in documentation](test_modeling_glpn.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         initializer_range=0.02,         deco...

[View in documentation](test_modeling_glpn.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=64,         num_channels=3...

[View in documentation](test_modeling_glpn.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_glpn.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_glpn.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...ig_common_properties(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTru...

[View in documentation](test_modeling_glpn.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = GLPNModelTester(self)         self.config_tester = GLPNConfigTester(self, config_class=GLPNConfig)...

[View in documentation](test_modeling_glpn.py_docs.md)

### `create_and_check_for_depth_estimation`

Occurrences: 2

Context: ...pected_height, expected_width)         )      def create_and_check_for_depth_estimation(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_glpn.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...size=self.decoder_hidden_size,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_glpn.py_docs.md)

### `create_and_test_config_common_properties`

Occurrences: 1

Context: ...r   class GLPNConfigTester(ConfigTester):     def create_and_test_config_common_properties(self):         config = self.config_class(**self....

[View in documentation](test_modeling_glpn.py_docs.md)

### `decoder_hidden_size`

Occurrences: 5

Context: ...prob=0.1,         initializer_range=0.02,         decoder_hidden_size=16,         num_labels=3,         scope=None,    ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `downsampling_rates`

Occurrences: 4

Context: ...,         hidden_sizes=[16, 32, 64, 128],         downsampling_rates=[1, 4, 8, 16],         num_attention_heads=[1, 2,...

[View in documentation](test_modeling_glpn.py_docs.md)

### `expected_height`

Occurrences: 2

Context: ...al()         result = model(pixel_values)         expected_height = expected_width = self.image_size // (self.downs...

[View in documentation](test_modeling_glpn.py_docs.md)

### `expected_num_attentions`

Occurrences: 4

Context: ...     attentions = outputs.attentions              expected_num_attentions = sum(self.model_tester.depths)             self....

[View in documentation](test_modeling_glpn.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = self.model_tester.num_encoder_blocks           ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `expected_reduced_seq_len`

Occurrences: 6

Context: ...lf.model_tester.image_size // 4) ** 2             expected_reduced_seq_len = (self.model_tester.image_size // (4 * self.mode...

[View in documentation](test_modeling_glpn.py_docs.md)

### `expected_seq_len`

Occurrences: 6

Context: ...attentions (first block, first layer)             expected_seq_len = (self.model_tester.image_size // 4) ** 2       ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...ts)          # verify the predicted depth         expected_shape = torch.Size([1, 480, 640])         self.assertEq...

[View in documentation](test_modeling_glpn.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...s.predicted_depth.shape, expected_shape)          expected_slice = torch.tensor(             [[3.4291, 2.7865, 2.5...

[View in documentation](test_modeling_glpn.py_docs.md)

### `expected_width`

Occurrences: 2

Context: ...t = model(pixel_values)         expected_height = expected_width = self.image_size // (self.downsampling_rates[-1]...

[View in documentation](test_modeling_glpn.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_glpn.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ... "vinvino02/glpn-kitti"         model = GLPNModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ge_size], self.num_labels)          config = self.get_config()         return config, pixel_values, labels    ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ss      @unittest.skip(reason="GLPN does not have get_input_embeddings method and get_output_embeddings methods")     de...

[View in documentation](test_modeling_glpn.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...LPN does not have get_input_embeddings method and get_output_embeddings methods")     def test_model_get_set_embeddings(s...

[View in documentation](test_modeling_glpn.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...s_training=True,         use_labels=True,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...e_labels=True,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `hidden_sizes`

Occurrences: 8

Context: ...)         self.parent.assertTrue(hasattr(config, "hidden_sizes"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_glpn.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_glpn.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_glpn.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...ef test_inference_depth_estimation(self):         image_processor = GLPNImageProcessor.from_pretrained("vinvino02/g...

[View in documentation](test_modeling_glpn.py_docs.md)

### `image_size`

Occurrences: 22

Context: ...f,         parent,         batch_size=13,         image_size=64,         num_channels=3,         num_encoder_b...

[View in documentation](test_modeling_glpn.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         initializer_range=0.02,         decoder_hidden_size=16,         num...

[View in documentation](test_modeling_glpn.py_docs.md)

### `inputs_dict`

Occurrences: 23

Context: ...(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTrue(hasattr(config, "...

[View in documentation](test_modeling_glpn.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...ts)      @unittest.skip(reason="GLPN does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...el."""  import unittest  from transformers import is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_glpn.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...        num_attention_heads=[1, 2, 4, 8],         is_training=True,         use_labels=True,         hidden_act...

[View in documentation](test_modeling_glpn.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...est  from transformers import is_torch_available, is_vision_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_glpn.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.hidden_sizes[-1], e...

[View in documentation](test_modeling_glpn.py_docs.md)

### `model_class`

Occurrences: 18

Context: ...()         config.return_dict = True          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_glpn.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "vinvino02/glpn-kitti"         model = GLPNMode...

[View in documentation](test_modeling_glpn.py_docs.md)

### `model_tester`

Occurrences: 28

Context: ...ortable = True      def setUp(self):         self.model_tester = GLPNModelTester(self)         self.config_teste...

[View in documentation](test_modeling_glpn.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...tion, GLPNModel     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_glpn.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_glpn.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...)         self.parent.assertTrue(hasattr(config, "num_attention_heads"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_glpn.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...    batch_size=13,         image_size=64,         num_channels=3,         num_encoder_blocks=4,         depths=[...

[View in documentation](test_modeling_glpn.py_docs.md)

### `num_encoder_blocks`

Occurrences: 7

Context: ...)         self.parent.assertTrue(hasattr(config, "num_encoder_blocks"))   class GLPNModelTester:     def __init__(    ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...nge=0.02,         decoder_hidden_size=16,         num_labels=3,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_glpn.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...ected_reduced_seq_len],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_glpn.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...thEstimation) if is_torch_available() else ()     pipeline_model_mapping = (         {"depth-estimation": GLPNForDepthEsti...

[View in documentation](test_modeling_glpn.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_glpn.py_docs.md)

### `predicted_depth`

Occurrences: 4

Context: ...el_values)         self.parent.assertEqual(result.predicted_depth.shape, (self.batch_size, self.image_size, self.im...

[View in documentation](test_modeling_glpn.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ... = num_labels         self.scope = scope      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_glpn.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...size, self.image_size, self.image_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_glpn.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_glpn.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, require_vision, slow, torch_device  from ...test...

[View in documentation](test_modeling_glpn.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_glpn.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_glpn.py_docs.md)

### `return_labels`

Occurrences: 1

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             loss = model(**inputs).loss    ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_glpn.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...sertEqual(out_len + 1, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_glpn.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = GLPNModelTeste...

[View in documentation](test_modeling_glpn.py_docs.md)

### `sr_ratios`

Occurrences: 6

Context: ...er_blocks=4,         depths=[2, 2, 2, 2],         sr_ratios=[8, 4, 2, 1],         hidden_sizes=[16, 32, 64, 1...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_batching_equivalence(self, atol=3e-4, rtol=3e-4):         super().test...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...figTester(self, config_class=GLPNConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...orch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_for_depth_estimation`

Occurrences: 1

Context: ...tching_equivalence(atol=atol, rtol=rtol)      def test_for_depth_estimation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...expected_reduced_seq_len],             )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_inference_depth_estimation`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_depth_estimation(self):         image_processor = GLPNImageProcess...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...reason="GLPN does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="G...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ss             loss.backward()      @slow     def test_model_from_pretrained(self):         model_name = "vinvino02/glpn-kitti...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...ethod and get_output_embeddings methods")     def test_model_get_set_embeddings(self):         pass      def test_attention_outpu...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_glpn.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_glpn.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_glpn.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_glpn.py_docs.md)

### `torch`

Occurrences: 10

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import GLPNConfig, GLPNFor...

[View in documentation](test_modeling_glpn.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...utils import require_torch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_glpn.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...the PyTorch GLPN model."""  import unittest  from transformers import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_glpn.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...onfig, GLPNForDepthEstimation, GLPNModel     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_glpn.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_glpn.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...ting suite for the PyTorch GLPN model."""  import unittest  from transformers import is_torch_available, is_...

[View in documentation](test_modeling_glpn.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...s=[1, 2, 4, 8],         is_training=True,         use_labels=True,         hidden_act="gelu",         hidden_d...

[View in documentation](test_modeling_glpn.py_docs.md)

