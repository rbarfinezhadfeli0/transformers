# Keywords: test_modeling_xcodec.py

**File**: `tests/models/xcodec/test_modeling_xcodec.py`
**Keywords extracted**: 152

---

## Keyword Index

### `Audio`

Occurrences: 2

Context: ...ort Path  import numpy as np from datasets import Audio, load_dataset from parameterized import parameter...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...loats_tensor, ids_tensor from transformers import AutoFeatureExtractor, XcodecConfig from transformers.testing_utils imp...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ized  from tests.test_configuration_common import ConfigTester from tests.test_modeling_common import ModelTeste...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `DacConfig`

Occurrences: 2

Context: ...):     import torch      from transformers import DacConfig, HubertConfig, XcodecModel   @require_torch class...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `HubertConfig`

Occurrences: 2

Context: ...rt torch      from transformers import DacConfig, HubertConfig, XcodecModel   @require_torch class XcodecModelTe...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...nfigTester from tests.test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from transformers impo...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `Path`

Occurrences: 2

Context: ...n import math import unittest from pathlib import Path  import numpy as np from datasets import Audio, l...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Xcodec model."""  import inspect import json impo...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... class XcodecModelTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (XcodecModel,) if is_to...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `XcodecConfig`

Occurrences: 3

Context: ...or from transformers import AutoFeatureExtractor, XcodecConfig from transformers.testing_utils import (     is_t...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `XcodecIntegrationTest`

Occurrences: 1

Context: ... for d in raw_data ]   @slow @require_torch class XcodecIntegrationTest(unittest.TestCase):     @parameterized.expand(EXP...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `XcodecModel`

Occurrences: 10

Context: ...from transformers import DacConfig, HubertConfig, XcodecModel   @require_torch class XcodecModelTester:     def...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `XcodecModelTest`

Occurrences: 1

Context: ...annels, self.num_samples))   @require_torch class XcodecModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `XcodecModelTester`

Occurrences: 2

Context: ... HubertConfig, XcodecModel   @require_torch class XcodecModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...  @require_torch class XcodecModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `_prepare_for_class`

Occurrences: 6

Context: ...True      test_resize_embeddings = False      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `acoustic_model_config`

Occurrences: 3

Context: ...      self.num_samples = num_samples         self.acoustic_model_config = DacConfig(             decoder_hidden_size=8, e...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...delTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (XcodecModel,) if is_torch_available() else () ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...s).to(torch_device)                 torch.testing.assert_close(                     audio_codes[..., : exp_codes...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `audio_array`

Occurrences: 2

Context: ...eature_extractor.sampling_rate)         )         audio_array = librispeech_dummy[0]["audio"]["array"]         ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `audio_channels`

Occurrences: 1

Context: ...        sample_rate=self.sample_rate,             audio_channels=self.num_channels,             codebook_size=self...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `audio_codes`

Occurrences: 5

Context: ...samples / config.hop_length)         inputs_dict["audio_codes"] = ids_tensor(             [self.batch_size, con...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `audio_encoder`

Occurrences: 1

Context: ....gradient_checkpointing = True             config.audio_encoder.gradient_checkpointing = True             config....

[View in documentation](test_modeling_xcodec.py_docs.md)

### `audio_values`

Occurrences: 3

Context: ..._values"])         self.parent.assertEqual(result.audio_values.shape, (self.batch_size, self.num_channels, self....

[View in documentation](test_modeling_xcodec.py_docs.md)

### `audio_values_enc_dec`

Occurrences: 2

Context: ... forward and decode gives same result             audio_values_enc_dec = model(x, bandwidth=bandwidth).audio_values     ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=4,         num_channels=1,         sample_rate=16...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...n")         librispeech_dummy = librispeech_dummy.cast_column(             "audio", Audio(sampling_rate=feature...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `check_determinism`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def check_determinism(first, second):             # outputs are not ten...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `check_equivalence`

Occurrences: 2

Context: ...  t[t != t] = 0             return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `codebook_size`

Occurrences: 7

Context: ...um_channels=1,         sample_rate=16000,         codebook_size=1024,         num_samples=256,         is_trainin...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `codec_err`

Occurrences: 2

Context: ... )              # compute codec error             codec_err = compute_rmse(input_values_dec, x)             t...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `codec_error`

Occurrences: 1

Context: ...     d["codes"],         d["decoded"],         d["codec_error"],         d["codec_tol"],         d["dec_tol"], ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `codec_tol`

Occurrences: 4

Context: ...["decoded"],         d["codec_error"],         d["codec_tol"],         d["dec_tol"],     )     for d in raw_d...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `codes_length`

Occurrences: 2

Context: ...s_dict = self.prepare_config_and_inputs()         codes_length = math.ceil(self.num_samples / config.hop_length)...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...ter(             self, config_class=XcodecConfig, common_properties=[], has_text_modality=False         )      def te...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `compute_rmse`

Occurrences: 3

Context: ... transformers.tests.encodec.test_modeling_encodec.compute_rmse def compute_rmse(arr1, arr2):     arr1_np = arr1....

[View in documentation](test_modeling_xcodec.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...ests()      def test_model_forward(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=XcodecConfig, common_properties=[], has_text_moda...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = XcodecModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Xc...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `conv_dim`

Occurrences: 1

Context: ...=2,             intermediate_size=12,             conv_dim=(4, 4, 4, 4, 4, 4, 4),         )      def prepare...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `create_and_check_model_forward`

Occurrences: 2

Context: ...ig=self.semantic_model_config,         )      def create_and_check_model_forward(self, config, inputs_dict):         model = Xcode...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...from pathlib import Path  import numpy as np from datasets import Audio, load_dataset from parameterized imp...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `dec_tol`

Occurrences: 5

Context: ...codec_error"],         d["codec_tol"],         d["dec_tol"],     )     for d in raw_data ]   @slow @require...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `decoder_hidden_size`

Occurrences: 1

Context: ...lf.acoustic_model_config = DacConfig(             decoder_hidden_size=8, encoder_hidden_size=8, codebook_size=16, downs...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `dict_inputs`

Occurrences: 4

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `dict_output`

Occurrences: 3

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `dict_value`

Occurrences: 5

Context: ..._output, dict))                  for tuple_value, dict_value in zip(tuple_output, dict_output.values()):      ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `downsampling_ratios`

Occurrences: 1

Context: ..._size=8, encoder_hidden_size=8, codebook_size=16, downsampling_ratios=[16, 16]         )         self.semantic_model_co...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `encoder_hidden_size`

Occurrences: 1

Context: ...g = DacConfig(             decoder_hidden_size=8, encoder_hidden_size=8, codebook_size=16, downsampling_ratios=[16, 16]...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `exp_codec_err`

Occurrences: 2

Context: ...name, repo_id, bandwidth, exp_codes, exp_decoded, exp_codec_err, codec_tol, dec_tol     ):         # load model  ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `exp_codes`

Occurrences: 6

Context: ...ion(         self, test_name, repo_id, bandwidth, exp_codes, exp_decoded, exp_codec_err, codec_tol, dec_tol  ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `exp_decoded`

Occurrences: 6

Context: ...  self, test_name, repo_id, bandwidth, exp_codes, exp_decoded, exp_codec_err, codec_tol, dec_tol     ):        ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `expected_arg_names`

Occurrences: 3

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["input_values", "audio_codes", "bandwidth", "r...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...etrained(repo_id).to(torch_device).eval()         feature_extractor = AutoFeatureExtractor.from_pretrained(repo_id)  ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...sts.test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from transformers import AutoFeatureE...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ...but list (since each sequence don't have the same frame_length)             out_1 = first.cpu().numpy()         ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         # load model         model = XcodecModel.from_pretrained(repo_id).to(torch_device).eval()         feature_...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...re_config_and_inputs(self):         config = self.get_config()         inputs_dict = {             "input_valu...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...        continue              config.text_encoder.gradient_checkpointing = True             config.audio_encoder.gradient_...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... config_class=XcodecConfig, common_properties=[], has_text_modality=False         )      def test_config(self):      ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...semantic_model_config = HubertConfig(             hidden_size=32,             num_hidden_layers=2,             ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...(reason="The XcodecModel does not have the usual `hidden_states` logic")     def test_hidden_states_output(self):...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `hop_length`

Occurrences: 1

Context: ...odes_length = math.ceil(self.num_samples / config.hop_length)         inputs_dict["audio_codes"] = ids_tensor(...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from transformers import AutoFeatureExtractor, Xc...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `input_values`

Occurrences: 5

Context: ...get_config()         inputs_dict = {             "input_values": floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `input_values_dec`

Occurrences: 4

Context: ...creased to 1e-4 for passing on 4 kbps             input_values_dec = model.decode(audio_codes).audio_values         ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `inputs_dict`

Occurrences: 24

Context: ...self):         config = self.get_config()         inputs_dict = {             "input_values": floats_tensor([se...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ttest.skip(reason="The XcodecModel does not have `inputs_embeds` logics")     def test_inputs_embeds(self):      ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ng suite for the PyTorch Xcodec model."""  import inspect import json import math import unittest from path...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `integration_tests`

