# Keywords: test_modeling_mask2former.py

**File**: `tests/models/mask2former/test_modeling_mask2former.py`
**Keywords extracted**: 155

---

## Keyword Index

### `AutoModelForImageClassification`

Occurrences: 2

Context: ...mon import floats_tensor from transformers import AutoModelForImageClassification, Mask2FormerConfig, is_torch_available, is_vision...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `DataParallel`

Occurrences: 1

Context: ...ing `add_module` which doesn't work well with `nn.DataParallel`"     )     def test_multi_gpu_data_parallel_forw...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `Image`

Occurrences: 2

Context: ...or  if is_vision_available():     from PIL import Image   class Mask2FormerModelTester:     def __init__(...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `Mask2FormerForUniversalSegmentation`

Occurrences: 11

Context: ...):     import torch      from transformers import Mask2FormerForUniversalSegmentation, Mask2FormerModel      if is_vision_available(): ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `Mask2FormerImageProcessor`

Occurrences: 2

Context: ...ion_available():         from transformers import Mask2FormerImageProcessor  if is_vision_available():     from PIL import Im...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `Mask2FormerModelIntegrationTest`

Occurrences: 1

Context: ...")     return image   @require_vision @slow class Mask2FormerModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `Mask2FormerModelTest`

Occurrences: 1

