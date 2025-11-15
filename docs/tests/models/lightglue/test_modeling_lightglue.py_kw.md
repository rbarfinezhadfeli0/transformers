# Keywords: test_modeling_lightglue.py

**File**: `tests/models/lightglue/test_modeling_lightglue.py`
**Keywords extracted**: 136

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import AutoImageProcessor   class LightGlueModelTester:     def __init__(  ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `LightGlue`

Occurrences: 2

Context: ...   def prepare_config_and_inputs(self):         # LightGlue expects a grayscale image as input         pixel_...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `LightGlueConfig`

Occurrences: 3

Context: ...s.models.lightglue.configuration_lightglue import LightGlueConfig from transformers.testing_utils import get_device...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `LightGlueForKeypointMatching`

Occurrences: 15

Context: ...):     import torch      from transformers import LightGlueForKeypointMatching  if is_vision_available():     from transformers ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `LightGlueModelIntegrationTest`

Occurrences: 1

Context: ..., image1]]   @require_torch @require_vision class LightGlueModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `LightGlueModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class LightGlueModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `LightGlueModelTester`

Occurrences: 2

Context: ...om transformers import AutoImageProcessor   class LightGlueModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_torch_available():     imp...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `SuperGlue`

Occurrences: 3

Context: ...n CUDA versions, the checks here are less strict. SuperGlue relies         on SuperPoint, which may, dependin...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `SuperGlueModelTest`

Occurrences: 1

Context: ...om tests.models.superglue.test_modeling_superglue.SuperGlueModelTest.test_forward_labels_should_be_none     def test_f...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `SuperPoint`

Occurrences: 3

Context: ...here are less strict. SuperGlue relies         on SuperPoint, which may, depending on CUDA version, return dif...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ass LightGlueModelTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (LightGlueForKeypointMa...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...28, 128))                  with self.assertRaises(ValueError) as cm:                     model(**model_inputs)...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...geProcessor   class LightGlueModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...intMatching,) if is_torch_available() else ()     all_generative_model_classes = () if is_torch_available() else ()      test_re...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...delTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (LightGlueForKeypointMatching,) if is_torch_ava...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `attn_implementation`

Occurrences: 5

Context: ...ng_threshold=self.matching_threshold,             attn_implementation="eager",         )      def create_and_check_mode...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=2,         image_width=80,         image_height=6...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `border_removal_distance`

Occurrences: 1

Context: ...": 256,             "nms_radius": 4,             "border_removal_distance": 4,         },         descriptor_dim: int = 64,...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...ort inspect import unittest from functools import cached_property  from datasets import load_dataset  from transfor...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `check_attention_output`

Occurrences: 3

Context: ...    def test_attention_outputs(self):         def check_attention_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `check_config_arguments_init`

Occurrences: 1

Context: ..._init_without_params()         self.config_tester.check_config_arguments_init()      def test_batching_equivalence(self, atol=1...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `check_config_can_be_init_without_params`

Occurrences: 1

Context: ...nfig_with_num_labels()         self.config_tester.check_config_can_be_init_without_params()         self.config_tester.check_config_argumen...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=LightGlueConfig, has_text_modality=False, hidden_...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `config_tester`

Occurrences: 7

Context: ..._tester = LightGlueModelTester(self)         self.config_tester = ConfigTester(self, config_class=LightGlueConfig...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `configuration_lightglue`

Occurrences: 1

Context: ... load_dataset  from transformers.models.lightglue.configuration_lightglue import LightGlueConfig from transformers.testing_...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...  attn_implementation="eager",         )      def create_and_check_model(self, config, pixel_values):         model = Ligh...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `create_and_test_config_from_and_save_pretrained`

Occurrences: 1

Context: ..._config_to_json_file()         self.config_tester.create_and_test_config_from_and_save_pretrained()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `create_and_test_config_to_json_file`

Occurrences: 1

Context: ...onfig_to_json_string()         self.config_tester.create_and_test_config_to_json_file()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `create_and_test_config_to_json_string`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.create_and_test_config_to_json_string()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `create_and_test_config_with_num_labels`

Occurrences: 1

Context: ..._and_save_pretrained()         self.config_tester.create_and_test_config_with_num_labels()         self.config_tester.check_config_can_be_...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ttest from functools import cached_property  from datasets import load_dataset  from transformers.models.lig...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `decoder_hidden_size`

Occurrences: 1

Context: ...encoder_hidden_sizes": [32, 32, 64],             "decoder_hidden_size": 64,             "keypoint_decoder_dim": 65,    ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `default_image_processor`

Occurrences: 5

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return AutoImageProcessor.from_pre...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `depth_confidence`

Occurrences: 7

Context: ...ers: int = 2,         num_heads: int = 4,         depth_confidence: float = 1.0,         width_confidence: float = 1...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `descriptor_decoder_dim`

Occurrences: 1

Context: ...         "keypoint_decoder_dim": 65,             "descriptor_decoder_dim": 64,             "keypoint_threshold": 0.005,   ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `descriptor_dim`

Occurrences: 12

Context: ... "border_removal_distance": 4,         },         descriptor_dim: int = 64,         num_layers: int = 2,         n...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `device_properties`

Occurrences: 3

Context: ..._equivalence(self, atol=1e-5, rtol=1e-5):         device_properties = get_device_properties()         if device_prope...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `encoder_hidden_sizes`

Occurrences: 1

Context: ...,         keypoint_detector_config={             "encoder_hidden_sizes": [32, 32, 64],             "decoder_hidden_size"...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `expected_attention_shape`

Occurrences: 2

Context: ...num_matches = outputs.mask.shape[-1]              expected_attention_shape = [self.model_tester.num_heads, maximum_num_match...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `expected_early_stopping_layer`

Occurrences: 6

Context: ...        device=torch_device,         )          # expected_early_stopping_layer = 2         # predicted_early_stopping_layer = to...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `expected_second_number_of_matches`

Occurrences: 3

Context: ...  # self.assertEqual(predicted_number_of_matches, expected_second_number_of_matches)          """         Because of inconsistencies ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `filter_threshold`

Occurrences: 5

Context: ...0,         width_confidence: float = 1.0,         filter_threshold: float = 0.1,         matching_threshold: float =...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...             model = LightGlueForKeypointMatching.from_pretrained(model_name)             self.assertIsNotNone(mode...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `from_pretrained_ids`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         from_pretrained_ids = ["ETH-CVG/lightglue_superpoint"]         for mo...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `functools`

Occurrences: 1

Context: ... the License. import inspect import unittest from functools import cached_property  from datasets import load...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._height, self.image_width])         config = self.get_config()         return config, pixel_values      def ge...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `get_device_properties`

Occurrences: 2

Context: ...GlueConfig from transformers.testing_utils import get_device_properties, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     has_attentions = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... ConfigTester(self, config_class=LightGlueConfig, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...g_class=LightGlueConfig, has_text_modality=False, hidden_size=37)      def test_config(self):         self.conf...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states             maximum_num_m...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `hidden_states_size`

Occurrences: 2

Context: ... self.model_tester.num_layers              for i, hidden_states_size in enumerate(hidden_states_sizes):               ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `hidden_states_sizes`

Occurrences: 2

Context: ...num_matches = outputs.mask.shape[-1]              hidden_states_sizes = [                 self.model_tester.descriptor_...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `image_height`

Occurrences: 4

Context: ...    batch_size=2,         image_width=80,         image_height=60,         keypoint_detector_config={           ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `image_width`

Occurrences: 4

Context: ...lf,         parent,         batch_size=2,         image_width=80,         image_height=60,         keypoint_det...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `inputs_dict`

Occurrences: 18

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...reason="LightGlueForKeypointMatching does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...sions and # limitations under the License. import inspect import unittest from functools import cached_prop...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `keypoint_decoder_dim`

Occurrences: 1

Context: ...          "decoder_hidden_size": 64,             "keypoint_decoder_dim": 65,             "descriptor_decoder_dim": 64,  ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `keypoint_detector_config`

Occurrences: 5

Context: ... image_width=80,         image_height=60,         keypoint_detector_config={             "encoder_hidden_sizes": [32, 32, 64...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `keypoint_threshold`

Occurrences: 1

Context: ...       "descriptor_decoder_dim": 64,             "keypoint_threshold": 0.005,             "max_keypoints": 256,       ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `lightglue_superpoint`

Occurrences: 7

Context: ...ed(self):         from_pretrained_ids = ["ETH-CVG/lightglue_superpoint"]         for model_name in from_pretrained_ids: ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...ools import cached_property  from datasets import load_dataset  from transformers.models.lightglue.configuration...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `matching_scores`

Occurrences: 7

Context: ...      self.parent.assertEqual(             result.matching_scores.shape,             (self.batch_size, 2, maximum_n...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `matching_threshold`

Occurrences: 5

Context: ...0,         filter_threshold: float = 0.1,         matching_threshold: float = 0.0,     ):         self.parent = parent...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `max_keypoints`

Occurrences: 1

Context: ...        "keypoint_threshold": 0.005,             "max_keypoints": 256,             "nms_radius": 4,             "...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `maximum_num_matches`

Occurrences: 10

Context: ...al()         result = model(pixel_values)         maximum_num_matches = result.mask.shape[-1]         self.parent.asser...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `model_class`

Occurrences: 17

Context: ...l_tester.prepare_config_and_inputs()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...            with torch.no_grad():                 model_inputs = self._prepare_for_class(inputs_dict, model_clas...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...ds = ["ETH-CVG/lightglue_superpoint"]         for model_name in from_pretrained_ids:             model = Light...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `model_tester`

Occurrences: 16

Context: ...entions = True      def setUp(self):         self.model_tester = LightGlueModelTester(self)         self.config_...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `nms_radius`

Occurrences: 1

Context: ...5,             "max_keypoints": 256,             "nms_radius": 4,             "border_removal_distance": 4,   ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...   num_hidden_layers=self.num_layers,             num_attention_heads=self.num_heads,             depth_confidence=self...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...m: int = 64,         num_layers: int = 2,         num_heads: int = 4,         depth_confidence: float = 1.0, ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...  descriptor_dim=self.descriptor_dim,             num_hidden_layers=self.num_layers,             num_attention_heads=...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...     },         descriptor_dim: int = 64,         num_layers: int = 2,         num_heads: int = 4,         dep...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             check_attention_output(input...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `output_hidden_states`

Occurrences: 9

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...htGlue expects a grayscale image as input         pixel_values = floats_tensor([self.batch_size, 2, 3, self.imag...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `predicted_early_stopping_layer`

Occurrences: 6

Context: ...    # expected_early_stopping_layer = 2         # predicted_early_stopping_layer = torch.max(outputs.prune[1]).item()         # se...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `predicted_number_of_matches`

Occurrences: 3

Context: ..._early_stopping_layer)         # self.assertEqual(predicted_number_of_matches, expected_second_number_of_matches)          """ ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ....matching_threshold = matching_threshold      def prepare_config_and_inputs(self):         # LightGlue expects a grayscale im...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...size, 2, maximum_num_matches),         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `prepare_imgs`

Occurrences: 5

Context: ...rtEqual(ValueError, cm.exception.__class__)   def prepare_imgs():     dataset = load_dataset("hf-internal-testin...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...rmers.testing_utils import get_device_properties, require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...tils import get_device_properties, require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...gs()         inputs = preprocessor(images=images, return_tensors="pt").to(torch_device)         with torch.no_grad...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ddings = False     has_attentions = True      def setUp(self):         self.model_tester = LightGlueModel...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_attention_outputs(self):         def check_attention_output(inputs_...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...fig_tester.check_config_arguments_init()      def test_batching_equivalence(self, atol=1e-5, rtol=1e-5):         device_prope...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.create_and_test...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...ching does not use feedforward chunking")     def test_feed_forward_chunking(self):         pass      @unittest.skip(reason="L...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_forward_labels_should_be_none`

