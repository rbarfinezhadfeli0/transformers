# Keywords: test_modeling_pvt.py

**File**: `tests/models/pvt/test_modeling_pvt.py`
**Keywords extracted**: 104

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_pvt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_pvt.py_docs.md)

### `Image`

Occurrences: 2

Context: ...S   if is_vision_available():     from PIL import Image   class PvtConfigTester(ConfigTester):     def ru...

[View in documentation](test_modeling_pvt.py_docs.md)

### `MODEL_MAPPING_NAMES`

Occurrences: 2

Context: ...rom transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_pvt.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_pvt.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `PvtConfig`

Occurrences: 3

Context: ...):     import torch      from transformers import PvtConfig, PvtForImageClassification, PvtImageProcessor, Pv...

[View in documentation](test_modeling_pvt.py_docs.md)

### `PvtConfigTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class PvtConfigTester(ConfigTester):     def run_common_tests(self):   ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `PvtForImageClassification`

Occurrences: 5

Context: ...rt torch      from transformers import PvtConfig, PvtForImageClassification, PvtImageProcessor, PvtModel     from transformer...

[View in documentation](test_modeling_pvt.py_docs.md)

### `PvtImageProcessor`

Occurrences: 4

Context: ...mers import PvtConfig, PvtForImageClassification, PvtImageProcessor, PvtModel     from transformers.models.auto.model...

[View in documentation](test_modeling_pvt.py_docs.md)

### `PvtModel`

Occurrences: 6

Context: ...ig, PvtForImageClassification, PvtImageProcessor, PvtModel     from transformers.models.auto.modeling_auto i...

[View in documentation](test_modeling_pvt.py_docs.md)

### `PvtModelIntegrationTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class PvtModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_pvt.py_docs.md)

### `PvtModelTest`

Occurrences: 1

Context: ...769.png")     return image   @require_torch class PvtModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_pvt.py_docs.md)

### `PvtModelTester`

Occurrences: 2

Context: ...ue(hasattr(config, "num_encoder_blocks"))   class PvtModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Pvt model."""  import unittest  from transformers...

[View in documentation](test_modeling_pvt.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (PvtModel, PvtForImageC...

[View in documentation](test_modeling_pvt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...encoder_blocks"))   class PvtModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_pvt.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (PvtModel, PvtForImageClassification) if is_tor...

[View in documentation](test_modeling_pvt.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...tation()).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=2e-4,...

[View in documentation](test_modeling_pvt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         initializer_range=0.02,         num_...

[View in documentation](test_modeling_pvt.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=64,         num_channels=3...

[View in documentation](test_modeling_pvt.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_pvt.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_pvt.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...def run_common_tests(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTru...

[View in documentation](test_modeling_pvt.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = PvtModelTester(self)         self.config_tester = PvtConfigTester(self, config_class=PvtConfig)  ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_pvt.py_docs.md)

### `downsampling_rates`

Occurrences: 3

Context: ...,         hidden_sizes=[16, 32, 64, 128],         downsampling_rates=[1, 4, 8, 16],         num_attention_heads=[1, 2,...

[View in documentation](test_modeling_pvt.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...ce).eval()          image = prepare_img()         encoded_inputs = image_processor(images=image, return_tensors="p...

[View in documentation](test_modeling_pvt.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = sum(self.model_tester.depths) + 1             s...

[View in documentation](test_modeling_pvt.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...           outputs = model(pixel_values)          expected_shape = torch.Size((1, model.config.num_labels))       ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...1.9161, -0.9705],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_pvt.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_pvt.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ... "Zetatech/pvt-tiny-224"         model = PvtModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ge_size], self.num_labels)          config = self.get_config()         return config, pixel_values, labels    ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)          torch.testing.assert...

[View in documentation](test_modeling_pvt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ass      @unittest.skip(reason="Pvt does not have get_input_embeddings method and get_output_embeddings methods")     de...

[View in documentation](test_modeling_pvt.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...Pvt does not have get_input_embeddings method and get_output_embeddings methods")     def test_model_get_set_embeddings(s...

[View in documentation](test_modeling_pvt.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     has_attentions = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_pvt.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...s_training=True,         use_labels=True,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...e_labels=True,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `hidden_sizes`

Occurrences: 6

Context: ...)         self.parent.assertTrue(hasattr(config, "hidden_sizes"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_pvt.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_pvt.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_pvt.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...(self):         # only resize + normalize         image_processor = PvtImageProcessor.from_pretrained("Zetatech/pvt...

[View in documentation](test_modeling_pvt.py_docs.md)

### `image_size`

Occurrences: 11

Context: ...f,         parent,         batch_size=13,         image_size=64,         num_channels=3,         num_encoder_b...

[View in documentation](test_modeling_pvt.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         initializer_range=0.02,         num_labels=3,         scope=None,  ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `inputs_dict`

Occurrences: 12

Context: ...(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTrue(hasattr(config, "...

[View in documentation](test_modeling_pvt.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...uts)      @unittest.skip(reason="Pvt does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...el."""  import unittest  from transformers import is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_pvt.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...        num_attention_heads=[1, 2, 4, 8],         is_training=True,         use_labels=True,         hidden_act...

