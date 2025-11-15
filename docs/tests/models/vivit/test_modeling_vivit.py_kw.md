# Keywords: test_modeling_vivit.py

**File**: `tests/models/vivit/test_modeling_vivit.py`
**Keywords extracted**: 132

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_vivit.py_docs.md)

### `Expectations`

Occurrences: 2

Context: ...get_values from transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_devic...

[View in documentation](test_modeling_vivit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_vivit.py_docs.md)

### `MODEL_FOR_VIDEO_CLASSIFICATION_MAPPING`

Occurrences: 2

Context: ...rom torch import nn      from transformers import MODEL_FOR_VIDEO_CLASSIFICATION_MAPPING, VivitForVideoClassification, VivitModel   if is_...

[View in documentation](test_modeling_vivit.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_vivit.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_vivit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch ViViT model."""  import copy import inspect impor...

[View in documentation](test_modeling_vivit.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `VivitConfig`

Occurrences: 3

Context: ... import hf_hub_download  from transformers import VivitConfig from transformers.models.auto import get_values f...

[View in documentation](test_modeling_vivit.py_docs.md)

### `VivitForVideoClassification`

Occurrences: 5

Context: ...rs import MODEL_FOR_VIDEO_CLASSIFICATION_MAPPING, VivitForVideoClassification, VivitModel   if is_vision_available():     from ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `VivitImageProcessor`

Occurrences: 3

Context: ..._vision_available():     from transformers import VivitImageProcessor   class VivitModelTester:     def __init__(      ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `VivitModel`

Occurrences: 6

Context: ...SSIFICATION_MAPPING, VivitForVideoClassification, VivitModel   if is_vision_available():     from transformers...

[View in documentation](test_modeling_vivit.py_docs.md)

### `VivitModelIntegrationTest`

Occurrences: 1

Context: ...ist(video)   @require_torch @require_vision class VivitModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `VivitModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class VivitModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_vivit.py_docs.md)

### `VivitModelTester`

Occurrences: 2

Context: ...m transformers import VivitImageProcessor   class VivitModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...tImageProcessor   class VivitModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_vivit.py_docs.md)

### `_prepare_for_class`

Occurrences: 5

Context: ...has_text_modality=False, hidden_size=37)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_vivit.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (VivitModel, VivitForVideoClassification) if is...

[View in documentation](test_modeling_vivit.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_vivit.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...ctation()).to(torch_device)         torch.testing.assert_close(outputs.logits[0, :5], expected_slice, rtol=2e-4,...

[View in documentation](test_modeling_vivit.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ... Vivit does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...u_fast",         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,         initializer_range=0.02,         laye...

[View in documentation](test_modeling_vivit.py_docs.md)

### `attn_implementation`

Occurrences: 6

Context: ...       qkv_bias=True,         scope=None,         attn_implementation="eager",         mask_ratio=0.5,     ):         s...

[View in documentation](test_modeling_vivit.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=2,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_vivit.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...ort inspect import unittest from functools import cached_property  import numpy as np from huggingface_hub import h...

[View in documentation](test_modeling_vivit.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_vivit.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_vivit.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=VivitConfig, has_text_modality=False, hidden_size...

[View in documentation](test_modeling_vivit.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...odel_tester = VivitModelTester(self)         self.config_tester = ConfigTester(self, config_class=VivitConfig, ha...

[View in documentation](test_modeling_vivit.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_vivit.py_docs.md)

### `create_and_check_for_video_classification`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_video_classification(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_vivit.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ... = self.num_labels         return config      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_vivit.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...(             video, size={"shortest_edge": 480}, crop_size={"height": 232, "width": 232}, return_tensors="pt...

[View in documentation](test_modeling_vivit.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return VivitImageProcessor() if is...

[View in documentation](test_modeling_vivit.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...hidden_states = outputs.hidden_states             expected_num_layers = self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...alues)          # verify the logits shape         expected_shape = torch.Size((self.batch_size, self.num_labels)) ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...0.1025, -1.8353],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_vivit.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_vivit.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...it-b-16x2-kinetics400"         model = VivitModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `functools`

Occurrences: 1

Context: ...  import copy import inspect import unittest from functools import cached_property  import numpy as np from h...

[View in documentation](test_modeling_vivit.py_docs.md)

### `gelu_fast`

Occurrences: 1

Context: ...        intermediate_size=37,         hidden_act="gelu_fast",         hidden_dropout_prob=0.0,         attent...

[View in documentation](test_modeling_vivit.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)         torch.testing.assert_...

[View in documentation](test_modeling_vivit.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_vivit.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_vivit.py_docs.md)

### `get_values`

Occurrences: 2

Context: ... VivitConfig from transformers.models.auto import get_values from transformers.testing_utils import Expectatio...

[View in documentation](test_modeling_vivit.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...er = ConfigTester(self, config_class=VivitConfig, has_text_modality=False, hidden_size=37)      def _prepare_for_clas...

[View in documentation](test_modeling_vivit.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...y  import numpy as np from huggingface_hub import hf_hub_download  from transformers import VivitConfig from transf...

[View in documentation](test_modeling_vivit.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu_fast",         hidden_dropout_prob=0.0,    ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ..._size=37,         hidden_act="gelu_fast",         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,   ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...t_size=[2, 4, 4],         num_channels=3,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_vivit.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states             expected_num_...

[View in documentation](test_modeling_vivit.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...s import cached_property  import numpy as np from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_vivit.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...it-b-16x2-kinetics400").to(torch_device)          image_processor = self.default_image_processor         video = pr...

[View in documentation](test_modeling_vivit.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...  use_labels=True,         num_labels=10,         image_size=10,         num_frames=8,  # decreased, because d...

[View in documentation](test_modeling_vivit.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.0,         initializer_range=0.02,         layer_norm_eps=1e-06,         qkv_b...

[View in documentation](test_modeling_vivit.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...of test_modeling_common.py, as Vivit does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_vivit.py_docs.md)

### `inputs_dict`

Occurrences: 23

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_vivit.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...eling_common.py, as Vivit does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...r the PyTorch ViViT model."""  import copy import inspect import unittest from functools import cached_prop...

[View in documentation](test_modeling_vivit.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu_fast",         hidde...

[View in documentation](test_modeling_vivit.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 2

Context: ...s_encoding(self):         # Vivit models have an `interpolate_pos_encoding` argument in their forward method,         # allo...

[View in documentation](test_modeling_vivit.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_vivit.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...lf,         parent,         batch_size=2,         is_training=True,         use_labels=True,         num_labels...

[View in documentation](test_modeling_vivit.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_vivit.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...el_values)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_vivit.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...prob=0.0,         initializer_range=0.02,         layer_norm_eps=1e-06,         qkv_bias=True,         scope=None,...

[View in documentation](test_modeling_vivit.py_docs.md)

### `mask_ratio`

Occurrences: 4

Context: ...one,         attn_implementation="eager",         mask_ratio=0.5,     ):         self.parent = parent         ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `model_class`

Occurrences: 19

Context: ...7)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy...

[View in documentation](test_modeling_vivit.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "google/vivit-b-16x2-kinetics400"         model...

[View in documentation](test_modeling_vivit.py_docs.md)

### `model_tester`

Occurrences: 19

Context: ...ortable = True      def setUp(self):         self.model_tester = VivitModelTester(self)         self.config_test...

[View in documentation](test_modeling_vivit.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_vivit.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_vivit.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...inference         tubelet_size=[2, 4, 4],         num_channels=3,         hidden_size=32,         num_hidden_lay...

[View in documentation](test_modeling_vivit.py_docs.md)

### `num_frames`

Occurrences: 7

Context: ...    num_labels=10,         image_size=10,         num_frames=8,  # decreased, because default 32 takes too muc...

[View in documentation](test_modeling_vivit.py_docs.md)

### `num_hidden_layers`

Occurrences: 9

Context: ...  num_channels=3,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_vivit.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...s_training=True,         use_labels=True,         num_labels=10,         image_size=10,         num_frames=8, ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `num_masks`

Occurrences: 1

Context: ...        self.mask_ratio = mask_ratio         self.num_masks = int(mask_ratio * self.seq_length)      def prep...

[View in documentation](test_modeling_vivit.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...est from functools import cached_property  import numpy as np from huggingface_hub import hf_hub_download...

[View in documentation](test_modeling_vivit.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...ads, seq_len, seq_len],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ...model_tester.seq_length              inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_vivit.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...assification) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": VivitModel, "v...

[View in documentation](test_modeling_vivit.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [self.batch_size, se...

[View in documentation](test_modeling_vivit.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...asks = int(mask_ratio * self.seq_length)      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...ual(result.logits.shape, expected_shape)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_vivit.py_docs.md)

### `prepare_video`

Occurrences: 3

Context: ... 185 189 193 198 202 206 210 215 219 223 227] def prepare_video():     file = hf_hub_download(         repo_id="h...

[View in documentation](test_modeling_vivit.py_docs.md)

### `qkv_bias`

Occurrences: 5

Context: ...range=0.02,         layer_norm_eps=1e-06,         qkv_bias=True,         scope=None,         attn_implementa...

[View in documentation](test_modeling_vivit.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...pare_video():     file = hf_hub_download(         repo_id="hf-internal-testing/spaghetti-video", filename="...

[View in documentation](test_modeling_vivit.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...ideo", filename="eating_spaghetti_32_frames.npy", repo_type="dataset"     )     video = np.load(file)     ret...

[View in documentation](test_modeling_vivit.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...m transformers.testing_utils import Expectations, require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_vivit.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...testing_utils import Expectations, require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_vivit.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_vivit.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_vivit.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...e_video()         inputs = image_processor(video, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="Vivit does not use ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...sertEqual(out_len + 1, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_vivit.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...odel_class in self.all_model_classes:             seq_len = self.model_tester.seq_length              input...

[View in documentation](test_modeling_vivit.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ...mplementation = attn_implementation          self.seq_length = (             (self.image_size // self.tubelet_...

[View in documentation](test_modeling_vivit.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = VivitModelTest...

[View in documentation](test_modeling_vivit.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...puts = image_processor(             video, size={"shortest_edge": 480}, crop_size={"height": 232, "width": 232}, ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...           )          return inputs_dict      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_for_video_classification`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_video_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ..._heads, seq_len, seq_len],             )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_inference_for_video_classification`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_for_video_classification(self):         model = VivitForVideoClassificatio...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ...d_slice, rtol=2e-4, atol=2e-4)      @slow     def test_inference_interpolate_pos_encoding(self):         # Vivit models have an `interpolat...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...eason="Vivit does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...ssertEqual(arg_names[0], "pixel_values")      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "google/vivit-b-16x2-...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_vivit.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_vivit.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_vivit.py_docs.md)

### `torch`

Occurrences: 15

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_vivit.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...xpectations, require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_vivit.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...from huggingface_hub import hf_hub_download  from transformers import VivitConfig from transformers.models.auto ...

[View in documentation](test_modeling_vivit.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...wnload  from transformers import VivitConfig from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_vivit.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import Expectations, require_torch, require_visio...

[View in documentation](test_modeling_vivit.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_vivit.py_docs.md)

### `tubelet_size`

Occurrences: 8

Context: ...efault 32 takes too much RAM at inference         tubelet_size=[2, 4, 4],         num_channels=3,         hidden...

[View in documentation](test_modeling_vivit.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...iViT model."""  import copy import inspect import unittest from functools import cached_property  import num...

[View in documentation](test_modeling_vivit.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...  batch_size=2,         is_training=True,         use_labels=True,         num_labels=10,         image_size=1...

[View in documentation](test_modeling_vivit.py_docs.md)