Occurrences: 1

Context: ...__file__).parent.parent.parent / "fixtures/xcodec/integration_tests.json"  with open(RESULTS_PATH, "r") as f:     raw...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...2,             num_attention_heads=2,             intermediate_size=12,             conv_dim=(4, 4, 4, 4, 4, 4, 4),  ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...XcodecModel,) if is_torch_available() else ()     is_encoder_decoder = True      test_resize_embeddings = False      d...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `is_gradient_checkpointing`

Occurrences: 1

Context: ...l_class(config)             self.assertTrue(model.is_gradient_checkpointing)      @unittest.skip(reason="The XcodecModel does...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...nfig from transformers.testing_utils import (     is_torch_available,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...ebook_size=1024,         num_samples=256,         is_training=False,     ):         self.parent = parent       ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `json`

Occurrences: 3

Context: ...e PyTorch Xcodec model."""  import inspect import json import math import unittest from pathlib import P...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...ispeech_dummy = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         librispeec...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `librispeech_dummy`

Occurrences: 4

Context: ...ed(repo_id)          # load audio example         librispeech_dummy = load_dataset("hf-internal-testing/librispeech_a...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...h  import numpy as np from datasets import Audio, load_dataset from parameterized import parameterized  from tes...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `math`

Occurrences: 2

Context: ...odec model."""  import inspect import json import math import unittest from pathlib import Path  import ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `max_diff`

Occurrences: 2

Context: ...      out_2 = out_2[~np.isnan(out_2)]             max_diff = np.amax(np.abs(out_1 - out_2))             self...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...()     arr2_np = arr2.cpu().numpy().squeeze()     max_length = min(arr1.shape[-1], arr2.shape[-1])     arr1_np...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `model_class`

Occurrences: 16

Context: ...f prepare_config_and_inputs_for_model_class(self, model_class):         config, inputs_dict = self.prepare_conf...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `model_tester`

Occurrences: 7

Context: ...rn inputs_dict      def setUp(self):         self.model_tester = XcodecModelTester(self)         self.config_tes...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...)             model.eval()             with torch.no_grad():                 first = model(**self._prepare_...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `normalize`

Occurrences: 4

Context: ... transformers.tests.encodec.test_modeling_encodec.normalize def normalize(arr):     norm = np.linalg.norm(arr...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `normalized_arr`

Occurrences: 2

Context: ...ormalize(arr):     norm = np.linalg.norm(arr)     normalized_arr = arr / norm     return normalized_arr   # Copied...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...=32,             num_hidden_layers=2,             num_attention_heads=2,             intermediate_size=12,             ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=4,         num_channels=1,         sample_rate=16000,         codebook_si...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...rtConfig(             hidden_size=32,             num_hidden_layers=2,             num_attention_heads=2,            ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `num_quantizers`

Occurrences: 1

Context: ... ids_tensor(             [self.batch_size, config.num_quantizers, codes_length], config.codebook_size         )   ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `num_samples`

Occurrences: 6

Context: ...e_rate=16000,         codebook_size=1024,         num_samples=256,         is_training=False,     ):         se...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `numpy`

Occurrences: 5

Context: ... import unittest from pathlib import Path  import numpy as np from datasets import Audio, load_dataset fr...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...l_class, return_labels=return_labels)         if "output_attentions" in inputs_dict:             inputs_dict.pop("out...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ... inputs_dict.pop("output_attentions")         if "output_hidden_states" in inputs_dict:             inputs_dict.pop("out...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ... np from datasets import Audio, load_dataset from parameterized import parameterized  from tests.test_configurati...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...pect import json import math import unittest from pathlib import Path  import numpy as np from datasets imp...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...onv_dim=(4, 4, 4, 4, 4, 4, 4),         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...    }         return config, inputs_dict      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `prepare_config_and_inputs_for_model_class`

