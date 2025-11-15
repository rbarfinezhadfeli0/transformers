# Keywords: test_modeling_owlv2.py

**File**: `tests/models/owlv2/test_modeling_owlv2.py`
**Keywords extracted**: 175

---

## Keyword Index

### `ConfigTester`

Occurrences: 4

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import OwlViTImageProcesso...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 5

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `OwlViTImageProcessor`

Occurrences: 7

Context: ...om PIL import Image      from transformers import OwlViTImageProcessor, OwlViTProcessor   # Copied from tests.models.owl...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `Owlv2Config`

Occurrences: 6

Context: ...y as np import requests  from transformers import Owlv2Config, Owlv2TextConfig, Owlv2VisionConfig from transfor...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `Owlv2ForObjectDetection`

Occurrences: 11

Context: ...rom torch import nn      from transformers import Owlv2ForObjectDetection, Owlv2Model, Owlv2TextModel, Owlv2VisionModel   i...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `Owlv2ForObjectDetectionTest`

Occurrences: 1

Context: ...t-base-patch32->owlv2-base-patch16-ensemble class Owlv2ForObjectDetectionTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `Owlv2ForObjectDetectionTester`

Occurrences: 2

Context: ...wlViT->Owlv2, OWL-ViT->OwlV2, OWLVIT->OWLV2 class Owlv2ForObjectDetectionTester:     def __init__(self, parent, is_training=True)...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `Owlv2ModelIntegrationTest`

Occurrences: 1

Context: ... return im   @require_vision @require_torch class Owlv2ModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `Owlv2ModelTest`

Occurrences: 1

Context: ...t-base-patch32->owlv2-base-patch16-ensemble class Owlv2ModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `Owlv2ModelTester`

Occurrences: 2

Context: ...name)         self.assertIsNotNone(model)   class Owlv2ModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `Owlv2TextModelTest`

Occurrences: 1

Context: ...t-base-patch32->owlv2-base-patch16-ensemble class Owlv2TextModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `Owlv2TextModelTester`

Occurrences: 4

Context: ...it.OwlViTTextModelTester with OwlViT->Owlv2 class Owlv2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `Owlv2VisionModelTest`

Occurrences: 1

Context: ...t-base-patch32->owlv2-base-patch16-ensemble class Owlv2VisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `Owlv2VisionModelTester`

Occurrences: 4

Context: ....OwlViTVisionModelTester with OwlViT->Owlv2 class Owlv2VisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Owlv2 model."""  import inspect import tempfile i...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...d Owlv2VisionConfig from it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretra...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ...s Owlv2VisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...lViT->Owlv2 class Owlv2VisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `all_model_classes`

Occurrences: 6

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (Owlv2VisionModel,) if is_torch_available() els...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `assert_close`

Occurrences: 8

Context: ...601]], device=torch_device)         torch.testing.assert_close(outputs.logits_per_image, expected_logits, rtol=1...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `attention_mask`

Occurrences: 19

Context: ... OWLV2 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `batch_size`

Occurrences: 24

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=32,         patch_size=2, ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `batching_equivalence`

Occurrences: 2

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test      def prepare_config_and_inputs(self):   ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `box_bias`

Occurrences: 2

Context: ...ncoding of variables: self.sqrt_num_patches, self.box_bias from (OwlViTForObjectDetection).         image_pr...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `class_embeds`

Occurrences: 1

Context: ...gits_size)         self.parent.assertEqual(result.class_embeds.shape, pred_class_embeds_size)      def prepare_c...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...elf.model_tester = Owlv2ModelTester(self)         common_properties = ["projection_dim", "logit_scale_init_value"]   ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `config_and_inputs`

Occurrences: 16

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...f.config_tester = ConfigTester(             self, config_class=Owlv2VisionConfig, has_text_modality=False, hidde...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...ester = Owlv2VisionModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Ow...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `create_and_check_model`

Occurrences: 8

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values):         model = Owlv...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `expected_default_box_bias`

Occurrences: 2

Context: ....shape, torch.Size((1, num_queries, 4)))          expected_default_box_bias = torch.tensor(             [                 [-4...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `expected_logits`

Occurrences: 4

Context: ...inputs.pixel_values.shape[0])),         )         expected_logits = torch.tensor([[-6.2229, -8.2601]], device=torch...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...e, expected_logits, rtol=1e-3, atol=1e-3)         expected_shape = torch.Size((1, 4097, 768))         self.assertE...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `expected_slice_boxes`

Occurrences: 9

Context: ...s.shape, torch.Size((1, num_queries, 4)))         expected_slice_boxes = torch.tensor(             [[0.2407, 0.0553, 0.4...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `expected_slice_logits`

Occurrences: 2

Context: ....shape, torch.Size((1, num_queries, 4)))          expected_slice_logits = torch.tensor(             [[-21.413497, -21.612...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `from_pretrained`

Occurrences: 25

Context: ...atch16-ensemble"         model = Owlv2VisionModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `get_config`

Occurrences: 12

Context: ...age_size, self.image_size])         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...            self, config_class=Owlv2VisionConfig, has_text_modality=False, hidden_size=37         )      def test_con...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...num_channels=3,         is_training=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `image_guided_detection`

Occurrences: 4

Context: ...with torch.no_grad():             outputs = model.image_guided_detection(**inputs, interpolate_pos_encoding=True)         ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `image_logits_size`

Occurrences: 2

Context: ...ntion_mask=attention_mask,             )          image_logits_size = (             self.vision_model_tester.batch_si...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `image_processor`

Occurrences: 21

Context: ...m_pretrained(model_name).to(torch_device)         image_processor = OwlViTImageProcessor.from_pretrained(model_name...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...f,         parent,         batch_size=12,         image_size=32,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `input_ids`

Occurrences: 29

Context: ...of test_modeling_common.py, as OWLV2 does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `input_mask`

Occurrences: 11

Context: ...eries, self.seq_length], self.vocab_size)         input_mask = None          if self.use_input_mask:          ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...eling_common.py, as OWLV2 does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ing suite for the PyTorch Owlv2 model."""  import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 8

