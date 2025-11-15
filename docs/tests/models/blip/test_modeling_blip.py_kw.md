# Keywords: test_modeling_blip.py

**File**: `tests/models/blip/test_modeling_blip.py`
**Keywords extracted**: 184

---

## Keyword Index

### `BlipConfig`

Occurrences: 12

Context: ...y as np import requests  from transformers import BlipConfig, BlipTextConfig, BlipVisionConfig from transforme...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipForConditionalGeneration`

Occurrences: 9

Context: ...import nn      from transformers import (         BlipForConditionalGeneration,         BlipForImageTextRetrieval,         BlipF...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipForImageTextRetrieval`

Occurrences: 3

Context: ...t (         BlipForConditionalGeneration,         BlipForImageTextRetrieval,         BlipForQuestionAnswering,         BlipMo...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipForQuestionAnswering`

Occurrences: 4

Context: ...ation,         BlipForImageTextRetrieval,         BlipForQuestionAnswering,         BlipModel,         BlipTextModel,       ...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipModel`

Occurrences: 17

Context: ...rieval,         BlipForQuestionAnswering,         BlipModel,         BlipTextModel,         BlipVisionModel, ...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipModelIntegrationTest`

Occurrences: 1

Context: ...n im   @require_vision @require_torch @slow class BlipModelIntegrationTest(unittest.TestCase):     def test_inference_image_...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BlipModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipModelTester`

Occurrences: 2

Context: ...name)         self.assertIsNotNone(model)   class BlipModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipProcessor`

Occurrences: 6

Context: ...om PIL import Image      from transformers import BlipProcessor   class BlipVisionModelTester:     def __init__( ...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipTextConfig`

Occurrences: 9

Context: ...rt requests  from transformers import BlipConfig, BlipTextConfig, BlipVisionConfig from transformers.testing_utils...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipTextImageModelTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class BlipTextImageModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipTextImageModelsModelTester`

Occurrences: 2

Context: ...     }         return config, inputs_dict   class BlipTextImageModelsModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipTextModel`

Occurrences: 4

Context: ...pForQuestionAnswering,         BlipModel,         BlipTextModel,         BlipVisionModel,     )   if is_vision_av...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipTextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BlipTextModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipTextModelTester`

Occurrences: 6

Context: ...name)         self.assertIsNotNone(model)   class BlipTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipTextRetrievalModelTest`

Occurrences: 1

Context: ...ddings(self):         pass   @require_torch class BlipTextRetrievalModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipTextRetrievalModelTester`

Occurrences: 2

Context: ....projection_dim,             ),         )   class BlipTextRetrievalModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipVQAModelTest`

Occurrences: 1

Context: ...nputs_dict   @require_torch @require_vision class BlipVQAModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipVQAModelTester`

Occurrences: 2

Context: ...     }         return config, inputs_dict   class BlipVQAModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipVisionConfig`

Occurrences: 9