[View in documentation](test_modeling_pvt.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...est  from transformers import is_torch_available, is_vision_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_pvt.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...alues)         self.parent.assertIsNotNone(result.last_hidden_state)      def prepare_config_and_inputs_for_common(se...

[View in documentation](test_modeling_pvt.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...f check_hidden_states_output(inputs_dict, config, model_class):             model = model_class(config)        ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "Zetatech/pvt-tiny-224"         model = PvtMode...

[View in documentation](test_modeling_pvt.py_docs.md)

### `model_tester`

Occurrences: 11

Context: ...ortable = True      def setUp(self):         self.model_tester = PvtModelTester(self)         self.config_tester...

[View in documentation](test_modeling_pvt.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...essor, PvtModel     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_pvt.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_pvt.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...        downsampling_rates=[1, 4, 8, 16],         num_attention_heads=[1, 2, 4, 8],         is_training=True,         u...

[View in documentation](test_modeling_pvt.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...    batch_size=13,         image_size=64,         num_channels=3,         num_encoder_blocks=4,         depths=[...

[View in documentation](test_modeling_pvt.py_docs.md)

### `num_encoder_blocks`

Occurrences: 6

Context: ...)         self.parent.assertTrue(hasattr(config, "num_encoder_blocks"))   class PvtModelTester:     def __init__(     ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ...prob=0.1,         initializer_range=0.02,         num_labels=3,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_pvt.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_pvt.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...assification) if is_torch_available() else ()     pipeline_model_mapping = (         {"image-feature-extraction": PvtModel...

[View in documentation](test_modeling_pvt.py_docs.md)

### `pixel_values`

Occurrences: 16

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_pvt.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ... = num_labels         self.scope = scope      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_pvt.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...ssertIsNotNone(result.last_hidden_state)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_pvt.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_pvt.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     require_accelerate,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_pvt.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...t (     Expectations,     require_accelerate,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_pvt.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...s,     require_accelerate,     require_torch,     require_torch_accelerator,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_pvt.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_pvt.py_docs.md)

### `return_labels`

Occurrences: 1

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             loss = model(**inputs).loss    ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...   encoded_inputs = image_processor(images=image, return_tensors="pt")         pixel_values = encoded_inputs.pixel...

[View in documentation](test_modeling_pvt.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...ge   class PvtConfigTester(ConfigTester):     def run_common_tests(self):         config = self.config_class(**self....

[View in documentation](test_modeling_pvt.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = PvtModelTester...

[View in documentation](test_modeling_pvt.py_docs.md)

### `sr_ratios`

Occurrences: 3

Context: ...er_blocks=4,         depths=[2, 2, 2, 2],         sr_ratios=[8, 4, 2, 1],         hidden_sizes=[16, 32, 64, 1...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...nfigTester(self, config_class=PvtConfig)      def test_batching_equivalence(self, atol=1e-4, rtol=1e-4):         super().test...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...tching_equivalence(atol=atol, rtol=rtol)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...orch_fp16,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_inference_fp16`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_inference_fp16(self):         r"""         A small test to make ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_inference_image_classification`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_image_classification(self):         # only resize + normalize         ...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_inference_model`

Occurrences: 1

Context: ...d_slice, rtol=2e-4, atol=2e-4)      @slow     def test_inference_model(self):         model = PvtModel.from_pretrained("...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...(reason="Pvt does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ss             loss.backward()      @slow     def test_model_from_pretrained(self):         model_name = "Zetatech/pvt-tiny-22...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...ethod and get_output_embeddings methods")     def test_model_get_set_embeddings(self):         pass      def test_hidden_states_o...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     has_attentions = False     test_torch...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...embeddings = False     has_attentions = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_pvt.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_pvt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import (     Expectations,     require_accelerate...

[View in documentation](test_modeling_pvt.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_pvt.py_docs.md)

### `torch`

Occurrences: 13

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import PvtConfig, PvtForIm...

[View in documentation](test_modeling_pvt.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...ccelerator,     require_torch_fp16,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_pvt.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... the PyTorch Pvt model."""  import unittest  from transformers import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_pvt.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...ssification, PvtImageProcessor, PvtModel     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_pvt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.testing_utils import (     Expectations,     require_accelerate...

[View in documentation](test_modeling_pvt.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...sting suite for the PyTorch Pvt model."""  import unittest  from transformers import is_torch_available, is_...

[View in documentation](test_modeling_pvt.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...s=[1, 2, 4, 8],         is_training=True,         use_labels=True,         hidden_act="gelu",         hidden_d...

[View in documentation](test_modeling_pvt.py_docs.md)