Context: ....no_grad():             outputs = model(**inputs, interpolate_pos_encoding=True)          # verify the logits         self.a...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `is_torch_available`

Occurrences: 7

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `is_training`

Occurrences: 12

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...size) ** 2         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, num_patches + 1, self.hi...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...)         common_properties = ["projection_dim", "logit_scale_init_value"]         self.config_tester = ConfigTester(     ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `logits_per_image`

Occurrences: 5

Context: ...         )         self.parent.assertEqual(result.logits_per_image.shape, image_logits_size)         self.parent.ass...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `logits_per_text`

Occurrences: 3

Context: ...gits_size)         self.parent.assertEqual(result.logits_per_text.shape, text_logits_size)      def prepare_config_...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `max_diff`

Occurrences: 2

Context: ...ice_boxes = outputs.pred_boxes[0, :3, :3]         max_diff = torch.max(torch.abs(resulted_slice_boxes - expe...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `max_length`

Occurrences: 18

Context: ...f a dog"]],             images=image,             max_length=16,             padding="max_length",            ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=16,         initializer_range=0.02,         scope...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `model_name`

Occurrences: 32

Context: ...    def test_model_from_pretrained(self):         model_name = "google/owlv2-base-patch16-ensemble"         mo...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `model_tester`

Occurrences: 15

Context: ...ddings = False      def setUp(self):         self.model_tester = Owlv2VisionModelTester(self)         self.confi...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `no_grad`

Occurrences: 14

Context: ...ixel_values.to(torch.float32)          with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=32,         patch_size=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...is_training=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `num_queries`

Occurrences: 25

Context: ...f,         parent,         batch_size=12,         num_queries=4,         seq_length=16,         is_training=Tru...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `num_text`

Occurrences: 2

Context: ...)          if input_mask is not None:             num_text, seq_length = input_mask.shape              rnd_s...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np import requests  from transformers import O...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `objects_labels`

Occurrences: 2

Context: ...tputs, text_labels=text_labels         )          objects_labels = post_processed_output_with_text_labels[0]["labe...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `objects_text_labels`

Occurrences: 3

Context: ....assertListEqual(objects_labels, [0, 0])          objects_text_labels = post_processed_output_with_text_labels[0]["text...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `patch_size`

Occurrences: 20

Context: ...    batch_size=12,         image_size=32,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...(Owlv2Model,) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": O...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `pixel_values`

Occurrences: 37

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `post_process_grounded_object_detection`

Occurrences: 2

Context: ...cessing         post_processed_output = processor.post_process_grounded_object_detection(outputs)         self.assertIsNone(post_processed...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `post_processed_output`

Occurrences: 2

Context: ...ff, 3e-4)          # test post-processing         post_processed_output = processor.post_process_grounded_object_detectio...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `post_processed_output_with_text_labels`

Occurrences: 3

Context: ...post_processed_output[0]["text_labels"])          post_processed_output_with_text_labels = processor.post_process_grounded_object_detectio...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `pred_boxes`

Occurrences: 9

Context: ...         )         self.parent.assertEqual(result.pred_boxes.shape, pred_boxes_size)         self.parent.asser...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `pred_boxes_size`

