# Keywords: test_modeling_superglue.py

**File**: `tests/models/superglue/test_modeling_superglue.py`
**Keywords extracted**: 140

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import AutoImageProcessor   class SuperGlueModelTester:     def __init__(  ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_superglue.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_superglue.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_torch_available():     imp...

[View in documentation](test_modeling_superglue.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `SuperGlue`

Occurrences: 4

Context: ...   def prepare_config_and_inputs(self):         # SuperGlue expects a grayscale image as input         pixel_...

[View in documentation](test_modeling_superglue.py_docs.md)

### `SuperGlueConfig`

Occurrences: 3

Context: ...s.models.superglue.configuration_superglue import SuperGlueConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_superglue.py_docs.md)

### `SuperGlueForKeypointMatching`

Occurrences: 12

Context: ...):     import torch      from transformers import SuperGlueForKeypointMatching  if is_vision_available():     from transformers ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `SuperGlueModelIntegrationTest`

Occurrences: 1

Context: ..., image2]]   @require_torch @require_vision class SuperGlueModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `SuperGlueModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SuperGlueModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_superglue.py_docs.md)

### `SuperGlueModelTester`

Occurrences: 2

Context: ...om transformers import AutoImageProcessor   class SuperGlueModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `SuperPoint`

Occurrences: 1

Context: ...here are less strict. SuperGlue relies         on SuperPoint, which may, depending on CUDA version, return dif...

[View in documentation](test_modeling_superglue.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ass SuperGlueModelTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (SuperGlueForKeypointMa...

[View in documentation](test_modeling_superglue.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...28, 128))                  with self.assertRaises(ValueError) as cm:                     model(**model_inputs)...

[View in documentation](test_modeling_superglue.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...geProcessor   class SuperGlueModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_superglue.py_docs.md)

### `all_model_classes`

Occurrences: 6

Context: ...delTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (SuperGlueForKeypointMatching,) if is_torch_ava...

[View in documentation](test_modeling_superglue.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_superglue.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...f __init__(         self,         parent,         batch_size=2,         image_width=80,         image_height=6...

[View in documentation](test_modeling_superglue.py_docs.md)

### `batched_input`

Occurrences: 2

Context: ...ax(torch.abs(tensor1 - tensor2))          config, batched_input = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_superglue.py_docs.md)

### `batched_input_prepared`

Occurrences: 3

Context: ...    model_name = model_class.__name__             batched_input_prepared = self._prepare_for_class(batched_input, model_cl...

[View in documentation](test_modeling_superglue.py_docs.md)

### `batched_object`

Occurrences: 9

Context: ...81539481         """          def recursive_check(batched_object, single_row_object, model_name, key):            ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `batched_object_value`

Occurrences: 4

Context: ...tched_object, (list, tuple)):                 for batched_object_value, single_row_object_value in zip(batched_object, s...

[View in documentation](test_modeling_superglue.py_docs.md)

### `batched_row`

Occurrences: 5

Context: ...index in single_row_object.shape]                 batched_row = batched_object[slice_ids]                 self....

[View in documentation](test_modeling_superglue.py_docs.md)

### `border_removal_distance`

Occurrences: 1

Context: ...                "nms_radius": 4,                 "border_removal_distance": 4,             }         self.parent = parent  ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...ort inspect import unittest from functools import cached_property  from datasets import load_dataset  from transfor...

[View in documentation](test_modeling_superglue.py_docs.md)

### `check_attention_output`

Occurrences: 3

Context: ...    def test_attention_outputs(self):         def check_attention_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_superglue.py_docs.md)

### `check_config_arguments_init`

Occurrences: 1

Context: ..._init_without_params()         self.config_tester.check_config_arguments_init()      @unittest.skip(reason="SuperGlueForKeypoin...

[View in documentation](test_modeling_superglue.py_docs.md)

### `check_config_can_be_init_without_params`

Occurrences: 1

Context: ...nfig_with_num_labels()         self.config_tester.check_config_can_be_init_without_params()         self.config_tester.check_config_argumen...

[View in documentation](test_modeling_superglue.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_superglue.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_superglue.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=SuperGlueConfig, has_text_modality=False, hidden_...

[View in documentation](test_modeling_superglue.py_docs.md)

### `config_tester`

Occurrences: 7

Context: ..._tester = SuperGlueModelTester(self)         self.config_tester = ConfigTester(self, config_class=SuperGlueConfig...

[View in documentation](test_modeling_superglue.py_docs.md)

### `configuration_superglue`

Occurrences: 1

Context: ... load_dataset  from transformers.models.superglue.configuration_superglue import SuperGlueConfig from transformers.testing_...

[View in documentation](test_modeling_superglue.py_docs.md)

### `cosine_similarity`

Occurrences: 1

Context: ...     zeros which causes the test to fail, because cosine_similarity of two zero tensors is 0.         Discussed here ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...shold=self.matching_threshold,         )      def create_and_check_model(self, config, pixel_values):         model = Supe...

[View in documentation](test_modeling_superglue.py_docs.md)

### `create_and_test_config_from_and_save_pretrained`

Occurrences: 1

Context: ..._config_to_json_file()         self.config_tester.create_and_test_config_from_and_save_pretrained()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_superglue.py_docs.md)

### `create_and_test_config_to_json_file`

Occurrences: 1

Context: ...onfig_to_json_string()         self.config_tester.create_and_test_config_to_json_file()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_superglue.py_docs.md)

### `create_and_test_config_to_json_string`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.create_and_test_config_to_json_string()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_superglue.py_docs.md)

### `create_and_test_config_with_num_labels`

Occurrences: 1

Context: ..._and_save_pretrained()         self.config_tester.create_and_test_config_with_num_labels()         self.config_tester.check_config_can_be_...

[View in documentation](test_modeling_superglue.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ttest from functools import cached_property  from datasets import load_dataset  from transformers.models.sup...

[View in documentation](test_modeling_superglue.py_docs.md)

### `decoder_hidden_size`

Occurrences: 1

Context: ...encoder_hidden_sizes": [32, 64],                 "decoder_hidden_size": 64,                 "keypoint_decoder_dim": 65,...

[View in documentation](test_modeling_superglue.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return (             AutoImageProc...

[View in documentation](test_modeling_superglue.py_docs.md)

### `descriptor_decoder_dim`

Occurrences: 1

Context: ...     "keypoint_decoder_dim": 65,                 "descriptor_decoder_dim": 64,                 "keypoint_threshold": 0.005...

[View in documentation](test_modeling_superglue.py_docs.md)

### `encoder_hidden_sizes`

Occurrences: 1

Context: ...    keypoint_detector_config = {                 "encoder_hidden_sizes": [32, 64],                 "decoder_hidden_size"...

[View in documentation](test_modeling_superglue.py_docs.md)

### `equivalence`

Occurrences: 3

Context: ...            self.assertTrue(                     (equivalence(batched_row, single_row_object)) <= 1e-03,       ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_superglue.py_docs.md)

### `expected_attention_shape`

Occurrences: 2

Context: ...num_matches = outputs.mask.shape[-1]              expected_attention_shape = [                 self.model_tester.num_attenti...

[View in documentation](test_modeling_superglue.py_docs.md)

### `expected_matches_values`

Occurrences: 2

Context: ...         expected_number_of_matches = 282         expected_matches_values = torch.tensor([125,630,137,138,136,143,135,-1,-1...

[View in documentation](test_modeling_superglue.py_docs.md)

### `expected_matching_scores_values`

Occurrences: 2

Context: ...dicted_matches_values.device)  # fmt:skip         expected_matching_scores_values = torch.tensor([0.9899,0.0033,0.9897,0.9889,0.987...

[View in documentation](test_modeling_superglue.py_docs.md)

### `expected_number_of_matches`

Occurrences: 2

Context: ...ues = outputs.matching_scores[0, 0, :20]          expected_number_of_matches = 282         expected_matches_values = torch.ten...

[View in documentation](test_modeling_superglue.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...             model = SuperGlueForKeypointMatching.from_pretrained(model_name)             self.assertIsNotNone(mode...

[View in documentation](test_modeling_superglue.py_docs.md)

### `from_pretrained_ids`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         from_pretrained_ids = ["magic-leap-community/superglue_indoor", "magi...

[View in documentation](test_modeling_superglue.py_docs.md)

### `functools`

Occurrences: 1

Context: ... the License. import inspect import unittest from functools import cached_property  from datasets import load...

[View in documentation](test_modeling_superglue.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._height, self.image_width])         config = self.get_config()         return config, pixel_values      def ge...

[View in documentation](test_modeling_superglue.py_docs.md)

### `gnn_layers_types`

Occurrences: 6

Context: ...oint_encoder_sizes: list[int] = [32, 64],         gnn_layers_types: list[str] = ["self", "cross"] * 2,         num_a...

[View in documentation](test_modeling_superglue.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     has_attentions = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_superglue.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... ConfigTester(self, config_class=SuperGlueConfig, has_text_modality=False, hidden_size=64)      def test_config(self)...

[View in documentation](test_modeling_superglue.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...0,         keypoint_detector_config=None,         hidden_size: int = 64,         keypoint_encoder_sizes: list[i...

[View in documentation](test_modeling_superglue.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states             maximum_num_m...

[View in documentation](test_modeling_superglue.py_docs.md)

### `hidden_states_size`

Occurrences: 2

Context: ...idden_size] * 2             )              for i, hidden_states_size in enumerate(hidden_states_sizes):               ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `hidden_states_sizes`

Occurrences: 2

Context: ...num_matches = outputs.mask.shape[-1]              hidden_states_sizes = (                 self.model_tester.keypoint_en...

[View in documentation](test_modeling_superglue.py_docs.md)

### `image_height`

Occurrences: 4

Context: ...    batch_size=2,         image_width=80,         image_height=60,         keypoint_detector_config=None,       ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `image_width`

Occurrences: 4

Context: ...lf,         parent,         batch_size=2,         image_width=80,         image_height=60,         keypoint_det...

[View in documentation](test_modeling_superglue.py_docs.md)

### `inputs_dict`

Occurrences: 18

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_superglue.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...reason="SuperGlueForKeypointMatching does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...sions and # limitations under the License. import inspect import unittest from functools import cached_prop...

[View in documentation](test_modeling_superglue.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_superglue.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_superglue.py_docs.md)

### `keypoint_decoder_dim`

Occurrences: 1

Context: ...      "decoder_hidden_size": 64,                 "keypoint_decoder_dim": 65,                 "descriptor_decoder_dim": 6...

[View in documentation](test_modeling_superglue.py_docs.md)

### `keypoint_detector_config`

Occurrences: 7

Context: ... image_width=80,         image_height=60,         keypoint_detector_config=None,         hidden_size: int = 64,         keyp...

[View in documentation](test_modeling_superglue.py_docs.md)

### `keypoint_encoder_sizes`

Occurrences: 6

Context: ...nfig=None,         hidden_size: int = 64,         keypoint_encoder_sizes: list[int] = [32, 64],         gnn_layers_types: ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `keypoint_threshold`

Occurrences: 1

Context: ...   "descriptor_decoder_dim": 64,                 "keypoint_threshold": 0.005,                 "max_keypoints": 256,   ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...ools import cached_property  from datasets import load_dataset  from transformers.models.superglue.configuration...

[View in documentation](test_modeling_superglue.py_docs.md)

### `matching_scores`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.matching_scores.shape,             (self.batch_size, 2, maximum_n...

[View in documentation](test_modeling_superglue.py_docs.md)

### `matching_threshold`

Occurrences: 5

Context: ...,         sinkhorn_iterations: int = 100,         matching_threshold: float = 0.2,     ):         if keypoint_detector...

[View in documentation](test_modeling_superglue.py_docs.md)

### `max_keypoints`

Occurrences: 1

Context: ...    "keypoint_threshold": 0.005,                 "max_keypoints": 256,                 "nms_radius": 4,          ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `maximum_num_matches`

Occurrences: 9

Context: ...al()         result = model(pixel_values)         maximum_num_matches = result.mask.shape[-1]         self.parent.asser...

[View in documentation](test_modeling_superglue.py_docs.md)

### `model_batched_output`

Occurrences: 6

Context: ...            with torch.no_grad():                 model_batched_output = model(**batched_input_prepared)                ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `model_class`

Occurrences: 21

Context: ...l_tester.prepare_config_and_inputs()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_superglue.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...            with torch.no_grad():                 model_inputs = self._prepare_for_class(inputs_dict, model_clas...

[View in documentation](test_modeling_superglue.py_docs.md)

### `model_name`

Occurrences: 12

Context: ...ic-leap-community/superglue_outdoor"]         for model_name in from_pretrained_ids:             model = Super...

[View in documentation](test_modeling_superglue.py_docs.md)

### `model_output`

Occurrences: 2

Context: ...Tensor):                 model_batched_output = {"model_output": model_batched_output}                 model_row...

[View in documentation](test_modeling_superglue.py_docs.md)

### `model_row_output`

Occurrences: 4

Context: ...= model(**batched_input_prepared)                 model_row_output = model(**single_row_input)              if isins...

[View in documentation](test_modeling_superglue.py_docs.md)

### `model_tester`

Occurrences: 16

Context: ...entions = True      def setUp(self):         self.model_tester = SuperGlueModelTester(self)         self.config_...

[View in documentation](test_modeling_superglue.py_docs.md)

### `nms_radius`

Occurrences: 1

Context: ...           "max_keypoints": 256,                 "nms_radius": 4,                 "border_removal_distance": 4...

[View in documentation](test_modeling_superglue.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_superglue.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...types: list[str] = ["self", "cross"] * 2,         num_attention_heads: int = 4,         sinkhorn_iterations: int = 100,...

[View in documentation](test_modeling_superglue.py_docs.md)

### `output_attentions`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             check_attention_output(input...

[View in documentation](test_modeling_superglue.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_superglue.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...erGlue expects a grayscale image as input         pixel_values = floats_tensor([self.batch_size, 2, 3, self.imag...

[View in documentation](test_modeling_superglue.py_docs.md)

### `predicted_matches_values`

Occurrences: 4

Context: ...h.sum(outputs.matches[0][0] != -1).item()         predicted_matches_values = outputs.matches[0, 0, :30]         predicted_ma...

[View in documentation](test_modeling_superglue.py_docs.md)

### `predicted_matching_scores_values`

Occurrences: 2

Context: ...tches_values = outputs.matches[0, 0, :30]         predicted_matching_scores_values = outputs.matching_scores[0, 0, :20]          exp...

[View in documentation](test_modeling_superglue.py_docs.md)

### `predicted_number_of_matches`

Occurrences: 2

Context: ...den_states=True, output_attentions=True)          predicted_number_of_matches = torch.sum(outputs.matches[0][0] != -1).item()  ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ....matching_threshold = matching_threshold      def prepare_config_and_inputs(self):         # SuperGlue expects a grayscale im...

[View in documentation](test_modeling_superglue.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...size, 2, maximum_num_matches),         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_superglue.py_docs.md)

### `prepare_imgs`

Occurrences: 2

Context: ...y], model_row_output[key], model_name, key)   def prepare_imgs():     dataset = load_dataset("hf-internal-testin...

[View in documentation](test_modeling_superglue.py_docs.md)

### `recursive_check`

Occurrences: 4

Context: ...#issuecomment-2481539481         """          def recursive_check(batched_object, single_row_object, model_name, ke...

[View in documentation](test_modeling_superglue.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...GlueConfig from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_superglue.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_superglue.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...gs()         inputs = preprocessor(images=images, return_tensors="pt").to(torch_device)         with torch.no_grad...

[View in documentation](test_modeling_superglue.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ddings = False     has_attentions = True      def setUp(self):         self.model_tester = SuperGlueModel...

[View in documentation](test_modeling_superglue.py_docs.md)

### `single_batch_shape`

Occurrences: 2

Context: ... value.shape[0] == batch_size                     single_batch_shape = value.shape[0] // batch_size                   ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `single_row_input`

Occurrences: 4

Context: ...h_size = self.model_tester.batch_size             single_row_input = {}             for key, value in batched_input_...

[View in documentation](test_modeling_superglue.py_docs.md)

### `single_row_object`

Occurrences: 8

Context: ... """          def recursive_check(batched_object, single_row_object, model_name, key):             if isinstance(batc...

[View in documentation](test_modeling_superglue.py_docs.md)

### `single_row_object_value`

Occurrences: 4

Context: ...uple)):                 for batched_object_value, single_row_object_value in zip(batched_object, single_row_object):       ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `sinkhorn_iterations`

Occurrences: 5

Context: ... 2,         num_attention_heads: int = 4,         sinkhorn_iterations: int = 100,         matching_threshold: float = 0...

[View in documentation](test_modeling_superglue.py_docs.md)

### `slice_ids`

Occurrences: 2

Context: ...(N, M) would need to index [0, 0]                 slice_ids = [slice(0, index) for index in single_row_object...

[View in documentation](test_modeling_superglue.py_docs.md)

### `superglue_indoor`

Occurrences: 1

Context: ...     from_pretrained_ids = ["magic-leap-community/superglue_indoor", "magic-leap-community/superglue_outdoor"]      ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `superglue_outdoor`

Occurrences: 3

Context: ...ommunity/superglue_indoor", "magic-leap-community/superglue_outdoor"]         for model_name in from_pretrained_ids: ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_attention_outputs(self):         def check_attention_output(inputs_...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...qual(ValueError, cm.exception.__class__)      def test_batching_equivalence(self):         """         Overwriting ModelTeste...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...has_text_modality=False, hidden_size=64)      def test_config(self):         self.config_tester.create_and_test...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...ching does not use feedforward chunking")     def test_feed_forward_chunking(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_forward_labels_should_be_none`

