# Keywords: test_modeling_efficientloftr.py

**File**: `tests/models/efficientloftr/test_modeling_efficientloftr.py`
**Keywords extracted**: 141

---

## Keyword Index

### `AssertionError`

Occurrences: 2

Context: ... atol=atol, rtol=rtol)                     except AssertionError as e:                         msg = f"Batched and...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import AutoImageProcessor   class EfficientLoFTRModelTester:     def __init...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRConfig`

Occurrences: 3

Context: ...t  from transformers.models.efficientloftr import EfficientLoFTRConfig, EfficientLoFTRModel from transformers.testing_ut...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRForKeypointMatching`

Occurrences: 12

Context: ...):     import torch      from transformers import EfficientLoFTRForKeypointMatching  if is_vision_available():     from transformers ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRModelIntegrationTest`

Occurrences: 1

Context: ..., image2]]   @require_torch @require_vision class EfficientLoFTRModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class EfficientLoFTRModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRModelTester`

Occurrences: 2

Context: ...om transformers import AutoImageProcessor   class EfficientLoFTRModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_torch_available():     imp...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `SuperGlue`

Occurrences: 2

Context: ...         Similarly to the problem discussed about SuperGlue implementation         [here](https://github.com/...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...fficientLoFTRModelTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (EfficientLoFTRForKeypo...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...28, 128))                  with self.assertRaises(ValueError) as cm:                     model(**model_inputs)...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...cessor   class EfficientLoFTRModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `all_model_classes`

Occurrences: 6

Context: ...delTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (EfficientLoFTRForKeypointMatching, EfficientLo...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...       try:                         torch.testing.assert_close(batched_row, single_row_object, atol=atol, rtol=r...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...ined(             "zju-community/efficientloftr", attn_implementation="eager"         ).to(torch_device)         prepro...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...f __init__(         self,         parent,         batch_size=2,         image_width=6,  # need to be a multipl...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `batched_input`

Occurrences: 3

Context: ...       raise AssertionError(msg)          config, batched_input = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `batched_input_prepared`

Occurrences: 3

Context: ...d_inputs_for_model_class(model_class)             batched_input_prepared = self._prepare_for_class(batched_input, model_cl...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `batched_object`

Occurrences: 10

Context: ...n number         """          def recursive_check(batched_object, single_row_object, model_name, key):            ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `batched_object_value`

Occurrences: 4

Context: ...tched_object, (list, tuple)):                 for batched_object_value, single_row_object_value in zip(batched_object, s...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `batched_row`

Occurrences: 7

Context: ...index in single_row_object.shape]                 batched_row = batched_object[slice_ids]                 if ke...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...ort inspect import unittest from functools import cached_property, reduce  from datasets import load_dataset  from ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `check_attention_output`

Occurrences: 3

Context: ...    def test_attention_outputs(self):         def check_attention_output(inputs_dict, config, model_class):             co...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `check_config_arguments_init`

Occurrences: 1

Context: ..._init_without_params()         self.config_tester.check_config_arguments_init()      @unittest.skip(reason="EfficientLoFTRForKe...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `check_config_can_be_init_without_params`

Occurrences: 1

Context: ...nfig_with_num_labels()         self.config_tester.check_config_can_be_init_without_params()         self.config_tester.check_config_argumen...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `coarse_matching_border_removal`

Occurrences: 5

Context: ...= 0.0,         fine_kernel_size: int = 2,         coarse_matching_border_removal: int = 0,     ):         self.parent = parent    ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `coarse_matching_threshold`

Occurrences: 5

Context: ...: int = 8,         hidden_size: int = 16,         coarse_matching_threshold: float = 0.0,         fine_kernel_size: int = 2, ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=EfficientLoFTRConfig, has_text_modality=False)   ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `config_tester`

Occurrences: 7

Context: ...er = EfficientLoFTRModelTester(self)         self.config_tester = ConfigTester(self, config_class=EfficientLoFTRC...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `cos_similarity`

Occurrences: 1

Context: ...rts from zero-init queries to decoder, leading to cos_similarity = `nan`                 if hasattr(self, "zero_in...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...el_size=self.fine_kernel_size,         )      def create_and_check_model(self, config, pixel_values):         model = Effi...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `create_and_test_config_from_and_save_pretrained`

Occurrences: 1

Context: ..._config_to_json_file()         self.config_tester.create_and_test_config_from_and_save_pretrained()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `create_and_test_config_to_json_file`

Occurrences: 1

Context: ...onfig_to_json_string()         self.config_tester.create_and_test_config_to_json_file()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `create_and_test_config_to_json_string`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.create_and_test_config_to_json_string()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `create_and_test_config_with_num_labels`

Occurrences: 1

Context: ..._and_save_pretrained()         self.config_tester.create_and_test_config_with_num_labels()         self.config_tester.check_config_can_be_...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...om functools import cached_property, reduce  from datasets import load_dataset  from transformers.models.eff...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ...  if hasattr(self, "zero_init_hidden_state") and "decoder_hidden_states" in key:                     model_batched_output...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return AutoImageProcessor.from_pre...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `expected_attention_shape`

Occurrences: 2

Context: ..._width // total_stride             )              expected_attention_shape = [                 self.model_tester.num_attenti...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `expected_matches_shape`

Occurrences: 2

Context: ...        expected_number_of_matches = 4800         expected_matches_shape = torch.Size((len(images), 2, expected_number_of_...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `expected_matching_scores_shape`

Occurrences: 2

Context: ...(images), 2, expected_number_of_matches))         expected_matching_scores_shape = torch.Size((len(images), 2, expected_number_of_...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `expected_num_hidden_states`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_hidden_states = len(self.model_tester.stage_num_blocks) + 1    ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `expected_number_of_matches`

Occurrences: 3

Context: ...matching_scores = predicted_top10.values          expected_number_of_matches = 4800         expected_matches_shape = torch.Siz...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `fine_fusion_dims`

Occurrences: 1

Context: ...t] = [16, 16],  # need to be >= 2 to make `config.fine_fusion_dims > 0`         stage_stride: list[int] = [2, 1],   ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `fine_kernel_size`

Occurrences: 5

Context: ...  coarse_matching_threshold: float = 0.0,         fine_kernel_size: int = 2,         coarse_matching_border_removal:...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...        model = EfficientLoFTRForKeypointMatching.from_pretrained(model_name)             self.assertIsNotNone(mode...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `from_pretrained_ids`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         from_pretrained_ids = ["zju-community/efficientloftr"]         for mo...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `functools`

Occurrences: 1

Context: ... the License. import inspect import unittest from functools import cached_property, reduce  from datasets imp...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._height, self.image_width])         config = self.get_config()         return config, pixel_values      def ge...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     has_attentions = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...igTester(self, config_class=EfficientLoFTRConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ... 2,         num_attention_heads: int = 8,         hidden_size: int = 16,         coarse_matching_threshold: flo...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `image_height`

Occurrences: 6

Context: ...le of `stage_stride[0] * stage_stride[1]`         image_height=4,  # need to be a multiple of `stage_stride[0] *...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `image_width`

