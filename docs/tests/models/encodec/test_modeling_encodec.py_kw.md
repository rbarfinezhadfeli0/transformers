# Keywords: test_modeling_encodec.py

**File**: `tests/models/encodec/test_modeling_encodec.py`
**Keywords extracted**: 157

---

## Keyword Index

### `Audio`

Occurrences: 3

Context: ...unittest  import numpy as np from datasets import Audio, load_dataset from parameterized import parameter...

[View in documentation](test_modeling_encodec.py_docs.md)

### `AutoProcessor`

Occurrences: 3

Context: ...ed import parameterized  from transformers import AutoProcessor, EncodecConfig from transformers.testing_utils im...

[View in documentation](test_modeling_encodec.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_encodec.py_docs.md)

### `EncodecConfig`

Occurrences: 3

Context: ...eterized  from transformers import AutoProcessor, EncodecConfig from transformers.testing_utils import (     is_t...

[View in documentation](test_modeling_encodec.py_docs.md)

### `EncodecFeatureExtractor`

Occurrences: 2

Context: ...):     import torch      from transformers import EncodecFeatureExtractor, EncodecModel   def prepare_inputs_dict(     conf...

[View in documentation](test_modeling_encodec.py_docs.md)

### `EncodecIntegrationTest`

Occurrences: 1

Context: ...4,     } } # fmt: on   @slow @require_torch class EncodecIntegrationTest(unittest.TestCase):     @parameterized.expand(   ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `EncodecModel`

Occurrences: 11

Context: ...from transformers import EncodecFeatureExtractor, EncodecModel   def prepare_inputs_dict(     config,     input_...

[View in documentation](test_modeling_encodec.py_docs.md)

### `EncodecModelTest`

Occurrences: 1

Context: ...termediate_size)         )   @require_torch class EncodecModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_encodec.py_docs.md)

### `EncodecModelTester`

Occurrences: 2

