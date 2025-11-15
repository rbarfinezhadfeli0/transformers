# Keywords: test_modeling_cvt.py

**File**: `tests/models/cvt/test_modeling_cvt.py`
**Keywords extracted**: 109

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoImageProcessor   class CvtConfigTester(ConfigTester):     def cr...

[View in documentation](test_modeling_cvt.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_cvt.py_docs.md)

### `CvtConfig`

Occurrences: 3

Context: ... from math import floor  from transformers import CvtConfig from transformers.file_utils import is_torch_avai...

[View in documentation](test_modeling_cvt.py_docs.md)

### `CvtConfigTester`

Occurrences: 1

Context: ...om transformers import AutoImageProcessor   class CvtConfigTester(ConfigTester):     def create_and_test_config_com...

[View in documentation](test_modeling_cvt.py_docs.md)

### `CvtForImageClassification`

Occurrences: 5

Context: ...):     import torch      from transformers import CvtForImageClassification, CvtModel   if is_vision_available():     from PI...

[View in documentation](test_modeling_cvt.py_docs.md)

### `CvtModel`

Occurrences: 5

Context: ...om transformers import CvtForImageClassification, CvtModel   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_cvt.py_docs.md)

### `CvtModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class CvtModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `CvtModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class CvtModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_cvt.py_docs.md)

### `CvtModelTester`

Occurrences: 2

Context: ....assertTrue(hasattr(config, "num_heads"))   class CvtModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_cvt.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import AutoImageProcessor ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_cvt.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch CvT model."""  import unittest from functools imp...

[View in documentation](test_modeling_cvt.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ig, "num_heads"))   class CvtModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_cvt.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (CvtModel, CvtForImageClassification) if is_tor...

[View in documentation](test_modeling_cvt.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...-0.3152]).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=2e-4,...

[View in documentation](test_modeling_cvt.py_docs.md)

### `attention_drop_rate`

Occurrences: 5

Context: ...,         cls_token=[False, False, True],         attention_drop_rate=[0.0, 0.0, 0.0],         initializer_range=0.02, ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...as Cvt does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=64,         num_channels=3...

[View in documentation](test_modeling_cvt.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property from math import floor  from transformers import ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_cvt.py_docs.md)

### `cls_token`

Occurrences: 5

Context: ...g=[2, 1, 1],         stride_kv=[2, 2, 2],         cls_token=[False, False, True],         attention_drop_rate...

[View in documentation](test_modeling_cvt.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...ty=False,             hidden_size=37,             common_properties=["hidden_size", "num_channels"],         )      d...

[View in documentation](test_modeling_cvt.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_cvt.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...ig_common_properties(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTru...

[View in documentation](test_modeling_cvt.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = CvtModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_cvt.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ...ize, self.embed_dim[-1], height, width))      def create_and_check_for_image_classification(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_cvt.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_cvt.py_docs.md)

### `create_and_test_config_common_properties`

Occurrences: 1

Context: ...or   class CvtConfigTester(ConfigTester):     def create_and_test_config_common_properties(self):         config = self.config_class(**self....

[View in documentation](test_modeling_cvt.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return AutoImageProcessor.from_pre...

[View in documentation](test_modeling_cvt.py_docs.md)

### `embed_dim`

Occurrences: 8

Context: ...)         self.parent.assertTrue(hasattr(config, "embed_dim"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_cvt.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = len(self.model_tester.depth)             self.a...

[View in documentation](test_modeling_cvt.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_cvt.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...al(outputs.logits.shape, expected_shape)          expected_slice = torch.tensor([0.9287, 0.9016, -0.3152]).to(torc...

[View in documentation](test_modeling_cvt.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...m transformers import CvtConfig from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_cvt.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_cvt.py_docs.md)

### `floor`

Occurrences: 3

Context: ...functools import cached_property from math import floor  from transformers import CvtConfig from transfor...

[View in documentation](test_modeling_cvt.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...ame = "microsoft/cvt-13"         model = CvtModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `functools`

Occurrences: 1

Context: ...r the PyTorch CvT model."""  import unittest from functools import cached_property from math import floor  fr...

[View in documentation](test_modeling_cvt.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size], self.num_labels)          config = self.get_config()         return config, pixel_values, labels    ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     has_attentions = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_cvt.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...,             config_class=CvtConfig,             has_text_modality=False,             hidden_size=37,             co...