Context: ...oss.shape, torch.Size([]))   @require_torch class Mask2FormerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `Mask2FormerModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class Mask2FormerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...delTesterMixin from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Mask2Former model."""  import unittest from funct...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Mask2FormerModel, Mask...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ort Image   class Mask2FormerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `add_module`

Occurrences: 1

Context: ...       reason="Mask2Former has some layers using `add_module` which doesn't work well with `nn.DataParallel`" ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Mask2FormerModel, Mask2FormerForUniversalSegme...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `assert_close`

Occurrences: 7

Context: ...         ).to(torch_device)         torch.testing.assert_close(             outputs.encoder_last_hidden_state[0,...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `backbone_config`

Occurrences: 8

Context: ...nfig.num_labels = self.num_labels          config.backbone_config.embed_dim = 16         config.backbone_config.dep...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `backbone_kwargs`

Occurrences: 1

Context: ...     config.backbone_config = None         config.backbone_kwargs = {"out_indices": [1, 2, 3]}         config.use_p...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `backbone_model`

Occurrences: 3

Context: ...    )          # load pretrained backbone         backbone_model = AutoModelForImageClassification.from_pretrained...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `backbone_name`

Occurrences: 3

Context: ...initialization_pretrained_backbone(self):         backbone_name = "microsoft/resnet-18"          # load Mask2Form...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `base_model`

Occurrences: 2

Context: ...ams_match(                         backbone_model.base_model.encoder.parameters(),                         mod...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...f __init__(         self,         parent,         batch_size=2,         is_training=True,         use_auxiliar...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ... model."""  import unittest from functools import cached_property  import numpy as np import pytest  from tests.tes...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `check_output_hidden_state`

Occurrences: 2

Context: ...mask}         return config, inputs_dict      def check_output_hidden_state(self, output, config):         encoder_hidden_sta...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `class_labels`

Occurrences: 14

Context: ...ice=torch_device) > 0.5         ).float()         class_labels = (torch.rand((self.batch_size, self.num_labels),...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `class_queries_logits`

Occurrences: 10

Context: ...  self.parent.assertEqual(                 result.class_queries_logits.shape, (self.batch_size, self.num_queries, self.n...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `comm_check_on_output`

Occurrences: 3

Context: ...o(torch_device)         model.eval()          def comm_check_on_output(result):             # let's still check that all...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...r_instance_segmentation_head_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Mask2FormerConfig, has_text_modality=False)      ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ester = Mask2FormerModelTester(self)         self.config_tester = ConfigTester(self, config_class=Mask2FormerConf...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `create_and_check_mask2former_instance_segmentation_head_model`

Occurrences: 2

Context: ...heck_output_hidden_state(output, config)      def create_and_check_mask2former_instance_segmentation_head_model(         self, config, pixel_values, pixel_mask, ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `create_and_check_mask2former_model`

Occurrences: 3

Context: ...r_hidden_states), config.decoder_layers)      def create_and_check_mask2former_model(self, config, pixel_values, pixel_mask, output_hi...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...          num_labels=self.num_labels,             decoder_layers=2,             encoder_layers=2,             feat...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `default_image_processor`

Occurrences: 6

Context: ...mall-coco-instance"      @cached_property     def default_image_processor(self):         return Mask2FormerImageProcessor.f...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...mageClassification.from_pretrained(backbone_name, device_map=torch_device)          def params_match(params1, ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `dim_feedforward`

Occurrences: 1

Context: ...          encoder_feedforward_dim=16,             dim_feedforward=32,             num_queries=self.num_queries,    ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `eager_outputs`

Occurrences: 5

Context: ...      )         with torch.no_grad():             eager_outputs = model(**inputs)             exported_outputs = ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...= self.num_labels          config.backbone_config.embed_dim = 16         config.backbone_config.depths = [1, ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `encoder_feedforward_dim`

Occurrences: 1

Context: ...hidden_layers=self.num_hidden_layers,             encoder_feedforward_dim=16,             dim_feedforward=32,             n...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `encoder_hidden_states`

Occurrences: 7

Context: ...utput_hidden_state(self, output, config):         encoder_hidden_states = output.encoder_hidden_states         pixel_deco...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...s not None)         self.parent.assertTrue(output.encoder_last_hidden_state is not None)          if output_hidden_states:   ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...labels,             decoder_layers=2,             encoder_layers=2,             feature_size=16,         )        ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...               ],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `expected_slice_hidden_state`

Occurrences: 6

Context: ...):             outputs = model(**inputs)          expected_slice_hidden_state = torch.tensor(             [                 [-0...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `exported_outputs`

Occurrences: 5

Context: ...      eager_outputs = model(**inputs)             exported_outputs = exported_program.module().forward(inputs["pixel...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `exported_program`

Occurrences: 2

Context: ...e, return_tensors="pt").to(torch_device)          exported_program = torch.export.export(             model,        ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `feature_size`

Occurrences: 2

Context: ...yers=2,             encoder_layers=2,             feature_size=16,         )         config.num_queries = self.n...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `features_only`

Occurrences: 1

Context: ...heckpoint with timm backbone, as we can't specify features_only and out_indices         config.backbone = "resnet...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...rt pytest  from tests.test_modeling_common import floats_tensor from transformers import AutoModelForImageClassif...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...-instance"]:             model = Mask2FormerModel.from_pretrained(model_name)             self.assertIsNotNone(mode...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `functools`

Occurrences: 1

Context: ...Torch Mask2Former model."""  import unittest from functools import cached_property  import numpy as np import...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...orch_device) > 0.5).long()          config = self.get_config()         return config, pixel_values, pixel_mask...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `get_expectation`

Occurrences: 4

Context: ...ed_slice_hidden_state = torch.tensor(expectations.get_expectation()).to(torch_device)         torch.testing.assert_...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...unittest.skip(reason="Mask2Former does not have a get_input_embeddings method")     def test_model_get_set_embeddings(se...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...onfigTester(self, config_class=Mask2FormerConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `hidden_dim`

Occurrences: 10

Context: ...   max_size=32 * 8,         num_labels=4,         hidden_dim=64,         num_attention_heads=4,         num_hi...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...:         config = Mask2FormerConfig(             hidden_size=self.hidden_dim,             num_attention_heads=...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `image_processor`

Occurrences: 10

Context: ...(self.model_checkpoints).to(torch_device)         image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ..., _, _ = self.prepare_config_and_inputs()         inputs_dict = {"pixel_values": pixel_values, "pixel_mask": pi...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...  @unittest.skip(reason="Mask2Former does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `inputs_shape`

Occurrences: 10

Context: ...ge, return_tensors="pt").to(torch_device)         inputs_shape = inputs["pixel_values"].shape         # check si...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...FormerModel} if is_torch_available() else {}      is_encoder_decoder = False      test_missing_keys = False     test_t...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...toModelForImageClassification, Mask2FormerConfig, is_torch_available, is_vision_available from transformers.pytorch_ut...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `is_torch_greater_or_equal_than_2_4`

Occurrences: 2

Context: ..._available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...lf,         parent,         batch_size=2,         is_training=True,         use_auxiliary_loss=False,         n...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `is_vision_available`

Occurrences: 4

Context: ...ification, Mask2FormerConfig, is_torch_available, is_vision_available from transformers.pytorch_utils import is_torch_g...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `mask_feature_size`

Occurrences: 2

Context: ...        self.hidden_dim = hidden_dim         self.mask_feature_size = hidden_dim         self.num_attention_heads = n...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `mask_labels`

Occurrences: 14

Context: ...ze, self.max_size], device=torch_device)          mask_labels = (             torch.rand([self.batch_size, self...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `masks_queries_logits`

Occurrences: 10

Context: ...  self.parent.assertEqual(                 result.masks_queries_logits.shape,                 (self.batch_size, self.num...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `max_size`

Occurrences: 7

Context: ... num_channels=3,         min_size=32 * 8,         max_size=32 * 8,         num_labels=4,         hidden_dim=...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `min_size`

Occurrences: 8

Context: ...  num_queries=10,         num_channels=3,         min_size=32 * 8,         max_size=32 * 8,         num_labe...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `model_checkpoints`

Occurrences: 7

Context: ...(unittest.TestCase):     @cached_property     def model_checkpoints(self):         return "facebook/mask2former-swin-...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `model_class`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...def test_model_from_pretrained(self):         for model_name in ["facebook/mask2former-swin-small-coco-instanc...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `model_tester`

Occurrences: 15

Context: ...ortable = True      def setUp(self):         self.model_tester = Mask2FormerModelTester(self)         self.confi...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ..., output_hidden_states=False):         with torch.no_grad():             model = Mask2FormerModel(config=co...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...     num_labels=4,         hidden_dim=64,         num_attention_heads=4,         num_hidden_layers=2,     ):         se...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...liary_loss=False,         num_queries=10,         num_channels=3,         min_size=32 * 8,         max_size=32 *...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ... self.num_channels         config.backbone_config.num_heads = [1, 1, 2, 2]         config.backbone = None    ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...en_dim=64,         num_attention_heads=4,         num_hidden_layers=2,     ):         self.parent = parent         se...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `num_labels`

Occurrences: 11

Context: ...min_size=32 * 8,         max_size=32 * 8,         num_labels=4,         hidden_dim=64,         num_attention_h...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `num_queries`

Occurrences: 12

Context: ...g=True,         use_auxiliary_loss=False,         num_queries=10,         num_channels=3,         min_size=32 *...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...est from functools import cached_property  import numpy as np import pytest  from tests.test_modeling_com...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ..._config = None         config.backbone_kwargs = {"out_indices": [1, 2, 3]}         config.use_pretrained_backbo...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...rch_device)             outputs = model(**inputs, output_attentions=True)             self.assertTrue(outputs.attenti...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...mer_model(self, config, pixel_values, pixel_mask, output_hidden_states=False):         with torch.no_grad():            ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `params_match`

Occurrences: 3

Context: ...kbone_name, device_map=torch_device)          def params_match(params1, params2):             return all((p1 == ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...Segmentation) if is_torch_available() else ()     pipeline_model_mapping = {"image-feature-extraction": Mask2FormerModel} ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `pixel_decoder_hidden_states`

Occurrences: 7

Context: ...den_states = output.encoder_hidden_states         pixel_decoder_hidden_states = output.pixel_decoder_hidden_states         tran...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `pixel_decoder_last_hidden_state`

Occurrences: 3

Context: ...tate exists         self.parent.assertTrue(output.pixel_decoder_last_hidden_state is not None)         self.parent.assertTrue(outpu...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `pixel_level_module`

Occurrences: 6

Context: ...merModel":                 self.assertEqual(model.pixel_level_module.encoder.out_indices, [1, 2, 3])             elif ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `pixel_mask`

Occurrences: 17

Context: ...).to(             torch_device         )          pixel_mask = torch.ones([self.batch_size, self.min_size, sel...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `pixel_values`

Occurrences: 26

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...lf.num_hidden_layers = num_hidden_layers      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ... = self.hidden_dim         return config      def prepare_config_and_inputs_for_common(self):         config, pixel_values, pixel_mask, ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `prepare_img`

Occurrences: 5

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...import cached_property  import numpy as np import pytest  from tests.test_modeling_common import floats_te...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from tr...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `require_timm`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     require_timm,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... import (     Expectations,     require_timm,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...tations,     require_timm,     require_torch,     require_torch_accelerator,     require_torch_fp16,     require_torch_multi_...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...re_torch_accelerator,     require_torch_fp16,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...uire_torch_fp16,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `retain_grad`

Occurrences: 4

Context: ...er_hidden_states[0]         encoder_hidden_states.retain_grad()          pixel_decoder_hidden_states = outputs....

[View in documentation](test_modeling_mask2former.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...ions.retain_grad()          outputs.loss.backward(retain_graph=True)          self.assertIsNotNone(encoder_hidde...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...are_img()         inputs = image_processor(image, return_tensors="pt").to(torch_device)         inputs_shape = inp...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_mask2former_model(self):         ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `segmentation_maps`

Occurrences: 1

Context: ...0, 1333)), np.zeros((3, 800, 1333))],             segmentation_maps=[np.zeros((384, 384)).astype(np.float32), np.zero...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = Mask2FormerMod...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...ig, **inputs, output_hidden_states=True)      def test_attention_outputs(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_backbone_selection`

