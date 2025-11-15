# Keywords: test_modeling_x_clip.py

**File**: `tests/models/x_clip/test_modeling_x_clip.py`
**Keywords extracted**: 160

---

## Keyword Index

### `ConfigTester`

Occurrences: 4

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `DataParallel`

Occurrences: 2

Context: ...     model.eval()              # Wrap model in nn.DataParallel             model = nn.DataParallel(model)       ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `ModelTesterMixin`

Occurrences: 4

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch XCLIP model."""  import inspect import tempfile i...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...d XCLIPVisionConfig from it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretra...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...s XCLIPVisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...return value error         with self.assertRaises(ValueError, msg="doesn't match model"):             with tor...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `XCLIPConfig`

Occurrences: 5

Context: ... import hf_hub_download  from transformers import XCLIPConfig, XCLIPTextConfig, XCLIPVisionConfig from transfor...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `XCLIPModel`

Occurrences: 9

Context: ...rom torch import nn      from transformers import XCLIPModel, XCLIPTextModel, XCLIPVisionModel   if is_vision_...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `XCLIPModelIntegrationTest`

Occurrences: 1

Context: ...ist(video)   @require_vision @require_torch class XCLIPModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `XCLIPModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class XCLIPModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `XCLIPModelTester`

Occurrences: 2

Context: ...name)         self.assertIsNotNone(model)   class XCLIPModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `XCLIPProcessor`

Occurrences: 3

Context: ..._vision_available():     from transformers import XCLIPProcessor   class XCLIPVisionModelTester:     def __init__(...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `XCLIPTextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class XCLIPTextModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `XCLIPTextModelTester`

Occurrences: 3

Context: ...pare_for_class(inputs_dict, model_class))   class XCLIPTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `XCLIPVisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class XCLIPVisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `XCLIPVisionModelTester`

Occurrences: 3

Context: ...  from transformers import XCLIPProcessor   class XCLIPVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...Processor   class XCLIPVisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `all_model_classes`

Occurrences: 8

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (XCLIPVisionModel,) if is_torch_available() els...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...76]], device=torch_device)          torch.testing.assert_close(outputs.logits_per_video, expected_logits, rtol=1...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ... mit_hidden_size=64,         dropout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...X-CLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...f __init__(         self,         parent,         batch_size=8,         image_size=30,         patch_size=2,  ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.is_training = is_training      ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...elf.model_tester = XCLIPModelTester(self)         common_properties = ["projection_dim", "prompt_layers", "prompt_num...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...f.config_tester = ConfigTester(             self, config_class=XCLIPVisionConfig, has_text_modality=False, hidde...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...ester = XCLIPVisionModelTester(self)         self.config_tester = ConfigTester(             self, config_class=XC...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values):         model = XCLI...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...        "microsoft/xclip-base-patch32", size=180, crop_size={"height": 180, "width": 180}         )          ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `encoder_seq_length`

Occurrences: 6

Context: ...elf.model_tester, "seq_length", None) + 1         encoder_seq_length = getattr(self.model_tester, "encoder_seq_length"...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `expected_logits`

Occurrences: 2

Context: ...nputs.pixel_values.shape[0])),         )          expected_logits = torch.tensor([[14.0181, 20.2771, 14.4776]], dev...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...coding=True)          # verify the logits         expected_shape = torch.Size((8, 26, 768))          self.assertEq...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ....8525, -0.3044]],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...ip-base-patch32"         model = XCLIPVisionModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `get_config`

Occurrences: 8

Context: ... self.image_size]         )         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)         torch.testing.assert_...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...("Model class:", model_class)              config.gradient_checkpointing = True             model = model_class(config)   ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...            self, config_class=XCLIPVisionConfig, has_text_modality=False, hidden_size=37         )      def test_con...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...t  import numpy as np from huggingface_hub import hf_hub_download  from transformers import XCLIPConfig, XCLIPTextC...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ...umber of frames         is_training=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...lf,         parent,         batch_size=8,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ...f test_modeling_common.py, as X-CLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `input_mask`

Occurrences: 11

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `inputs_dict`

Occurrences: 22

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...ling_common.py, as X-CLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ing suite for the PyTorch XCLIP model."""  import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         mit_hidden_size=64,         dropout=0...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 3

Context: ...s_encoding(self):         # XCLIP models have an `interpolate_pos_encoding` argument in their forward method,         # allo...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `interpolate_pos_encodiung`

Occurrences: 1

Context: ... return_tensors="pt").to(torch_device)          # interpolate_pos_encodiung false should return value error         with self...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `is_gradient_checkpointing`

Occurrences: 1

Context: ...l_class(config)             self.assertTrue(model.is_gradient_checkpointing)      def test_attention_outputs(self):         c...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...k, v in inputs_dict.items():             if torch.is_tensor(v):                 inputs_dict[k] = v.to(0)     ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `is_training`

Occurrences: 9

Context: ...must be divisible by the number of frames         is_training=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size * self.num_frames, num_pa...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `logits_per_text`

Occurrences: 2