Occurrences: 2

Context: ...         return_dict=True,             )          pred_boxes_size = (             self.vision_model_tester.batch_si...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `pred_class_embeds_size`

Occurrences: 2

Context: ...atch_size) ** 2,             4,         )         pred_class_embeds_size = (             self.vision_model_tester.batch_si...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `pred_logits_size`

Occurrences: 2

Context: ...atch_size) ** 2,             4,         )         pred_logits_size = (             self.vision_model_tester.batch_si...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 16

Context: ...       self.seq_length = num_patches + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ...pe, (self.batch_size, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `prepare_img`

Occurrences: 12

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `projection_dim`

Occurrences: 3

Context: ...    vision_config=self.vision_config,             projection_dim=64,         )      def create_and_check_model(sel...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `query_image`

Occurrences: 8

Context: ...m_pretrained(model_name).to(torch_device)         query_image = prepare_img()         inputs = processor(      ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `query_images`

Occurrences: 4

Context: ... processor(             images=image,             query_images=query_image,             max_length=16,          ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...mpfile import unittest  import numpy as np import requests  from transformers import Owlv2Config, Owlv2TextC...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...nfig from transformers.testing_utils import (     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_torch_accelerator,     require_torch_fp16,     require_vision,     ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...re_torch_accelerator,     require_torch_fp16,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_owlv2.py_docs.md)

### `resulted_slice_boxes`

Occurrences: 2

Context: ...pected_slice_boxes, rtol=1e-4, atol=1e-4)         resulted_slice_boxes = outputs.pred_boxes[0, :3, :3]         max_diff ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...   attention_mask=attention_mask,                 return_dict=True,             )          pred_boxes_size = ( ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...   "attention_mask": attention_mask,             "return_loss": False,         }         return config, inputs_...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...16,             padding="max_length",             return_tensors="pt",         ).to(torch_device)          # forwa...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ..._text, seq_length = input_mask.shape              rnd_start_indices = np.random.randint(1, seq_length - 1, size=(num_...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="OWLV2 does not use ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)             vision_config = Owlv2Vi...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def prepare_config_and_inp...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `setUp`

Occurrences: 4

Context: ...e ()      test_resize_embeddings = False      def setUp(self):         self.model_tester = Owlv2VisionMod...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `sqrt_num_patches`

Occurrences: 1

Context: ...on of interpolate_pos_encoding of variables: self.sqrt_num_patches, self.box_bias from (OwlViTForObjectDetection).  ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...ength - 1, size=(num_text,))             for idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `target_pred_boxes`

Occurrences: 5