Occurrences: 6

Context: ...lf,         parent,         batch_size=2,         image_width=6,  # need to be a multiple of `stage_stride[0] *...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `inputs_dict`

Occurrences: 18

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...n="EfficientLoFTRForKeypointMatching does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...sions and # limitations under the License. import inspect import unittest from functools import cached_prop...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ...lly different results)             elif not torch.is_floating_point(batched_object):                 return          ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `kv_aggregation_kernel_size`

Occurrences: 5

Context: ...      q_aggregation_kernel_size: int = 1,         kv_aggregation_kernel_size: int = 1,         q_aggregation_stride: int = 1, ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `kv_aggregation_stride`

Occurrences: 5

Context: ...1,         q_aggregation_stride: int = 1,         kv_aggregation_stride: int = 1,         num_attention_layers: int = 2, ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...ort cached_property, reduce  from datasets import load_dataset  from transformers.models.efficientloftr import E...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `matching_scores`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.matching_scores.shape,             (self.batch_size, 2, maximum_n...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `maximum_num_matches`

Occurrences: 4

Context: ...al()         result = model(pixel_values)         maximum_num_matches = result.matches.shape[-1]         self.parent.as...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `model_batched_output`

Occurrences: 8

Context: ...            with torch.no_grad():                 model_batched_output = model(**batched_input_prepared)                ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `model_class`

Occurrences: 22

Context: ...l_tester.prepare_config_and_inputs()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...            with torch.no_grad():                 model_inputs = self._prepare_for_class(inputs_dict, model_clas...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `model_name`

Occurrences: 12

Context: ...ds = ["zju-community/efficientloftr"]         for model_name in from_pretrained_ids:             model = Effic...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `model_output`

Occurrences: 2

Context: ...Tensor):                 model_batched_output = {"model_output": model_batched_output}                 model_row...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `model_row_output`

Occurrences: 6

Context: ...= model(**batched_input_prepared)                 model_row_output = model(**single_row_input)              if isins...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `model_tester`

Occurrences: 17

Context: ...entions = True      def setUp(self):         self.model_tester = EfficientLoFTRModelTester(self)         self.co...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...1,         num_attention_layers: int = 2,         num_attention_heads: int = 8,         hidden_size: int = 16,         ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `num_attention_layers`

Occurrences: 5

Context: ...,         kv_aggregation_stride: int = 1,         num_attention_layers: int = 2,         num_attention_heads: int = 8,  ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `out_features`

Occurrences: 5

Context: ...    stage_num_blocks: list[int] = [1, 1],         out_features: list[int] = [16, 16],  # need to be >= 2 to make...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `output_attentions`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             check_attention_output(input...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...tLoFTR expects a grayscale image as input         pixel_values = floats_tensor([self.batch_size, 2, 3, self.imag...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...self.fine_kernel_size = fine_kernel_size      def prepare_config_and_inputs(self):         # EfficientLoFTR expects a graysca...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...size, 2, maximum_num_matches),         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `prepare_config_and_inputs_for_model_class`

Occurrences: 2

Context: ...name__             if hasattr(self.model_tester, "prepare_config_and_inputs_for_model_class"):                 config, batched_input = self.m...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `prepare_imgs`

Occurrences: 2

Context: ...y], model_row_output[key], model_name, key)   def prepare_imgs():     dataset = load_dataset("hf-internal-testin...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `q_aggregation_kernel_size`

Occurrences: 5

Context: ...        stage_stride: list[int] = [2, 1],         q_aggregation_kernel_size: int = 1,         kv_aggregation_kernel_size: int...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `q_aggregation_stride`

Occurrences: 5

Context: ...     kv_aggregation_kernel_size: int = 1,         q_aggregation_stride: int = 1,         kv_aggregation_stride: int = 1,...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `recursive_check`

Occurrences: 4

Context: ...than a TODO given number         """          def recursive_check(batched_object, single_row_object, model_name, ke...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...odel from transformers.testing_utils import (     require_torch,     require_vision,     set_config_for_less_flak...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_vision,     set_config_for_less_flaky_test,     set_mode...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...gs()         inputs = preprocessor(images=images, return_tensors="pt").to(torch_device)         with torch.no_grad...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ddings = False     has_attentions = True      def setUp(self):         self.model_tester = EfficientLoFTR...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `set_config_for_less_flaky_test`

Occurrences: 2

Context: ...port (     require_torch,     require_vision,     set_config_for_less_flaky_test,     set_model_for_less_flaky_test,     slow,    ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `set_model_for_less_flaky_test`

Occurrences: 2

Context: ...e_vision,     set_config_for_less_flaky_test,     set_model_for_less_flaky_test,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `single_batch_shape`

Occurrences: 2

Context: ... value.shape[0] == batch_size                     single_batch_shape = value.shape[0] // batch_size                   ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `single_row_input`

Occurrences: 4

Context: ...h_size = self.model_tester.batch_size             single_row_input = {}             for key, value in batched_input_...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `single_row_object`

Occurrences: 11

Context: ... """          def recursive_check(batched_object, single_row_object, model_name, key):             if isinstance(batc...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `single_row_object_value`

Occurrences: 4

Context: ...uple)):                 for batched_object_value, single_row_object_value in zip(batched_object, single_row_object):       ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `slice_ids`