Occurrences: 1

Context: ...uts()         return config, inputs_dict      def prepare_config_and_inputs_for_model_class(self, model_class):         config, inputs_dict =...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `raw_audio`

Occurrences: 1

Context: ...]         inputs = feature_extractor(             raw_audio=audio_array, sampling_rate=feature_extractor.samp...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `raw_data`

Occurrences: 2

Context: ...sts.json"  with open(RESULTS_PATH, "r") as f:     raw_data = json.load(f)  # convert dicts into tuples order...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `repo_id`

Occurrences: 5

Context: ...rgs EXPECTED_OUTPUTS_JSON = [     (         f"{d['repo_id']}_{d['bandwidth']}",         d["repo_id"],      ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...esting_utils import (     is_torch_available,     require_torch,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...s = ["input_values", "audio_codes", "bandwidth", "return_dict"]             self.assertListEqual(arg_names[: le...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `return_labels`

Occurrences: 3

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         # model does not support returnin...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...y, sampling_rate=feature_extractor.sampling_rate, return_tensors="pt"         ).to(torch_device)         x = input...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model_forward(self):         conf...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `sample_rate`

Occurrences: 5

Context: ...    batch_size=4,         num_channels=1,         sample_rate=16000,         codebook_size=1024,         num_sa...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...ech_dummy.cast_column(             "audio", Audio(sampling_rate=feature_extractor.sampling_rate)         )       ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `semantic_model_config`

Occurrences: 3

Context: ...wnsampling_ratios=[16, 16]         )         self.semantic_model_config = HubertConfig(             hidden_size=32,      ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...dden_states")         return inputs_dict      def setUp(self):         self.model_tester = XcodecModelTes...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `set_nan_tensor_to_zero`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def set_nan_tensor_to_zero(t):             t[t != t] = 0             return ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...all_model_classes:             if not model_class.supports_gradient_checkpointing:                 continue              config.tex...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...es not have the usual `attention` logic")     def test_attention_outputs(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...es=[], has_text_modality=False         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...om parameterized import parameterized  from tests.test_configuration_common import ConfigTester from tests.test_modeling_comm...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_determinism`

Occurrences: 2

Context: ...sts.encodec.test_modeling_encodecEncodecModelTest.test_determinism     def test_determinism(self):         config, i...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ..._check_model_forward(*config_and_inputs)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_gradient_checkpointing_backward_compatibility`

Occurrences: 1

Context: ...xpected_arg_names)], expected_arg_names)      def test_gradient_checkpointing_backward_compatibility(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...ot have the usual `hidden_states` logic")     def test_hidden_states_output(self):         pass      # Copied from transforme...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...el does not have `inputs_embeds` logics")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_integration`

Occurrences: 1

Context: ...rameterized.expand(EXPECTED_OUTPUTS_JSON)     def test_integration(         self, test_name, repo_id, bandwidth, exp...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_model_forward`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...el does not have `inputs_embeds` logics")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 2

Context: ...sts.encodec.test_modeling_encodecEncodecModelTest.test_model_outputs_equivalence     def test_model_outputs_equivalence(self):    ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...nfiguration_common import ConfigTester from tests.test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_modeling_encodec`

Occurrences: 2

Context: ...  pass   # Copied from transformers.tests.encodec.test_modeling_encodec.normalize def normalize(arr):     norm = np.linal...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_name`

Occurrences: 1

Context: ...UTS_JSON)     def test_integration(         self, test_name, repo_id, bandwidth, exp_codes, exp_decoded, exp_...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...able() else ()     is_encoder_decoder = True      test_resize_embeddings = False      def _prepare_for_class(self, inputs_...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...es not have the usual `attention` logic")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...es not have support dynamic compile yet")     def test_sdpa_can_compile_dynamic(self):         pass   # Copied from transformers....

[View in documentation](test_modeling_xcodec.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...oFeatureExtractor, XcodecConfig from transformers.testing_utils import (     is_torch_available,     require_torc...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `tests.test_configuration_common`

Occurrences: 1

Context: ...set from parameterized import parameterized  from tests.test_configuration_common import ConfigTester from tests.test_modeling_comm...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `tests.test_modeling_common`

Occurrences: 1

Context: ...est_configuration_common import ConfigTester from tests.test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `text_encoder`

Occurrences: 1

Context: ...ing:                 continue              config.text_encoder.gradient_checkpointing = True             config....

[View in documentation](test_modeling_xcodec.py_docs.md)

### `torch`

Occurrences: 17

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import DacConfig, HubertCo...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...torch_available,     require_torch,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `transformers`

Occurrences: 8

Context: ... ModelTesterMixin, floats_tensor, ids_tensor from transformers import AutoFeatureExtractor, XcodecConfig from tr...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rs import AutoFeatureExtractor, XcodecConfig from transformers.testing_utils import (     is_torch_available,     require_torc...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `transformers.tests.encodec.test_modeling_encodec.compute_rmse`

Occurrences: 1

Context: ... / norm     return normalized_arr   # Copied from transformers.tests.encodec.test_modeling_encodec.compute_rmse def compute_rmse(arr1, arr2):     arr1_np = arr1....

[View in documentation](test_modeling_xcodec.py_docs.md)

### `transformers.tests.encodec.test_modeling_encodec.normalize`

Occurrences: 1

Context: ...mpile_dynamic(self):         pass   # Copied from transformers.tests.encodec.test_modeling_encodec.normalize def normalize(arr):     norm = np.linalg.norm(arr...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `transformers.tests.encodec.test_modeling_encodecEncodecModelTest.test_determinism`

Occurrences: 1

Context: ...tes_output(self):         pass      # Copied from transformers.tests.encodec.test_modeling_encodecEncodecModelTest.test_determinism     def test_determinism(self):         config, i...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `transformers.tests.encodec.test_modeling_encodecEncodecModelTest.test_model_outputs_equivalence`

Occurrences: 1

Context: ...eck_determinism(first, second)      # Copied from transformers.tests.encodec.test_modeling_encodecEncodecModelTest.test_model_outputs_equivalence     def test_model_outputs_equivalence(self):    ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `tuple_inputs`

Occurrences: 4

Context: ...   return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `tuple_output`

Occurrences: 3

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `tuple_value`

Occurrences: 5

Context: ...instance(dict_output, dict))                  for tuple_value, dict_value in zip(tuple_output, dict_output.valu...

[View in documentation](test_modeling_xcodec.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...""  import inspect import json import math import unittest from pathlib import Path  import numpy as np from...

[View in documentation](test_modeling_xcodec.py_docs.md)

