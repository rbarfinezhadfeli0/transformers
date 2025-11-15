# Keywords: test_modeling_clap.py

**File**: `tests/models/clap/test_modeling_clap.py`
**Keywords extracted**: 160

---

## Keyword Index

### `ClapAudioConfig`

Occurrences: 5

Context: ...ets import load_dataset  from transformers import ClapAudioConfig, ClapConfig, ClapProcessor, ClapTextConfig from t...

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapAudioModel`

Occurrences: 8

Context: ...import nn      from transformers import (         ClapAudioModel,         ClapAudioModelWithProjection,         Cl...

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapAudioModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ClapAudioModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapAudioModelTester`

Occurrences: 3

Context: ...       ClapTextModelWithProjection,     )   class ClapAudioModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapAudioModelWithProjection`

Occurrences: 4

Context: ...sformers import (         ClapAudioModel,         ClapAudioModelWithProjection,         ClapModel,         ClapTextModel,       ...

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapConfig`

Occurrences: 5

Context: ...ataset  from transformers import ClapAudioConfig, ClapConfig, ClapProcessor, ClapTextConfig from transformers....

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapModel`

Occurrences: 10

Context: ...el,         ClapAudioModelWithProjection,         ClapModel,         ClapTextModel,         ClapTextModelWith...

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapModelIntegrationTest`

Occurrences: 1

