# Keywords: test_modeling_seggpt.py

**File**: `tests/models/seggpt/test_modeling_seggpt.py`
**Keywords extracted**: 157

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `EduardoPacheco`

Occurrences: 1

Context: ...odel)   def prepare_img():     ds = load_dataset("EduardoPacheco/seggpt-example-data")["train"]     images = [imag...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...randperm(num_patches)     bool_masked_pos = torch.FloatTensor([0] * (num_patches - num_masked_patches) + [1] * ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch SegGpt model."""  import inspect import math impo...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `SegGpt`

Occurrences: 4

Context: ...der the License. """Testing suite for the PyTorch SegGpt model."""  import inspect import math import unit...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `SegGptConfig`

Occurrences: 4

Context: ...ets import load_dataset  from transformers import SegGptConfig from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `SegGptForImageSegmentation`

Occurrences: 5

Context: ...rom torch import nn      from transformers import SegGptForImageSegmentation, SegGptModel     from transformers.models.seggpt....

[View in documentation](test_modeling_seggpt.py_docs.md)

### `SegGptImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import SegGptImageProcessor   class SegGptModelTester:     def __init__(     ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `SegGptLoss`

Occurrences: 2

Context: ...transformers.models.seggpt.modeling_seggpt import SegGptLoss   if is_vision_available():     from transformers...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `SegGptModel`

Occurrences: 6

Context: ...m transformers import SegGptForImageSegmentation, SegGptModel     from transformers.models.seggpt.modeling_segg...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `SegGptModelIntegrationTest`

Occurrences: 1

Context: ...masked_pos   @require_torch @require_vision class SegGptModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `SegGptModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SegGptModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `SegGptModelTester`

Occurrences: 2

Context: ... transformers import SegGptImageProcessor   class SegGptModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ImageProcessor   class SegGptModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (SegGptModel, SegGptForImageSegmentation) if is...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...lue = torch.tensor(0.3340)          torch.testing.assert_close(loss_value, expected_loss_value, rtol=1e-4, atol=...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...SegGpt does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 3

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         initializer_range=0.02,         mlp_...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...f __init__(         self,         parent,         batch_size=2,         image_size=30,         patch_size=2,  ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `batched_input`

Occurrences: 2

Context: ...            ),                 )          config, batched_input = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `batched_input_prepared`

Occurrences: 3

Context: ...    model_name = model_class.__name__             batched_input_prepared = self._prepare_for_class(batched_input, model_cl...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `batched_object`

Occurrences: 4

Context: ...ng_equivalence(self):         def recursive_check(batched_object, single_row_object, model_name, key):            ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `batched_object_value`

Occurrences: 2

Context: ...tched_object, (list, tuple)):                 for batched_object_value, single_row_object_value in zip(batched_object, s...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `batched_row`

Occurrences: 5

Context: ...odel_name, key)             else:                 batched_row = batched_object[:1]                 self.assertF...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `bool_masked_pos`

Occurrences: 9

Context: ... and labels as pred_masks is concatenated         bool_masked_pos = torch.rand(1, self.model_tester.seq_length * 2)...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...import math import unittest from functools import cached_property  from datasets import load_dataset  from transfor...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=SegGptConfig, has_text_modality=False)      def t...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = SegGptModelTester(self)         self.config_tester = ConfigTester(self, config_class=SegGptConfig, h...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...size=self.decoder_hidden_size,         )      def create_and_check_model(self, config, pixel_values, prompt_pixel_values, ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ttest from functools import cached_property  from datasets import load_dataset  from transformers import Seg...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `decoder_hidden_size`

Occurrences: 5

Context: ...ices=[1],         pretrain_image_size=10,         decoder_hidden_size=10,     ):         self.parent = parent         s...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `default_image_processor`

Occurrences: 4

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return SegGptImageProcessor.from_p...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `do_convert_rgb`

Occurrences: 4

Context: ...ask,             return_tensors="pt",             do_convert_rgb=False,         )          inputs = inputs.to(torc...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `expected_area`

Occurrences: 2

Context: ...t_expected_shape = torch.Size((170, 297))         expected_area = 1082         area = (result > 0).sum().item()  ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values", "prompt_pixel_values", "prompt...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `expected_loss`

Occurrences: 2

Context: ...labels, bool_masked_pos=bool_masked_pos)          expected_loss = torch.tensor(0.0074).to(torch_device)         t...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `expected_loss_value`

Occurrences: 2

Context: ...asks, pred_masks, label, bool_masked_pos)         expected_loss_value = torch.tensor(0.3340)          torch.testing.ass...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 3, 896, 448))         self.asser...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...               ],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `feature_ensemble`

Occurrences: 1

Context: ....no_grad():             outputs = model(**inputs, feature_ensemble=True)          expected_shape = torch.Size((2, 3,...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `floats_tensor`

Occurrences: 5

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...AAI/seggpt-vit-large"         model = SegGptModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `functools`

Occurrences: 1

Context: ...  import inspect import math import unittest from functools import cached_property  from datasets import load...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...ze // 2, self.image_size])          config = self.get_config()          return config, pixel_values, prompt_pi...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)          torch.testing.assert...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))      def test_forward_signature(s...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...r = ConfigTester(self, config_class=SegGptConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...ntion_heads=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ..._training=False,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...BAAI/seggpt-vit-large").to(torch_device)          image_processor = self.default_image_processor          images, m...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `image_size`

Occurrences: 24

Context: ...lf,         parent,         batch_size=2,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         initializer_range=0.02,         mlp_ratio=2.0,         merge_index=...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...f test_modeling_common.py, as SegGpt does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `input_image`

Occurrences: 5

Context: ...or          images, masks = prepare_img()         input_image = images[1]         prompt_image = images[0]     ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `input_images`

Occurrences: 2

Context: ...or          images, masks = prepare_img()         input_images = [images[1]] * 2         prompt_images = [images...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ...    labels,         ) = config_and_inputs         inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ling_common.py, as SegGpt does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ng suite for the PyTorch SegGpt model."""  import inspect import math import unittest from functools import...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `intermediate_hidden_state_indices`

Occurrences: 5

Context: ...    mlp_ratio=2.0,         merge_index=0,         intermediate_hidden_state_indices=[1],         pretrain_image_size=10,         deco...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ..._states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_states              expected_...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    patch_size=2,         num_channels=3,         is_training=False,         use_labels=True,         hidden_si...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape,             (                 self.batch_s...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...ools import cached_property  from datasets import load_dataset  from transformers import SegGptConfig from trans...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `loss_value`

Occurrences: 2

Context: ... > 0.5          loss = SegGptLoss(config)         loss_value = loss(prompt_masks, pred_masks, label, bool_mask...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...y)      def test_seggpt_loss(self):         torch.manual_seed(100)         config = self.model_tester.get_confi...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `mask_ratio`

Occurrences: 2

Context: ...onfig.patch_size for i in config.image_size])     mask_ratio = 0.75     torch.manual_seed(2)     num_masked_pa...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `math`

Occurrences: 2

Context: ...e PyTorch SegGpt model."""  import inspect import math import unittest from functools import cached_prop...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `merge_index`

Occurrences: 5

Context: ...alizer_range=0.02,         mlp_ratio=2.0,         merge_index=0,         intermediate_hidden_state_indices=[1],...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `mlp_ratio`

Occurrences: 5

Context: ...prob=0.1,         initializer_range=0.02,         mlp_ratio=2.0,         merge_index=0,         intermediate_...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `model_batched_output`

Occurrences: 5

Context: ...            with torch.no_grad():                 model_batched_output = model(**batched_input_prepared)                ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `model_class`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `model_name`

Occurrences: 11

Context: ...ecursive_check(batched_object, single_row_object, model_name, key):             if isinstance(batched_object, ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `model_row_output`

Occurrences: 4

Context: ...= model(**batched_input_prepared)                 model_row_output = model(**single_row_input)              for key ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `model_tester`

Occurrences: 13

Context: ... else {}     )      def setUp(self):         self.model_tester = SegGptModelTester(self)         self.config_tes...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `modeling_seggpt`

Occurrences: 1

Context: ..., SegGptModel     from transformers.models.seggpt.modeling_seggpt import SegGptLoss   if is_vision_available():    ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `num_channels`

Occurrences: 12

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=False,         use_labels=...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         hidden_...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `num_masked_patches`

Occurrences: 3

Context: ...   mask_ratio = 0.75     torch.manual_seed(2)     num_masked_patches = int(num_patches * mask_ratio)     shuffle_idx =...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `num_patches`

Occurrences: 6

Context: ...of patches (we don't use the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `output_hidden_states`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `patch_height`

Occurrences: 2

Context: ...hidden_states), expected_num_layers)              patch_height = patch_width = config.image_size // config.patch...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `patch_size`

Occurrences: 10

Context: ...     batch_size=2,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Fa...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `patch_width`

Occurrences: 2

Context: ... expected_num_layers)              patch_height = patch_width = config.image_size // config.patch_size         ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ngs = False     test_torch_exportable = True      pipeline_model_mapping = (         {"feature-extraction": SegGptModel, "...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...e-4, atol=2e-4)          result = image_processor.post_process_semantic_segmentation(outputs, [input_image.size[::-1]])[0]          re...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `pred_masks`

Occurrences: 7

Context: ...ls, config.image_size, config.image_size)         pred_masks = torch.rand(1, config.num_channels, config.image...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `prepare_bool_masked_pos`

Occurrences: 2

Context: ...age in ds["mask"]]     return images, masks   def prepare_bool_masked_pos(config: SegGptConfig):     num_patches = math.pro...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ... 2         self.seq_length = num_patches      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...lf.hidden_size,             ),         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l_name)         self.assertIsNotNone(model)   def prepare_img():     ds = load_dataset("EduardoPacheco/seggpt-e...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `pretrain_image_size`

Occurrences: 5

Context: ...   intermediate_hidden_state_indices=[1],         pretrain_image_size=10,         decoder_hidden_size=10,     ):       ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `prompt_image`

Occurrences: 4

Context: ...are_img()         input_image = images[1]         prompt_image = images[0]         prompt_mask = masks[0]       ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `prompt_images`

Occurrences: 5

Context: ...ssor(             images=input_image,             prompt_images=prompt_image,             prompt_masks=prompt_mas...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `prompt_mask`

Occurrences: 4

Context: ...mages[1]         prompt_image = images[0]         prompt_mask = masks[0]          inputs = image_processor(    ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `prompt_masks`

Occurrences: 18

Context: ...age_size // 2, self.image_size]         )         prompt_masks = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `prompt_pixel_values`

Occurrences: 8

Context: ..., self.image_size // 2, self.image_size])         prompt_pixel_values = floats_tensor(             [self.batch_size, se...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `recursive_check`

Occurrences: 3

Context: ... def test_batching_equivalence(self):         def recursive_check(batched_object, single_row_object, model_name, ke...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...mers.testing_utils import (     Expectations,     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...import (     Expectations,     require_torch,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_seggpt.py_docs.md)

### `result_expected_shape`

Occurrences: 2

Context: ...on(outputs, [input_image.size[::-1]])[0]          result_expected_shape = torch.Size((170, 297))         expected_area = ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...            prompt_masks=prompt_mask,             return_tensors="pt",             do_convert_rgb=False,         )...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="SegGpt does not use...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...nfig.image_size * 2, config.image_size)         # seq_len x 2 because the loss concatenates prompt_masks an...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches      def prepare_config_and_inputs(...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...l} if is_torch_available() else {}     )      def setUp(self):         self.model_tester = SegGptModelTes...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `shuffle_idx`

Occurrences: 2

Context: ...asked_patches = int(num_patches * mask_ratio)     shuffle_idx = torch.randperm(num_patches)     bool_masked_pos...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `single_batch_shape`

Occurrences: 2

Context: ...e.shape[0] % batch_size == 0:                     single_batch_shape = value.shape[0] // batch_size                   ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `single_row_input`

Occurrences: 3

Context: ...h_size = self.model_tester.batch_size             single_row_input = {}             for key, value in batched_input_...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `single_row_object`

Occurrences: 6

Context: ...elf):         def recursive_check(batched_object, single_row_object, model_name, key):             if isinstance(batc...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `single_row_object_value`

Occurrences: 2

Context: ...uple)):                 for batched_object_value, single_row_object_value in zip(batched_object, single_row_object):       ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_batching_equivalence(self):         def recursive_check(batched_object...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...s=SegGptConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_few_shot_inference`

Occurrences: 1

Context: ...sertEqual(area, expected_area)      @slow     def test_few_shot_inference(self):         model = SegGptForImageSegmentation...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...del.get_input_embeddings(), (nn.Module))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ason="SegGpt does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...Equal(arg_names[:3], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...s_value, rtol=1e-4, atol=1e-4)      @slow     def test_model_from_pretrained(self):         model_name = "BAAI/seggpt-vit-larg...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_one_shot_inference`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_one_shot_inference(self):         model = SegGptForImageSegmentation...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_one_shot_with_label`

Occurrences: 1

Context: ...d_slice, rtol=4e-4, atol=4e-4)      @slow     def test_one_shot_with_label(self):         model = SegGptForImageSegmentation...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...egmentation) if is_torch_available() else ()      test_resize_embeddings = False     test_torch_exportable = True      pip...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_seggpt_loss`

Occurrences: 1

Context: ... model_row_output[key], model_name, key)      def test_seggpt_loss(self):         torch.manual_seed(100)         con...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     test_torch_exportable = True      pipeline_model_mapping = (         {"...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ransformers import SegGptConfig from transformers.testing_utils import (     Expectations,     require_torch,    ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `torch`

Occurrences: 35

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `torch_device`

Occurrences: 15

Context: ... require_torch,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...property  from datasets import load_dataset  from transformers import SegGptConfig from transformers.testing_uti...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `transformers.models.seggpt.modeling_seggpt`

Occurrences: 1

Context: ... SegGptForImageSegmentation, SegGptModel     from transformers.models.seggpt.modeling_seggpt import SegGptLoss   if is_vision_available():    ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...taset  from transformers import SegGptConfig from transformers.testing_utils import (     Expectations,     require_torch,    ...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...gGpt model."""  import inspect import math import unittest from functools import cached_property  from datas...

[View in documentation](test_modeling_seggpt.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...um_channels=3,         is_training=False,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_seggpt.py_docs.md)