Occurrences: 1

Context: ...tNone(attentions.grad)      @require_timm     def test_backbone_selection(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...k2FormerConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...re_vision,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_export`

Occurrences: 1

Context: ...None)      @pytest.mark.torch_export_test     def test_export(self):         if not is_torch_greater_or_equal_t...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...="Mask2Former is not a generative model")     def test_generate_without_input_ids(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...elf.assertTrue(outputs.loss is not None)      def test_hidden_states_output(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_inference_fp16`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_inference_fp16(self):         model = (             Mask2FormerF...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...ints) if is_vision_available() else None      def test_inference_no_head(self):         model = Mask2FormerModel.from_pret...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_inference_universal_segmentation_head`

Occurrences: 1

Context: ...=TOLERANCE, rtol=TOLERANCE)  # fmt: skip      def test_inference_universal_segmentation_head(self):         model = Mask2FormerForUniversalSeg...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_initialization_pretrained_backbone`

Occurrences: 1

Context: ...l_module.encoder.out_indices, [1, 2, 3])      def test_initialization_pretrained_backbone(self):         backbone_name = "microsoft/resnet-...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ..."Mask2Former does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_mask2former_instance_segmentation_head_model`

Occurrences: 1

Context: ...g, **inputs, output_hidden_states=False)      def test_mask2former_instance_segmentation_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_mask2former_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_mask2former_model(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...le() else {}      is_encoder_decoder = False      test_missing_keys = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...el_forward(self):         pass      @slow     def test_model_from_pretrained(self):         for model_name in ["facebook/mask2...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ... not have a get_input_embeddings method")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_model_with_labels`

