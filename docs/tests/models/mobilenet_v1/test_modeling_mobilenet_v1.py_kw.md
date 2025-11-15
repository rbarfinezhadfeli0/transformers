# Keywords: test_modeling_mobilenet_v1.py

**File**: `tests/models/mobilenet_v1/test_modeling_mobilenet_v1.py`
**Keywords extracted**: 103

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `Expectations`

Occurrences: 2

Context: ...etV1Config from transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import MobileNetV1ImagePro...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `MobileNetV1Config`

Occurrences: 3

Context: ... import cached_property  from transformers import MobileNetV1Config from transformers.testing_utils import Expectatio...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `MobileNetV1ConfigTester`

Occurrences: 2

Context: ...sformers import MobileNetV1ImageProcessor   class MobileNetV1ConfigTester(ConfigTester):     def create_and_test_config_com...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `MobileNetV1ForImageClassification`

Occurrences: 5

Context: ...):     import torch      from transformers import MobileNetV1ForImageClassification, MobileNetV1Model   if is_vision_available():    ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `MobileNetV1ImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import MobileNetV1ImageProcessor   class MobileNetV1ConfigTester(ConfigTester):   ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `MobileNetV1ModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class MobileNetV1ModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `MobileNetV1ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MobileNetV1ModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `MobileNetV1ModelTester`

Occurrences: 2

Context: ...True(hasattr(config, "depth_multiplier"))   class MobileNetV1ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch MobileNetV1 model."""  import unittest from funct...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...iplier"))   class MobileNetV1ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (MobileNetV1Model, MobileNetV1ForImageClassific...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...tation()).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=2e-4,...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...eNetV1 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=13,         num_channels=3,         image_size=32...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  from transformers import MobileNetV1Config from ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 5

Context: ...ut_stride=32,         hidden_act="relu6",         classifier_dropout_prob=0.1,         initializer_range=0.02,         is_t...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...ig_common_properties(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTru...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ester = MobileNetV1ModelTester(self)         self.config_tester = MobileNetV1ConfigTester(self, config_class=Mobi...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ....output_stride,             ),         )      def create_and_check_for_image_classification(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values, labels, pixel_labels)...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `create_and_test_config_common_properties`

Occurrences: 1

Context: ...ss MobileNetV1ConfigTester(ConfigTester):     def create_and_test_config_common_properties(self):         config = self.config_class(**self....

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return (             MobileNetV1Im...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `depth_multiplier`

Occurrences: 7

Context: ...)         self.parent.assertTrue(hasattr(config, "depth_multiplier"))   class MobileNetV1ModelTester:     def __init...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `expected_num_stages`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_stages = 26             self.assertEqual(len(hidden_stat...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 1001))         self.assertEqual(...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...-1.1233, 3.1205],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...enet_v1_1.0_224"         model = MobileNetV1Model.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `functools`

Occurrences: 1

Context: ...Torch MobileNetV1 model."""  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ge_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels, p...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)          torch.testing.assert...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     has_attentions = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...onfigTester(self, config_class=MobileNetV1Config, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...dden_size=1024,         output_stride=32,         hidden_act="relu6",         classifier_dropout_prob=0.1,    ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `image_processor`

Occurrences: 2

Context: .../mobilenet_v1_1.0_224").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `image_size`

Occurrences: 11

Context: ...   batch_size=13,         num_channels=3,         image_size=32,         depth_multiplier=0.25,         min_de...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...u6",         classifier_dropout_prob=0.1,         initializer_range=0.02,         is_training=True,         use_label...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...t_modeling_common.py, as MobileNetV1 does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `inputs_dict`

Occurrences: 10

Context: ...(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTrue(hasattr(config, "...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...common.py, as MobileNetV1 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...prob=0.1,         initializer_range=0.02,         is_training=True,         use_labels=True,         num_labels...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `last_hidden_size`

Occurrences: 4

Context: ...    min_depth=8,         tf_padding=True,         last_hidden_size=1024,         output_stride=32,         hidden_ac...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape,             (                 self.batch_s...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `min_depth`

Occurrences: 5

Context: ...e_size=32,         depth_multiplier=0.25,         min_depth=8,         tf_padding=True,         last_hidden_s...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...f check_hidden_states_output(inputs_dict, config, model_class):             model = model_class(config)        ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "google/mobilenet_v1_1.0_224"         model = M...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `model_tester`

Occurrences: 6

Context: ...ortable = True      def setUp(self):         self.model_tester = MobileNetV1ModelTester(self)         self.confi...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         num_channels=3,         image_size=32,         depth_multiplie...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `num_labels`

Occurrences: 8

Context: ...s_training=True,         use_labels=True,         num_labels=10,         scope=None,     ):         self.paren...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `output_stride`

Occurrences: 5

Context: ...ding=True,         last_hidden_size=1024,         output_stride=32,         hidden_act="relu6",         classifie...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...assification) if is_torch_available() else ()     pipeline_model_mapping = (         {"image-feature-extraction": MobileNe...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `pixel_labels`

Occurrences: 6

Context: ... self.image_size])          labels = None         pixel_labels = None         if self.use_labels:             la...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...ializer_range         self.scope = scope      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...m transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...testing_utils import Expectations, require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="MobileNetV1 does no...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (MobileNetV1Mod...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = MobileNetV1Mod...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ..."MobileNetV1 does not output attentions")     def test_attention_outputs(self):         pass      def test_model(self):   ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ileNetV1Config, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ...vailable() else None         )      @slow     def test_inference_image_classification_head(self):         model = MobileNetV1ForImageClassif...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ..."MobileNetV1 does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...st_attention_outputs(self):         pass      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "google/mobilenet_v1_...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     has_attentions = False     test_torch...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...embeddings = False     has_attentions = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ormers import MobileNetV1Config from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `tf_padding`

Occurrences: 6

Context: ...)         self.parent.assertTrue(hasattr(config, "tf_padding"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `torch`

Occurrences: 6

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import MobileNetV1ForImage...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...xpectations, require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers import MobileNetV1Config from transformers.testin...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...  from transformers import MobileNetV1Config from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...ite for the PyTorch MobileNetV1 model."""  import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...zer_range=0.02,         is_training=True,         use_labels=True,         num_labels=10,         scope=None, ...

[View in documentation](test_modeling_mobilenet_v1.py_docs.md)