Context: ...oder_dict, **decoder_dict}   @require_torch class EncodecModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_encodec.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_encodec.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Encodec model."""  import copy import inspect imp...

[View in documentation](test_modeling_encodec.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (EncodecModel,) if is_t...

[View in documentation](test_modeling_encodec.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...        )             else:                 raise ValueError(f"Mismatch between {a} vs {b}")          def chec...

[View in documentation](test_modeling_encodec.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... @require_torch class EncodecModelTester:     def __init__(         self,         parent,         # `batch_s...

[View in documentation](test_modeling_encodec.py_docs.md)

### `_prepare_for_class`

Occurrences: 7

Context: ...ecModel} if is_torch_available() else {}      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_encodec.py_docs.md)

### `a_clean`

Occurrences: 3

Context: ...tensor(a) and torch.is_tensor(b):                 a_clean = set_nan_tensor_to_zero(a)                 b_cle...

[View in documentation](test_modeling_encodec.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (EncodecModel,) if is_torch_available() else ()...

[View in documentation](test_modeling_encodec.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_encodec.py_docs.md)

### `assert_close`

Occurrences: 11

Context: ...nk = model(**inputs)[1]             torch.testing.assert_close(hidden_states_no_chunk, hidden_states_with_chunk,...

[View in documentation](test_modeling_encodec.py_docs.md)

### `assert_nested_tensors_close`

Occurrences: 3

Context: ...  t[t != t] = 0             return t          def assert_nested_tensors_close(a, b):             if isinstance(a, (tuple, list)...

[View in documentation](test_modeling_encodec.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...nput_values=None,     decoder_input_ids=None,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `audio_array`

Occurrences: 6

Context: ...o(sampling_rate=processor.sampling_rate))         audio_array = librispeech_dummy[0]["audio"]["array"]         ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `audio_channels`

Occurrences: 5

Context: ...sor = EncodecFeatureExtractor(feature_size=config.audio_channels, sampling_rate=config.sampling_rate)         inpu...

[View in documentation](test_modeling_encodec.py_docs.md)

### `audio_codes`

Occurrences: 5

Context: ....prepare_config_and_inputs()         inputs_dict["audio_codes"] = ids_tensor([1, self.batch_size, 1, self.num_c...

[View in documentation](test_modeling_encodec.py_docs.md)

### `audio_sample`

Occurrences: 2

Context: ... if n_channels == 1:             audio_samples = [audio_sample["array"] for audio_sample in librispeech_dummy[-2...

[View in documentation](test_modeling_encodec.py_docs.md)

### `audio_samples`

Occurrences: 4

Context: ..._channels         if n_channels == 1:             audio_samples = [audio_sample["array"] for audio_sample in libr...

[View in documentation](test_modeling_encodec.py_docs.md)

### `audio_scales`

Occurrences: 5

Context: ...       torch.int32         )         inputs_dict["audio_scales"] = [None]          return config, inputs_dict   ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `audio_values`

Occurrences: 9

Context: ...      self.parent.assertEqual(             result.audio_values.shape, (self.batch_size, self.num_channels, self....

[View in documentation](test_modeling_encodec.py_docs.md)

### `b_clean`

Occurrences: 3

Context: ...clean = set_nan_tensor_to_zero(a)                 b_clean = set_nan_tensor_to_zero(b)                 asser...

[View in documentation](test_modeling_encodec.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ..._init__(         self,         parent,         # `batch_size` needs to be an even number if the model has some...

[View in documentation](test_modeling_encodec.py_docs.md)

### `cast_column`

Occurrences: 2

Context: ...n")         librispeech_dummy = librispeech_dummy.cast_column("audio", Audio(sampling_rate=processor.sampling_r...

[View in documentation](test_modeling_encodec.py_docs.md)

### `check_determinism`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def check_determinism(first, second):             # outputs are not ten...

[View in documentation](test_modeling_encodec.py_docs.md)

### `check_equivalence`

Occurrences: 2

Context: ...rror(f"Mismatch between {a} vs {b}")          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_encodec.py_docs.md)

### `chunk_in_sec`

Occurrences: 1

Context: ...    audio_channels=self.num_channels,             chunk_in_sec=None,             hidden_size=self.hidden_size,  ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `chunk_length_s`

Occurrences: 2

Context: ...copy.deepcopy(original_config)             config.chunk_length_s = None             config.overlap = None         ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `codebook_size`

Occurrences: 6

Context: ...ratios=[8, 4],         num_lstm_layers=1,         codebook_size=64,     ):         self.parent = parent         s...

[View in documentation](test_modeling_encodec.py_docs.md)

### `codec_error`

Occurrences: 4

Context: ...pare codec error with expected values             codec_error = compute_rmse(decoded_frames["audio_values"], in...

[View in documentation](test_modeling_encodec.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...self, config_class=EncodecConfig, hidden_size=37, common_properties=[], has_text_modality=False         )      def te...

[View in documentation](test_modeling_encodec.py_docs.md)

### `compute_rmse`

Occurrences: 3

Context: ..._arr = arr / norm     return normalized_arr   def compute_rmse(arr1, arr2):     arr1_np = arr1.cpu().numpy().squ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...ests()      def test_model_forward(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=EncodecConfig, hidden_size=37, common_properties=...

[View in documentation](test_modeling_encodec.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...el_tester = EncodecModelTester(self)         self.config_tester = ConfigTester(             self, config_class=En...

[View in documentation](test_modeling_encodec.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_encodec.py_docs.md)

### `create_and_check_model_forward`

Occurrences: 4

Context: ...ebook_size=self.codebook_size,         )      def create_and_check_model_forward(self, config, inputs_dict):         model = Encod...

[View in documentation](test_modeling_encodec.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...mport os import unittest  import numpy as np from datasets import Audio, load_dataset from parameterized imp...

[View in documentation](test_modeling_encodec.py_docs.md)

### `decoded_frames`

Occurrences: 8

Context: ... decoder outputs with expected values             decoded_frames = model.decode(                 encoded_frames["a...

[View in documentation](test_modeling_encodec.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...oder_input_ids=None,     attention_mask=None,     decoder_attention_mask=None, ):     if input_ids is not None:         en...

[View in documentation](test_modeling_encodec.py_docs.md)

### `decoder_dict`

Occurrences: 2

Context: ...ncoder_dict = {"input_values": input_values}      decoder_dict = {"decoder_input_ids": decoder_input_ids} if dec...

[View in documentation](test_modeling_encodec.py_docs.md)

### `decoder_input_ids`

Occurrences: 4

Context: ...g,     input_ids=None,     input_values=None,     decoder_input_ids=None,     attention_mask=None,     decoder_attent...

[View in documentation](test_modeling_encodec.py_docs.md)

### `dict_inputs`

Occurrences: 4

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_encodec.py_docs.md)

### `dict_output`

Occurrences: 4

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_encodec.py_docs.md)

### `encoded_frames`

Occurrences: 12

Context: ... encoder outputs with expected values             encoded_frames = model.encode(inputs["input_values"], inputs["pa...

[View in documentation](test_modeling_encodec.py_docs.md)

### `encoder_dict`

Occurrences: 3

Context: ...sk=None, ):     if input_ids is not None:         encoder_dict = {"input_ids": input_ids}     else:         enco...

[View in documentation](test_modeling_encodec.py_docs.md)

### `expected_arg_names`

Occurrences: 3

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["input_values", "padding_mask", "bandwidth"]  ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...True          processor = EncodecFeatureExtractor(feature_size=config.audio_channels, sampling_rate=config.sampl...

[View in documentation](test_modeling_encodec.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_encodec.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ...but list (since each sequence don't have the same frame_length)             out_1 = first.cpu().numpy()         ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...        # load model         model = EncodecModel.from_pretrained(model_id).to(torch_device)         processor = Au...

[View in documentation](test_modeling_encodec.py_docs.md)

### `full_enc`

Occurrences: 2

Context: ... forward and enc-dec give same result             full_enc = model(inputs["input_values"], inputs["padding_m...

[View in documentation](test_modeling_encodec.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...ermediate_size], scale=1.0)         config = self.get_config()         inputs_dict = {"input_values": input_va...

[View in documentation](test_modeling_encodec.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...odecConfig, hidden_size=37, common_properties=[], has_text_modality=False         )      def test_config(self):      ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...ning=False,         intermediate_size=40,         hidden_size=32,         num_filters=8,         num_residual_l...

[View in documentation](test_modeling_encodec.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...nsformers based, thus it does not have the usual `hidden_states` logic"     )     def test_hidden_states_output(s...

[View in documentation](test_modeling_encodec.py_docs.md)

### `hidden_states_no_chunk`

Occurrences: 2

Context: ...uts["input_values"].repeat(1, 1, 10)              hidden_states_no_chunk = model(**inputs)[1]              torch.manual_se...

[View in documentation](test_modeling_encodec.py_docs.md)

### `hidden_states_with_chunk`

Occurrences: 2

Context: ...rch_device)             model.eval()              hidden_states_with_chunk = model(**inputs)[1]             torch.testing.as...

[View in documentation](test_modeling_encodec.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_encodec.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...cModel   def prepare_inputs_dict(     config,     input_ids=None,     input_values=None,     decoder_input_id...

[View in documentation](test_modeling_encodec.py_docs.md)

### `input_values`

Occurrences: 19

Context: ..._inputs_dict(     config,     input_ids=None,     input_values=None,     decoder_input_ids=None,     attention_m...

[View in documentation](test_modeling_encodec.py_docs.md)

### `input_values_dec`

Occurrences: 2

Context: ... forward and enc-dec give same result             input_values_dec = model(inputs["input_values"], inputs["padding_m...

[View in documentation](test_modeling_encodec.py_docs.md)

### `inputs_dict`

Occurrences: 32

Context: ...e=1.0)         config = self.get_config()         inputs_dict = {"input_values": input_values}         return c...

[View in documentation](test_modeling_encodec.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...is not transformers based, thus it does not have `inputs_embeds` logics")     def test_inputs_embeds(self):      ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...the PyTorch Encodec model."""  import copy import inspect import os import unittest  import numpy as np fro...