Occurrences: 2

Context: ...erglue.test_modeling_superglue.SuperGlueModelTest.test_forward_labels_should_be_none     def test_forward_labels_should_be_none(self):...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference(self):         model = LightGlueForKeypointMatchi...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_inference_order_with_early_stop`

Occurrences: 1

Context: ...expected_matches_values1) < 4)      @slow     def test_inference_order_with_early_stop(self):         model = LightGlueForKeypointMatchi...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_inference_without_early_stop`

Occurrences: 1

Context: ...expected_matches_values1) < 4)      @slow     def test_inference_without_early_stop(self):         model = LightGlueForKeypointMatchi...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_inference_without_early_stop_and_keypoint_pruning`

Occurrences: 1

Context: ...expected_matches_values1) < 4)      @slow     def test_inference_without_early_stop_and_keypoint_pruning(self):         model = LightGlueForKeypointMatchi...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ointMatching does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="L...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...en_states_attentions(self):         pass      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...uts_dict, config, model_class)      @slow     def test_model_from_pretrained(self):         from_pretrained_ids = ["ETH-CVG/li...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="L...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_to...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_modeling_superglue`

Occurrences: 1

Context: ...(model)      # Copied from tests.models.superglue.test_modeling_superglue.SuperGlueModelTest.test_forward_labels_should_be_...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...classes = () if is_torch_available() else ()      test_resize_embeddings = False     has_attentions = True      def setUp(...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...utput any loss term in the forward pass")     def test_retain_grad_hidden_states_attentions(self):         pass      def test_model(self):   ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...lueForKeypointMatching is not trainable")     def test_training(self):         pass      @unittest.skip(reason="L...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...lueForKeypointMatching is not trainable")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="L...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...lueForKeypointMatching is not trainable")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(reason="L...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...lueForKeypointMatching is not trainable")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="L...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ightglue import LightGlueConfig from transformers.testing_utils import get_device_properties, require_torch, requ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `tests.models.superglue.test_modeling_superglue.SuperGlueModelTest.test_forward_labels_should_be_none`

