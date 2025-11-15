# Keywords: test_modeling_univnet.py

**File**: `tests/models/univnet/test_modeling_univnet.py`
**Keywords extracted**: 113

---

## Keyword Index

### `Audio`

Occurrences: 2

Context: ...port random import unittest  from datasets import Audio, load_dataset  from transformers import UnivNetCo...

[View in documentation](test_modeling_univnet.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_univnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_univnet.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor, )   if is_torch_available(): ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...class UnivNetModelTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (UnivNetModel,) if is_t...

[View in documentation](test_modeling_univnet.py_docs.md)

### `Tortoise`

Occurrences: 2

Context: ...ched(self):         # Load sample checkpoint from Tortoise TTS         model = UnivNetModel.from_pretrained(...

[View in documentation](test_modeling_univnet.py_docs.md)

### `UnivNetConfig`

Occurrences: 3

Context: ...ort Audio, load_dataset  from transformers import UnivNetConfig, UnivNetFeatureExtractor from transformers.testin...

[View in documentation](test_modeling_univnet.py_docs.md)

### `UnivNetFeatureExtractor`

Occurrences: 2

Context: ..._dataset  from transformers import UnivNetConfig, UnivNetFeatureExtractor from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_univnet.py_docs.md)

### `UnivNetModel`

Occurrences: 15

Context: ...):     import torch      from transformers import UnivNetModel   class UnivNetModelTester:     def __init__(    ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `UnivNetModelIntegrationTests`

Occurrences: 1

Context: ...sz = 1")   @require_torch_accelerator @slow class UnivNetModelIntegrationTests(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `UnivNetModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class UnivNetModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_univnet.py_docs.md)

### `UnivNetModelTester`

Occurrences: 2

Context: ...    from transformers import UnivNetModel   class UnivNetModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... UnivNetModel   class UnivNetModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_univnet.py_docs.md)

### `_load_datasamples`

Occurrences: 2

Context: ...  cleanup(torch_device, gc_collect=True)      def _load_datasamples(self, num_samples, sampling_rate=24000):         ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...delTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (UnivNetModel,) if is_torch_available() else ()...

[View in documentation](test_modeling_univnet.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_univnet.py_docs.md)

### `assert_close`

Occurrences: 9