[View in documentation](test_modeling_encodec.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ...um_channels=2,         is_training=False,         intermediate_size=40,         hidden_size=32,         num_filters=8...

[View in documentation](test_modeling_encodec.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...ncodecModel,) if is_torch_available() else ()     is_encoder_decoder = True      test_resize_embeddings = False     pi...

[View in documentation](test_modeling_encodec.py_docs.md)

### `is_tensor`

Occurrences: 2

Context: ...nested_tensors_close(x, y)             elif torch.is_tensor(a) and torch.is_tensor(b):                 a_clea...

[View in documentation](test_modeling_encodec.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...nfig from transformers.testing_utils import (     is_torch_available,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_encodec.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...   batch_size=12,         num_channels=2,         is_training=False,         intermediate_size=40,         hidd...

[View in documentation](test_modeling_encodec.py_docs.md)

### `last_frame_pad_length`

Occurrences: 4

Context: ...          inputs["padding_mask"],                 last_frame_pad_length=encoded_frames["last_frame_pad_length"],         ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 2

Context: ...ispeech_dummy = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         librispeec...

[View in documentation](test_modeling_encodec.py_docs.md)

### `librispeech_dummy`

Occurrences: 9

Context: ...retrained(model_id)          # load audio         librispeech_dummy = load_dataset("hf-internal-testing/librispeech_a...

[View in documentation](test_modeling_encodec.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...t  import numpy as np from datasets import Audio, load_dataset from parameterized import parameterized  from tra...

[View in documentation](test_modeling_encodec.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...lass in self.all_model_classes:             torch.manual_seed(0)             config = copy.deepcopy(original_co...

[View in documentation](test_modeling_encodec.py_docs.md)

### `max_diff`

Occurrences: 2

Context: ...      out_2 = out_2[~np.isnan(out_2)]             max_diff = np.amax(np.abs(out_1 - out_2))             self...

[View in documentation](test_modeling_encodec.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...()     arr2_np = arr2.cpu().numpy().squeeze()     max_length = min(arr1.shape[-1], arr2.shape[-1])     arr1_np...

[View in documentation](test_modeling_encodec.py_docs.md)

### `model_class`

Occurrences: 17

Context: ...f prepare_config_and_inputs_for_model_class(self, model_class):         config, inputs_dict = self.prepare_conf...

[View in documentation](test_modeling_encodec.py_docs.md)

### `model_id`

Occurrences: 27

Context: ..._encodec_batch-py  """  # fmt: off # first key is model_id from hub, second key is bandwidth # -- test_integ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `model_tester`

Occurrences: 11

Context: ...rn inputs_dict      def setUp(self):         self.model_tester = EncodecModelTester(self)         self.config_te...

[View in documentation](test_modeling_encodec.py_docs.md)

### `n_channels`

Occurrences: 3

Context: ...o(sampling_rate=processor.sampling_rate))         n_channels = model.config.audio_channels         if n_channe...

[View in documentation](test_modeling_encodec.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...)             model.eval()             with torch.no_grad():                 first = model(**self._prepare_...

[View in documentation](test_modeling_encodec.py_docs.md)

### `norm_type`

Occurrences: 1

Context: ...and_inputs_for_common()         # original_config.norm_type = "time_group_norm"         for model_class in se...

[View in documentation](test_modeling_encodec.py_docs.md)

### `normalize`

Occurrences: 4

Context: ...        config = self.get_config()         config.normalize = True          processor = EncodecFeatureExtract...

[View in documentation](test_modeling_encodec.py_docs.md)

### `normalized_arr`

Occurrences: 2

Context: ...ormalize(arr):     norm = np.linalg.norm(arr)     normalized_arr = arr / norm     return normalized_arr   def comp...

[View in documentation](test_modeling_encodec.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...th batch dim != 0.         batch_size=12,         num_channels=2,         is_training=False,         intermediat...

[View in documentation](test_modeling_encodec.py_docs.md)

### `num_filters`

Occurrences: 5

Context: ...rmediate_size=40,         hidden_size=32,         num_filters=8,         num_residual_layers=1,         upsampl...

[View in documentation](test_modeling_encodec.py_docs.md)

### `num_lstm_layers`

Occurrences: 5

Context: ...yers=1,         upsampling_ratios=[8, 4],         num_lstm_layers=1,         codebook_size=64,     ):         self....

[View in documentation](test_modeling_encodec.py_docs.md)

### `num_residual_layers`

Occurrences: 5

Context: ...   hidden_size=32,         num_filters=8,         num_residual_layers=1,         upsampling_ratios=[8, 4],         num_...

[View in documentation](test_modeling_encodec.py_docs.md)

### `numpy`

Occurrences: 5

Context: ... import inspect import os import unittest  import numpy as np from datasets import Audio, load_dataset fr...

[View in documentation](test_modeling_encodec.py_docs.md)

### `odict_values`

Occurrences: 1

Context: ...   # cast dict_output.values() to list as it is a odict_values object             assert_nested_tensors_close(tu...

[View in documentation](test_modeling_encodec.py_docs.md)

### `original_config`

Occurrences: 3

Context: ...   def test_feed_forward_chunking(self):         (original_config, inputs_dict) = self.model_tester.prepare_config_...

[View in documentation](test_modeling_encodec.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...l_class, return_labels=return_labels)         if "output_attentions" in inputs_dict:             inputs_dict.pop("out...

[View in documentation](test_modeling_encodec.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ... inputs_dict.pop("output_attentions")         if "output_hidden_states" in inputs_dict:             inputs_dict.pop("out...

[View in documentation](test_modeling_encodec.py_docs.md)

### `padding_mask`

Occurrences: 7

Context: ...           expected_arg_names = ["input_values", "padding_mask", "bandwidth"]             self.assertListEqual(a...

[View in documentation](test_modeling_encodec.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ... np from datasets import Audio, load_dataset from parameterized import parameterized  from transformers import Au...

[View in documentation](test_modeling_encodec.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...er = True      test_resize_embeddings = False     pipeline_model_mapping = {"feature-extraction": EncodecModel} if is_torc...

[View in documentation](test_modeling_encodec.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...      self.codebook_size = codebook_size      def prepare_config_and_inputs(self):         input_values = floats_tensor([self...

[View in documentation](test_modeling_encodec.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...lues}         return config, inputs_dict      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_encodec.py_docs.md)

### `prepare_config_and_inputs_for_model_class`

Occurrences: 1

Context: ...uts()         return config, inputs_dict      def prepare_config_and_inputs_for_model_class(self, model_class):         config, inputs_dict =...

[View in documentation](test_modeling_encodec.py_docs.md)

### `prepare_config_and_inputs_for_normalization`

Occurrences: 2

Context: ...one]          return config, inputs_dict      def prepare_config_and_inputs_for_normalization(self):         input_values = floats_tensor([self...

[View in documentation](test_modeling_encodec.py_docs.md)

### `prepare_inputs_dict`

Occurrences: 1

Context: ...mport EncodecFeatureExtractor, EncodecModel   def prepare_inputs_dict(     config,     input_ids=None,     input_values...

[View in documentation](test_modeling_encodec.py_docs.md)

### `raw_audio`

Occurrences: 2

Context: ...channels)         inputs = processor(             raw_audio=audio_array,             sampling_rate=processor....

[View in documentation](test_modeling_encodec.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...esting_utils import (     is_torch_available,     require_torch,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_encodec.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...             tuple_output = model(**tuple_inputs, return_dict=False, **additional_kwargs)                 dict_...

[View in documentation](test_modeling_encodec.py_docs.md)

### `return_labels`

Occurrences: 3

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         # model does not have attention a...

[View in documentation](test_modeling_encodec.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...sampling_rate=config.sampling_rate, padding=True, return_tensors="pt"         ).to(torch_device)          return c...

[View in documentation](test_modeling_encodec.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model_forward(self):         conf...

[View in documentation](test_modeling_encodec.py_docs.md)

### `sampling_rate`

Occurrences: 14

Context: ...tureExtractor(feature_size=config.audio_channels, sampling_rate=config.sampling_rate)         input_values = inpu...

[View in documentation](test_modeling_encodec.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...dden_states")         return inputs_dict      def setUp(self):         self.model_tester = EncodecModelTe...

[View in documentation](test_modeling_encodec.py_docs.md)

### `set_nan_tensor_to_zero`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def set_nan_tensor_to_zero(t):             t[t != t] = 0             return ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...t have the usual `attention` logic"     )     def test_attention_outputs(self):         pass      def test_feed_forward_ch...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_batch`

Occurrences: 3

Context: ...49e729881130d1f5a42229d31f#file-test_encodec-py - test_batch: https://gist.github.com/ebezzam/2a34e249e7298811...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...es=[], has_text_modality=False         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_determinism`

Occurrences: 1

Context: ...hidden_states_output(self):         pass      def test_determinism(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_encodec`

Occurrences: 1

Context: ...com/ebezzam/2a34e249e729881130d1f5a42229d31f#file-test_encodec-py - test_batch: https://gist.github.com/ebezzam/...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_encodec_batch`

Occurrences: 1

Context: ...com/ebezzam/2a34e249e729881130d1f5a42229d31f#file-test_encodec_batch-py  """  # fmt: off # first key is model_id from ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...st_attention_outputs(self):         pass      def test_feed_forward_chunking(self):         (original_config, inputs_dict) = s...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ..._check_model_forward(*config_and_inputs)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...ve the usual `hidden_states` logic"     )     def test_hidden_states_output(self):         pass      def test_determinism(sel...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_identity_shortcut`

Occurrences: 1

Context: ...alence(model, tuple_inputs, dict_inputs)      def test_identity_shortcut(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...it does not have `inputs_embeds` logics")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_integration`

Occurrences: 3

Context: ....  Code for expected output can be found below: - test_integration: https://gist.github.com/ebezzam/2a34e249e7298811...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_model_forward`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_model_forward_with_normalization`

Occurrences: 1

Context: ...check_model_forward(config, inputs_dict)      def test_model_forward_with_normalization(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...it does not have `inputs_embeds` logics")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...        check_determinism(first, second)      def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...able() else ()     is_encoder_decoder = True      test_resize_embeddings = False     pipeline_model_mapping = {"feature-ex...

[View in documentation](test_modeling_encodec.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...t have the usual `attention` logic"     )     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rt AutoProcessor, EncodecConfig from transformers.testing_utils import (     is_torch_available,     require_torc...

[View in documentation](test_modeling_encodec.py_docs.md)

### `time_group_norm`

Occurrences: 1

Context: ...r_common()         # original_config.norm_type = "time_group_norm"         for model_class in self.all_model_classe...

[View in documentation](test_modeling_encodec.py_docs.md)

### `torch`

Occurrences: 75

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import EncodecFeatureExtra...

[View in documentation](test_modeling_encodec.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...torch_available,     require_torch,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_encodec.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...set from parameterized import parameterized  from transformers import AutoProcessor, EncodecConfig from transfor...

[View in documentation](test_modeling_encodec.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...sformers import AutoProcessor, EncodecConfig from transformers.testing_utils import (     is_torch_available,     require_torc...

[View in documentation](test_modeling_encodec.py_docs.md)

### `tuple_inputs`

Occurrences: 4

Context: ...a} vs {b}")          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_encodec.py_docs.md)

### `tuple_output`

Occurrences: 3

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_encodec.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...."""  import copy import inspect import os import unittest  import numpy as np from datasets import Audio, l...

[View in documentation](test_modeling_encodec.py_docs.md)

### `upsampling_ratios`

Occurrences: 5

Context: ...filters=8,         num_residual_layers=1,         upsampling_ratios=[8, 4],         num_lstm_layers=1,         codebo...

[View in documentation](test_modeling_encodec.py_docs.md)

### `use_conv_shortcut`

Occurrences: 1

Context: ...tester.prepare_config_and_inputs()         config.use_conv_shortcut = False         self.model_tester.create_and_chec...

[View in documentation](test_modeling_encodec.py_docs.md)