Context: ...atch_size) ** 2)         self.assertEqual(outputs.target_pred_boxes.shape, torch.Size((1, num_queries, 4)))          ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...he PyTorch Owlv2 model."""  import inspect import tempfile import unittest  import numpy as np import reques...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ... {}     )      test_resize_embeddings = False     test_attention_outputs = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_config`

Occurrences: 3

Context: ...modality=False, hidden_size=37         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_forward_signature`

Occurrences: 2

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_hidden_states_output`

Occurrences: 2

Context: ...tes is tested in individual model tests")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         model_name = "google/owlv2-base-pa...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ..._logits, rtol=1e-3, atol=1e-3)      @slow     def test_inference_interpolate_pos_encoding(self):         model_name = "google/owlv2-base-pa...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_inference_object_detection`

Occurrences: 1

Context: ...rch.Size((1, num_queries, 4)))      @slow     def test_inference_object_detection(self):         model_name = "google/owlv2-base-pa...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_inference_one_shot_object_detection`

Occurrences: 1

Context: ...f a cat", "a photo of a cat"])      @slow     def test_inference_one_shot_object_detection(self):         model_name = "google/owlv2-base-pa...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_inference_one_shot_object_detection_fp16`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_inference_one_shot_object_detection_fp16(self):         model_name = "google/owlv2-base-pa...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 4

Context: ...eason="OWLV2 does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_load_vision_text_config`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_load_vision_text_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_model`

Occurrences: 4

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 4

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "google/owlv2-base-pa...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 3

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_modeling_owlvit`

Occurrences: 7

Context: ...lViTProcessor   # Copied from tests.models.owlvit.test_modeling_owlvit.OwlViTVisionModelTester with OwlViT->Owlv2 class ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_resize_embeddings`

Occurrences: 3

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...rad is tested in individual model tests")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="O...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_training`

Occurrences: 3

Context: ...on="OwlV2 does not support training yet")     def test_training(self):         pass      @unittest.skip(reason="O...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 3

Context: ...on="OwlV2 does not support training yet")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 3

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 3

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...v2TextConfig, Owlv2VisionConfig from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `tests.models.owlvit.test_modeling_owlvit.OwlViTForObjectDetectionTest`

Occurrences: 1

Context: ...onfig, inputs_dict   @require_torch # Copied from tests.models.owlvit.test_modeling_owlvit.OwlViTForObjectDetectionTest with OwlViT->Owlv2, OWL-ViT->OwlV2, OWLVIT->OWLV2...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `tests.models.owlvit.test_modeling_owlvit.OwlViTForObjectDetectionTester`

Occurrences: 1

Context: ...      self.assertIsNotNone(model)   # Copied from tests.models.owlvit.test_modeling_owlvit.OwlViTForObjectDetectionTester with OwlViT->Owlv2, OWL-ViT->OwlV2, OWLVIT->OWLV2...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `tests.models.owlvit.test_modeling_owlvit.OwlViTModelTest`

Occurrences: 1

Context: ...onfig, inputs_dict   @require_torch # Copied from tests.models.owlvit.test_modeling_owlvit.OwlViTModelTest with OwlViT->Owlv2, OWL-ViT->OwlV2, OWLVIT->OWLV2...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `tests.models.owlvit.test_modeling_owlvit.OwlViTTextModelTest`

Occurrences: 1

Context: ...onfig, inputs_dict   @require_torch # Copied from tests.models.owlvit.test_modeling_owlvit.OwlViTTextModelTest with OwlViT->Owlv2, OWL-ViT->OwlV2, OWLVIT->OWLV2...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `tests.models.owlvit.test_modeling_owlvit.OwlViTTextModelTester`

Occurrences: 1

Context: ...      self.assertIsNotNone(model)   # Copied from tests.models.owlvit.test_modeling_owlvit.OwlViTTextModelTester with OwlViT->Owlv2 class Owlv2TextModelTester:   ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `tests.models.owlvit.test_modeling_owlvit.OwlViTVisionModelTest`

Occurrences: 1

Context: ...onfig, inputs_dict   @require_torch # Copied from tests.models.owlvit.test_modeling_owlvit.OwlViTVisionModelTest with OwlViT->Owlv2, OWL-ViT->OwlV2, OWLVIT->OWLV2...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `tests.models.owlvit.test_modeling_owlvit.OwlViTVisionModelTester`

Occurrences: 1

Context: ...iTImageProcessor, OwlViTProcessor   # Copied from tests.models.owlvit.test_modeling_owlvit.OwlViTVisionModelTester with OwlViT->Owlv2 class Owlv2VisionModelTester: ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...      self.is_training = is_training         self.text_config = self.text_model_tester.get_config().to_dict()  ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ... Owlv2ModelTester:     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):     ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `text_labels`

Occurrences: 6

Context: ...processor)          image = prepare_img()         text_labels = [["a photo of a cat", "a photo of a dog"]]     ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `text_logits_size`

Occurrences: 2

Context: ....text_model_tester.num_queries,         )         text_logits_size = (             self.text_model_tester.batch_size...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `text_model_tester`

Occurrences: 13

Context: ...s = {}          self.parent = parent         self.text_model_tester = Owlv2TextModelTester(parent, **text_kwargs)    ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `tmp_dir_name`

Occurrences: 6

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `to_dict`

Occurrences: 8

Context: ...text_config = self.text_model_tester.get_config().to_dict()         self.vision_config = self.vision_model_...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `torch`

Occurrences: 49

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `torch_device`

Occurrences: 28

Context: ...ire_torch_fp16,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...nittest  import numpy as np import requests  from transformers import Owlv2Config, Owlv2TextConfig, Owlv2VisionC...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...v2Config, Owlv2TextConfig, Owlv2VisionConfig from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `unittest`

Occurrences: 29

Context: ... model."""  import inspect import tempfile import unittest  import numpy as np import requests  from transfo...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ... seq_length=16,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `vision_config`

Occurrences: 24

Context: ..._model_tester.get_config().to_dict()         self.vision_config = self.vision_model_tester.get_config().to_dict()...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):         if text_kwargs i...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `vision_model_output`

Occurrences: 1

Context: ...((1, 4097, 768))         self.assertEqual(outputs.vision_model_output.last_hidden_state.shape, expected_shape)         ...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `vision_model_tester`

Occurrences: 17

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = Owlv2VisionModelTester(parent, **vision_kwargs)...

[View in documentation](test_modeling_owlv2.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=64,         num_hidden_la...

[View in documentation](test_modeling_owlv2.py_docs.md)