Occurrences: 1

Context: ...   self.assertIsNotNone(model)      # Copied from tests.models.superglue.test_modeling_superglue.SuperGlueModelTest.test_forward_labels_should_be_none     def test_forward_labels_should_be_none(self):...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `torch`

Occurrences: 57

Context: ...oats_tensor   if is_torch_available():     import torch      from transformers import LightGlueForKeypoin...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `torch_device`

Occurrences: 25

Context: ..._properties, require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...property  from datasets import load_dataset  from transformers.models.lightglue.configuration_lightglue import L...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `transformers.models.lightglue.configuration_lightglue`

Occurrences: 1

Context: ...property  from datasets import load_dataset  from transformers.models.lightglue.configuration_lightglue import LightGlueConfig from transformers.testing_...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nfiguration_lightglue import LightGlueConfig from transformers.testing_utils import get_device_properties, require_torch, requ...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `unittest`

Occurrences: 11

Context: ...itations under the License. import inspect import unittest from functools import cached_property  from datas...

[View in documentation](test_modeling_lightglue.py_docs.md)

### `width_confidence`

Occurrences: 6

Context: ...4,         depth_confidence: float = 1.0,         width_confidence: float = 1.0,         filter_threshold: float = 0...

[View in documentation](test_modeling_lightglue.py_docs.md)

