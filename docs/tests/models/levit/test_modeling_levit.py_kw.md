# Keywords: test_modeling_levit.py

**File**: `tests/models/levit/test_modeling_levit.py`
**Keywords extracted**: 128

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_levit.py_docs.md)

### `Expectations`

Occurrences: 2

Context: ..._available from transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_levit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_levit.py_docs.md)

### `Image`

Occurrences: 2

Context: ...)   if is_vision_available():     from PIL import Image      from transformers import LevitImageProcessor...

[View in documentation](test_modeling_levit.py_docs.md)

### `LevitConfig`

Occurrences: 3

Context: ...math import ceil, floor  from transformers import LevitConfig from transformers.file_utils import is_torch_avai...

[View in documentation](test_modeling_levit.py_docs.md)

### `LevitConfigTester`

Occurrences: 1

Context: ...m transformers import LevitImageProcessor   class LevitConfigTester(ConfigTester):     def create_and_test_config_com...

[View in documentation](test_modeling_levit.py_docs.md)

### `LevitForImageClassification`

Occurrences: 4

Context: ...ort torch      from transformers import (         LevitForImageClassification,         LevitForImageClassificationWithTeacher, ...

[View in documentation](test_modeling_levit.py_docs.md)

### `LevitForImageClassificationWithTeacher`

Occurrences: 11

Context: ...rt (         LevitForImageClassification,         LevitForImageClassificationWithTeacher,         LevitModel,     )     from transformers....

[View in documentation](test_modeling_levit.py_docs.md)

### `LevitImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import LevitImageProcessor   class LevitConfigTester(ConfigTester):     def ...

[View in documentation](test_modeling_levit.py_docs.md)

### `LevitModel`

Occurrences: 5

Context: ...  LevitForImageClassificationWithTeacher,         LevitModel,     )     from transformers.models.auto.modeling...

[View in documentation](test_modeling_levit.py_docs.md)

### `LevitModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class LevitModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_levit.py_docs.md)

### `LevitModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class LevitModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_levit.py_docs.md)

### `LevitModelTester`

Occurrences: 2

Context: ...e(hasattr(config, "num_attention_heads"))   class LevitModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_levit.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_levit.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_levit.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...tions under the License. """Testing suite for the PyTorch LeViT model."""  import unittest import warnings ...