Context: ...0.3024, -0.5290, -0.5019])          torch.testing.assert_close(waveform_mean, EXPECTED_MEAN, rtol=1e-4, atol=1e-...

[View in documentation](test_modeling_univnet.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...shapes = False     # UnivNetModel does not have a base_model_prefix attribute.     test_missing_keys = False     is_e...

[View in documentation](test_modeling_univnet.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=2,         seq_length=7,         in_channels=8,  ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `batched_noise_sequence`

Occurrences: 2

Context: ...pectrogram = inputs["input_features"]             batched_noise_sequence = inputs["noise_sequence"]             with torch...

[View in documentation](test_modeling_univnet.py_docs.md)

### `batched_outputs`

Occurrences: 2

Context: ...            with torch.no_grad():                 batched_outputs = model(                     batched_spectrogram....

[View in documentation](test_modeling_univnet.py_docs.md)

### `batched_spectrogram`

Occurrences: 3

Context: ...rch_device)             model.eval()              batched_spectrogram = inputs["input_features"]             batched_no...

[View in documentation](test_modeling_univnet.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...my", "clean", split="validation")         ds = ds.cast_column("audio", Audio(sampling_rate=sampling_rate))     ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...fig_class=UnivNetConfig, has_text_modality=False, common_properties=["num_mel_bins"]         )      @unittest.skip(re...

[View in documentation](test_modeling_univnet.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=UnivNetConfig, has_text_modality=False, common_pr...

[View in documentation](test_modeling_univnet.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...el_tester = UnivNetModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Un...

[View in documentation](test_modeling_univnet.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...nel_predictor_hidden_channels,         )      def create_and_check_model(self, config, spectrogram, noise_sequence):      ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...mport inspect import random import unittest  from datasets import Audio, load_dataset  from transformers imp...

[View in documentation](test_modeling_univnet.py_docs.md)

### `expected_arg_names`

Occurrences: 3

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = [                 "input_features",            ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...ol=1e-3)      def test_integration(self):         feature_extractor = UnivNetFeatureExtractor.from_pretrained("dg845/...

[View in documentation](test_modeling_univnet.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...nt from Tortoise TTS         model = UnivNetModel.from_pretrained("dg845/univnet-dev")         model.eval().to(torc...

[View in documentation](test_modeling_univnet.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ... super().tearDown()         cleanup(torch_device, gc_collect=True)      def _load_datasamples(self, num_sample...

[View in documentation](test_modeling_univnet.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ence.to(spectrogram.device)         config = self.get_config()         return config, spectrogram, noise_seque...

[View in documentation](test_modeling_univnet.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...del does not use input embeddings and thus has no get_input_embeddings method.")     def test_model_get_set_embeddings(s...

[View in documentation](test_modeling_univnet.py_docs.md)

### `get_inputs`

Occurrences: 4

Context: ...sampling_rate"] for x in speech_samples]      def get_inputs(self, device, num_samples: int = 3, noise_length:...

[View in documentation](test_modeling_univnet.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...g_keys = False     is_encoder_decoder = False     has_attentions = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_univnet.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...er(             self, config_class=UnivNetConfig, has_text_modality=False, common_properties=["num_mel_bins"]        ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `hidden_channels`

Occurrences: 4

Context: ...     seq_length=7,         in_channels=8,         hidden_channels=8,         num_mel_bins=20,         kernel_predic...

[View in documentation](test_modeling_univnet.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...nittest.skip(reason="UnivNetModel does not output hidden_states.")     def test_hidden_states_output(self):      ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `in_channels`

Occurrences: 5

Context: ...      batch_size=2,         seq_length=7,         in_channels=8,         hidden_channels=8,         num_mel_bin...

[View in documentation](test_modeling_univnet.py_docs.md)

### `input_features`

Occurrences: 12

Context: ...epare_config_and_inputs()         inputs_dict = {"input_features": spectrogram, "noise_sequence": noise_sequence} ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `input_speech`

Occurrences: 7

Context: ...Get batched noise and spectrogram inputs.         input_speech = self.get_inputs(torch_device, num_samples=3)   ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...quence = self.prepare_config_and_inputs()         inputs_dict = {"input_features": spectrogram, "noise_sequence...

[View in documentation](test_modeling_univnet.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...p(reason="UnivNetModel.forward does not accept an inputs_embeds argument.")     def test_inputs_embeds(self):    ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ions and # limitations under the License.  import inspect import random import unittest  from datasets impo...

[View in documentation](test_modeling_univnet.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...efix attribute.     test_missing_keys = False     is_encoder_decoder = False     has_attentions = False      def setUp...

[View in documentation](test_modeling_univnet.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...nsformers.testing_utils import (     cleanup,     is_torch_available,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_univnet.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...dictor_hidden_channels=8,         seed=0,         is_training=False,     ):         self.parent = parent       ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `kernel_predictor_hidden_channels`

Occurrences: 5

Context: ...dden_channels=8,         num_mel_bins=20,         kernel_predictor_hidden_channels=8,         seed=0,         is_training=False,    ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         ds = ds.ca...

[View in documentation](test_modeling_univnet.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...ndom import unittest  from datasets import Audio, load_dataset  from transformers import UnivNetConfig, UnivNetF...

[View in documentation](test_modeling_univnet.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...e_noise_sequence(self):         generator = torch.manual_seed(self.seed)         noise_shape = (self.batch_size...

[View in documentation](test_modeling_univnet.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_univnet.py_docs.md)

### `model_hidden_channels`

Occurrences: 1

Context: ...  model_in_channels=self.in_channels,             model_hidden_channels=self.hidden_channels,             num_mel_bins=se...

[View in documentation](test_modeling_univnet.py_docs.md)

### `model_in_channels`

Occurrences: 2

Context: ...(self):         return UnivNetConfig(             model_in_channels=self.in_channels,             model_hidden_channe...

[View in documentation](test_modeling_univnet.py_docs.md)

### `model_tester`

Occurrences: 6

Context: ...ntions = False      def setUp(self):         self.model_tester = UnivNetModelTester(self)         self.config_te...

[View in documentation](test_modeling_univnet.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...= inputs["noise_sequence"]             with torch.no_grad():                 batched_outputs = model(      ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `noise_length`

Occurrences: 6

Context: ...ef get_inputs(self, device, num_samples: int = 3, noise_length: int = 10, seed: int = 0):         generator = to...

[View in documentation](test_modeling_univnet.py_docs.md)

### `noise_sequence`

Occurrences: 24

Context: ...# Create noise on CPU for reproducibility         noise_sequence = torch.randn(noise_shape, generator=generator, d...

[View in documentation](test_modeling_univnet.py_docs.md)

### `noise_sequence_shape`

Occurrences: 3

Context: ...ls -> 64         if num_samples == 1:             noise_sequence_shape = (64, noise_length)         else:             no...

[View in documentation](test_modeling_univnet.py_docs.md)

### `noise_shape`

Occurrences: 2

Context: ... generator = torch.manual_seed(self.seed)         noise_shape = (self.batch_size, self.seq_length, self.in_chan...

[View in documentation](test_modeling_univnet.py_docs.md)

### `num_mel_bins`

Occurrences: 7

Context: ...in_channels=8,         hidden_channels=8,         num_mel_bins=20,         kernel_predictor_hidden_channels=8,  ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `num_mel_channels`

Occurrences: 1

Context: ...ise_sequence.to(device)          # Note: hardcode num_mel_channels -> 100         if num_samples == 1:             s...

[View in documentation](test_modeling_univnet.py_docs.md)

### `num_samples`

Occurrences: 11

Context: ...gc_collect=True)      def _load_datasamples(self, num_samples, sampling_rate=24000):         ds = load_dataset(...

[View in documentation](test_modeling_univnet.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...el does not support all arguments tested, such as output_hidden_states.")     def test_model_outputs_equivalence(self): ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...rch.float)         return noise_sequence      def prepare_config_and_inputs(self):         spectrogram = floats_tensor([self....

[View in documentation](test_modeling_univnet.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...self.batch_size, self.seq_length * 256))      def prepare_config_and_inputs_for_common(self):         config, spectrogram, noise_sequenc...

[View in documentation](test_modeling_univnet.py_docs.md)

### `prepare_noise_sequence`

Occurrences: 2

Context: ...d         self.is_training = is_training      def prepare_noise_sequence(self):         generator = torch.manual_seed(self...

[View in documentation](test_modeling_univnet.py_docs.md)

### `random`

Occurrences: 2

Context: ...tations under the License.  import inspect import random import unittest  from datasets import Audio, load...

[View in documentation](test_modeling_univnet.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...import (     cleanup,     is_torch_available,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_univnet.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...p,     is_torch_available,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_univnet.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...s = feature_extractor(audio, sampling_rate=sr[0], return_tensors="pt").input_features         input_features = inp...

[View in documentation](test_modeling_univnet.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_univnet.py_docs.md)

### `sampling_rate`

Occurrences: 7

Context: ...ue)      def _load_datasamples(self, num_samples, sampling_rate=24000):         ds = load_dataset("hf-internal-te...

[View in documentation](test_modeling_univnet.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...lf,         parent,         batch_size=2,         seq_length=7,         in_channels=8,         hidden_channels...

[View in documentation](test_modeling_univnet.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...coder = False     has_attentions = False      def setUp(self):         self.model_tester = UnivNetModelTe...

[View in documentation](test_modeling_univnet.py_docs.md)

### `spectrogram_shape`

Occurrences: 3

Context: ...s -> 100         if num_samples == 1:             spectrogram_shape = [100, noise_length]         else:             s...

[View in documentation](test_modeling_univnet.py_docs.md)

### `speech_samples`

Occurrences: 3

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id")[:num_samples]["audio"]          r...

[View in documentation](test_modeling_univnet.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...ModelIntegrationTests(unittest.TestCase):     def tearDown(self):         super().tearDown()         cleanup...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_batched_inputs_outputs`

Occurrences: 1

Context: ...en_states_attentions(self):         pass      def test_batched_inputs_outputs(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...).test_multi_gpu_data_parallel_forward()      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...celerator,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...NetModel does not output hidden_states.")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="U...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...s not accept an inputs_embeds argument.")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="U...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_integration`

Occurrences: 1

Context: ...e, EXPECTED_SLICE, rtol=1e-3, atol=1e-3)      def test_integration(self):         feature_extractor = UnivNetFeature...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_mismatched_shapes`

Occurrences: 1

Context: ...Model is not a sequence classification model.     test_mismatched_shapes = False     # UnivNetModel does not have a base_m...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ... does not have a base_model_prefix attribute.     test_missing_keys = False     is_encoder_decoder = False     has_at...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...hus has no get_input_embeddings method.")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="U...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_model_inference_batched`

Occurrences: 1

Context: ...erator,         }          return inputs      def test_model_inference_batched(self):         # Load sample checkpoint from Tort...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_model_inference_unbatched`

Occurrences: 1

Context: ...e, EXPECTED_SLICE, rtol=5e-4, atol=5e-4)      def test_model_inference_unbatched(self):         # Load sample checkpoint from Tort...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...s tested, such as output_hidden_states.")     def test_model_outputs_equivalence(self):         pass      @unittest.skip(reason="U...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 2

Context: ...eason="fix this once it gets more usage")     def test_multi_gpu_data_parallel_forward(self):         super().test_multi_gpu_data_parall...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...p transformer/attention     # related tests.      test_resize_embeddings = False     test_resize_position_embeddings = Fal...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_resize_position_embeddings`

Occurrences: 1

Context: ...ed tests.      test_resize_embeddings = False     test_resize_position_embeddings = False     # UnivNetModel is not a sequence clas...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...NetModel does not output hidden_states.")     def test_retain_grad_hidden_states_attentions(self):         pass      def test_batched_inputs_...

[View in documentation](test_modeling_univnet.py_docs.md)

### `test_unbatched_inputs_outputs`

Occurrences: 1

Context: ...ims for input and output",             )      def test_unbatched_inputs_outputs(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_univnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...Config, UnivNetFeatureExtractor from transformers.testing_utils import (     cleanup,     is_torch_available,    ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `torch`

Occurrences: 37

Context: ...s_tensor, )   if is_torch_available():     import torch      from transformers import UnivNetModel   clas...

[View in documentation](test_modeling_univnet.py_docs.md)

### `torch_device`

Occurrences: 17

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_univnet.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...t  from datasets import Audio, load_dataset  from transformers import UnivNetConfig, UnivNetFeatureExtractor fro...

[View in documentation](test_modeling_univnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mport UnivNetConfig, UnivNetFeatureExtractor from transformers.testing_utils import (     cleanup,     is_torch_available,    ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...the License.  import inspect import random import unittest  from datasets import Audio, load_dataset  from t...

[View in documentation](test_modeling_univnet.py_docs.md)

### `waveform_mean`

Occurrences: 6

Context: ...ch)[0]         waveform = waveform.cpu()          waveform_mean = torch.mean(waveform)         waveform_stddev = ...

[View in documentation](test_modeling_univnet.py_docs.md)

### `waveform_slice`

Occurrences: 6

Context: ...    waveform_stddev = torch.std(waveform)         waveform_slice = waveform[-1, -9:].flatten()          EXPECTED_M...

[View in documentation](test_modeling_univnet.py_docs.md)

### `waveform_stddev`

Occurrences: 6

Context: ...     waveform_mean = torch.mean(waveform)         waveform_stddev = torch.std(waveform)         waveform_slice = wa...

[View in documentation](test_modeling_univnet.py_docs.md)