Occurrences: 1

Context: ...             self.assertIsNotNone(model)      def test_model_with_labels(self):         size = (self.model_tester.min_size...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ...rty  import numpy as np import pytest  from tests.test_modeling_common import floats_tensor from transformers import Aut...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...t work well with `nn.DataParallel`"     )     def test_multi_gpu_data_parallel_forward(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...t_modeling_common import ModelTesterMixin from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...sk2Former does not use token embeddings")     def test_resize_tokens_embeddings(self):         pass      @require_torch_multi_gpu...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...ass_labels).loss         loss.backward()      def test_retain_grad_hidden_states_attentions(self):         model_class = self.all_model_class...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...ecoder = False      test_missing_keys = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...sertTrue(outputs.attentions is not None)      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `test_with_segmentation_maps_and_loss`

Occurrences: 1

Context: ..._grad():             _ = model(**inputs)      def test_with_segmentation_maps_and_loss(self):         model = Mask2FormerForUniversalSeg...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...torch_greater_or_equal_than_2_4 from transformers.testing_utils import (     Expectations,     require_timm,     ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `tests.test_modeling_common`

Occurrences: 1

Context: ..._property  import numpy as np import pytest  from tests.test_modeling_common import floats_tensor from transformers import Aut...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `torch`

Occurrences: 31

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import Mask2FormerForUnive...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `torch_device`

Occurrences: 35

Context: ...orch_multi_gpu,     require_vision,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...tTrue(outputs.loss is not None)      @pytest.mark.torch_export_test     def test_export(self):         if not is_torc...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `transformer_decoder_hidden_states`

Occurrences: 7

Context: ...ates = output.pixel_decoder_hidden_states         transformer_decoder_hidden_states = output.transformer_decoder_hidden_states       ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `transformer_decoder_last_hidden_state`

Occurrences: 3

Context: ...      self.parent.assertEqual(             output.transformer_decoder_last_hidden_state.shape,             (self.batch_size, self.num_que...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ts.test_modeling_common import floats_tensor from transformers import AutoModelForImageClassification, Mask2Form...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `transformers.pytorch_utils`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from tr...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ls import is_torch_greater_or_equal_than_2_4 from transformers.testing_utils import (     Expectations,     require_timm,     ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...ite for the PyTorch Mask2Former model."""  import unittest from functools import cached_property  import num...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `use_auxiliary_loss`

Occurrences: 3

Context: ...  batch_size=2,         is_training=True,         use_auxiliary_loss=False,         num_queries=10,         num_channe...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 2

Context: ...wargs = {"out_indices": [1, 2, 3]}         config.use_pretrained_backbone = True          # Load a timm backbone         # ...

[View in documentation](test_modeling_mask2former.py_docs.md)

### `use_timm_backbone`

Occurrences: 2

Context: ...      config.backbone = "resnet18"         config.use_timm_backbone = True          for model_class in self.all_model...

[View in documentation](test_modeling_mask2former.py_docs.md)

