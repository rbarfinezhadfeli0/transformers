# Keywords: test_modeling_timesformer.py

**File**: `tests/models/timesformer/test_modeling_timesformer.py`
**Keywords extracted**: 127

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `Expectations`

Occurrences: 2

Context: ...get_values from transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch TimeSformer model."""  import copy import unittes...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `TimeSformer`

Occurrences: 4

Context: ...der the License. """Testing suite for the PyTorch TimeSformer model."""  import copy import unittest from funct...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `TimesformerConfig`

Occurrences: 3

Context: ... import hf_hub_download  from transformers import TimesformerConfig from transformers.models.auto import get_values f...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `TimesformerForVideoClassification`

Occurrences: 5

Context: ...  MODEL_FOR_VIDEO_CLASSIFICATION_MAPPING,         TimesformerForVideoClassification,         TimesformerModel,     )   if is_vision_a...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `TimesformerModel`

Occurrences: 5

Context: ...       TimesformerForVideoClassification,         TimesformerModel,     )   if is_vision_available():     from trans...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `TimesformerModelIntegrationTest`

Occurrences: 1

Context: ...ist(video)   @require_torch @require_vision class TimesformerModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `TimesformerModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class TimesformerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `TimesformerModelTester`

Occurrences: 2

Context: ...ransformers import VideoMAEImageProcessor   class TimesformerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `VideoMAEImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import VideoMAEImageProcessor   class TimesformerModelTester:     def __init__(...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...Processor   class TimesformerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `_prepare_for_class`

Occurrences: 5

Context: ...modality=False, hidden_size=37         )      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (TimesformerModel, TimesformerForVideoClassific...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...ctation()).to(torch_device)         torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=2e-4,...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...former does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         num_labels=10,         initializer_r...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `attention_type`

Occurrences: 5

Context: ...abels=10,         initializer_range=0.02,         attention_type="divided_space_time",         scope=None,     ): ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=10,         num_channels=3...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...import copy import unittest from functools import cached_property  import numpy as np from huggingface_hub import h...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=TimesformerConfig, has_text_modality=False, hidde...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ester = TimesformerModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Ti...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `create_and_check_for_video_classification`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_video_classification(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ... = self.num_labels         return config      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         # logits were tested with a differ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `divided_space_time`

Occurrences: 1

Context: ...  initializer_range=0.02,         attention_type="divided_space_time",         scope=None,     ):         self.parent ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `eating_spaghetti`

Occurrences: 1

Context: ...="hf-internal-testing/spaghetti-video", filename="eating_spaghetti.npy", repo_type="dataset"     )     video = np.lo...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...hidden_states = outputs.hidden_states             expected_num_layers = self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...alues)          # verify the logits shape         expected_shape = torch.Size((self.batch_size, self.num_labels)) ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...0.7713, -0.4205],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...-finetuned-k400"         model = TimesformerModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ormer model."""  import copy import unittest from functools import cached_property  import numpy as np from h...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)         torch.testing.assert_...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...formerConfig from transformers.models.auto import get_values from transformers.testing_utils import Expectatio...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...test_attention_outputs(self):         if not self.has_attentions:             self.skipTest(reason="Model has no a...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...            self, config_class=TimesformerConfig, has_text_modality=False, hidden_size=37         )      def _prepare...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...y  import numpy as np from huggingface_hub import hf_hub_download  from transformers import TimesformerConfig from ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states             expected_num_...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...s import cached_property  import numpy as np from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...      return (             VideoMAEImageProcessor(image_mean=[0.5, 0.5, 0.5], image_std=[0.5, 0.5, 0.5])      ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...).to(             torch_device         )          image_processor = self.default_image_processor         video = pr...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...f,         parent,         batch_size=13,         image_size=10,         num_channels=3,         patch_size=2,...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ideoMAEImageProcessor(image_mean=[0.5, 0.5, 0.5], image_std=[0.5, 0.5, 0.5])             if is_vision_availab...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ..._dropout_prob=0.1,         num_labels=10,         initializer_range=0.02,         attention_type="divided_space_time"...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...t_modeling_common.py, as TimeSformer does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `inputs_dict`

Occurrences: 23

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...common.py, as TimeSformer does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...      patch_size=2,         num_frames=2,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...el_values)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `model_class`

