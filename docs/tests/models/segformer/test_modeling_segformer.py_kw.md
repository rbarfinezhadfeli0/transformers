# Keywords: test_modeling_segformer.py

**File**: `tests/models/segformer/test_modeling_segformer.py`
**Keywords extracted**: 124

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_segformer.py_docs.md)

### `Expectations`

Occurrences: 3

Context: ..._available from transformers.testing_utils import Expectations, require_torch, slow, torch_device  from ...test_...

[View in documentation](test_modeling_segformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_segformer.py_docs.md)

### `Image`

Occurrences: 2

Context: ...S   if is_vision_available():     from PIL import Image      from transformers import SegformerImageProce...

[View in documentation](test_modeling_segformer.py_docs.md)

### `MODEL_MAPPING_NAMES`

Occurrences: 2

Context: ...rom transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_segformer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_segformer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch SegFormer model."""  import unittest  from transf...

[View in documentation](test_modeling_segformer.py_docs.md)

### `SegFormer`

Occurrences: 3

Context: ...der the License. """Testing suite for the PyTorch SegFormer model."""  import unittest  from transformers imp...

[View in documentation](test_modeling_segformer.py_docs.md)

### `SegformerConfig`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import SegformerConfig, is_torch_available, is_vision_available from tra...

[View in documentation](test_modeling_segformer.py_docs.md)

### `SegformerConfigTester`

Occurrences: 2

Context: ...ansformers import SegformerImageProcessor   class SegformerConfigTester(ConfigTester):     def create_and_test_config_com...

[View in documentation](test_modeling_segformer.py_docs.md)

### `SegformerForImageClassification`

Occurrences: 3

Context: ...ort torch      from transformers import (         SegformerForImageClassification,         SegformerForSemanticSegmentation,       ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `SegformerForSemanticSegmentation`

Occurrences: 8

Context: ...         SegformerForImageClassification,         SegformerForSemanticSegmentation,         SegformerModel,     )     from transform...

[View in documentation](test_modeling_segformer.py_docs.md)

### `SegformerImageProcessor`

Occurrences: 4

Context: ...om PIL import Image      from transformers import SegformerImageProcessor   class SegformerConfigTester(ConfigTester):     ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `SegformerModel`

Occurrences: 5

Context: ...        SegformerForSemanticSegmentation,         SegformerModel,     )     from transformers.models.auto.modeling...

[View in documentation](test_modeling_segformer.py_docs.md)

### `SegformerModelIntegrationTest`

Occurrences: 1

Context: ...769.png")     return image   @require_torch class SegformerModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_segformer.py_docs.md)

### `SegformerModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SegformerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_segformer.py_docs.md)

### `SegformerModelTester`

Occurrences: 2

Context: ...ue(hasattr(config, "num_encoder_blocks"))   class SegformerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...r_blocks"))   class SegformerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_segformer.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             SegformerModel,        ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...ctation()).to(torch_device)         torch.testing.assert_close(outputs.logits[0, :3, :3, :3], expected_slice, rt...

[View in documentation](test_modeling_segformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         initializer_range=0.02,         num_...

[View in documentation](test_modeling_segformer.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=64,         num_channels=3...

[View in documentation](test_modeling_segformer.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_segformer.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_segformer.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...ig_common_properties(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTru...

[View in documentation](test_modeling_segformer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._tester = SegformerModelTester(self)         self.config_tester = SegformerConfigTester(self, config_class=Segfor...

[View in documentation](test_modeling_segformer.py_docs.md)

### `create_and_check_for_binary_image_segmentation`

Occurrences: 2

Context: ...f.parent.assertGreater(result.loss, 0.0)      def create_and_check_for_binary_image_segmentation(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_segformer.py_docs.md)

### `create_and_check_for_image_segmentation`

Occurrences: 2

Context: ...pected_height, expected_width)         )      def create_and_check_for_image_segmentation(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_segformer.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_segformer.py_docs.md)

### `create_and_test_config_common_properties`

Occurrences: 1

Context: ...lass SegformerConfigTester(ConfigTester):     def create_and_test_config_common_properties(self):         config = self.config_class(**self....

[View in documentation](test_modeling_segformer.py_docs.md)

### `do_random_crop`

Occurrences: 3

Context: ..._scale=(512, 512), keep_ratio=False, align=False, do_random_crop=False         )         model = SegformerForSeman...

[View in documentation](test_modeling_segformer.py_docs.md)

### `downsampling_rates`

Occurrences: 4

Context: ... 1],         hidden_sizes=[8, 8, 16, 16],         downsampling_rates=[1, 4, 8, 16],         num_attention_heads=[1, 1,...

[View in documentation](test_modeling_segformer.py_docs.md)

### `encoded_inputs`

Occurrences: 6

Context: ...         )          image = prepare_img()         encoded_inputs = image_processor(images=image, return_tensors="p...

[View in documentation](test_modeling_segformer.py_docs.md)

### `expected_height`

Occurrences: 2

Context: ...al()         result = model(pixel_values)         expected_height = expected_width = self.image_size // (self.downs...

[View in documentation](test_modeling_segformer.py_docs.md)

### `expected_num_attentions`

Occurrences: 4

Context: ...     attentions = outputs.attentions              expected_num_attentions = sum(self.model_tester.depths)             self....

[View in documentation](test_modeling_segformer.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = self.model_tester.num_encoder_blocks           ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `expected_reduced_seq_len`

Occurrences: 6

Context: ...lf.model_tester.image_size // 4) ** 2             expected_reduced_seq_len = (self.model_tester.image_size // (4 * self.mode...

[View in documentation](test_modeling_segformer.py_docs.md)

### `expected_seq_len`

Occurrences: 6

Context: ...attentions (first block, first layer)             expected_seq_len = (self.model_tester.image_size // 4) ** 2       ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `expected_shape`

Occurrences: 8

Context: ...           outputs = model(pixel_values)          expected_shape = torch.Size((1, model.config.num_labels, 128, 12...

[View in documentation](test_modeling_segformer.py_docs.md)

### `expected_slice`

Occurrences: 5

Context: ...               ],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_segformer.py_docs.md)

### `expected_width`

Occurrences: 2

Context: ...t = model(pixel_values)         expected_height = expected_width = self.image_size // (self.downsampling_rates[-1]...

[View in documentation](test_modeling_segformer.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_segformer.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...tuned-ade-512-512"         model = SegformerModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ge_size], self.num_labels)          config = self.get_config()         return config, pixel_values, labels    ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)         torch.testing.assert_...

[View in documentation](test_modeling_segformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...   @unittest.skip(reason="SegFormer does not have get_input_embeddings method and get_output_embeddings methods")     de...

[View in documentation](test_modeling_segformer.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...mer does not have get_input_embeddings method and get_output_embeddings methods")     def test_model_get_set_embeddings(s...

[View in documentation](test_modeling_segformer.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...s_training=True,         use_labels=True,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...e_labels=True,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `hidden_sizes`

Occurrences: 8

Context: ...)         self.parent.assertTrue(hasattr(config, "hidden_sizes"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_segformer.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_segformer.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_segformer.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...(self):         # only resize + normalize         image_processor = SegformerImageProcessor(             image_scal...

[View in documentation](test_modeling_segformer.py_docs.md)

### `image_scale`

Occurrences: 3

Context: ..._processor = SegformerImageProcessor(             image_scale=(512, 512), keep_ratio=False, align=False, do_ran...

[View in documentation](test_modeling_segformer.py_docs.md)

### `image_size`

Occurrences: 24

Context: ...f,         parent,         batch_size=13,         image_size=64,         num_channels=3,         num_encoder_b...

[View in documentation](test_modeling_segformer.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         initializer_range=0.02,         num_labels=3,         scope=None,  ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `inputs_dict`

Occurrences: 21

Context: ...(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTrue(hasattr(config, "...

[View in documentation](test_modeling_segformer.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...    @unittest.skip(reason="SegFormer does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ittest  from transformers import SegformerConfig, is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_segformer.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...        num_attention_heads=[1, 1, 2, 2],         is_training=True,         use_labels=True,         hidden_act...

[View in documentation](test_modeling_segformer.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rmers import SegformerConfig, is_torch_available, is_vision_available from transformers.testing_utils import Expectatio...

[View in documentation](test_modeling_segformer.py_docs.md)

### `keep_ratio`

Occurrences: 3

Context: ...ageProcessor(             image_scale=(512, 512), keep_ratio=False, align=False, do_random_crop=False         ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.hidden_sizes[-1], e...

[View in documentation](test_modeling_segformer.py_docs.md)

### `model_class`

Occurrences: 17

Context: ...()         config.return_dict = True          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_segformer.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "nvidia/segformer-b0-finetuned-ade-512-512"    ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `model_tester`

Occurrences: 29

Context: ...ortable = True      def setUp(self):         self.model_tester = SegformerModelTester(self)         self.config_...

[View in documentation](test_modeling_segformer.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...merModel,     )     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_segformer.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_segformer.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...)         self.parent.assertTrue(hasattr(config, "num_attention_heads"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_segformer.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...    batch_size=13,         image_size=64,         num_channels=3,         num_encoder_blocks=4,         depths=[...

[View in documentation](test_modeling_segformer.py_docs.md)

### `num_encoder_blocks`

Occurrences: 7

Context: ...)         self.parent.assertTrue(hasattr(config, "num_encoder_blocks"))   class SegformerModelTester:     def __init__...

[View in documentation](test_modeling_segformer.py_docs.md)

### `num_labels`

Occurrences: 11

Context: ...prob=0.1,         initializer_range=0.02,         num_labels=3,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_segformer.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...ected_reduced_seq_len],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_segformer.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "image-feature-extracti...

[View in documentation](test_modeling_segformer.py_docs.md)

### `pixel_values`

Occurrences: 21

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_segformer.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...h().cpu()          segmentation = image_processor.post_process_semantic_segmentation(outputs=outputs, target_sizes=[(500, 300)])      ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ... = num_labels         self.scope = scope      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_segformer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...f.parent.assertGreater(result.loss, 0.0)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_segformer.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_segformer.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...m transformers.testing_utils import Expectations, require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_segformer.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_segformer.py_docs.md)

### `return_labels`

Occurrences: 1

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             loss = model(**inputs).loss    ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...   encoded_inputs = image_processor(images=image, return_tensors="pt")         pixel_values = encoded_inputs.pixel...

[View in documentation](test_modeling_segformer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_segformer.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...sertEqual(out_len + 1, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_segformer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = SegformerModel...

[View in documentation](test_modeling_segformer.py_docs.md)

### `sr_ratios`

Occurrences: 6

Context: ...er_blocks=4,         depths=[1, 1, 1, 1],         sr_ratios=[8, 4, 2, 1],         hidden_sizes=[8, 8, 16, 16]...

[View in documentation](test_modeling_segformer.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...st_process_semantic_segmentation(outputs=outputs, target_sizes=[(500, 300)])         expected_shape = torch.Size...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...r_image_segmentation(*config_and_inputs)      def test_batching_equivalence(self, atol=2e-4, rtol=2e-4):         super().test...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ster(self, config_class=SegformerConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...tions, require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_for_binary_image_segmentation`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_binary_image_segmentation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_for_image_segmentation`

Occurrences: 1

Context: ...y_image_segmentation(*config_and_inputs)      def test_for_image_segmentation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...expected_reduced_seq_len],             )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_inference_image_segmentation_ade`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_image_segmentation_ade(self):         # only resize + normalize         ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_inference_image_segmentation_city`

Occurrences: 1

Context: ...d_slice, rtol=2e-4, atol=2e-4)      @slow     def test_inference_image_segmentation_city(self):         # only resize + normalize         ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...n="SegFormer does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ss             loss.backward()      @slow     def test_model_from_pretrained(self):         model_name = "nvidia/segformer-b0-...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...ethod and get_output_embeddings methods")     def test_model_get_set_embeddings(self):         pass      def test_attention_outpu...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_post_processing_semantic_segmentation`

Occurrences: 1

Context: ...d_slice, rtol=1e-1, atol=1e-1)      @slow     def test_post_processing_semantic_segmentation(self):         # only resize + normalize         ...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_segformer.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_segformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import Expectations, require_torch, slow, torch_d...

[View in documentation](test_modeling_segformer.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_segformer.py_docs.md)

### `torch`

Occurrences: 18

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         Segformer...

[View in documentation](test_modeling_segformer.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ...g_utils import Expectations, require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_segformer.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...yTorch SegFormer model."""  import unittest  from transformers import SegformerConfig, is_torch_available, is_vi...

[View in documentation](test_modeling_segformer.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...mentation,         SegformerModel,     )     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES   if is_vision_availab...

[View in documentation](test_modeling_segformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.testing_utils import Expectations, require_torch, slow, torch_d...

[View in documentation](test_modeling_segformer.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...suite for the PyTorch SegFormer model."""  import unittest  from transformers import SegformerConfig, is_tor...

[View in documentation](test_modeling_segformer.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...s=[1, 1, 2, 2],         is_training=True,         use_labels=True,         hidden_act="gelu",         hidden_d...

[View in documentation](test_modeling_segformer.py_docs.md)