Context: ...sertIsNotNone(model)   @slow @require_torch class ClapModelIntegrationTest(unittest.TestCase):     paddings = ["repeatpad", ...

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ClapModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapModelTester`

Occurrences: 2

Context: ...rtTrue(hasattr(model, "text_projection"))   class ClapModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapProcessor`

Occurrences: 5

Context: ... transformers import ClapAudioConfig, ClapConfig, ClapProcessor, ClapTextConfig from transformers.testing_utils i...

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapTextConfig`

Occurrences: 5

Context: ...mport ClapAudioConfig, ClapConfig, ClapProcessor, ClapTextConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapTextModel`

Occurrences: 7

Context: ...ioModelWithProjection,         ClapModel,         ClapTextModel,         ClapTextModelWithProjection,     )   cla...

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapTextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ClapTextModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapTextModelTester`

Occurrences: 3

Context: ...tTrue(hasattr(model, "audio_projection"))   class ClapTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_clap.py_docs.md)

### `ClapTextModelWithProjection`

Occurrences: 4

Context: ...        ClapModel,         ClapTextModel,         ClapTextModelWithProjection,     )   class ClapAudioModelTester:     def __in...

[View in documentation](test_modeling_clap.py_docs.md)

### `ConfigTester`

Occurrences: 4

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_clap.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_clap.py_docs.md)

### `ModelTesterMixin`

Occurrences: 4

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_clap.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_clap.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_clap.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch CLAP model."""  import inspect import tempfile im...

[View in documentation](test_modeling_clap.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...oad ClapAudioConfig from it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretra...

[View in documentation](test_modeling_clap.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...ass ClapAudioModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_clap.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...tion,     )   class ClapAudioModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_clap.py_docs.md)

### `all_model_classes`

Occurrences: 6

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (ClapAudioModel, ClapAudioModelWithProjection) ...

[View in documentation](test_modeling_clap.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_clap.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_clap.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...s CLAP does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_clap.py_docs.md)

### `audio_config`

Occurrences: 4

Context: ..._model_tester.get_config().to_dict(),             audio_config=self.audio_model_tester.get_config().to_dict(),  ...

[View in documentation](test_modeling_clap.py_docs.md)

### `audio_embed`

Occurrences: 8

Context: ...          torch_device             )              audio_embed = model.get_audio_features(**inputs)             ...

[View in documentation](test_modeling_clap.py_docs.md)

### `audio_embeds`

Occurrences: 1

Context: ..._features)         self.parent.assertEqual(result.audio_embeds.shape, (self.batch_size, self.projection_dim))   ...

[View in documentation](test_modeling_clap.py_docs.md)

### `audio_kwargs`

Occurrences: 4

Context: ...     def __init__(self, parent, text_kwargs=None, audio_kwargs=None, is_training=True):         if text_kwargs i...

[View in documentation](test_modeling_clap.py_docs.md)

### `audio_model_tester`

Occurrences: 5

Context: ...xtModelTester(parent, **text_kwargs)         self.audio_model_tester = ClapAudioModelTester(parent, **audio_kwargs)   ...

[View in documentation](test_modeling_clap.py_docs.md)

### `audio_projection`

Occurrences: 1

Context: ...ne(model)         self.assertTrue(hasattr(model, "audio_projection"))   class ClapTextModelTester:     def __init__(...

[View in documentation](test_modeling_clap.py_docs.md)

### `audio_sample`

Occurrences: 4

Context: ..._asr_dummy", "clean", split="validation")         audio_sample = librispeech_dummy[-1]          model_id = "laio...

[View in documentation](test_modeling_clap.py_docs.md)

### `audio_samples`

Occurrences: 4

Context: ..._asr_dummy", "clean", split="validation")         audio_samples = [sample["array"] for sample in librispeech_dumm...

[View in documentation](test_modeling_clap.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_clap.py_docs.md)

### `batch_size`

Occurrences: 23

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=60,         num_mel_bins=1...

[View in documentation](test_modeling_clap.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.is_training = is_training      ...

[View in documentation](test_modeling_clap.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_clap.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...self.model_tester = ClapModelTester(self)         common_properties = ["logit_scale_init_value", "projection_hidden_a...

[View in documentation](test_modeling_clap.py_docs.md)

### `config_and_inputs`

Occurrences: 16

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_clap.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...)         self.config_tester = ConfigTester(self, config_class=ClapAudioConfig, has_text_modality=False, hidden_...

[View in documentation](test_modeling_clap.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ..._tester = ClapAudioModelTester(self)         self.config_tester = ConfigTester(self, config_class=ClapAudioConfig...

[View in documentation](test_modeling_clap.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ...self.patch_embeds_hidden_size,         )      def create_and_check_model(self, config, input_features):         model = Cl...

[View in documentation](test_modeling_clap.py_docs.md)

### `create_and_check_model_with_projection`

Occurrences: 4

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_model_with_projection(self, config, input_features):         model = Cl...

[View in documentation](test_modeling_clap.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from datasets import load_dataset  from transformers import Cla...

[View in documentation](test_modeling_clap.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["input_features"]             self.assertListE...

[View in documentation](test_modeling_clap.py_docs.md)

### `expected_mean`

Occurrences: 8

Context: ... = model.get_audio_features(**inputs)             expected_mean = EXPECTED_MEANS_UNFUSED[padding]              se...

[View in documentation](test_modeling_clap.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_clap.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_clap.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_clap.py_docs.md)

### `freq_ratio`

Occurrences: 5

Context: ...   patch_stride=2,         seq_length=16,         freq_ratio=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_clap.py_docs.md)

### `from_pretrained`

Occurrences: 15

Context: .../clap-htsat-fused"         model = ClapAudioModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_clap.py_docs.md)

### `get_audio_features`

Occurrences: 4

Context: ...ce             )              audio_embed = model.get_audio_features(**inputs)             expected_mean = EXPECTED_ME...

[View in documentation](test_modeling_clap.py_docs.md)

### `get_config`

Occurrences: 8

Context: ...n_size, self.num_mel_bins])         config = self.get_config()          return config, input_features      def...

[View in documentation](test_modeling_clap.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_clap.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_clap.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ... ConfigTester(self, config_class=ClapAudioConfig, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_clap.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...num_channels=3,         is_training=True,         hidden_size=32,         patch_embeds_hidden_size=16,         ...

[View in documentation](test_modeling_clap.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_clap.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_clap.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...f,         parent,         batch_size=12,         image_size=60,         num_mel_bins=16,         window_size=...

[View in documentation](test_modeling_clap.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_clap.py_docs.md)

### `input_features`

Occurrences: 17

Context: ...     def prepare_config_and_inputs(self):         input_features = floats_tensor([self.batch_size, 1, self.hidden_...

[View in documentation](test_modeling_clap.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ... of test_modeling_common.py, as CLAP does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_clap.py_docs.md)

### `input_mask`

Occurrences: 13

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_clap.py_docs.md)

### `inputs_dict`

Occurrences: 14

Context: ...onfig, input_features = config_and_inputs         inputs_dict = {"input_features": input_features}         retu...

[View in documentation](test_modeling_clap.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...deling_common.py, as CLAP does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_clap.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ting suite for the PyTorch CLAP model."""  import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_clap.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ...idden_layers=2,         num_heads=[2, 2],         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_clap.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...slow, torch_device from transformers.utils import is_torch_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_clap.py_docs.md)

### `is_training`

Occurrences: 9

Context: ...    freq_ratio=2,         num_channels=3,         is_training=True,         hidden_size=32,         patch_embed...

[View in documentation](test_modeling_clap.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_clap.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 4

Context: ...ispeech_dummy = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         audio_samp...

[View in documentation](test_modeling_clap.py_docs.md)

### `librispeech_dummy`

Occurrences: 8

Context: ...             "repeat": 0.0023,         }          librispeech_dummy = load_dataset("hf-internal-testing/librispeech_a...

[View in documentation](test_modeling_clap.py_docs.md)

### `load_dataset`

Occurrences: 5

Context: ...unittest  import numpy as np from datasets import load_dataset  from transformers import ClapAudioConfig, ClapCo...

[View in documentation](test_modeling_clap.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...apModelTester(self)         common_properties = ["logit_scale_init_value", "projection_hidden_act", "projection_dim"]     ...

[View in documentation](test_modeling_clap.py_docs.md)

### `logits_per_audio`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.logits_per_audio.shape, (self.audio_model_tester.batch_size, self....

[View in documentation](test_modeling_clap.py_docs.md)

### `logits_per_text`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.logits_per_text.shape, (self.text_model_tester.batch_size, self.a...

[View in documentation](test_modeling_clap.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_clap.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_clap.py_docs.md)

### `model_id`

Occurrences: 12

Context: ...    audio_sample = librispeech_dummy[-1]          model_id = "laion/clap-htsat-unfused"          model = Cla...

[View in documentation](test_modeling_clap.py_docs.md)

### `model_name`

Occurrences: 10

Context: ...    def test_model_from_pretrained(self):         model_name = "laion/clap-htsat-fused"         model = ClapAu...

[View in documentation](test_modeling_clap.py_docs.md)

### `model_tester`

Occurrences: 21

Context: ...ddings = False      def setUp(self):         self.model_tester = ClapAudioModelTester(self)         self.config_...

[View in documentation](test_modeling_clap.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(input_features)    ...

[View in documentation](test_modeling_clap.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...s         self.num_heads = num_heads         self.num_attention_heads = num_heads[0]         self.seq_length = seq_leng...

[View in documentation](test_modeling_clap.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...     seq_length=16,         freq_ratio=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_clap.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...pths=[2, 2],         num_hidden_layers=2,         num_heads=[2, 2],         intermediate_size=37,         dro...

[View in documentation](test_modeling_clap.py_docs.md)

### `num_hidden_layers`

Occurrences: 11

Context: ...projection_dim=32,         depths=[2, 2],         num_hidden_layers=2,         num_heads=[2, 2],         intermediate...

[View in documentation](test_modeling_clap.py_docs.md)

### `num_mel_bins`

Occurrences: 6

Context: ...    batch_size=12,         image_size=60,         num_mel_bins=16,         window_size=4,         spec_size=64, ...

[View in documentation](test_modeling_clap.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np from datasets import load_dataset  from tra...

[View in documentation](test_modeling_clap.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_clap.py_docs.md)

### `patch_embeds_hidden_size`

Occurrences: 7

Context: ...is_training=True,         hidden_size=32,         patch_embeds_hidden_size=16,         projection_dim=32,         depths=[2,...

[View in documentation](test_modeling_clap.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...     window_size=4,         spec_size=64,         patch_size=2,         patch_stride=2,         seq_length=16,...

[View in documentation](test_modeling_clap.py_docs.md)

### `patch_stride`

Occurrences: 5

Context: ...      spec_size=64,         patch_size=2,         patch_stride=2,         seq_length=16,         freq_ratio=2,  ...

[View in documentation](test_modeling_clap.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... (ClapModel,) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": ClapModel} if is_torch_a...

[View in documentation](test_modeling_clap.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ..._features)         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_clap.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 13

Context: ...ializer_range         self.scope = scope      def prepare_config_and_inputs(self):         input_features = floats_tensor([se...

[View in documentation](test_modeling_clap.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ... (self.batch_size, self.projection_dim))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_clap.py_docs.md)

### `projection_dim`

Occurrences: 14

Context: ...=32,         patch_embeds_hidden_size=16,         projection_dim=32,         depths=[2, 2],         num_hidden_lay...

[View in documentation](test_modeling_clap.py_docs.md)

### `projection_hidden_act`

Occurrences: 6

Context: ...itializer_range=0.02,         scope=None,         projection_hidden_act="relu",     ):         self.parent = parent      ...

[View in documentation](test_modeling_clap.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_clap.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...TextConfig from transformers.testing_utils import require_torch, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_clap.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...   "input_features": input_features,             "return_loss": True,         }         return config, inputs_d...

[View in documentation](test_modeling_clap.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...= processor(audio=audio_sample["audio"]["array"], return_tensors="pt", padding=padding).to(                 torch_...

[View in documentation](test_modeling_clap.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_clap.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="ClapAudioModel does...

[View in documentation](test_modeling_clap.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)             audio_config = ClapAudi...

[View in documentation](test_modeling_clap.py_docs.md)

### `seq_length`

Occurrences: 13

Context: ...    patch_size=2,         patch_stride=2,         seq_length=16,         freq_ratio=2,         num_channels=3,...

[View in documentation](test_modeling_clap.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...e ()      test_resize_embeddings = False      def setUp(self):         self.model_tester = ClapAudioModel...

[View in documentation](test_modeling_clap.py_docs.md)

### `spec_size`

Occurrences: 5

Context: ...  num_mel_bins=16,         window_size=4,         spec_size=64,         patch_size=2,         patch_stride=2,...

[View in documentation](test_modeling_clap.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_clap.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...the PyTorch CLAP model."""  import inspect import tempfile import unittest  import numpy as np from datasets...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...) else {}      test_resize_embeddings = False     test_attention_outputs = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_batched_fused`