[View in documentation](test_modeling_levit.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_levit.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...str(w.message):                             raise ValueError(                                 f"Something is g...

[View in documentation](test_modeling_levit.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ention_heads"))   class LevitModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_levit.py_docs.md)

### `_prepare_for_class`

Occurrences: 6

Context: ...no_grad():                 outputs = model(**self._prepare_for_class(inputs_dict, model_class))              hidden_st...

[View in documentation](test_modeling_levit.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (         (LevitModel, LevitForImageClassificat...

[View in documentation](test_modeling_levit.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...ctation()).to(torch_device)         torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=2e-4,...

[View in documentation](test_modeling_levit.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ... Levit does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_levit.py_docs.md)

### `attention_ratio`

Occurrences: 5

Context: ...path_rate=0,         mlp_ratio=[2, 2, 2],         attention_ratio=[2, 2, 2],         initializer_range=0.02,       ...

[View in documentation](test_modeling_levit.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=64,         num_channels=3...

[View in documentation](test_modeling_levit.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...rt unittest import warnings from functools import cached_property from math import ceil, floor  from transformers i...

[View in documentation](test_modeling_levit.py_docs.md)

### `catch_warnings`

Occurrences: 1

Context: ...rs/issues/11780                     with warnings.catch_warnings(record=True) as warning_list:                    ...

[View in documentation](test_modeling_levit.py_docs.md)

### `ceil`

Occurrences: 3

Context: ...functools import cached_property from math import ceil, floor  from transformers import LevitConfig from...

[View in documentation](test_modeling_levit.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_levit.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...onfig_class=LevitConfig, has_text_modality=False, common_properties=["image_size", "num_channels"]         )      def...

[View in documentation](test_modeling_levit.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_levit.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...ig_common_properties(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTru...

[View in documentation](test_modeling_levit.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...odel_tester = LevitModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Le...

[View in documentation](test_modeling_levit.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ... / 4), self.hidden_sizes[-1]),         )      def create_and_check_for_image_classification(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_levit.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...       down_ops=self.down_ops,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_levit.py_docs.md)

### `create_and_test_config_common_properties`

Occurrences: 1

Context: ...   class LevitConfigTester(ConfigTester):     def create_and_test_config_common_properties(self):         config = self.config_class(**self....

[View in documentation](test_modeling_levit.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return LevitImageProcessor.from_pr...

[View in documentation](test_modeling_levit.py_docs.md)

### `down_ops`

Occurrences: 3

Context: ...nitializer_range = initializer_range         self.down_ops = [             ["Subsample", key_dim[0], hidden_...

[View in documentation](test_modeling_levit.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ...ths=[2, 3, 4],         key_dim=[8, 8, 8],         drop_path_rate=0,         mlp_ratio=[2, 2, 2],         attention...

[View in documentation](test_modeling_levit.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = len(self.model_tester.depths) + 1             s...

[View in documentation](test_modeling_levit.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_levit.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...0.3745, -1.8317],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_levit.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...transformers import LevitConfig from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_levit.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_levit.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ... "facebook/levit-128S"         model = LevitModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_levit.py_docs.md)

### `functools`

Occurrences: 1

Context: ...T model."""  import unittest import warnings from functools import cached_property from math import ceil, flo...

[View in documentation](test_modeling_levit.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size], self.num_labels)          config = self.get_config()         return config, pixel_values, labels    ...

[View in documentation](test_modeling_levit.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)         torch.testing.assert_...

[View in documentation](test_modeling_levit.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...    model = model_class(config)             model.gradient_checkpointing_enable()             model.to(torch_device)             ...

[View in documentation](test_modeling_levit.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     has_attentions = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_levit.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ster(             self, config_class=LevitConfig, has_text_modality=False, common_properties=["image_size", "num_chan...

[View in documentation](test_modeling_levit.py_docs.md)

### `hidden_sizes`

Occurrences: 10

Context: ...)         self.parent.assertTrue(hasattr(config, "hidden_sizes"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_levit.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_levit.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_levit.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...("facebook/levit-128S").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_levit.py_docs.md)

### `image_size`

Occurrences: 18

Context: ...f,         parent,         batch_size=13,         image_size=64,         num_channels=3,         kernel_size=3...

[View in documentation](test_modeling_levit.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ...2, 2],         attention_ratio=[2, 2, 2],         initializer_range=0.02,         is_training=True,         use_label...

[View in documentation](test_modeling_levit.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...of test_modeling_common.py, as Levit does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_levit.py_docs.md)

### `inputs_dict`

Occurrences: 21

Context: ...(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTrue(hasattr(config, "...

[View in documentation](test_modeling_levit.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...eling_common.py, as Levit does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_levit.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...t LevitConfig from transformers.file_utils import is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_levit.py_docs.md)

### `is_training`

Occurrences: 7

Context: ...2, 2, 2],         initializer_range=0.02,         is_training=True,         use_labels=True,         num_labels...

[View in documentation](test_modeling_levit.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ransformers.file_utils import is_torch_available, is_vision_available from transformers.testing_utils import Expectatio...

[View in documentation](test_modeling_levit.py_docs.md)

### `kernel_size`

Occurrences: 9

Context: ...   image_size=64,         num_channels=3,         kernel_size=3,         stride=2,         padding=1,         p...

[View in documentation](test_modeling_levit.py_docs.md)

### `key_dim`

Occurrences: 9

Context: ...eads=[1, 2, 3],         depths=[2, 3, 4],         key_dim=[8, 8, 8],         drop_path_rate=0,         mlp_...

[View in documentation](test_modeling_levit.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape,             (self.batch_size, ceil(height ...

[View in documentation](test_modeling_levit.py_docs.md)

### `math`

Occurrences: 1

Context: ...rnings from functools import cached_property from math import ceil, floor  from transformers import Levi...

[View in documentation](test_modeling_levit.py_docs.md)

### `mlp_ratio`

Occurrences: 5

Context: ..._dim=[8, 8, 8],         drop_path_rate=0,         mlp_ratio=[2, 2, 2],         attention_ratio=[2, 2, 2],    ...

[View in documentation](test_modeling_levit.py_docs.md)

### `model_class`

Occurrences: 26

Context: ...f check_hidden_states_output(inputs_dict, config, model_class):             model = model_class(config)        ...

[View in documentation](test_modeling_levit.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "facebook/levit-128S"         model = LevitMode...

[View in documentation](test_modeling_levit.py_docs.md)

### `model_tester`

Occurrences: 23

Context: ...ntions = False      def setUp(self):         self.model_tester = LevitModelTester(self)         self.config_test...

[View in documentation](test_modeling_levit.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...vitModel,     )     from transformers.models.auto.modeling_auto import (         MODEL_FOR_IMAGE_CLASSIFICATION_M...

[View in documentation](test_modeling_levit.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...         problem_types = [             {"title": "multi_label_classification", "num_labels": 2, "dtype": torch.float},        ...

[View in documentation](test_modeling_levit.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_levit.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...)         self.parent.assertTrue(hasattr(config, "num_attention_heads"))   class LevitModelTester:     def __init__(   ...

[View in documentation](test_modeling_levit.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...    batch_size=13,         image_size=64,         num_channels=3,         kernel_size=3,         stride=2,      ...

[View in documentation](test_modeling_levit.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ...s_training=True,         use_labels=True,         num_labels=2,  # Check     ):         self.parent = parent  ...

[View in documentation](test_modeling_levit.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_levit.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...e=3,         stride=2,         padding=1,         patch_size=16,         hidden_sizes=[16, 32, 48],         nu...

[View in documentation](test_modeling_levit.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "image-feature-extracti...

[View in documentation](test_modeling_levit.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_levit.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...lf.initializer_range = initializer_range      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_levit.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...ape, (self.batch_size, self.num_labels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_levit.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_levit.py_docs.md)

### `problem_type`

Occurrences: 8

Context: ...     ):                 continue              for problem_type in problem_types:                 with self.subTe...

[View in documentation](test_modeling_levit.py_docs.md)

### `problem_types`

Occurrences: 2

Context: ...r.prepare_config_and_inputs_for_common()          problem_types = [             {"title": "multi_label_classifica...

[View in documentation](test_modeling_levit.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...m transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_device  from ...test...

[View in documentation](test_modeling_levit.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...testing_utils import Expectations, require_torch, require_vision, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_levit.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_levit.py_docs.md)

### `return_labels`

Occurrences: 7

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_levit.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_levit.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="Levit does not use ...

[View in documentation](test_modeling_levit.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (         (Levi...

[View in documentation](test_modeling_levit.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...dings = False     has_attentions = False      def setUp(self):         self.model_tester = LevitModelTest...

[View in documentation](test_modeling_levit.py_docs.md)

### `single_label_classification`

Occurrences: 1

Context: ... 2, "dtype": torch.float},             {"title": "single_label_classification", "num_labels": 1, "dtype": torch.long},         ...

[View in documentation](test_modeling_levit.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...n MODEL_MAPPING_NAMES.values() or not model_class.supports_gradient_checkpointing:                 continue             # LevitForI...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...eason="Levit does not output attentions")     def test_attention_outputs(self):         pass      def test_hidden_states_o...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...["image_size", "num_channels"]         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...orch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...st_attention_outputs(self):         pass      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ...trained("facebook/levit-128S")      @slow     def test_inference_image_classification_head(self):         model = LevitForImageClassificatio...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...eason="Levit does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="L...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...ct["labels"]          return inputs_dict      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...               loss.backward()      @slow     def test_model_from_pretrained(self):         model_name = "facebook/levit-128S"...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="L...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_problem_types`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_problem_types(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     has_attentions = False      def setUp...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...itForImageClassificationWithTeacher model     def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_levit.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_training_gradient_checkpointing(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_levit.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_levit.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_levit.py_docs.md)

### `torch`

Occurrences: 9

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         LevitForI...

[View in documentation](test_modeling_levit.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...xpectations, require_torch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_levit.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...ached_property from math import ceil, floor  from transformers import LevitConfig from transformers.file_utils i...

[View in documentation](test_modeling_levit.py_docs.md)

### `transformers.file_utils`

Occurrences: 1

Context: ... floor  from transformers import LevitConfig from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_levit.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...onWithTeacher,         LevitModel,     )     from transformers.models.auto.modeling_auto import (         MODEL_FOR_IMAGE_CLASSIFICATION_M...

[View in documentation](test_modeling_levit.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_levit.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...ing suite for the PyTorch LeViT model."""  import unittest import warnings from functools import cached_prop...

[View in documentation](test_modeling_levit.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...ter.is_training is set to False")          config.use_cache = False         config.return_dict = True        ...

[View in documentation](test_modeling_levit.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...zer_range=0.02,         is_training=True,         use_labels=True,         num_labels=2,  # Check     ):      ...

[View in documentation](test_modeling_levit.py_docs.md)

### `warning_list`

Occurrences: 2

Context: ...     with warnings.catch_warnings(record=True) as warning_list:                         loss = model(**inputs).l...

[View in documentation](test_modeling_levit.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...e PyTorch LeViT model."""  import unittest import warnings from functools import cached_property from math i...

[View in documentation](test_modeling_levit.py_docs.md)

