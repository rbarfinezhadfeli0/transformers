# Keywords: test_modeling_poolformer.py

**File**: `tests/models/poolformer/test_modeling_poolformer.py`
**Keywords extracted**: 101

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `Expectations`

Occurrences: 2

Context: ...get_values from transformers.testing_utils import Expectations, require_torch, slow, torch_device  from ...test_...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import PoolFormerImageProc...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `MODEL_MAPPING`

Occurrences: 2

Context: ...):     import torch      from transformers import MODEL_MAPPING, PoolFormerConfig, PoolFormerForImageClassificati...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `PoolFormer`

Occurrences: 3

Context: ...der the License. """Testing suite for the PyTorch PoolFormer model."""  import unittest  from transformers imp...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `PoolFormerConfig`

Occurrences: 3

Context: ...orch      from transformers import MODEL_MAPPING, PoolFormerConfig, PoolFormerForImageClassification, PoolFormerMode...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `PoolFormerConfigTester`

Occurrences: 2

Context: ...nsformers import PoolFormerImageProcessor   class PoolFormerConfigTester(ConfigTester):     def create_and_test_config_com...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `PoolFormerForImageClassification`

Occurrences: 4

Context: ...nsformers import MODEL_MAPPING, PoolFormerConfig, PoolFormerForImageClassification, PoolFormerModel   if is_vision_available():     ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `PoolFormerImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import PoolFormerImageProcessor   class PoolFormerConfigTester(ConfigTester):    ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `PoolFormerModel`

Occurrences: 5

Context: ...olFormerConfig, PoolFormerForImageClassification, PoolFormerModel   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `PoolFormerModelIntegrationTest`

Occurrences: 1

Context: ...769.png")     return image   @require_torch class PoolFormerModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `PoolFormerModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class PoolFormerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `PoolFormerModelTester`

Occurrences: 2

Context: ...ue(hasattr(config, "num_encoder_blocks"))   class PoolFormerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch PoolFormer model."""  import unittest  from trans...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (PoolFormerModel, PoolF...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ..._blocks"))   class PoolFormerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (PoolFormerModel, PoolFormerForImageClassificat...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...ctation()).to(torch_device)         torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=2e-4,...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=64,         num_channels=3...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...ig_common_properties(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTru...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...tester = PoolFormerModelTester(self)         self.config_tester = PoolFormerConfigTester(self, config_class=PoolF...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...     return config, pixel_values, labels      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `create_and_test_config_common_properties`

Occurrences: 1

Context: ...ass PoolFormerConfigTester(ConfigTester):     def create_and_test_config_common_properties(self):         config = self.config_class(**self....

[View in documentation](test_modeling_poolformer.py_docs.md)

### `downsampling_rates`

Occurrences: 3

Context: ...,         hidden_sizes=[16, 32, 64, 128],         downsampling_rates=[1, 4, 8, 16],         is_training=False,        ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `expected_height`

Occurrences: 2

Context: ...al()         result = model(pixel_values)         expected_height = expected_width = self.image_size // 32.0       ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = self.model_tester.num_encoder_blocks           ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...0.1685, -0.0492],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `expected_width`

Occurrences: 2

Context: ...t = model(pixel_values)         expected_height = expected_width = self.image_size // 32.0         self.parent.ass...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...l/poolformer_s12"         model = PoolFormerModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)         torch.testing.assert_...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...  @unittest.skip(reason="PoolFormer does not have get_input_embeddings method and get_output_embeddings methods")     de...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...mer does not have get_input_embeddings method and get_output_embeddings methods")     def test_model_get_set_embeddings(s...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...on_available from transformers.models.auto import get_values from transformers.testing_utils import Expectatio...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     has_attentions = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ..._training=False,         use_labels=True,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...e_labels=True,         hidden_act="gelu",         hidden_dropout_prob=0.1,         initializer_range=0.02,         num_...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `hidden_sizes`

Occurrences: 8

Context: ...)         self.parent.assertTrue(hasattr(config, "hidden_sizes"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...nference_image_classification_head(self):         image_processor = PoolFormerImageProcessor()         model = Pool...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `image_size`

Occurrences: 12

Context: ...f,         parent,         batch_size=13,         image_size=64,         num_channels=3,         num_encoder_b...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         initializer_range=0.02,         num_labels=3,         scope=None,  ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `inputs_dict`

Occurrences: 12

Context: ...(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTrue(hasattr(config, "...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...   @unittest.skip(reason="PoolFormer does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...el."""  import unittest  from transformers import is_torch_available, is_vision_available from transformers.models.aut...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...        downsampling_rates=[1, 4, 8, 16],         is_training=False,         use_labels=True,         hidden_ac...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...est  from transformers import is_torch_available, is_vision_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.hidden_sizes[-1], e...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...f check_hidden_states_output(inputs_dict, config, model_class):             model = model_class(config)        ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "sail/poolformer_s12"         model = PoolForme...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `model_tester`

Occurrences: 11

Context: ...ortable = True      def setUp(self):         self.model_tester = PoolFormerModelTester(self)         self.config...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...    batch_size=13,         image_size=64,         num_channels=3,         num_encoder_blocks=4,         depths=[...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `num_encoder_blocks`

Occurrences: 7

Context: ...)         self.parent.assertTrue(hasattr(config, "num_encoder_blocks"))   class PoolFormerModelTester:     def __init_...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...prob=0.1,         initializer_range=0.02,         num_labels=3,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...assification) if is_torch_available() else ()     pipeline_model_mapping = (         {"image-feature-extraction": PoolForm...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ... = num_labels         self.scope = scope      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...pected_height, expected_width)         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...m transformers.testing_utils import Expectations, require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `return_labels`

Occurrences: 1

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             loss = model(**inputs).loss    ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...   inputs = image_processor(images=prepare_img(), return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = PoolFormerMode...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `sr_ratios`

Occurrences: 3

Context: ...er_blocks=4,         depths=[2, 2, 2, 2],         sr_ratios=[8, 4, 2, 1],         hidden_sizes=[16, 32, 64, 1...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_batching_equivalence(self, atol=2e-4, rtol=2e-4):         super().test...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ter(self, config_class=PoolFormerConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...tions, require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_image_classification_head(self):         image_processor = PoolFormerImageP...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...="PoolFormer does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ss             loss.backward()      @slow     def test_model_from_pretrained(self):         model_name = "sail/poolformer_s12"...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...ethod and get_output_embeddings methods")     def test_model_get_set_embeddings(self):         pass      def test_hidden_states_o...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     has_attentions = False     test_torch...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...embeddings = False     has_attentions = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import Expectations, require_torch, slow, torch_d...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `torch`

Occurrences: 6

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import MODEL_MAPPING, Pool...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...g_utils import Expectations, require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...Torch PoolFormer model."""  import unittest  from transformers import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import Expectations, require_torch, slow, torch_d...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...uite for the PyTorch PoolFormer model."""  import unittest  from transformers import is_torch_available, is_...

[View in documentation](test_modeling_poolformer.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...[1, 4, 8, 16],         is_training=False,         use_labels=True,         hidden_act="gelu",         hidden_d...

[View in documentation](test_modeling_poolformer.py_docs.md)