Context: ...m transformers import BlipConfig, BlipTextConfig, BlipVisionConfig from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipVisionModel`

Occurrences: 4

Context: ...        BlipModel,         BlipTextModel,         BlipVisionModel,     )   if is_vision_available():     from PIL i...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipVisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BlipVisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_blip.py_docs.md)

### `BlipVisionModelTester`

Occurrences: 6

Context: ...   from transformers import BlipProcessor   class BlipVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_blip.py_docs.md)

### `ConfigTester`

Occurrences: 4

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_blip.py_docs.md)

### `ForQuestionAnswering`

Occurrences: 2

Context: ... all VQA models have a class name that ends with "ForQuestionAnswering"         """         for model_class in self.all_...

[View in documentation](test_modeling_blip.py_docs.md)

### `ForVisualQuestionAnswering`

Occurrences: 1

Context: ..."),                 f"Class name should end with 'ForVisualQuestionAnswering' got {model.__class__.__name__}",             )  ...

[View in documentation](test_modeling_blip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_blip.py_docs.md)

### `Image`

Occurrences: 2

Context: ...)   if is_vision_available():     from PIL import Image      from transformers import BlipProcessor   cla...

[View in documentation](test_modeling_blip.py_docs.md)

### `ModelTester`

Occurrences: 4

Context: ...er.is_training:             self.skipTest(reason="ModelTester is not setup for training")          for model_cl...

[View in documentation](test_modeling_blip.py_docs.md)

### `ModelTesterMixin`

Occurrences: 7

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_blip.py_docs.md)

### `OrderedDict`

Occurrences: 4

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_blip.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_blip.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Blip model."""  import inspect import tempfile im...

[View in documentation](test_modeling_blip.py_docs.md)

### `TemporaryDirectory`

Occurrences: 6

Context: ...ad BlipVisionConfig from it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretra...

[View in documentation](test_modeling_blip.py_docs.md)

### `TestCase`

Occurrences: 7

Context: ...ss BlipVisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_blip.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...pProcessor   class BlipVisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_blip.py_docs.md)

### `_prepare_inputs_for_vqa`

Occurrences: 1

Context: ....model_tester = BlipVQAModelTester(self)      def _prepare_inputs_for_vqa(self):         _, inputs_dict = self.model_tester...

[View in documentation](test_modeling_blip.py_docs.md)

### `all_generative_model_classes`

Occurrences: 2

Context: ...s due to custom generation logic -- won't fix     all_generative_model_classes = ()      test_resize_embeddings = True     test_...

[View in documentation](test_modeling_blip.py_docs.md)

### `all_model_classes`

Occurrences: 17

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (BlipVisionModel,) if is_torch_available() else...

[View in documentation](test_modeling_blip.py_docs.md)

### `arg_names`

Occurrences: 11

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_blip.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...Tensor([[0.0029, 0.9971]])          torch.testing.assert_close(torch.nn.Softmax()(out_itm[0].cpu()), expected_sc...

[View in documentation](test_modeling_blip.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=1e-10,         sco...

[View in documentation](test_modeling_blip.py_docs.md)

### `attention_mask`

Occurrences: 35

Context: ...s Blip does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_blip.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...encoding=True)         generated_text = processor.batch_decode(predictions, skip_special_tokens=True)[0].strip()...

[View in documentation](test_modeling_blip.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_blip.py_docs.md)

### `batch_size`

Occurrences: 42

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_blip.py_docs.md)

### `batching_equivalence`

Occurrences: 4

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.is_training = is_training      ...

[View in documentation](test_modeling_blip.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...ings=512,         initializer_range=0.02,         bos_token_id=0,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_blip.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...self.model_tester = BlipModelTester(self)         common_properties = ["logit_scale_init_value", "image_text_hidden_s...

[View in documentation](test_modeling_blip.py_docs.md)

### `config_and_inputs`

Occurrences: 22

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_blip.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...)         self.config_tester = ConfigTester(self, config_class=BlipVisionConfig, has_text_modality=False, hidden...

[View in documentation](test_modeling_blip.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...tester = BlipVisionModelTester(self)         self.config_tester = ConfigTester(self, config_class=BlipVisionConfi...

[View in documentation](test_modeling_blip.py_docs.md)

### `create_and_check_model`

Occurrences: 11

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values):         model = Blip...

[View in documentation](test_modeling_blip.py_docs.md)

### `decoder_attention_mask`

Occurrences: 3

Context: ...            "decoder_input_ids",                 "decoder_attention_mask",             ]             for arg in expected_a...

[View in documentation](test_modeling_blip.py_docs.md)

### `decoder_input_ids`

Occurrences: 5

Context: ...             "input_ids": input_ids,             "decoder_input_ids": input_ids,             "attention_mask": attent...

[View in documentation](test_modeling_blip.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...    ]                 expected_arg_names.extend(["encoder_outputs"])                 self.assertListEqual(arg_names...

[View in documentation](test_modeling_blip.py_docs.md)

### `expected_arg_names`

Occurrences: 14

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_blip.py_docs.md)

### `expected_args`

Occurrences: 2

Context: ...s = list(signature.parameters.keys())             expected_args = [                 "input_ids",                 ...

[View in documentation](test_modeling_blip.py_docs.md)

### `expected_scores`

Occurrences: 2

Context: ...ut = model(**inputs, use_itm_head=False)          expected_scores = torch.Tensor([[0.0029, 0.9971]])          torch...

[View in documentation](test_modeling_blip.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_blip.py_docs.md)

### `from_pretrained`

Occurrences: 21

Context: ...ce/blip-vqa-base"         model = BlipVisionModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_blip.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...(**inputs, interpolate_pos_encoding=True)         generated_text = processor.batch_decode(predictions, skip_specia...

[View in documentation](test_modeling_blip.py_docs.md)

### `get_config`

Occurrences: 23

Context: ...age_size, self.image_size])         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_blip.py_docs.md)

### `get_image_features`

Occurrences: 1

Context: ...      model.eval()         image_features = model.get_image_features(**inputs_dict)         self.assertEqual(         ...

[View in documentation](test_modeling_blip.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_blip.py_docs.md)

### `get_multimodal_features`

Occurrences: 1

Context: ... model.eval()         multimodal_features = model.get_multimodal_features(**inputs_dict)         self.assertEqual(         ...

[View in documentation](test_modeling_blip.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_blip.py_docs.md)

### `get_text_features`

Occurrences: 1

Context: ...       model.eval()         text_features = model.get_text_features(**inputs_dict)         self.assertEqual(         ...

[View in documentation](test_modeling_blip.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 2

Context: ...         model.to(torch_device)             model.gradient_checkpointing_enable()             model.train()             inputs = ...

[View in documentation](test_modeling_blip.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...ConfigTester(self, config_class=BlipVisionConfig, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_blip.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ...num_channels=3,         is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden...

[View in documentation](test_modeling_blip.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_blip.py_docs.md)

### `image_features`

Occurrences: 2

Context: ...ig).to(torch_device)         model.eval()         image_features = model.get_image_features(**inputs_dict)        ...

[View in documentation](test_modeling_blip.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...ce/blip-image-captioning-base")         processor.image_processor.size = {"height": 500, "width": 500}          ima...

[View in documentation](test_modeling_blip.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...f,         parent,         batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_blip.py_docs.md)

### `image_text_hidden_size`

Occurrences: 1

Context: ...  common_properties = ["logit_scale_init_value", "image_text_hidden_size", "projection_dim", "label_smoothing"]         se...

[View in documentation](test_modeling_blip.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=1e-10,         scope=None,     ):         self.pa...

[View in documentation](test_modeling_blip.py_docs.md)

### `input_ids`

Occurrences: 54

Context: ... of test_modeling_common.py, as Blip does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_blip.py_docs.md)

### `input_mask`

Occurrences: 11

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_blip.py_docs.md)

### `inputs_dict`

Occurrences: 37

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_blip.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...deling_common.py, as Blip does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_blip.py_docs.md)

### `inspect`

Occurrences: 5

Context: ...ting suite for the PyTorch Blip model."""  import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_blip.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_blip.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 1

Context: ...)          predictions = model.generate(**inputs, interpolate_pos_encoding=True)         generated_text = processor.batch_de...

[View in documentation](test_modeling_blip.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...e.parameters.keys()]              if model.config.is_encoder_decoder:                 expected_arg_names = [          ...

[View in documentation](test_modeling_blip.py_docs.md)

### `is_torch_available`

Occurrences: 9

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_blip.py_docs.md)

### `is_training`

Occurrences: 22

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         hidden_size=32,         projection_...

[View in documentation](test_modeling_blip.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_blip.py_docs.md)

### `keys_to_pop`

Occurrences: 6

Context: ...r.prepare_config_and_inputs_for_common()          keys_to_pop = ["input_ids", "attention_mask", "return_loss"] ...

[View in documentation](test_modeling_blip.py_docs.md)

### `label_smoothing`

Occurrences: 1

Context: ...ue", "image_text_hidden_size", "projection_dim", "label_smoothing"]         self.config_tester = ConfigTester(     ...

[View in documentation](test_modeling_blip.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...h_size[0])         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, num_patches + 1, self.hi...

[View in documentation](test_modeling_blip.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...ipModelTester(self)         common_properties = ["logit_scale_init_value", "image_text_hidden_size", "projection_dim", "la...

[View in documentation](test_modeling_blip.py_docs.md)

### `logits_per_image`

Occurrences: 4

Context: ...      self.parent.assertEqual(             result.logits_per_image.shape, (self.vision_model_tester.batch_size, self...

[View in documentation](test_modeling_blip.py_docs.md)

### `logits_per_text`

Occurrences: 4

Context: ...      self.parent.assertEqual(             result.logits_per_text.shape, (self.text_model_tester.batch_size, self.v...

[View in documentation](test_modeling_blip.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         initializer_range=0.02,         bos_...

[View in documentation](test_modeling_blip.py_docs.md)

### `model_class`

Occurrences: 28

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_blip.py_docs.md)

### `model_name`

Occurrences: 10

Context: ...    def test_model_from_pretrained(self):         model_name = "Salesforce/blip-vqa-base"         model = Blip...

[View in documentation](test_modeling_blip.py_docs.md)

### `model_tester`

Occurrences: 42

Context: ...ddings = False      def setUp(self):         self.model_tester = BlipVisionModelTester(self)         self.config...

[View in documentation](test_modeling_blip.py_docs.md)

### `multimodal_features`

Occurrences: 2

Context: ...ig).to(torch_device)         model.eval()         multimodal_features = model.get_multimodal_features(**inputs_dict)   ...

[View in documentation](test_modeling_blip.py_docs.md)

### `name`

Occurrences: 4

Context: ...""         Tests that all VQA models have a class name that ends with "ForQuestionAnswering"         """...

[View in documentation](test_modeling_blip.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...are not None             for name, param in model.named_parameters():                 self.assertIsNotNone(param.gra...

[View in documentation](test_modeling_blip.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_blip.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...tion_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_blip.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_blip.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...idden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_blip.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_blip.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np import requests  from transformers import B...

[View in documentation](test_modeling_blip.py_docs.md)

### `out_itm`

Occurrences: 2

Context: ...t, return_tensors="pt").to(torch_device)          out_itm = model(**inputs)         out = model(**inputs, u...

[View in documentation](test_modeling_blip.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...    batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_blip.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... (BlipModel,) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": B...

[View in documentation](test_modeling_blip.py_docs.md)

### `pixel_values`

Occurrences: 39

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_blip.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_blip.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 25

Context: ...       self.seq_length = num_patches + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_blip.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 22

Context: ...pe, (self.batch_size, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_blip.py_docs.md)

### `prepare_img`

Occurrences: 6

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "https://huggingface.co/hf-internal-...

[View in documentation](test_modeling_blip.py_docs.md)

### `projection_dim`

Occurrences: 18

Context: ...is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_blip.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_blip.py_docs.md)

### `requests`

Occurrences: 2

Context: ...mpfile import unittest  import numpy as np import requests  from transformers import BlipConfig, BlipTextCon...

[View in documentation](test_modeling_blip.py_docs.md)

### `require_torch`

Occurrences: 8

Context: ...nfig from transformers.testing_utils import (     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_blip.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_torch_accelerator,     require_torch_fp16,     require_vision,     ...

[View in documentation](test_modeling_blip.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ...re_torch_accelerator,     require_torch_fp16,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_blip.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...config_and_inputs_for_common()             config.return_dict = True              model = model_class(config)  ...

[View in documentation](test_modeling_blip.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)              # hardcode labels to be the sa...

[View in documentation](test_modeling_blip.py_docs.md)

### `return_loss`

Occurrences: 5

Context: ...       "pixel_values": pixel_values,             "return_loss": True,         }         return config, inputs_d...

[View in documentation](test_modeling_blip.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...age only         inputs = processor(images=image, return_tensors="pt").to(torch_device)          predictions = mod...

[View in documentation](test_modeling_blip.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_blip.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="Blip does not use i...

[View in documentation](test_modeling_blip.py_docs.md)

### `save_pretrained`

Occurrences: 6

Context: ...ryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)             vision_config = BlipVis...

[View in documentation](test_modeling_blip.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def prepare_config_and_inp...

[View in documentation](test_modeling_blip.py_docs.md)

### `setUp`

Occurrences: 6

Context: ...e ()      test_resize_embeddings = False      def setUp(self):         self.model_tester = BlipVisionMode...

[View in documentation](test_modeling_blip.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...erated_text = processor.batch_decode(predictions, skip_special_tokens=True)[0].strip()          self.assertEqual(predic...

[View in documentation](test_modeling_blip.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_blip.py_docs.md)

### `tempfile`

Occurrences: 7

Context: ...the PyTorch Blip model."""  import inspect import tempfile import unittest  import numpy as np import reques...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_attention_outputs`

