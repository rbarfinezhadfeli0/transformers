# Keywords: test_modeling_flava.py

**File**: `tests/models/flava/test_modeling_flava.py`
**Keywords extracted**: 210

---

## Keyword Index

### `ConfigTester`

Occurrences: 7

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaConfig`

Occurrences: 7

Context: ...p import requests  from transformers import (     FlavaConfig,     FlavaImageCodebookConfig,     FlavaImageConf...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaForPreTraining`

Occurrences: 6

Context: ...import nn      from transformers import (         FlavaForPreTraining,         FlavaImageCodebook,         FlavaImageMo...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaForPreTrainingIntegrationTest`

Occurrences: 1

Context: ... places=4)   @require_vision @require_torch class FlavaForPreTrainingIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaForPreTrainingTest`

Occurrences: 1

Context: ...ult.multimodal_embeddings)   @require_torch class FlavaForPreTrainingTest(FlavaModelTest):     all_model_classes = (FlavaFo...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaForPreTrainingTester`

Occurrences: 2

Context: ...name)         self.assertIsNotNone(model)   class FlavaForPreTrainingTester(FlavaModelTester):     model_class = FlavaForPreT...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaImageCodebook`

Occurrences: 5

Context: ...ers import (         FlavaForPreTraining,         FlavaImageCodebook,         FlavaImageModel,         FlavaModel,    ...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaImageCodebookConfig`

Occurrences: 3

Context: ...  from transformers import (     FlavaConfig,     FlavaImageCodebookConfig,     FlavaImageConfig,     FlavaMultimodalConfig,...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaImageCodebookTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class FlavaImageCodebookTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaImageCodebookTester`

Occurrences: 3

Context: ...name)         self.assertIsNotNone(model)   class FlavaImageCodebookTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaImageConfig`

Occurrences: 5

Context: ...   FlavaConfig,     FlavaImageCodebookConfig,     FlavaImageConfig,     FlavaMultimodalConfig,     FlavaTextConfig, ...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaImageModel`

Occurrences: 4

Context: ...rPreTraining,         FlavaImageCodebook,         FlavaImageModel,         FlavaModel,         FlavaMultimodalModel...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaImageModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class FlavaImageModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaImageModelTester`

Occurrences: 3

Context: ...  from transformers import FlavaProcessor   class FlavaImageModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaModel`

Occurrences: 9

Context: ...vaImageCodebook,         FlavaImageModel,         FlavaModel,         FlavaMultimodalModel,         FlavaTextM...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaModelIntegrationTest`

Occurrences: 1

Context: ... return im   @require_vision @require_torch class FlavaModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaModelTest`

Occurrences: 2

Context: ...ult.multimodal_embeddings)   @require_torch class FlavaModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaModelTester`

Occurrences: 3

Context: ...name)         self.assertIsNotNone(model)   class FlavaModelTester:     model_class = FlavaModel      def __init__( ...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaMultimodalConfig`

Occurrences: 5

Context: ...avaImageCodebookConfig,     FlavaImageConfig,     FlavaMultimodalConfig,     FlavaTextConfig, ) from transformers.testing...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaMultimodalModel`

Occurrences: 4

Context: ...     FlavaImageModel,         FlavaModel,         FlavaMultimodalModel,         FlavaTextModel,     ) else:     FlavaMod...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaMultimodalModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class FlavaMultimodalModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaMultimodalModelTester`

Occurrences: 3

Context: ...name)         self.assertIsNotNone(model)   class FlavaMultimodalModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaProcessor`

Occurrences: 4

Context: ...om PIL import Image      from transformers import FlavaProcessor   class FlavaImageModelTester:     def __init__( ...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaTextConfig`

Occurrences: 5

