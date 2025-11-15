# Keywords: test_modeling_oneformer.py

**File**: `tests/models/oneformer/test_modeling_oneformer.py`
**Keywords extracted**: 183

---

## Keyword Index

### `AutoModelForImageClassification`

Occurrences: 2

Context: ...mon import floats_tensor from transformers import AutoModelForImageClassification, OneFormerConfig, is_torch_available, is_vision_a...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `DataParallel`

Occurrences: 1

Context: ...ing `add_module` which doesn't work well with `nn.DataParallel`"     )     def test_multi_gpu_data_parallel_forw...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `FeatureExtractionPipelineTests`

Occurrences: 1

Context: ...me,     ):         if pipeline_test_case_name == "FeatureExtractionPipelineTests":             return True          return False  ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `Image`

Occurrences: 2

Context: ...or  if is_vision_available():     from PIL import Image   class OneFormerModelTester:     def __init__(  ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `OneFormer`

Occurrences: 6

Context: ...der the License. """Testing suite for the PyTorch OneFormer model."""  import inspect import unittest from fu...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `OneFormerConfig`

Occurrences: 5

Context: ...nsformers import AutoModelForImageClassification, OneFormerConfig, is_torch_available, is_vision_available from tra...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `OneFormerForUniversalSegmentation`

Occurrences: 14

Context: ...):     import torch      from transformers import OneFormerForUniversalSegmentation, OneFormerModel      if is_vision_available():   ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `OneFormerModel`

Occurrences: 9

Context: ...formers import OneFormerForUniversalSegmentation, OneFormerModel      if is_vision_available():         from trans...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `OneFormerModelIntegrationTest`

Occurrences: 1

Context: ...")     return image   @require_vision @slow class OneFormerModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `OneFormerModelTest`

Occurrences: 1

Context: ...ss.shape, torch.Size([1]))   @require_torch class OneFormerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `OneFormerModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class OneFormerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `OneFormerProcessor`

Occurrences: 2

Context: ...ion_available():         from transformers import OneFormerProcessor  if is_vision_available():     from PIL import Im...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `OneFormerTransformerDecoder`

Occurrences: 1

Context: ...n="The `attention_mask` computed with `< 0.5` in `OneFormerTransformerDecoder.forward_prediction_heads` is sensitive to input v...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...delTesterMixin from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch OneFormer model."""  import inspect import unitte...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (OneFormerModel, OneFor...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...mport Image   class OneFormerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `add_module`

Occurrences: 1

Context: ...         reason="OneFormer has some layers using `add_module` which doesn't work well with `nn.DataParallel`" ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `all_model_classes`

Occurrences: 9

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (OneFormerModel, OneFormerForUniversalSegmentat...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `assert_close`

Occurrences: 5

Context: ...en_states[-1][0, 0, :3, :3]         torch.testing.assert_close(slice_hidden_state, expected_slice_hidden_state, ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...tests()      @is_flaky(         description="The `attention_mask` computed with `< 0.5` in `OneFormerTransformerDe...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `backbone_config`

Occurrences: 7

Context: ...      decoder_layers=2,         )          config.backbone_config.embed_dim = 16         config.backbone_config.dep...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `backbone_kwargs`

Occurrences: 1

Context: ...     config.backbone_config = None         config.backbone_kwargs = {"out_indices": [1, 2, 3]}         config.use_p...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `backbone_model`

Occurrences: 3

Context: ...    )          # load pretrained backbone         backbone_model = AutoModelForImageClassification.from_pretrained...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `backbone_name`

Occurrences: 3

Context: ...initialization_pretrained_backbone(self):         backbone_name = "microsoft/resnet-18"          # load OneFormer...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `base_model`

Occurrences: 2