Context: ...      self.parent.assertEqual(             result.logits_per_text.shape,             (self.text_model_tester.batch_...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `logits_per_video`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.logits_per_video.shape,             (self.vision_model_tester.batc...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `mit_hidden_size`

Occurrences: 8

Context: ...on_heads=4,         intermediate_size=37,         mit_hidden_size=64,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `model_class`

Occurrences: 19

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `model_name`

Occurrences: 9

Context: ...    def test_model_from_pretrained(self):         model_name = "microsoft/xclip-base-patch32"         model = ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `model_tester`

Occurrences: 22

Context: ...ddings = False      def setUp(self):         self.model_tester = XCLIPVisionModelTester(self)         self.confi...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `no_grad`

Occurrences: 10

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         mit_hidd...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         num_frames=8,  # important; the batch ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `num_frames`

Occurrences: 9

Context: ...    patch_size=2,         num_channels=3,         num_frames=8,  # important; the batch size * time must be di...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `num_hidden_layers`

Occurrences: 13

Context: ...is_training=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np from huggingface_hub import hf_hub_download...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...h, encoder_seq_length],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...     batch_size=8,         image_size=30,         patch_size=2,         num_channels=3,         num_frames=8, ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...(XCLIPModel,) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": XCLIPModel} if is_torch_...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [self.batch_size * s...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...         )         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size * self.num_frames, self.h...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 11

Context: ...       self.seq_length = num_patches + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 9

Context: ...ze * self.num_frames, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `prepare_video`

Occurrences: 3

Context: ... will verify our results on a spaghetti video def prepare_video():     file = hf_hub_download(         repo_id="h...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `projection_dim`

Occurrences: 6

Context: ..._kwargs=None,         vision_kwargs=None,         projection_dim=64,         mit_hidden_size=64,         is_traini...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `prompt_layers`

Occurrences: 1

Context: ...)         common_properties = ["projection_dim", "prompt_layers", "prompt_num_attention_heads"]         self.conf...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `prompt_num_attention_heads`

Occurrences: 1

Context: ...properties = ["projection_dim", "prompt_layers", "prompt_num_attention_heads"]         self.config_tester = ConfigTester(     ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...pare_video():     file = hf_hub_download(         repo_id="hf-internal-testing/spaghetti-video", filename="...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...video", filename="eating_spaghetti_8_frames.npy", repo_type="dataset"     )     video = np.load(file)     ret...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...mers.testing_utils import (     Expectations,     require_torch,     require_torch_multi_gpu,     require_vision,...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...import (     Expectations,     require_torch,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...  require_torch,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_x_clip.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          # we add 1 here due to the specia...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...       "pixel_values": pixel_values,             "return_loss": True,         }         return config, inputs_d...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ..."eating spaghetti", "go shopping"], videos=video, return_tensors="pt", padding=True         ).to(torch_device)    ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="X-CLIP does not use...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)             vision_config = XCLIPVi...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...sertEqual(out_len + 1, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ... message token in X-CLIP's vision encoder         seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def prepare_config_and_inp...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...e ()      test_resize_embeddings = False      def setUp(self):         self.model_tester = XCLIPVisionMod...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...all_model_classes:             if not model_class.supports_gradient_checkpointing:                 continue              print("Mod...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...he PyTorch XCLIP model."""  import inspect import tempfile import unittest  import numpy as np from huggingf...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ...ertTrue(model.is_gradient_checkpointing)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_config`

Occurrences: 3

Context: ...modality=False, hidden_size=37         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...l does not support feedforward chunking")     def test_feed_forward_chunking(self):         pass      def test_load_vision_tex...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_gradient_checkpointing_backward_compatibility`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_gradient_checkpointing_backward_compatibility(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...tes is tested in individual model tests")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         model_name = "microsoft/xclip-base...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ..._logits, rtol=1e-3, atol=1e-3)      @slow     def test_inference_interpolate_pos_encoding(self):         # XCLIP models have an `interpolat...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_inputs_embeds`

Occurrences: 3

Context: ...ason="X-CLIP does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_load_vision_text_config`

Occurrences: 1

Context: ...eed_forward_chunking(self):         pass      def test_load_vision_text_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_model`

Occurrences: 3

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 3

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "microsoft/xclip-base...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...          )      @require_torch_multi_gpu     def test_multi_gpu_data_parallel_forward(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...rad is tested in individual model tests")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="X...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_training`

Occurrences: 2

Context: ...l(*config_and_inputs)      @unittest.skip     def test_training(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 2

Context: ...g(self):         pass      @unittest.skip     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...IPTextConfig, XCLIPVisionConfig from transformers.testing_utils import (     Expectations,     require_torch,    ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(self):         text_config, input_ids, attention_mask = self.text_model_test...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...f __init__(         self,         parent,         text_kwargs=None,         vision_kwargs=None,         project...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `text_model_tester`

Occurrences: 6

Context: ...lf.mit_hidden_size = mit_hidden_size         self.text_model_tester = XCLIPTextModelTester(parent, **text_kwargs)    ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `tmp_dir_name`

Occurrences: 6

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...  text_config=self.text_model_tester.get_config().to_dict(),             vision_config=self.vision_model_te...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `torch`

Occurrences: 21

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...orch_multi_gpu,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...from huggingface_hub import hf_hub_download  from transformers import XCLIPConfig, XCLIPTextConfig, XCLIPVisionC...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...IPConfig, XCLIPTextConfig, XCLIPVisionConfig from transformers.testing_utils import (     Expectations,     require_torch,    ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `unittest`

Occurrences: 20

Context: ... model."""  import inspect import tempfile import unittest  import numpy as np from huggingface_hub import h...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, _ = self.vision_model_tester.prepare_config_and_...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...        parent,         text_kwargs=None,         vision_kwargs=None,         projection_dim=64,         mit_hidd...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `vision_model_output`

Occurrences: 2

Context: ...e((8, 26, 768))          self.assertEqual(outputs.vision_model_output.last_hidden_state.shape, expected_shape)         ...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `vision_model_tester`

Occurrences: 10

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = XCLIPVisionModelTester(parent, **vision_kwargs)...

[View in documentation](test_modeling_x_clip.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_x_clip.py_docs.md)

