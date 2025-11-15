# Keywords: test_modeling_swiftformer.py

**File**: `tests/models/swiftformer/test_modeling_swiftformer.py`
**Keywords extracted**: 109

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import ViTImageProcessor  ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch SwiftFormer model."""  import unittest from funct...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `SwiftFormer`

Occurrences: 5

Context: ...der the License. """Testing suite for the PyTorch SwiftFormer model."""  import unittest from functools import ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `SwiftFormerConfig`

Occurrences: 3

Context: ... import cached_property  from transformers import SwiftFormerConfig from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `SwiftFormerForImageClassification`

Occurrences: 6

Context: ...rom torch import nn      from transformers import SwiftFormerForImageClassification, SwiftFormerModel   if is_vision_available():    ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `SwiftFormerModel`

Occurrences: 5

Context: ...formers import SwiftFormerForImageClassification, SwiftFormerModel   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `SwiftFormerModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class SwiftFormerModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `SwiftFormerModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SwiftFormerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `SwiftFormerModelTester`

Occurrences: 2

Context: ...rom transformers import ViTImageProcessor   class SwiftFormerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `ViTImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import ViTImageProcessor   class SwiftFormerModelTester:     def __init__(...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...Processor   class SwiftFormerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (SwiftFormerModel, SwiftFormerForImageClassific...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...0811e00]]).to(torch_device)         torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=1e-4,...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...Former does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 3

Context: ...ls=True,         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         image_size=224,         num_labels=3...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=13,         num_channels=3,         is_training=T...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  from transformers import SwiftFormerConfig from ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=SwiftFormerConfig,             has_text_modality=...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ester = SwiftFormerModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ....batch_size, self.embed_dims[-1], 7, 7))      def create_and_check_for_image_classification(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...  layer_scale_init_value=1e-5,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return ViTImageProcessor.from_pret...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `down_pad`

Occurrences: 1

Context: ...ch_size=3,             down_stride=2,             down_pad=1,             drop_rate=0.0,             drop_pa...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `down_patch_size`

Occurrences: 1

Context: ...          num_labels=self.num_labels,             down_patch_size=3,             down_stride=2,             down_pa...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `down_stride`

Occurrences: 1

Context: ...abels,             down_patch_size=3,             down_stride=2,             down_pad=1,             drop_rate=...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...own_pad=1,             drop_rate=0.0,             drop_path_rate=0.0,             use_layer_scale=True,           ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `drop_rate`

Occurrences: 1

Context: ...own_stride=2,             down_pad=1,             drop_rate=0.0,             drop_path_rate=0.0,             ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `embed_dims`

Occurrences: 8

Context: ...els=3,         layer_depths=[1, 1, 1, 1],         embed_dims=[16, 16, 32, 32],     ):         self.parent = pa...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `expected_num_stages`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_stages = 8             self.assertEqual(len(hidden_state...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...al(outputs.logits.shape, expected_shape)          expected_slice = torch.tensor([[-2.1703e00, 2.1107e00, -2.0811e0...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: .../swiftformer-xs"         model = SwiftFormerModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `functools`

Occurrences: 1

Context: ...Torch SwiftFormer model."""  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...model = model_class(config)             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     has_attentions = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...      config_class=SwiftFormerConfig,             has_text_modality=False,             hidden_size=37,             nu...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...downsamples=[True, True, True, True],             hidden_act="gelu",             num_labels=self.num_labels,  ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...s_training=True,         use_labels=True,         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...             has_text_modality=False,             hidden_size=37,             num_attention_heads=12,          ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...MBZUAI/swiftformer-xs").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...        attention_probs_dropout_prob=0.1,         image_size=224,         num_labels=3,         layer_depths=[...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...t_modeling_common.py, as SwiftFormer does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ...abels) = self.prepare_config_and_inputs()         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...common.py, as SwiftFormer does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...   batch_size=13,         num_channels=3,         is_training=True,         use_labels=True,         hidden_dro...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...el_values)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.embed_dims[-1], 7, ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `layer_depths`

Occurrences: 4

Context: ...    image_size=224,         num_labels=3,         layer_depths=[1, 1, 1, 1],         embed_dims=[16, 16, 32, 32]...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `layer_scale_init_value`

Occurrences: 1

Context: ....0,             use_layer_scale=True,             layer_scale_init_value=1e-5,         )      def create_and_check_model(s...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ...          embed_dims=self.embed_dims,             mlp_ratio=4,             downsamples=[True, True, True, Tru...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `model_class`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "MBZUAI/swiftformer-xs"         model = SwiftFo...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `model_tester`

Occurrences: 11

Context: ...ortable = True      def setUp(self):         self.model_tester = SwiftFormerModelTester(self)         self.confi...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ty=False,             hidden_size=37,             num_attention_heads=12,             num_hidden_layers=12,         )  ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...f,         parent,         batch_size=13,         num_channels=3,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...,             num_attention_heads=12,             num_hidden_layers=12,         )      def test_config(self):        ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...dropout_prob=0.1,         image_size=224,         num_labels=3,         layer_depths=[1, 1, 1, 1],         emb...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...assification) if is_torch_available() else ()     pipeline_model_mapping = (         {"image-feature-extraction": SwiftFor...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...ths         self.embed_dims = embed_dims      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...ape, (self.batch_size, self.num_labels))      def prepare_config_and_inputs_for_common(self):         (config, pixel_values, labels) = s...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...nfig from transformers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="SwiftFormer does no...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (SwiftFormerMod...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = SwiftFormerMod...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ..."SwiftFormer does not output attentions")     def test_attention_outputs(self):         pass      def test_hidden_states_o...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...         num_hidden_layers=12,         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...st_attention_outputs(self):         pass      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_image_classification_head(self):         model = SwiftFormerForImageClassif...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ..."SwiftFormer does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "MBZUAI/swiftformer-x...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     has_attentions = False     test_torch...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...embeddings = False     has_attentions = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ormers import SwiftFormerConfig from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `torch`

Occurrences: 8

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ... require_torch,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers import SwiftFormerConfig from transformers.testin...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...  from transformers import SwiftFormerConfig from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...ite for the PyTorch SwiftFormer model."""  import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...num_channels=3,         is_training=True,         use_labels=True,         hidden_dropout_prob=0.1,         at...

[View in documentation](test_modeling_swiftformer.py_docs.md)

### `use_layer_scale`

Occurrences: 1

Context: ...=0.0,             drop_path_rate=0.0,             use_layer_scale=True,             layer_scale_init_value=1e-5,   ...

[View in documentation](test_modeling_swiftformer.py_docs.md)