Context: ...ams_match(                         backbone_model.base_model.encoder.parameters(),                         mod...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...f __init__(         self,         parent,         batch_size=2,         is_training=True,         vocab_size=9...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...ort inspect import unittest from functools import cached_property  import numpy as np  from tests.test_modeling_com...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `check_output_hidden_state`

Occurrences: 2

Context: ...puts}         return config, inputs_dict      def check_output_hidden_state(self, output, config):         encoder_hidden_sta...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `class_labels`

Occurrences: 14

Context: ...ice=torch_device) > 0.5         ).float()         class_labels = (torch.rand((self.batch_size, self.num_labels),...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `class_queries_logits`

Occurrences: 6

Context: ...  self.parent.assertEqual(                 result.class_queries_logits.shape, (self.batch_size, self.num_queries, self.n...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `comm_check_on_output`

Occurrences: 3

Context: ...o(torch_device)         model.eval()          def comm_check_on_output(result):             # let's still check that all...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ..._universal_segmentation_head_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._tester = OneFormerModelTester(self)         self.config_tester = ConfigTester(self, config_class=OneFormerConfig...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `conv_dim`

Occurrences: 1

Context: ... config.mask_dim = self.hidden_dim         config.conv_dim = self.hidden_dim          config.text_encoder_wi...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `create_and_check_oneformer_model`

Occurrences: 3

Context: ...dden_states), config.decoder_layers - 1)      def create_and_check_oneformer_model(         self, config, pixel_values, task_inputs,...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `create_and_check_oneformer_universal_segmentation_head_model`

Occurrences: 2

Context: ...heck_output_hidden_state(output, config)      def create_and_check_oneformer_universal_segmentation_head_model(         self, config, pixel_values, task_inputs,...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...ard=64,             encoder_layers=2,             decoder_layers=2,         )          config.backbone_config.embe...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `default_processor`

Occurrences: 5

Context: ...r_ade20k_swin_tiny"      @cached_property     def default_processor(self):         return OneFormerProcessor.from_pre...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...mageClassification.from_pretrained(backbone_name, device_map=torch_device)          def params_match(params1, ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `dim_feedforward`

Occurrences: 1

Context: ...          encoder_feedforward_dim=32,             dim_feedforward=64,             encoder_layers=2,             dec...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `dummy_model`

Occurrences: 6

Context: ...st_with_segmentation_maps_and_loss(self):         dummy_model = OneFormerForUniversalSegmentation.from_pretrain...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...yers=2,         )          config.backbone_config.embed_dim = 16         config.backbone_config.depths = [1, ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `encoder_feedforward_dim`

Occurrences: 1

Context: ...          num_labels=self.num_labels,             encoder_feedforward_dim=32,             dim_feedforward=64,             e...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 10

Context: ...utput_hidden_state(self, output, config):         encoder_hidden_states = output.encoder_hidden_states         pixel_deco...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ...m=32,             dim_feedforward=64,             encoder_layers=2,             decoder_layers=2,         )       ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values", "task_inputs"]             sel...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...3.0883, 3.6168]],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `expected_slice_hidden_state`

Occurrences: 10

Context: ...):             outputs = model(**inputs)          expected_slice_hidden_state = [[0.2723, 0.8280, 0.6026], [1.2699, 1.1257, 1.1...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `features_only`

Occurrences: 1

Context: ...heckpoint with timm backbone, as we can't specify features_only and out_indices         config.backbone = "resnet...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...mpy as np  from tests.test_modeling_common import floats_tensor from transformers import AutoModelForImageClassif...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `forward_prediction_heads`

Occurrences: 1

Context: ...uted with `< 0.5` in `OneFormerTransformerDecoder.forward_prediction_heads` is sensitive to input values."     )     def tes...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...k_swin_tiny"]:             model = OneFormerModel.from_pretrained(model_name)             self.assertIsNotNone(mode...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `functools`

Occurrences: 1

Context: ...er model."""  import inspect import unittest from functools import cached_property  import numpy as np  from ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...orch_device) > 0.5).long()          config = self.get_config()         return config, pixel_values, task_input...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `get_expectation`

Occurrences: 3

Context: ...ed_slice_hidden_state = torch.tensor(expectations.get_expectation()).to(torch_device)         slice_hidden_state = ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ... @unittest.skip(reason="OneFormer does not have a get_input_embeddings method")     def test_model_get_set_embeddings(se...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... ConfigTester(self, config_class=OneFormerConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `hidden_dim`

Occurrences: 10

Context: ...   max_size=32 * 8,         num_labels=4,         hidden_dim=64,         sequence_length=77,         n_ctx=4, ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...t_encoder_vocab_size=self.vocab_size,             hidden_size=self.hidden_dim,             num_queries=self.num...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...cessor = self.default_processor         processor.image_processor.num_text = dummy_model.config.num_queries - dummy...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ..., _, _ = self.prepare_config_and_inputs()         inputs_dict = {"pixel_values": pixel_values, "pixel_mask": pi...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...    @unittest.skip(reason="OneFormer does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `inputs_shape`

Occurrences: 6

Context: ..."], return_tensors="pt").to(torch_device)         inputs_shape = inputs["pixel_values"].shape         # check si...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...suite for the PyTorch OneFormer model."""  import inspect import unittest from functools import cached_prop...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...FormerModel} if is_torch_available() else {}      is_encoder_decoder = False      test_missing_keys = False      # TOD...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     is_flaky,     require_timm,     require_torch,     require...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...led tests when this model gets more usage     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...AutoModelForImageClassification, OneFormerConfig, is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `is_training`

Occurrences: 10

Context: ...lf,         parent,         batch_size=2,         is_training=True,         vocab_size=99,         use_auxiliar...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `is_vision_available`

Occurrences: 4

Context: ...ssification, OneFormerConfig, is_torch_available, is_vision_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...())[1:3]             self.assertEqual(model_class.main_input_name, observed_main_input_name)      @unittest.skip(re...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `mask_dim`

Occurrences: 1

Context: ...onfig.hidden_dim = self.hidden_dim         config.mask_dim = self.hidden_dim         config.conv_dim = self....

[View in documentation](test_modeling_oneformer.py_docs.md)

### `mask_labels`

Occurrences: 14

Context: ...ch_device)             .long()         )          mask_labels = (             torch.rand([self.batch_size, self...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `masks_queries_logits`

Occurrences: 6

Context: ...  self.parent.assertEqual(                 result.masks_queries_logits.shape,                 (self.batch_size, self.num...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `max_seq_len`

Occurrences: 1

Context: ...ask_seq_len = self.sequence_length         config.max_seq_len = self.sequence_length         config.text_encode...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `max_size`

Occurrences: 7

Context: ... num_channels=3,         min_size=32 * 8,         max_size=32 * 8,         num_labels=4,         hidden_dim=...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `min_size`

Occurrences: 8

Context: ...  num_queries=10,         num_channels=3,         min_size=32 * 8,         max_size=32 * 8,         num_labe...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `model_checkpoints`

Occurrences: 6

Context: ...(unittest.TestCase):     @cached_property     def model_checkpoints(self):         return "shi-labs/oneformer_ade20k_...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `model_class`

Occurrences: 17

Context: ...def test_model_main_input_name(self):         for model_class in self.all_model_classes:             model_sign...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...def test_model_from_pretrained(self):         for model_name in ["shi-labs/oneformer_ade20k_swin_tiny"]:      ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `model_signature`

Occurrences: 2

Context: ...odel_class in self.all_model_classes:             model_signature = inspect.signature(getattr(model_class, "forward...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `model_tester`

Occurrences: 18

Context: ...  return False      def setUp(self):         self.model_tester = OneFormerModelTester(self)         self.config_...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `n_ctx`

Occurrences: 5

Context: ...idden_dim=64,         sequence_length=77,         n_ctx=4,     ):         self.parent = parent         se...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ...put_hidden_states=False     ):         with torch.no_grad():             model = OneFormerModel(config=conf...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...liary_loss=False,         num_queries=10,         num_channels=3,         min_size=32 * 8,         max_size=32 *...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ... self.num_channels         config.backbone_config.num_heads = [1, 1, 2, 2]         config.backbone = None    ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...min_size=32 * 8,         max_size=32 * 8,         num_labels=4,         hidden_dim=64,         sequence_length...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `num_queries`

Occurrences: 12

Context: ...ize=99,         use_auxiliary_loss=False,         num_queries=10,         num_channels=3,         min_size=32 *...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `num_text`

Occurrences: 1

Context: ...fault_processor         processor.image_processor.num_text = dummy_model.config.num_queries - dummy_model.co...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...est from functools import cached_property  import numpy as np  from tests.test_modeling_common import flo...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `observed_main_input_name`

Occurrences: 2

Context: ...the name of the argument after `self`             observed_main_input_name = list(model_signature.parameters.keys())[1:3]   ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ..._config = None         config.backbone_kwargs = {"out_indices": [1, 2, 3]}         config.use_pretrained_backbo...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...rch_device)             outputs = model(**inputs, output_attentions=True)             self.assertTrue(outputs.attenti...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...f, config, pixel_values, task_inputs, pixel_mask, output_hidden_states=False     ):         with torch.no_grad():       ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `params_match`

Occurrences: 3

Context: ...kbone_name, device_map=torch_device)          def params_match(params1, params2):             return all((p1 == ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...Segmentation) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": OneFormerModel} if is_to...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `pixel_decoder_hidden_states`

Occurrences: 10

Context: ...den_states = output.encoder_hidden_states         pixel_decoder_hidden_states = output.pixel_decoder_hidden_states         tran...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `pixel_level_module`

Occurrences: 6

Context: ...coder.parameters(),                         model.pixel_level_module.encoder.encoder.parameters(),                    ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `pixel_mask`

Occurrences: 15

Context: ...ngth)).to(torch_device).long()         )          pixel_mask = torch.ones([self.batch_size, self.min_size, sel...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `pixel_values`

Occurrences: 25

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...quence_length         self.n_ctx = n_ctx      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ..._ctx = self.n_ctx          return config      def prepare_config_and_inputs_for_common(self):         config, pixel_values, task_inputs,...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "Fe...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `require_timm`

Occurrences: 2

Context: ...tils import (     Expectations,     is_flaky,     require_timm,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...Expectations,     is_flaky,     require_timm,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...s_flaky,     require_timm,     require_torch,     require_torch_accelerator,     require_torch_fp16,     require_torch_multi_...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...re_torch_accelerator,     require_torch_fp16,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...uire_torch_fp16,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `retain_grad`

Occurrences: 5

Context: ...er_hidden_states[0]         encoder_hidden_states.retain_grad()          pixel_decoder_hidden_states = outputs....

[View in documentation](test_modeling_oneformer.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...ions.retain_grad()          outputs.loss.backward(retain_graph=True)          self.assertIsNotNone(encoder_hidde...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...)         inputs = processor(image, ["semantic"], return_tensors="pt").to(torch_device)         inputs_shape = inp...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @is_flaky(         description="The `atten...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `segmentation_maps`

Occurrences: 1

Context: ...            ["semantic", "semantic"],             segmentation_maps=[np.zeros((384, 384)).astype(np.float32), np.zero...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...     num_labels=4,         hidden_dim=64,         sequence_length=77,         n_ctx=4,     ):         self.parent =...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...       return True          return False      def setUp(self):         self.model_tester = OneFormerModel...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `slice_hidden_state`

Occurrences: 6

Context: ...cted_slice_hidden_state).to(torch_device)         slice_hidden_state = outputs.encoder_hidden_states[-1][0, 0, :3, :3]...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `task_inputs`

Occurrences: 25

Context: ...).to(             torch_device         )          task_inputs = (             torch.randint(high=self.vocab_siz...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `task_inputs_shape`

Occurrences: 2

Context: ...ertEqual(inputs_shape, (1, 3, 512, 682))          task_inputs_shape = inputs["task_inputs"].shape         # check siz...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `task_seq_len`

Occurrences: 1

Context: ...xt_encoder_width = self.hidden_dim         config.task_seq_len = self.sequence_length         config.max_seq_len...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...ig, **inputs, output_hidden_states=True)      def test_attention_outputs(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_backbone_selection`

Occurrences: 1

Context: ...tNone(attentions.grad)      @require_timm     def test_backbone_selection(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...ads` is sensitive to input values."     )     def test_batching_equivalence(self):         super().test_batching_equivalence(...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...neFormerConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...re_vision,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...ata_parallel_forward(self):         pass      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...on="OneFormer is not a generative model")     def test_generate_without_input_ids(self):         pass      @unittest.skip(reason="O...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...elf.assertTrue(outputs.loss is not None)      def test_hidden_states_output(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_inference_fp16`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_inference_fp16(self):         model = (             OneFormerFor...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...ints) if is_vision_available() else None      def test_inference_no_head(self):         model = OneFormerModel.from_pretra...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_inference_universal_segmentation_head`

Occurrences: 1

Context: ...n_state, atol=TOLERANCE, rtol=TOLERANCE)      def test_inference_universal_segmentation_head(self):         model = OneFormerForUniversalSegme...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_initialization_pretrained_backbone`

Occurrences: 1

Context: ...sertTrue(outputs.attentions is not None)      def test_initialization_pretrained_backbone(self):         backbone_name = "microsoft/resnet-...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...n="OneFormer does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="O...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...le() else {}      is_encoder_decoder = False      test_missing_keys = False      # TODO: Fix the failed tests when th...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...names[:2], expected_arg_names)      @slow     def test_model_from_pretrained(self):         for model_name in ["shi-labs/onefo...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ... not have a get_input_embeddings method")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="O...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_model_main_input_name`

Occurrences: 1

Context: ...mentation_head_model(*config_and_inputs)      def test_model_main_input_name(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_model_with_labels`

Occurrences: 1

Context: ...             self.assertIsNotNone(model)      def test_model_with_labels(self):         size = (self.model_tester.min_size...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ...t cached_property  import numpy as np  from tests.test_modeling_common import floats_tensor from transformers import Aut...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...t work well with `nn.DataParallel`"     )     def test_multi_gpu_data_parallel_forward(self):         pass      def test_forward_signatu...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_oneformer_model`

Occurrences: 1

Context: ...     super().test_batching_equivalence()      def test_oneformer_model(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_oneformer_universal_segmentation_head_model`

Occurrences: 1

Context: ...g, **inputs, output_hidden_states=False)      def test_oneformer_universal_segmentation_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...t_modeling_common import ModelTesterMixin from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...OneFormer does not use token embeddings")     def test_resize_tokens_embeddings(self):         pass      @require_torch_multi_gpu...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...s         ).loss         loss.backward()      def test_retain_grad_hidden_states_attentions(self):         # only OneFormerForUniversalSegmen...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...                     )                 )      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `test_with_segmentation_maps_and_loss`

Occurrences: 1

Context: ..._grad():             _ = model(**inputs)      def test_with_segmentation_maps_and_loss(self):         dummy_model = OneFormerForUniversa...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import (     Expectations,     is_flaky,     requ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `tests.test_modeling_common`

Occurrences: 1

Context: ... import cached_property  import numpy as np  from tests.test_modeling_common import floats_tensor from transformers import Aut...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `text_encoder_context_length`

Occurrences: 1

Context: ...max_seq_len = self.sequence_length         config.text_encoder_context_length = self.sequence_length         config.text_encode...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `text_encoder_n_ctx`

Occurrences: 2

Context: ...text_length = self.sequence_length         config.text_encoder_n_ctx = self.n_ctx          return config      def prep...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `text_encoder_vocab_size`

Occurrences: 1

Context: ...f):         config = OneFormerConfig(             text_encoder_vocab_size=self.vocab_size,             hidden_size=self.hid...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `text_encoder_width`

Occurrences: 1

Context: ...config.conv_dim = self.hidden_dim          config.text_encoder_width = self.hidden_dim         config.task_seq_len = s...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `text_inputs`

Occurrences: 14

Context: ...ze, self.max_size], device=torch_device)          text_inputs = (             torch.randint(                 hi...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `torch`

Occurrences: 31

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import OneFormerForUnivers...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `torch_device`

Occurrences: 40

Context: ...orch_multi_gpu,     require_vision,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `transformer_decoder_class_predictions`

Occurrences: 5

Context: ...ixel_decoder_hidden_states.retain_grad()          transformer_decoder_class_predictions = outputs.transformer_decoder_class_predictions  ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `transformer_decoder_hidden_states`

Occurrences: 5

Context: ...ates = output.pixel_decoder_hidden_states         transformer_decoder_hidden_states = output.transformer_decoder_hidden_states       ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `transformer_decoder_mask_predictions`

Occurrences: 4

Context: ..._decoder_class_predictions.retain_grad()          transformer_decoder_mask_predictions = outputs.transformer_decoder_mask_predictions   ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `transformer_decoder_object_queries`

Occurrences: 1

Context: ...      self.parent.assertEqual(             output.transformer_decoder_object_queries.shape,             (self.batch_size, self.num_que...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ts.test_modeling_common import floats_tensor from transformers import AutoModelForImageClassification, OneFormer...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.testing_utils import (     Expectations,     is_flaky,     requ...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...yTorch OneFormer model."""  import inspect import unittest from functools import cached_property  import num...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `use_auxiliary_loss`

Occurrences: 3

Context: ... is_training=True,         vocab_size=99,         use_auxiliary_loss=False,         num_queries=10,         num_channe...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 2

Context: ...(             backbone=backbone_name,             use_pretrained_backbone=True,         )          # load pretrained backbo...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `use_timm_backbone`

Occurrences: 2

Context: ...      config.backbone = "resnet18"         config.use_timm_backbone = True          for model_class in self.all_model...

[View in documentation](test_modeling_oneformer.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...  batch_size=2,         is_training=True,         vocab_size=99,         use_auxiliary_loss=False,         num...

[View in documentation](test_modeling_oneformer.py_docs.md)