[View in documentation](test_modeling_cvt.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...             has_text_modality=False,             hidden_size=37,             common_properties=["hidden_size",...

[View in documentation](test_modeling_cvt.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_cvt.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_cvt.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...ned("microsoft/cvt-13").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_cvt.py_docs.md)

### `image_size`

Occurrences: 14

Context: ...f,         parent,         batch_size=13,         image_size=64,         num_channels=3,         embed_dim=[16...

[View in documentation](test_modeling_cvt.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...     attention_drop_rate=[0.0, 0.0, 0.0],         initializer_range=0.02,         layer_norm_eps=1e-12,         is_tr...

[View in documentation](test_modeling_cvt.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...s of test_modeling_common.py, as Cvt does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_cvt.py_docs.md)

### `inputs_dict`

Occurrences: 10

Context: ...(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTrue(hasattr(config, "...

[View in documentation](test_modeling_cvt.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...odeling_common.py, as Cvt does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ort CvtConfig from transformers.file_utils import is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_cvt.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...range=0.02,         layer_norm_eps=1e-12,         is_training=True,         use_labels=True,         num_labels...

[View in documentation](test_modeling_cvt.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ransformers.file_utils import is_torch_available, is_vision_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_cvt.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...e[i]) + 1)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.embed_dim[-1], heig...

[View in documentation](test_modeling_cvt.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ....0, 0.0],         initializer_range=0.02,         layer_norm_eps=1e-12,         is_training=True,         use_labe...

[View in documentation](test_modeling_cvt.py_docs.md)

### `math`

Occurrences: 1

Context: ...ittest from functools import cached_property from math import floor  from transformers import CvtConfig ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...f check_hidden_states_output(inputs_dict, config, model_class):             model = model_class(config)        ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "microsoft/cvt-13"         model = CvtModel.fro...

[View in documentation](test_modeling_cvt.py_docs.md)

### `model_tester`

Occurrences: 10

Context: ...ortable = True      def setUp(self):         self.model_tester = CvtModelTester(self)         self.config_tester...

[View in documentation](test_modeling_cvt.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_cvt.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...    batch_size=13,         image_size=64,         num_channels=3,         embed_dim=[16, 32, 48],         num_he...

[View in documentation](test_modeling_cvt.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ...)         self.parent.assertTrue(hasattr(config, "num_heads"))   class CvtModelTester:     def __init__(     ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...s_training=True,         use_labels=True,         num_labels=2,  # Check     ):         self.parent = parent  ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_cvt.py_docs.md)

### `patch_padding`

Occurrences: 7

Context: ...7, 3, 3],         patch_stride=[4, 2, 2],         patch_padding=[2, 1, 1],         stride_kv=[2, 2, 2],         c...

[View in documentation](test_modeling_cvt.py_docs.md)

### `patch_sizes`

Occurrences: 7

Context: ...eads=[1, 2, 3],         depth=[1, 2, 10],         patch_sizes=[7, 3, 3],         patch_stride=[4, 2, 2],       ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `patch_stride`

Occurrences: 7

Context: ...1, 2, 10],         patch_sizes=[7, 3, 3],         patch_stride=[4, 2, 2],         patch_padding=[2, 1, 1],      ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...assification) if is_torch_available() else ()     pipeline_model_mapping = (         {"image-feature-extraction": CvtModel...

[View in documentation](test_modeling_cvt.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_cvt.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...    self.layer_norm_eps = layer_norm_eps      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_cvt.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_cvt.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_cvt.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, require_vision, slow, torch_device  from ...test...

[View in documentation](test_modeling_cvt.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_cvt.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="Cvt does not output...

[View in documentation](test_modeling_cvt.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (CvtModel, CvtF...

[View in documentation](test_modeling_cvt.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = CvtModelTester...

[View in documentation](test_modeling_cvt.py_docs.md)

### `stride_kv`

Occurrences: 5

Context: ..., 2, 2],         patch_padding=[2, 1, 1],         stride_kv=[2, 2, 2],         cls_token=[False, False, True]...

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...(reason="Cvt does not output attentions")     def test_attention_outputs(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...      # Larger differences on A10 than T4     def test_batching_equivalence(self, atol=2e-4, rtol=2e-4):         super().test...

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...hidden_size", "num_channels"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...orch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ...pretrained("microsoft/cvt-13")      @slow     def test_inference_image_classification_head(self):         model = CvtForImageClassification....

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...(reason="Cvt does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...tching_equivalence(atol=atol, rtol=rtol)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "microsoft/cvt-13"   ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      # Larger differences on ...

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     has_attentions = False     test_torch...

[View in documentation](test_modeling_cvt.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...embeddings = False     has_attentions = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_cvt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_cvt.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_cvt.py_docs.md)

### `torch`

Occurrences: 6

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import CvtForImageClassifi...

[View in documentation](test_modeling_cvt.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...utils import require_torch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_cvt.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...port cached_property from math import floor  from transformers import CvtConfig from transformers.file_utils imp...

[View in documentation](test_modeling_cvt.py_docs.md)

### `transformers.file_utils`

Occurrences: 1

Context: ...rt floor  from transformers import CvtConfig from transformers.file_utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_cvt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_cvt.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...sting suite for the PyTorch CvT model."""  import unittest from functools import cached_property from math i...

[View in documentation](test_modeling_cvt.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...norm_eps=1e-12,         is_training=True,         use_labels=True,         num_labels=2,  # Check     ):      ...

[View in documentation](test_modeling_cvt.py_docs.md)