Occurrences: 4

Context: ...e {}     )      test_resize_embeddings = True     test_attention_outputs = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_class_name_consistency`

Occurrences: 1

Context: ...return_loss")         return inputs_dict      def test_class_name_consistency(self):         """         Tests that all VQA mod...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_config`

Occurrences: 3

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_forward_signature`

Occurrences: 4

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_get_image_features`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_get_image_features(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_get_multimodal_features`

Occurrences: 1

Context: ...projection_dim,             ),         )      def test_get_multimodal_features(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_get_text_features`

Occurrences: 1

Context: ...projection_dim,             ),         )      def test_get_text_features(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_hidden_states_output`

Occurrences: 4

Context: ...tes is tested in individual model tests")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_inference_image_captioning`

Occurrences: 1

Context: ...pModelIntegrationTest(unittest.TestCase):     def test_inference_image_captioning(self):         model = BlipForConditionalGenerati...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_inference_image_captioning_fp16`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_inference_image_captioning_fp16(self):         model = BlipForConditionalGenerati...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ... 3899, 2006, 1996, 3509, 102],         )      def test_inference_interpolate_pos_encoding(self):         model = BlipForConditionalGenerati...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_inference_itm`

Occurrences: 1

Context: ...ual(out[0].tolist(), [30522, 1015, 102])      def test_inference_itm(self):         model = BlipForImageTextRetrieval....

[View in documentation](test_modeling_blip.py_docs.md)

### `test_inference_vqa`

Occurrences: 1

Context: ... woman sitting on the beach with a dog")      def test_inference_vqa(self):         model = BlipForQuestionAnswering.f...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_inputs_embeds`

Occurrences: 6

Context: ...reason="Blip does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_load_vision_text_config`

Occurrences: 3

Context: ...l_get_set_embeddings(self):         pass      def test_load_vision_text_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_model`

Occurrences: 5

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 5

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "Salesforce/blip-vqa-...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 5

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_resize_embeddings`

Occurrences: 5

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 3

Context: ...rad is tested in individual model tests")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="B...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_training`

Occurrences: 5

Context: ...l(*config_and_inputs)      @unittest.skip     def test_training(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 4

Context: ...g(self):         pass      @unittest.skip     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 3

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_blip.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 3

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_blip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...lipTextConfig, BlipVisionConfig from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_modeling_blip.py_docs.md)

### `text_config`

Occurrences: 17

Context: ...     def prepare_config_and_inputs(self):         text_config, input_ids, attention_mask = self.text_model_test...

[View in documentation](test_modeling_blip.py_docs.md)

### `text_features`

Occurrences: 2

Context: ...ig).to(torch_device)         model.eval()         text_features = model.get_text_features(**inputs_dict)         ...

[View in documentation](test_modeling_blip.py_docs.md)

### `text_kwargs`

Occurrences: 16

Context: ...s BlipModelTester:     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):     ...

[View in documentation](test_modeling_blip.py_docs.md)

### `text_model_tester`

Occurrences: 25

Context: ...s = {}          self.parent = parent         self.text_model_tester = BlipTextModelTester(parent, **text_kwargs)     ...

[View in documentation](test_modeling_blip.py_docs.md)

### `tmp_dir_name`

Occurrences: 18

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_blip.py_docs.md)

### `to_dict`

Occurrences: 20

Context: ...  text_config=self.text_model_tester.get_config().to_dict(),             vision_config=self.vision_model_te...

[View in documentation](test_modeling_blip.py_docs.md)

### `torch`

Occurrences: 16

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_blip.py_docs.md)

### `torch_device`

Occurrences: 27

Context: ...ire_torch_fp16,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_blip.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...nittest  import numpy as np import requests  from transformers import BlipConfig, BlipTextConfig, BlipVisionConf...

[View in documentation](test_modeling_blip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...BlipConfig, BlipTextConfig, BlipVisionConfig from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_modeling_blip.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_blip.py_docs.md)

### `unittest`

Occurrences: 35

Context: ... model."""  import inspect import tempfile import unittest  import numpy as np import requests  from transfo...

[View in documentation](test_modeling_blip.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...config_and_inputs_for_common()             config.use_cache = False             config.return_dict = True    ...

[View in documentation](test_modeling_blip.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_blip.py_docs.md)

### `use_itm_head`

Occurrences: 1

Context: ...m = model(**inputs)         out = model(**inputs, use_itm_head=False)          expected_scores = torch.Tensor([[...

[View in documentation](test_modeling_blip.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_blip.py_docs.md)

### `vision_config`

Occurrences: 17

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, pixel_values = self.vision_model_tester.prepare_...

[View in documentation](test_modeling_blip.py_docs.md)

### `vision_kwargs`

Occurrences: 16

Context: ...     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, is_training=True):         if text_kwargs i...

[View in documentation](test_modeling_blip.py_docs.md)

### `vision_model_tester`

Occurrences: 20

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = BlipVisionModelTester(parent, **vision_kwargs) ...

[View in documentation](test_modeling_blip.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         projection_di...

[View in documentation](test_modeling_blip.py_docs.md)