Occurrences: 1

Context: ...n]), atol=1e-3, rtol=1e-3)             )      def test_batched_fused(self):         EXPECTED_MEANS_FUSED = {          ...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_batched_unfused`

Occurrences: 1

Context: ...n]), atol=1e-3, rtol=1e-3)             )      def test_batched_unfused(self):         EXPECTED_MEANS_FUSED = {          ...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_config`

Occurrences: 3

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...sformers.utils import is_torch_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...en_states_attentions(self):         pass      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_hidden_states_output`

Occurrences: 2

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_inputs_embeds`

Occurrences: 3

Context: ...apAudioModel does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_integration_fused`

Occurrences: 1

Context: ...n]), atol=1e-3, rtol=1e-3)             )      def test_integration_fused(self):         EXPECTED_MEANS_FUSED = {          ...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_integration_unfused`

Occurrences: 1

Context: ...addings = ["repeatpad", "repeat", "pad"]      def test_integration_unfused(self):         EXPECTED_MEANS_UNFUSED = {        ...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_load_audio_text_config`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_load_audio_text_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_model`

Occurrences: 3

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 3

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "laion/clap-htsat-fus...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_model_with_projection`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_with_projection(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_model_with_projection_from_pretrained`

Occurrences: 2

Context: ...   self.assertIsNotNone(model)      @slow     def test_model_with_projection_from_pretrained(self):         model_name = "laion/clap-htsat-fus...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...hProjection) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...utput any loss term in the forward pass")     def test_retain_grad_hidden_states_attentions(self):         pass      def test_forward_signatu...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_training`

Occurrences: 2

Context: ...utput any loss term in the forward pass")     def test_training(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 2

Context: ...utput any loss term in the forward pass")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_clap.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_clap.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..., ClapProcessor, ClapTextConfig from transformers.testing_utils import require_torch, slow, torch_device from tra...

[View in documentation](test_modeling_clap.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...fig(self):         return ClapConfig(             text_config=self.text_model_tester.get_config().to_dict(),   ...

[View in documentation](test_modeling_clap.py_docs.md)

### `text_embeds`

Occurrences: 1

Context: ...den_size))         self.parent.assertEqual(result.text_embeds.shape, (self.batch_size, self.projection_dim))   ...

[View in documentation](test_modeling_clap.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...s ClapModelTester:     def __init__(self, parent, text_kwargs=None, audio_kwargs=None, is_training=True):      ...

[View in documentation](test_modeling_clap.py_docs.md)

### `text_model_tester`

Occurrences: 6

Context: ...s = {}          self.parent = parent         self.text_model_tester = ClapTextModelTester(parent, **text_kwargs)     ...

[View in documentation](test_modeling_clap.py_docs.md)

### `text_projection`

Occurrences: 1

Context: ...ne(model)         self.assertTrue(hasattr(model, "text_projection"))   class ClapModelTester:     def __init__(self...

[View in documentation](test_modeling_clap.py_docs.md)

### `tmp_dir_name`

Occurrences: 6

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_clap.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...  text_config=self.text_model_tester.get_config().to_dict(),             audio_config=self.audio_model_test...

[View in documentation](test_modeling_clap.py_docs.md)

### `torch`

Occurrences: 16

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_clap.py_docs.md)

### `torch_device`

Occurrences: 15

Context: ...formers.testing_utils import require_torch, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_clap.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...mpy as np from datasets import load_dataset  from transformers import ClapAudioConfig, ClapConfig, ClapProcessor...

[View in documentation](test_modeling_clap.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...g, ClapConfig, ClapProcessor, ClapTextConfig from transformers.testing_utils import require_torch, slow, torch_device from tra...

[View in documentation](test_modeling_clap.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ils import require_torch, slow, torch_device from transformers.utils import is_torch_available  from ...test_configura...

[View in documentation](test_modeling_clap.py_docs.md)

### `unittest`

Occurrences: 20

Context: ... model."""  import inspect import tempfile import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_modeling_clap.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_clap.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_clap.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         projection_di...

[View in documentation](test_modeling_clap.py_docs.md)

### `window_size`

Occurrences: 5

Context: ...  image_size=60,         num_mel_bins=16,         window_size=4,         spec_size=64,         patch_size=2,   ...

[View in documentation](test_modeling_clap.py_docs.md)