Occurrences: 2

Context: ...(N, M) would need to index [0, 0]                 slice_ids = [slice(0, index) for index in single_row_object...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `stage_num_blocks`

Occurrences: 6

Context: ...le of `stage_stride[0] * stage_stride[1]`         stage_num_blocks: list[int] = [1, 1],         out_features: list[i...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `stage_stride`

Occurrences: 10

Context: ...      image_width=6,  # need to be a multiple of `stage_stride[0] * stage_stride[1]`         image_height=4,  # ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_attention_outputs(self):         def check_attention_output(inputs_...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ...qual(ValueError, cm.exception.__class__)      def test_batching_equivalence(self, atol=1e-5, rtol=1e-5):         """         ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...entLoFTRConfig, has_text_modality=False)      def test_config(self):         self.config_tester.create_and_test...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...ching does not use feedforward chunking")     def test_feed_forward_chunking(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_forward_labels_should_be_none`

Occurrences: 1

Context: ...             self.assertIsNotNone(model)      def test_forward_labels_should_be_none(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference(self):         model = EfficientLoFTRForKeypointM...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ointMatching does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...en_states_attentions(self):         pass      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...uts_dict, config, model_class)      @slow     def test_model_from_pretrained(self):         from_pretrained_ids = ["zju-commun...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_to...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...tLoFTRModel) if is_torch_available() else ()      test_resize_embeddings = False     has_attentions = True      def setUp(...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...utput any loss term in the forward pass")     def test_retain_grad_hidden_states_attentions(self):         pass      def test_model(self):   ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...FTRForKeypointMatching is not trainable")     def test_training(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...FTRForKeypointMatching is not trainable")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...FTRForKeypointMatching is not trainable")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...FTRForKeypointMatching is not trainable")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...oFTRConfig, EfficientLoFTRModel from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `torch`