Occurrences: 17

Context: ... )      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "facebook/timesformer-base-finetuned-k400"     ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `model_tester`

Occurrences: 19

Context: ...ortable = True      def setUp(self):         self.model_tester = TimesformerModelTester(self)         self.confi...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...          model.eval()                 with torch.no_grad():                     outputs = model(**self._pr...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...    batch_size=13,         image_size=10,         num_channels=3,         patch_size=2,         num_frames=2,   ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `num_frames`

Occurrences: 16

Context: ...    num_channels=3,         patch_size=2,         num_frames=2,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ... attentions has shape (batch_size x num_frames) x num_heads x (num_patches per frame + 1) x (num_patches per ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 9

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...        attention_probs_dropout_prob=0.1,         num_labels=10,         initializer_range=0.02,         atten...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ... the number of spatial tokens equals num_frames * num_patches per frame + 1 CLS token         self.num_patches_...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `num_patches_per_frame`

Occurrences: 2

Context: ... num_patches per frame + 1 CLS token         self.num_patches_per_frame = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...est from functools import cached_property  import numpy as np from huggingface_hub import hf_hub_download...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...um_frames + 1],                 )                 out_len = len(outputs)                  # Check attention...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ...l_tester.num_frames                  inputs_dict["output_attentions"] = True                 inputs_dict["output_hidd...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ..._attentions"] = True                 inputs_dict["output_hidden_states"] = False                 config.return_dict = Tr...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...   image_size=10,         num_channels=3,         patch_size=2,         num_frames=2,         is_training=True...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...assification) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": TimesformerMod...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [self.batch_size, se...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...frames) * self.num_patches_per_frame + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...ual(result.logits.shape, expected_shape)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `prepare_video`

Occurrences: 2

Context: ... 185 189 193 198 202 206 210 215 219 223 227] def prepare_video():     file = hf_hub_download(         repo_id="h...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...pare_video():     file = hf_hub_download(         repo_id="hf-internal-testing/spaghetti-video", filename="...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...paghetti-video", filename="eating_spaghetti.npy", repo_type="dataset"     )     video = np.load(file)     ret...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...m transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...testing_utils import Expectations, require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...config_and_inputs_for_common()             config.return_dict = True              for model_class in self.all_m...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...deo()         inputs = image_processor(video[:8], return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="TimeSformer does no...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...Equal(out_len + 1, len(outputs))                  self_attentions = outputs.attentions                  self.assert...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ..._class in self.all_model_classes:                 seq_len = self.model_tester.seq_length                 nu...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...me = (image_size // patch_size) ** 2         self.seq_length = (num_frames) * self.num_patches_per_frame + 1  ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = TimesformerMod...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_attention_outputs(self):         if not self.has_attentions:       ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...           )          return inputs_dict      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `test_for_video_classification`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_video_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...en // num_frames + 1],                 )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `test_inference_for_video_classification`

Occurrences: 1

Context: ...           else None         )      @slow     def test_inference_for_video_classification(self):         model = TimesformerForVideoClassif...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ..."TimeSformer does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "facebook/timesformer...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `torch`

Occurrences: 13

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ...xpectations, require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...from huggingface_hub import hf_hub_download  from transformers import TimesformerConfig from transformers.models...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...  from transformers import TimesformerConfig from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...PyTorch TimeSformer model."""  import copy import unittest from functools import cached_property  import num...

[View in documentation](test_modeling_timesformer.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...  num_frames=2,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_timesformer.py_docs.md)