Occurrences: 1

Context: ...             self.assertIsNotNone(model)      def test_forward_labels_should_be_none(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...           else None         )      @slow     def test_inference(self):         model = SuperGlueForKeypointMatchi...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ointMatching does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...en_states_attentions(self):         pass      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...uts_dict, config, model_class)      @slow     def test_model_from_pretrained(self):         from_pretrained_ids = ["magic-leap...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_to...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...ntMatching,) if is_torch_available() else ()      test_resize_embeddings = False     has_attentions = True      def setUp(...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...utput any loss term in the forward pass")     def test_retain_grad_hidden_states_attentions(self):         pass      def test_model(self):   ...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...lueForKeypointMatching is not trainable")     def test_training(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...lueForKeypointMatching is not trainable")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...lueForKeypointMatching is not trainable")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_superglue.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...lueForKeypointMatching is not trainable")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_superglue.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...uperglue import SuperGlueConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_superglue.py_docs.md)

### `torch`

Occurrences: 26

Context: ...oats_tensor   if is_torch_available():     import torch      from transformers import SuperGlueForKeypoin...

[View in documentation](test_modeling_superglue.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_superglue.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...property  from datasets import load_dataset  from transformers.models.superglue.configuration_superglue import S...

[View in documentation](test_modeling_superglue.py_docs.md)

### `transformers.models.superglue.configuration_superglue`

Occurrences: 1

Context: ...property  from datasets import load_dataset  from transformers.models.superglue.configuration_superglue import SuperGlueConfig from transformers.testing_...

[View in documentation](test_modeling_superglue.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nfiguration_superglue import SuperGlueConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_superglue.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_superglue.py_docs.md)

### `unittest`

Occurrences: 11

Context: ...itations under the License. import inspect import unittest from functools import cached_property  from datas...

[View in documentation](test_modeling_superglue.py_docs.md)