Occurrences: 28

Context: ...oats_tensor   if is_torch_available():     import torch      from transformers import EfficientLoFTRForKe...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...     set_model_for_less_flaky_test,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `total_stride`

Occurrences: 3

Context: ...      attentions = outputs.attentions             total_stride = reduce(lambda a, b: a * b, config.stage_stride)...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `transformers`

Occurrences: 6

Context: ..., reduce  from datasets import load_dataset  from transformers.models.efficientloftr import EfficientLoFTRConfig...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `transformers.models.efficientloftr`

Occurrences: 1

Context: ..., reduce  from datasets import load_dataset  from transformers.models.efficientloftr import EfficientLoFTRConfig, EfficientLoFTRModel ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rt EfficientLoFTRConfig, EfficientLoFTRModel from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ss_flaky_test,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `unittest`

Occurrences: 11

Context: ...itations under the License. import inspect import unittest from functools import cached_property, reduce  fr...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `zero`

Occurrences: 1

Context: ...atched_output:                 # DETR starts from zero-init queries to decoder, leading to cos_similarit...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

### `zero_init_hidden_state`

Occurrences: 1

Context: ...ilarity = `nan`                 if hasattr(self, "zero_init_hidden_state") and "decoder_hidden_states" in key:            ...

[View in documentation](test_modeling_efficientloftr.py_docs.md)