Context: ... FlavaImageConfig,     FlavaMultimodalConfig,     FlavaTextConfig, ) from transformers.testing_utils import require...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaTextModel`

Occurrences: 4

Context: ...FlavaModel,         FlavaMultimodalModel,         FlavaTextModel,     ) else:     FlavaModel = None     FlavaForPr...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaTextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class FlavaTextModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_flava.py_docs.md)

### `FlavaTextModelTester`

Occurrences: 3

Context: ...name)         self.assertIsNotNone(model)   class FlavaTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_flava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 Meta Platforms authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_flava.py_docs.md)

### `Image`

Occurrences: 2

Context: ...}   if is_vision_available():     from PIL import Image      from transformers import FlavaProcessor   cl...

[View in documentation](test_modeling_flava.py_docs.md)

### `ModelTesterMixin`

Occurrences: 6

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_flava.py_docs.md)

### `OrderedDict`

Occurrences: 3

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_flava.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_flava.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch FLAVA model."""  import inspect import random imp...

[View in documentation](test_modeling_flava.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...ad FlavaImageConfig from it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretra...

[View in documentation](test_modeling_flava.py_docs.md)

### `TestCase`

Occurrences: 7

Context: ...ss FlavaImageModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_flava.py_docs.md)

### `__init__`

Occurrences: 5

Context: ...aProcessor   class FlavaImageModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_flava.py_docs.md)

### `_test_model`

Occurrences: 5

Context: ...d_check_model(self, config, inputs):         self._test_model(config, inputs, test_image=True)         self._te...

[View in documentation](test_modeling_flava.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...for_class(inputs_dict, model_class))              added_hidden_states = 1             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_flava.py_docs.md)

### `all_model_classes`

Occurrences: 12

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (FlavaImageModel,) if is_torch_available() else...

[View in documentation](test_modeling_flava.py_docs.md)

### `arg_names`

Occurrences: 9

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_flava.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...033]], device=torch_device)         torch.testing.assert_close(outputs.contrastive_logits_per_image, expected_lo...

[View in documentation](test_modeling_flava.py_docs.md)

### `attention_mask`

Occurrences: 15

Context: ... FLAVA does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_flava.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 15

Context: ...="gelu",         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,         initializer_range=0.02,         laye...

[View in documentation](test_modeling_flava.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_flava.py_docs.md)

### `batch_idx`

Occurrences: 6

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_flava.py_docs.md)

### `batch_size`

Occurrences: 44

Context: ...f __init__(         self,         parent,         batch_size=12,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_flava.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test      def test_config(self):         self.con...

[View in documentation](test_modeling_flava.py_docs.md)

### `bool_masked_pos`

Occurrences: 23

Context: ...ches = self.image_size // self.patch_size         bool_masked_pos = (             torch.rand((self.batch_size, num_...

[View in documentation](test_modeling_flava.py_docs.md)

### `ce_ignore_index`

Occurrences: 9

Context: ...er_norm_eps=1e-12,         qkv_bias=True,         ce_ignore_index=-100,         use_cls_token=True,     ):         ...

[View in documentation](test_modeling_flava.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_flava.py_docs.md)

### `class_for_tester`

Occurrences: 3

Context: ...: FlavaModel} if is_torch_available() else {}     class_for_tester = FlavaModelTester      test_resize_embeddings = ...

[View in documentation](test_modeling_flava.py_docs.md)

### `common`

Occurrences: 1

Context: ...ultimodal_config.to_dict())      # overwrite from common since FlavaModel/TFFlavaModel return FLAVAOutput/...

[View in documentation](test_modeling_flava.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...odel_tester = self.class_for_tester(self)         common_properties = ["projection_dim", "logit_scale_init_value", "i...

[View in documentation](test_modeling_flava.py_docs.md)

### `config_and_inputs`

Occurrences: 18

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_flava.py_docs.md)

### `config_class`

Occurrences: 6

Context: ...)         self.config_tester = ConfigTester(self, config_class=FlavaImageConfig, has_text_modality=False, hidden...

[View in documentation](test_modeling_flava.py_docs.md)

### `config_tester`

Occurrences: 11

Context: ...tester = FlavaImageModelTester(self)         self.config_tester = ConfigTester(self, config_class=FlavaImageConfi...

[View in documentation](test_modeling_flava.py_docs.md)

### `contrastive_logits_per_image`

Occurrences: 5

Context: ...  self.parent.assertEqual(                 result.contrastive_logits_per_image.shape,                 (self.image_model_tester.b...

[View in documentation](test_modeling_flava.py_docs.md)

### `contrastive_logits_per_text`

Occurrences: 3

Context: ...  self.parent.assertEqual(                 result.contrastive_logits_per_text.shape,                 (self.text_model_tester.ba...

[View in documentation](test_modeling_flava.py_docs.md)

### `count_nonzero`

Occurrences: 2

Context: ...ts_per_image.shape,             torch.Size((torch.count_nonzero(inputs["itm_labels"]).item(), inputs.input_ids.sh...

[View in documentation](test_modeling_flava.py_docs.md)

### `create_and_check_model`

Occurrences: 10

Context: ...   vocab_size=self.vocab_size,         )      def create_and_check_model(self, config, pixel_values, bool_masked_pos):    ...

[View in documentation](test_modeling_flava.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_flava.py_docs.md)

### `expected_arg_names`

Occurrences: 6

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_flava.py_docs.md)

### `expected_logits`

Occurrences: 4

Context: ...nputs.pixel_values.shape[0])),         )          expected_logits = torch.tensor([[16.1291, 8.4033], [16.1291, 8.40...

[View in documentation](test_modeling_flava.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_flava.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_flava.py_docs.md)

### `floats_tensor`

Occurrences: 4

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_flava.py_docs.md)

### `from_pretrained`

Occurrences: 14

Context: ...ebook/flava-full"         model = FlavaImageModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_flava.py_docs.md)

### `get_config`

Occurrences: 15

Context: ...ice) < 0.9         ).long()         config = self.get_config()         return config, pixel_values, bool_maske...

[View in documentation](test_modeling_flava.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_flava.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_flava.py_docs.md)

### `global_contrastive`

Occurrences: 2

Context: ...   for item in [                 result.loss_info.global_contrastive,                 result.loss_info.itm,           ...

[View in documentation](test_modeling_flava.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     has_attentions = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_flava.py_docs.md)

### `has_text_modality`

Occurrences: 4

Context: ...ConfigTester(self, config_class=FlavaImageConfig, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_flava.py_docs.md)

### `hidden_act`

Occurrences: 15

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.0,         ...

[View in documentation](test_modeling_flava.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 15

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,   ...

[View in documentation](test_modeling_flava.py_docs.md)

### `hidden_size`

Occurrences: 43

Context: ...f,         parent,         batch_size=12,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_flava.py_docs.md)

### `hidden_states`

Occurrences: 13

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_flava.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_flava.py_docs.md)

### `image_codebook_config`

Occurrences: 1

Context: ...multimodal_model_tester.get_config(),             image_codebook_config=self.image_codebook_tester.get_config(),         ...

[View in documentation](test_modeling_flava.py_docs.md)

### `image_codebook_kwargs`

Occurrences: 4

Context: ...rgs=None,         multimodal_kwargs=None,         image_codebook_kwargs=None,         is_training=True,         hidden_si...

[View in documentation](test_modeling_flava.py_docs.md)

### `image_codebook_tester`

Occurrences: 2

Context: ...lTester(parent, **multimodal_kwargs)         self.image_codebook_tester = FlavaImageCodebookTester(parent, **image_codebo...

[View in documentation](test_modeling_flava.py_docs.md)

### `image_config`

Occurrences: 4

Context: ...ig(self):         return FlavaConfig(             image_config=self.image_model_tester.get_config(),            ...

[View in documentation](test_modeling_flava.py_docs.md)

### `image_embeddings`

Occurrences: 5

Context: ...  self.parent.assertEqual(                 result.image_embeddings.shape,                 (self.image_model_tester.b...

[View in documentation](test_modeling_flava.py_docs.md)

### `image_kwargs`

Occurrences: 4

Context: ...        parent,         text_kwargs=None,         image_kwargs=None,         multimodal_kwargs=None,         ima...

[View in documentation](test_modeling_flava.py_docs.md)

### `image_model_tester`

Occurrences: 21

Context: ...s = {}          self.parent = parent         self.image_model_tester = FlavaImageModelTester(parent, **image_kwargs)  ...

[View in documentation](test_modeling_flava.py_docs.md)

### `image_size`

Occurrences: 40

Context: ...range=0.02,         layer_norm_eps=1e-12,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_flava.py_docs.md)

### `init_codebook`

Occurrences: 1

Context: ...s = ["projection_dim", "logit_scale_init_value", "init_codebook"]         self.config_tester = ConfigTester(     ...

[View in documentation](test_modeling_flava.py_docs.md)

### `initializer_range`

Occurrences: 20

Context: ...        attention_probs_dropout_prob=0.0,         initializer_range=0.02,         layer_norm_eps=1e-12,         image...

[View in documentation](test_modeling_flava.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...ss      @unittest.skip(reason="FLAVA does not use input_embeds")     def test_inputs_embeds(self):         # FLA...

[View in documentation](test_modeling_flava.py_docs.md)

### `input_ids`

Occurrences: 36

Context: ...of test_modeling_common.py, as FLAVA does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_flava.py_docs.md)

### `input_ids_masked`

Occurrences: 10

Context: ...uts()         config = self.get_config()          input_ids_masked = input_ids.detach().clone()         input_ids_ma...

[View in documentation](test_modeling_flava.py_docs.md)

### `input_mask`

Occurrences: 22

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_flava.py_docs.md)

### `inputs_dict`

Occurrences: 25

Context: ...lues, bool_masked_pos = config_and_inputs         inputs_dict = {"pixel_values": pixel_values, "bool_masked_pos...

[View in documentation](test_modeling_flava.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...eling_common.py, as FLAVA does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_flava.py_docs.md)

### `inspect`

Occurrences: 4

Context: ...ing suite for the PyTorch FLAVA model."""  import inspect import random import tempfile import unittest  im...

[View in documentation](test_modeling_flava.py_docs.md)

### `intermediate_size`

Occurrences: 15

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_flava.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ..._states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_states              expected_...

[View in documentation](test_modeling_flava.py_docs.md)

### `is_torch_available`

Occurrences: 9

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_flava.py_docs.md)

### `is_training`

Occurrences: 6

Context: ...     batch_size=12,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_flava.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_flava.py_docs.md)

### `itm_labels`

Occurrences: 9

Context: ...ed_pos.ne(True)] = config.ce_ignore_index         itm_labels = torch.ones(mlm_labels.size(0), device=bool_mask...

[View in documentation](test_modeling_flava.py_docs.md)

### `itm_logits`

Occurrences: 1

Context: ...  self.parent.assertEqual(                 result.itm_logits.shape,                 (self.text_model_tester.ba...

[View in documentation](test_modeling_flava.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...h_size[0])         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, num_patches + 1, self.hi...

[View in documentation](test_modeling_flava.py_docs.md)

### `layer_norm_eps`

Occurrences: 20

Context: ...prob=0.0,         initializer_range=0.02,         layer_norm_eps=1e-12,         image_size=30,         patch_size=...

[View in documentation](test_modeling_flava.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...)         common_properties = ["projection_dim", "logit_scale_init_value", "init_codebook"]         self.config_tester = C...

[View in documentation](test_modeling_flava.py_docs.md)

### `loss_info`

Occurrences: 16

Context: ...lf.parent.assertEqual(                     result.loss_info.mim.dim(),                     0,                ...

[View in documentation](test_modeling_flava.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...ocessor.from_pretrained(model_name)         torch.manual_seed(1)         random.seed(1)          image = prepar...

[View in documentation](test_modeling_flava.py_docs.md)

### `mask_token`

Occurrences: 5

Context: ...   num_channels=3,         qkv_bias=True,         mask_token=True,         vocab_size=99,     ):         self....

[View in documentation](test_modeling_flava.py_docs.md)

### `max_length`

Occurrences: 6

Context: ...      images=[image, image],             padding="max_length",             max_length=77,             return_t...

[View in documentation](test_modeling_flava.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...ocab_size=102,         type_vocab_size=2,         max_position_embeddings=512,         hidden_size=32,         num_hidden_l...

[View in documentation](test_modeling_flava.py_docs.md)

### `mim_labels`

Occurrences: 6

Context: ...   mlm_labels[:, 1:3] = input_ids[:, 1:3]         mim_labels = torch.randint(             0, self.image_model_...

[View in documentation](test_modeling_flava.py_docs.md)

### `mim_logits`

Occurrences: 1

Context: ...lf.parent.assertEqual(                     result.mim_logits.shape,                     (inputs["bool_masked_p...

[View in documentation](test_modeling_flava.py_docs.md)

### `mlm_labels`

Occurrences: 16

Context: ...()         input_ids_masked[:, 1:3] = 100         mlm_labels = input_ids.detach().clone()         mlm_labels[:...

[View in documentation](test_modeling_flava.py_docs.md)

### `mlm_logits`

Occurrences: 1

Context: ...lf.parent.assertEqual(                     result.mlm_logits.shape,                     (                     ...

[View in documentation](test_modeling_flava.py_docs.md)

### `mmm_image`

Occurrences: 4

Context: ...s_info.mmm_text,                 result.loss_info.mmm_image,             ]:                 self.parent.asser...

[View in documentation](test_modeling_flava.py_docs.md)

### `mmm_image_logits`

Occurrences: 1

Context: ...  self.parent.assertEqual(                 result.mmm_image_logits.shape,                 (inputs["bool_masked_pos"]...

[View in documentation](test_modeling_flava.py_docs.md)

### `mmm_text`

Occurrences: 4

Context: ...t.loss_info.itm,                 result.loss_info.mmm_text,                 result.loss_info.mmm_image,     ...

[View in documentation](test_modeling_flava.py_docs.md)

### `mmm_text_logits`

Occurrences: 1

Context: ...  self.parent.assertEqual(                 result.mmm_text_logits.shape,                 (                     (inp...

[View in documentation](test_modeling_flava.py_docs.md)

### `model_class`

Occurrences: 25

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_flava.py_docs.md)

### `model_name`

Occurrences: 19

Context: ...    def test_model_from_pretrained(self):         model_name = "facebook/flava-full"         model = FlavaImag...

[View in documentation](test_modeling_flava.py_docs.md)

### `model_tester`

Occurrences: 37

Context: ...ddings = False      def setUp(self):         self.model_tester = FlavaImageModelTester(self)         self.config...

[View in documentation](test_modeling_flava.py_docs.md)

### `multimodal_config`

Occurrences: 4

Context: ...=self.text_model_tester.get_config(),             multimodal_config=self.multimodal_model_tester.get_config(),       ...

[View in documentation](test_modeling_flava.py_docs.md)

### `multimodal_embeddings`

Occurrences: 4

Context: ...  self.parent.assertEqual(                 result.multimodal_embeddings.shape,                 (                     self...

[View in documentation](test_modeling_flava.py_docs.md)

### `multimodal_kwargs`

Occurrences: 4

Context: ...t_kwargs=None,         image_kwargs=None,         multimodal_kwargs=None,         image_codebook_kwargs=None,        ...

[View in documentation](test_modeling_flava.py_docs.md)

### `multimodal_masked_embeddings`

Occurrences: 2

Context: ...  self.parent.assertEqual(                 result.multimodal_masked_embeddings.shape,                 (                     self...

[View in documentation](test_modeling_flava.py_docs.md)

### `multimodal_model_tester`

Occurrences: 8

Context: ...xtModelTester(parent, **text_kwargs)         self.multimodal_model_tester = FlavaMultimodalModelTester(parent, **multimodal...

[View in documentation](test_modeling_flava.py_docs.md)

### `no_grad`

Occurrences: 13

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values, bool_...

[View in documentation](test_modeling_flava.py_docs.md)

### `num_attention_heads`

Occurrences: 16

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_flava.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         qkv_bias=True,         mask_token=True...

[View in documentation](test_modeling_flava.py_docs.md)

### `num_groups`

Occurrences: 5

Context: ...  num_channels=3,         hidden_size=32,         num_groups=2,         vocab_size=99,     ):         self.par...

[View in documentation](test_modeling_flava.py_docs.md)

### `num_hidden_layers`

Occurrences: 19

Context: ...   batch_size=12,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_flava.py_docs.md)

### `num_patches`

Occurrences: 16

Context: ...nnels, self.image_size, self.image_size])         num_patches = self.image_size // self.patch_size         bool...

[View in documentation](test_modeling_flava.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt random import tempfile import unittest  import numpy as np import requests  from transformers import (...

[View in documentation](test_modeling_flava.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...self.model_tester.num_hidden_layers)              out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_flava.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_flava.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_flava.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...range=0.02,         layer_norm_eps=1e-12,         pad_token_id=0,         qkv_bias=True,     ):         self.par...

[View in documentation](test_modeling_flava.py_docs.md)

### `patch_size`

Occurrences: 31

Context: ...er_norm_eps=1e-12,         image_size=30,         patch_size=2,         num_channels=3,         qkv_bias=True,...

[View in documentation](test_modeling_flava.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...(FlavaModel,) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": FlavaModel} if is_torch_...

[View in documentation](test_modeling_flava.py_docs.md)

### `pixel_values`

Occurrences: 30

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_flava.py_docs.md)

### `pooler_output`

Occurrences: 3

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_flava.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 16

Context: ...ken         self.vocab_size = vocab_size      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_flava.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 14

Context: ...pe, (self.batch_size, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_flava.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](test_modeling_flava.py_docs.md)

### `projection_dim`

Occurrences: 6

Context: ...is_training=True,         hidden_size=32,         projection_dim=32,         initializer_range=0.02,         layer...

[View in documentation](test_modeling_flava.py_docs.md)

### `qkv_bias`

Occurrences: 15

Context: ...    patch_size=2,         num_channels=3,         qkv_bias=True,         mask_token=True,         vocab_size...

[View in documentation](test_modeling_flava.py_docs.md)

### `random`

Occurrences: 5

Context: ...he PyTorch FLAVA model."""  import inspect import random import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_flava.py_docs.md)

### `random_attention_mask`

Occurrences: 3

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_flava.py_docs.md)

### `requests`

Occurrences: 2

Context: ...mpfile import unittest  import numpy as np import requests  from transformers import (     FlavaConfig,     ...

[View in documentation](test_modeling_flava.py_docs.md)

### `require_torch`

Occurrences: 9

Context: ...tConfig, ) from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_flava.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_flava.py_docs.md)

### `return_codebook_pixels`

Occurrences: 2

Context: ...=77,             return_tensors="pt",             return_codebook_pixels=True,             return_image_mask=True,        ...

[View in documentation](test_modeling_flava.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          # in FLAVA, the seq_len equals th...

[View in documentation](test_modeling_flava.py_docs.md)

### `return_image_mask`

Occurrences: 2

Context: ...         return_codebook_pixels=True,             return_image_mask=True,         )         # Create a clone of the i...

[View in documentation](test_modeling_flava.py_docs.md)

### `return_loss`

Occurrences: 3

Context: ...           "itm_labels": itm_labels,             "return_loss": True,         }      def _test_model(self, conf...

[View in documentation](test_modeling_flava.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...x_length",             max_length=77,             return_tensors="pt",         ).to(torch_device)          # forwa...

[View in documentation](test_modeling_flava.py_docs.md)

### `rnd_start_indices`

Occurrences: 4

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_flava.py_docs.md)

### `run_common_tests`

Occurrences: 5

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip("Flava does not use input_i...

[View in documentation](test_modeling_flava.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...ryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)             image_config = FlavaIma...

[View in documentation](test_modeling_flava.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_flava.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...onfig.return_dict = True          # in FLAVA, the seq_len equals the number of patches + 1 (we add 1 for th...

[View in documentation](test_modeling_flava.py_docs.md)

### `seq_length`

Occurrences: 25

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (FlavaImageMode...

[View in documentation](test_modeling_flava.py_docs.md)

### `setUp`

Occurrences: 5

Context: ...e ()      test_resize_embeddings = False      def setUp(self):         self.model_tester = FlavaImageMode...

[View in documentation](test_modeling_flava.py_docs.md)

### `start_index`

Occurrences: 6

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_flava.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...VA model."""  import inspect import random import tempfile import unittest  import numpy as np import reques...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_attention_outputs`

Occurrences: 3

Context: ...eate_and_check_model(*config_and_inputs)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_config`

Occurrences: 5

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_forward_signature`

Occurrences: 3

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_hidden_states_output`

Occurrences: 3

Context: ..._heads, seq_len, seq_len],             )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_image`

Occurrences: 13

Context: ...inputs):         self._test_model(config, inputs, test_image=True)         self._test_model(config, inputs, te...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_inference`

Occurrences: 2

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         model_name = "facebook/flava-full"...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_inference_with_itm_labels`

Occurrences: 1

Context: ....item(), 11.3792324, places=4)      @slow     def test_inference_with_itm_labels(self):         model_name = "facebook/flava-full"...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_inputs_embeds`

Occurrences: 5

Context: ...test.skip("Flava does not use input_ids")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_load_image_text_config`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_load_image_text_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_model`

Occurrences: 5

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 5

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "facebook/flava-full"...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 4

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...s(self):         pass      @unittest.skip     def test_model_outputs_equivalence(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_resize_embeddings`

Occurrences: 4

Context: ...ImageModel,) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...n="FlavaImageCodebook has no attentions")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_text`

Occurrences: 16

Context: ...ge=True)         self._test_model(config, inputs, test_text=True)         self._test_model(config, inputs, te...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_training`

Occurrences: 4

Context: ... config, model_class)      @unittest.skip     def test_training(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 5

Context: ...g(self):         pass      @unittest.skip     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 5

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_flava.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 5

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_flava.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...lConfig,     FlavaTextConfig, ) from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_flava.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...self.image_model_tester.get_config(),             text_config=self.text_model_tester.get_config(),             ...

[View in documentation](test_modeling_flava.py_docs.md)

### `text_embeddings`

Occurrences: 5

Context: ...  self.parent.assertEqual(                 result.text_embeddings.shape,                 (                     self...

[View in documentation](test_modeling_flava.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...f __init__(         self,         parent,         text_kwargs=None,         image_kwargs=None,         multimod...

[View in documentation](test_modeling_flava.py_docs.md)

### `text_model_tester`

Occurrences: 18

Context: ...eModelTester(parent, **image_kwargs)         self.text_model_tester = FlavaTextModelTester(parent, **text_kwargs)    ...

[View in documentation](test_modeling_flava.py_docs.md)

### `tmp_dir_name`

Occurrences: 9

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_flava.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...         self.assertDictEqual(config.image_config.to_dict(), image_config.to_dict())          # Save FlavaC...

[View in documentation](test_modeling_flava.py_docs.md)

### `token_type_ids`

Occurrences: 19

Context: ... input_mask[batch_idx, start_index:] = 0          token_type_ids = None          if self.use_token_type_ids:      ...

[View in documentation](test_modeling_flava.py_docs.md)

### `torch`

Occurrences: 32

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_flava.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_flava.py_docs.md)

### `transformers`

Occurrences: 16

Context: ...nittest  import numpy as np import requests  from transformers import (     FlavaConfig,     FlavaImageCodebookC...

[View in documentation](test_modeling_flava.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...lavaMultimodalConfig,     FlavaTextConfig, ) from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_flava.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_flava.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...en_type_ids=True,         vocab_size=102,         type_vocab_size=2,         max_position_embeddings=512,         h...

[View in documentation](test_modeling_flava.py_docs.md)

### `unittest`

Occurrences: 41

Context: ...port inspect import random import tempfile import unittest  import numpy as np import requests  from transfo...

[View in documentation](test_modeling_flava.py_docs.md)

### `use_cls_token`

Occurrences: 5

Context: ..._bias=True,         ce_ignore_index=-100,         use_cls_token=True,     ):         self.parent = parent        ...

[View in documentation](test_modeling_flava.py_docs.md)

### `use_input_mask`

Occurrences: 8

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         vo...

[View in documentation](test_modeling_flava.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         vocab_size=102,         type_vocab_...

[View in documentation](test_modeling_flava.py_docs.md)

### `vocab_size`

Occurrences: 22

Context: ...  qkv_bias=True,         mask_token=True,         vocab_size=99,     ):         self.parent = parent         s...

[View in documentation](test_modeling_flava.py_docs.md)

