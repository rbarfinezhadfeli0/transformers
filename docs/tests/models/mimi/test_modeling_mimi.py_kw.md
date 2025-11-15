# Keywords: test_modeling_mimi.py

**File**: `tests/models/mimi/test_modeling_mimi.py`
**Keywords extracted**: 179

---

## Keyword Index

### `Audio`

Occurrences: 4

Context: ...rt numpy as np import pytest from datasets import Audio, load_dataset from pytest import mark  from trans...

[View in documentation](test_modeling_mimi.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 4

Context: ...from pytest import mark  from transformers import AutoFeatureExtractor, MimiConfig from transformers.testing_utils impor...

[View in documentation](test_modeling_mimi.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mimi.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_mimi.py_docs.md)

### `MimiConfig`

Occurrences: 3

Context: ...k  from transformers import AutoFeatureExtractor, MimiConfig from transformers.testing_utils import (     is_f...

[View in documentation](test_modeling_mimi.py_docs.md)

### `MimiIntegrationTest`

Occurrences: 1

Context: ...lized) ** 2).mean())   @slow @require_torch class MimiIntegrationTest(unittest.TestCase):     def test_integration_usin...

[View in documentation](test_modeling_mimi.py_docs.md)

### `MimiModel`

Occurrences: 13

Context: ...):     import torch      from transformers import MimiModel   # Copied from transformers.tests.encodec.test_m...

[View in documentation](test_modeling_mimi.py_docs.md)

### `MimiModelTest`

Occurrences: 4

Context: ...termediate_size)         )   @require_torch class MimiModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_mimi.py_docs.md)

### `MimiModelTester`

Occurrences: 2

Context: ...oder_dict, **decoder_dict}   @require_torch class MimiModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_mimi.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Mimi model."""  import inspect import tempfile im...

[View in documentation](test_modeling_mimi.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_mimi.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ch class MimiModelTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (MimiModel,) if is_torc...

[View in documentation](test_modeling_mimi.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...}   @require_torch class MimiModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_mimi.py_docs.md)

### `_prepare_for_class`

Occurrences: 6

Context: ...True      test_resize_embeddings = False      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_mimi.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...delTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (MimiModel,) if is_torch_available() else ()   ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_mimi.py_docs.md)

### `arr_enc_dec`

Occurrences: 2

Context: ...["input_values"][0].cpu().numpy()                 arr_enc_dec = input_values_enc_dec[0].cpu().numpy()          ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...coded_frames_list, dim=-1)          torch.testing.assert_close(streamed_audio_codes, audio_codes)      def test_...

[View in documentation](test_modeling_mimi.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...nput_values=None,     decoder_input_ids=None,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...                tmpdirname, dtype=torch.bfloat16, attn_implementation="flash_attention_2"                 )            ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `audio_channels`

Occurrences: 1

Context: ...fig(self):         return MimiConfig(             audio_channels=self.num_channels,             chunk_in_sec=None,...

[View in documentation](test_modeling_mimi.py_docs.md)

### `audio_code_sums`

Occurrences: 4

Context: ...antizers=int(num_codebooks))                      audio_code_sums = encoder_outputs[0].sum().item()                ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `audio_codes`

Occurrences: 11

Context: ....prepare_config_and_inputs()         inputs_dict["audio_codes"] = ids_tensor([self.batch_size, 1, self.num_chan...

[View in documentation](test_modeling_mimi.py_docs.md)

### `audio_output_concat_context`

Occurrences: 2

Context: ...xt = model.decode(audio_codes)[0]                 audio_output_concat_context = torch.cat(                     [decoder_outputs...

[View in documentation](test_modeling_mimi.py_docs.md)

### `audio_output_entire_context`

Occurrences: 2

Context: ...st_key_values,                 )                  audio_output_entire_context = model.decode(audio_codes)[0]                 au...

[View in documentation](test_modeling_mimi.py_docs.md)

### `audio_sample`

Occurrences: 6

Context: ...o(sampling_rate=processor.sampling_rate))         audio_sample = librispeech_dummy[-1]["audio"]["array"]        ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `audio_values`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.audio_values.shape, (self.batch_size, self.num_channels, self....

[View in documentation](test_modeling_mimi.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=5,         num_channels=1,         is_training=Fa...

[View in documentation](test_modeling_mimi.py_docs.md)

### `cast_column`

Occurrences: 3

Context: ...d)          librispeech_dummy = librispeech_dummy.cast_column("audio", Audio(sampling_rate=processor.sampling_r...

[View in documentation](test_modeling_mimi.py_docs.md)

### `check_determinism`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def check_determinism(first, second):             # outputs are not ten...

[View in documentation](test_modeling_mimi.py_docs.md)

### `check_equivalence`

Occurrences: 2

Context: ...  t[t != t] = 0             return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_mimi.py_docs.md)

### `chunk_in_sec`

Occurrences: 1

Context: ...    audio_channels=self.num_channels,             chunk_in_sec=None,             hidden_size=self.hidden_size,  ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `codebook_dim`

Occurrences: 5

Context: ... vector_quantization_hidden_dimension=64,         codebook_dim=64,         upsample_groups=32,         num_hidde...

[View in documentation](test_modeling_mimi.py_docs.md)

### `codebook_size`

Occurrences: 6

Context: ...yers=1,         upsampling_ratios=[8, 4],         codebook_size=64,         vector_quantization_hidden_dimension=...

[View in documentation](test_modeling_mimi.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...   self, config_class=MimiConfig, hidden_size=37, common_properties=[], has_text_modality=False         )      def te...

[View in documentation](test_modeling_mimi.py_docs.md)

### `compute_rmse`

Occurrences: 4

Context: ... transformers.tests.encodec.test_modeling_encodec.compute_rmse def compute_rmse(arr1, arr2):     arr1_normalized...

[View in documentation](test_modeling_mimi.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...ests()      def test_model_forward(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=MimiConfig, hidden_size=37, common_properties=[],...

[View in documentation](test_modeling_mimi.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = MimiModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Mi...

[View in documentation](test_modeling_mimi.py_docs.md)

### `create_and_check_model_forward`

Occurrences: 3

Context: ...     use_cache=self.use_cache,         )      def create_and_check_model_forward(self, config, inputs_dict):         model = MimiM...

[View in documentation](test_modeling_mimi.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...t unittest  import numpy as np import pytest from datasets import Audio, load_dataset from pytest import mar...

[View in documentation](test_modeling_mimi.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...oder_input_ids=None,     attention_mask=None,     decoder_attention_mask=None, ):     if input_ids is not None:         en...

[View in documentation](test_modeling_mimi.py_docs.md)

### `decoder_dict`

Occurrences: 2

Context: ...ncoder_dict = {"input_values": input_values}      decoder_dict = {"decoder_input_ids": decoder_input_ids} if dec...

[View in documentation](test_modeling_mimi.py_docs.md)

### `decoder_input_ids`

Occurrences: 4

Context: ...g,     input_ids=None,     input_values=None,     decoder_input_ids=None,     attention_mask=None,     decoder_attent...

[View in documentation](test_modeling_mimi.py_docs.md)

### `decoder_outputs_first_part`

Occurrences: 3

Context: ...audio_codes = encoder_outputs[0]                  decoder_outputs_first_part = model.decode(audio_codes[:, :, : audio_codes.sh...

[View in documentation](test_modeling_mimi.py_docs.md)

### `decoder_outputs_second_part`

Occurrences: 2

Context: ... :, : audio_codes.shape[2] // 2])                 decoder_outputs_second_part = model.decode(                     audio_codes[:...

[View in documentation](test_modeling_mimi.py_docs.md)

### `decoder_past_key_values`

Occurrences: 2

Context: ...audio_codes.shape[2] // 2 :],                     decoder_past_key_values=decoder_outputs_first_part.decoder_past_key_value...

[View in documentation](test_modeling_mimi.py_docs.md)

### `dict_inputs`

Occurrences: 4

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_mimi.py_docs.md)

### `dict_output`

Occurrences: 3

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_mimi.py_docs.md)

### `dict_value`

Occurrences: 5

Context: ..._output, dict))                  for tuple_value, dict_value in zip(tuple_output, dict_output.values()):      ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `dummy_input`

Occurrences: 6

Context: ...          model.to(torch_device)                  dummy_input = inputs_dict[model.main_input_name][:1]         ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `encoded_frames_list`

Occurrences: 3

Context: ...alues = None         padding_cache = None         encoded_frames_list = []          for start in range(0, inputs["input...

[View in documentation](test_modeling_mimi.py_docs.md)

### `encoder_dict`

Occurrences: 3

Context: ...sk=None, ):     if input_ids is not None:         encoder_dict = {"input_ids": input_ids}     else:         enco...

[View in documentation](test_modeling_mimi.py_docs.md)

### `encoder_outputs`

Occurrences: 9

Context: ... for best possible reconstruction                 encoder_outputs = model.encode(inputs["input_values"], num_quanti...

[View in documentation](test_modeling_mimi.py_docs.md)

### `encoder_past_key_values`

Occurrences: 5

Context: ...codes          # streaming chunk by chunk         encoder_past_key_values = None         padding_cache = None         encod...

[View in documentation](test_modeling_mimi.py_docs.md)

### `expected_arg_names`

Occurrences: 3

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["input_values", "padding_mask", "num_quantizer...

[View in documentation](test_modeling_mimi.py_docs.md)

### `expected_codesums`

Occurrences: 2

Context: ...            "32": 0.0012330565,         }         expected_codesums = {             "8": 426176,             "32": 17...

[View in documentation](test_modeling_mimi.py_docs.md)

### `expected_rmse`

Occurrences: 5

Context: ...est_integration_using_cache_decode(self):         expected_rmse = {             "8": 0.0018785292,             "3...

[View in documentation](test_modeling_mimi.py_docs.md)

### `expected_rmses`

Occurrences: 2

Context: ...o_codes)      def test_integration(self):         expected_rmses = {             "8": 0.0018785292,             "3...

[View in documentation](test_modeling_mimi.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...quire_flash_attn     @require_torch_gpu     @mark.flash_attn_test     @slow     @is_flaky()     def test_flash_attn...

[View in documentation](test_modeling_mimi.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_mimi.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ...but list (since each sequence don't have the same frame_length)             out_1 = first.cpu().numpy()         ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `frame_size`

Occurrences: 4

Context: ...return_tensors="pt",         ).to("cpu")          frame_size = model.config.frame_size         audio_codes = m...

[View in documentation](test_modeling_mimi.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...mpdirname)                 model_fa = model_class.from_pretrained(                     tmpdirname, dtype=torch.bflo...

[View in documentation](test_modeling_mimi.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...       scale=1.0,         )         config = self.get_config()         inputs_dict = {"input_values": input_va...

[View in documentation](test_modeling_mimi.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...MimiConfig, hidden_size=37, common_properties=[], has_text_modality=False         )      def test_config(self):      ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...ning=False,         intermediate_size=40,         hidden_size=32,         num_filters=8,         num_residual_l...

[View in documentation](test_modeling_mimi.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...ip(reason="The MimiModel does not have the usual `hidden_states` logic")     def test_hidden_states_output(self):...

[View in documentation](test_modeling_mimi.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...uts_dict def prepare_inputs_dict(     config,     input_ids=None,     input_values=None,     decoder_input_id...

[View in documentation](test_modeling_mimi.py_docs.md)

### `input_values`

Occurrences: 18

Context: ..._inputs_dict(     config,     input_ids=None,     input_values=None,     decoder_input_ids=None,     attention_m...

[View in documentation](test_modeling_mimi.py_docs.md)

### `input_values_chunk`

Occurrences: 2

Context: ...nput_values"].shape[-1], frame_size):             input_values_chunk = inputs["input_values"][:, :, start : start + fr...

[View in documentation](test_modeling_mimi.py_docs.md)

### `input_values_dec`

Occurrences: 2

Context: ..._sums)                     )                      input_values_dec = model.decode(encoder_outputs[0], padding_mask=i...

[View in documentation](test_modeling_mimi.py_docs.md)

### `input_values_enc_dec`

Occurrences: 4

Context: ...sk=inputs["padding_mask"])[0]                     input_values_enc_dec = model(                         inputs["input_va...

[View in documentation](test_modeling_mimi.py_docs.md)

### `input_values_length`

Occurrences: 6

Context: ...se_cache      def prepare_config_and_inputs(self, input_values_length=None):         input_values = floats_tensor(     ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `inputs_dict`

Occurrences: 27

Context: ...     )         config = self.get_config()         inputs_dict = {"input_values": input_values}         return c...

[View in documentation](test_modeling_mimi.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...nittest.skip(reason="The MimiModel does not have `inputs_embeds` logics")     def test_inputs_embeds(self):      ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ting suite for the PyTorch Mimi model."""  import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...um_channels=1,         is_training=False,         intermediate_size=40,         hidden_size=32,         num_filters=8...

[View in documentation](test_modeling_mimi.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ... (MimiModel,) if is_torch_available() else ()     is_encoder_decoder = True      test_resize_embeddings = False      d...

[View in documentation](test_modeling_mimi.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...nfig from transformers.testing_utils import (     is_flaky,     is_torch_available,     require_flash_attn, ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...sformers.testing_utils import (     is_flaky,     is_torch_available,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_mimi.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    batch_size=5,         num_channels=1,         is_training=False,         intermediate_size=40,         hidd...

[View in documentation](test_modeling_mimi.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 3

Context: ...ispeech_dummy = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")          model_id ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `librispeech_dummy`

Occurrences: 12

Context: ...           "32": 0.0012330565,         }          librispeech_dummy = load_dataset("hf-internal-testing/librispeech_a...

[View in documentation](test_modeling_mimi.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...y as np import pytest from datasets import Audio, load_dataset from pytest import mark  from transformers import...

[View in documentation](test_modeling_mimi.py_docs.md)

### `logits_fa`

Occurrences: 2

Context: ...              logits = outputs[1]                 logits_fa = outputs_fa[1]                  assert torch.all...

[View in documentation](test_modeling_mimi.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...                  dummy_input = inputs_dict[model.main_input_name][:1]                 if dummy_input.dtype in [tor...

[View in documentation](test_modeling_mimi.py_docs.md)

### `mark`

Occurrences: 3

Context: ...ets import Audio, load_dataset from pytest import mark  from transformers import AutoFeatureExtractor, M...

[View in documentation](test_modeling_mimi.py_docs.md)

### `max_diff`

Occurrences: 2

Context: ...      out_2 = out_2[~np.isnan(out_2)]             max_diff = np.amax(np.abs(out_1 - out_2))             self...

[View in documentation](test_modeling_mimi.py_docs.md)

### `model_class`

Occurrences: 17

Context: ...f prepare_config_and_inputs_for_model_class(self, model_class):         config, inputs_dict = self.prepare_conf...

[View in documentation](test_modeling_mimi.py_docs.md)

### `model_fa`

Occurrences: 3

Context: ...model.save_pretrained(tmpdirname)                 model_fa = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `model_id`

Occurrences: 9

Context: ...asr_dummy", "clean", split="validation")          model_id = "kyutai/mimi"          model = MimiModel.from_p...

[View in documentation](test_modeling_mimi.py_docs.md)

### `model_tester`

Occurrences: 9

Context: ...rn inputs_dict      def setUp(self):         self.model_tester = MimiModelTester(self)         self.config_teste...

[View in documentation](test_modeling_mimi.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...)             model.eval()             with torch.no_grad():                 first = model(**self._prepare_...

[View in documentation](test_modeling_mimi.py_docs.md)

### `normalize`

Occurrences: 4

Context: ... transformers.tests.encodec.test_modeling_encodec.normalize def normalize(arr):     norm = np.linalg.norm(arr...

[View in documentation](test_modeling_mimi.py_docs.md)

### `normalized_arr`

Occurrences: 2

Context: ...ormalize(arr):     norm = np.linalg.norm(arr)     normalized_arr = arr / norm     return normalized_arr   # Copied...

[View in documentation](test_modeling_mimi.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...e_groups=32,         num_hidden_layers=2,         num_attention_heads=2,         num_key_value_heads=2,         sliding...

[View in documentation](test_modeling_mimi.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...lf,         parent,         batch_size=5,         num_channels=1,         is_training=False,         intermediat...

[View in documentation](test_modeling_mimi.py_docs.md)

### `num_codebooks`

Occurrences: 6

Context: ...ors="pt",         ).to(torch_device)          for num_codebooks, expected_rmse in expected_rmse.items():         ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `num_filters`

Occurrences: 5

Context: ...rmediate_size=40,         hidden_size=32,         num_filters=8,         num_residual_layers=1,         upsampl...

[View in documentation](test_modeling_mimi.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...ebook_dim=64,         upsample_groups=32,         num_hidden_layers=2,         num_attention_heads=2,         num_key...

[View in documentation](test_modeling_mimi.py_docs.md)

### `num_key_value_heads`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         num_key_value_heads=2,         sliding_window=4,         use_cache=Fa...

[View in documentation](test_modeling_mimi.py_docs.md)

### `num_quantizers`

Occurrences: 4

Context: ...ted_arg_names = ["input_values", "padding_mask", "num_quantizers"]             self.assertListEqual(arg_names[: le...

[View in documentation](test_modeling_mimi.py_docs.md)

### `num_residual_layers`

Occurrences: 5

Context: ...   hidden_size=32,         num_filters=8,         num_residual_layers=1,         upsampling_ratios=[8, 4],         code...

[View in documentation](test_modeling_mimi.py_docs.md)

### `numpy`

Occurrences: 7

Context: ...t inspect import tempfile import unittest  import numpy as np import pytest from datasets import Audio, l...

[View in documentation](test_modeling_mimi.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...l_class, return_labels=return_labels)         if "output_attentions" in inputs_dict:             inputs_dict.pop("out...

[View in documentation](test_modeling_mimi.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ... inputs_dict.pop("output_attentions")         if "output_hidden_states" in inputs_dict:             inputs_dict.pop("out...

[View in documentation](test_modeling_mimi.py_docs.md)

### `outputs_fa`

Occurrences: 2

Context: ...     outputs = model(dummy_input)                 outputs_fa = model_fa(dummy_input)                  logits =...

[View in documentation](test_modeling_mimi.py_docs.md)

### `padding_cache`

Occurrences: 5

Context: ...nk         encoder_past_key_values = None         padding_cache = None         encoded_frames_list = []          ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...           expected_arg_names = ["input_values", "padding_mask", "num_quantizers"]             self.assertListEq...

[View in documentation](test_modeling_mimi.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...indow         self.use_cache = use_cache      def prepare_config_and_inputs(self, input_values_length=None):         input_va...

[View in documentation](test_modeling_mimi.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...lues}         return config, inputs_dict      def prepare_config_and_inputs_for_common(self, input_values_length=None):         config, ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `prepare_config_and_inputs_for_model_class`

Occurrences: 1

Context: ...ngth)         return config, inputs_dict      def prepare_config_and_inputs_for_model_class(self, model_class):         config, inputs_dict =...

[View in documentation](test_modeling_mimi.py_docs.md)

### `prepare_inputs_dict`

Occurrences: 2

Context: ... transformers.tests.encodec.test_modeling_encodec.prepare_inputs_dict def prepare_inputs_dict(     config,     input_id...

[View in documentation](test_modeling_mimi.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...mpfile import unittest  import numpy as np import pytest from datasets import Audio, load_dataset from pyt...

[View in documentation](test_modeling_mimi.py_docs.md)

### `raw_audio`

Occurrences: 3

Context: ..."array"]          inputs = processor(             raw_audio=audio_sample,             sampling_rate=processor...

[View in documentation](test_modeling_mimi.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...mport (     is_flaky,     is_torch_available,     require_flash_attn,     require_torch,     require_torch_gpu,     sl...

[View in documentation](test_modeling_mimi.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...  is_torch_available,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_mimi.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...e,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_mimi.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...             tuple_output = model(**tuple_inputs, return_dict=False, **additional_kwargs)                 dict_...

[View in documentation](test_modeling_mimi.py_docs.md)

### `return_labels`

Occurrences: 3

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         # model does support returning hi...

[View in documentation](test_modeling_mimi.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...ampling_rate=processor.sampling_rate,             return_tensors="pt",         ).to(torch_device)          for num...

[View in documentation](test_modeling_mimi.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model_forward(self):         conf...

[View in documentation](test_modeling_mimi.py_docs.md)

### `sampling_rate`

Occurrences: 12

Context: ...my = librispeech_dummy.cast_column("audio", Audio(sampling_rate=processor.sampling_rate))         audio_sample = ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_fa = model_clas...

[View in documentation](test_modeling_mimi.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...dden_states")         return inputs_dict      def setUp(self):         self.model_tester = MimiModelTeste...

[View in documentation](test_modeling_mimi.py_docs.md)

### `set_nan_tensor_to_zero`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def set_nan_tensor_to_zero(t):             t[t != t] = 0             return ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ...n_heads=2,         num_key_value_heads=2,         sliding_window=4,         use_cache=False,     ):         self.p...

[View in documentation](test_modeling_mimi.py_docs.md)

### `streamed_audio_codes`

Occurrences: 2

Context: ...list.append(encoder_outputs.audio_codes)          streamed_audio_codes = torch.cat(encoded_frames_list, dim=-1)         ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...the PyTorch Mimi model."""  import inspect import tempfile import unittest  import numpy as np import pytest...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...es not have the usual `attention` logic")     def test_attention_outputs(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...es=[], has_text_modality=False         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...torch_gpu,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_determinism`

Occurrences: 2

Context: ...tests.encodec.test_modeling_encodec.MimiModelTest.test_determinism     def test_determinism(self):         config, i...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_flash_attn_2_inference_equivalence`

Occurrences: 1

Context: ...flash_attn_test     @slow     @is_flaky()     def test_flash_attn_2_inference_equivalence(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...imiModel does not support right padding")     def test_flash_attn_2_inference_equivalence_right_padding(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ..._check_model_forward(*config_and_inputs)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...ot have the usual `hidden_states` logic")     def test_hidden_states_output(self):         pass      # Copied from transforme...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_identity_shortcut`

Occurrences: 2

Context: ...tests.encodec.test_modeling_encodec.MimiModelTest.test_identity_shortcut     def test_identity_shortcut(self):         con...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...el does not have `inputs_embeds` logics")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_integration`

Occurrences: 1

Context: ...close(streamed_audio_codes, audio_codes)      def test_integration(self):         expected_rmses = {             "8"...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_integration_encode_with_padding_cache`

Occurrences: 1

Context: ...            self.assertTrue(rmse < 1e-3)      def test_integration_encode_with_padding_cache(self):         """         We test here the possi...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_integration_using_cache_decode`

Occurrences: 1

Context: ...s MimiIntegrationTest(unittest.TestCase):     def test_integration_using_cache_decode(self):         expected_rmse = {             "8":...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_model_forward`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...el does not have `inputs_embeds` logics")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 2

Context: ...tests.encodec.test_modeling_encodec.MimiModelTest.test_model_outputs_equivalence     def test_model_outputs_equivalence(self):    ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_modeling_encodec`

Occurrences: 6

Context: ...iModel   # Copied from transformers.tests.encodec.test_modeling_encodec.prepare_inputs_dict def prepare_inputs_dict(     ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...able() else ()     is_encoder_decoder = True      test_resize_embeddings = False      def _prepare_for_class(self, inputs_...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...es not have the usual `attention` logic")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_mimi.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...yet")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass   # Copied from transformers....

[View in documentation](test_modeling_mimi.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...utoFeatureExtractor, MimiConfig from transformers.testing_utils import (     is_flaky,     is_torch_available,   ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `torch`

Occurrences: 24

Context: ... ids_tensor   if is_torch_available():     import torch      from transformers import MimiModel   # Copie...

[View in documentation](test_modeling_mimi.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...ve support dynamic compile yet")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...quire_torch,     require_torch_gpu,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_mimi.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...Audio, load_dataset from pytest import mark  from transformers import AutoFeatureExtractor, MimiConfig from tran...

[View in documentation](test_modeling_mimi.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mers import AutoFeatureExtractor, MimiConfig from transformers.testing_utils import (     is_flaky,     is_torch_available,   ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `transformers.tests.encodec.test_modeling_encodec.MimiModelTest.test_determinism`

Occurrences: 1

Context: ...tes_output(self):         pass      # Copied from transformers.tests.encodec.test_modeling_encodec.MimiModelTest.test_determinism     def test_determinism(self):         config, i...

[View in documentation](test_modeling_mimi.py_docs.md)

### `transformers.tests.encodec.test_modeling_encodec.MimiModelTest.test_identity_shortcut`

Occurrences: 1

Context: ...el, tuple_inputs, dict_inputs)      # Copied from transformers.tests.encodec.test_modeling_encodec.MimiModelTest.test_identity_shortcut     def test_identity_shortcut(self):         con...

[View in documentation](test_modeling_mimi.py_docs.md)

### `transformers.tests.encodec.test_modeling_encodec.MimiModelTest.test_model_outputs_equivalence`

Occurrences: 1

Context: ...eck_determinism(first, second)      # Copied from transformers.tests.encodec.test_modeling_encodec.MimiModelTest.test_model_outputs_equivalence     def test_model_outputs_equivalence(self):    ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `transformers.tests.encodec.test_modeling_encodec.compute_rmse`

Occurrences: 1

Context: ... / norm     return normalized_arr   # Copied from transformers.tests.encodec.test_modeling_encodec.compute_rmse def compute_rmse(arr1, arr2):     arr1_normalized...

[View in documentation](test_modeling_mimi.py_docs.md)

### `transformers.tests.encodec.test_modeling_encodec.normalize`

Occurrences: 1

Context: ...mpile_dynamic(self):         pass   # Copied from transformers.tests.encodec.test_modeling_encodec.normalize def normalize(arr):     norm = np.linalg.norm(arr...

[View in documentation](test_modeling_mimi.py_docs.md)

### `transformers.tests.encodec.test_modeling_encodec.prepare_inputs_dict`

Occurrences: 1

Context: ...rom transformers import MimiModel   # Copied from transformers.tests.encodec.test_modeling_encodec.prepare_inputs_dict def prepare_inputs_dict(     config,     input_id...

[View in documentation](test_modeling_mimi.py_docs.md)

### `tuple_inputs`

Occurrences: 4

Context: ...   return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `tuple_output`

Occurrences: 3

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_mimi.py_docs.md)

### `tuple_value`

Occurrences: 5

Context: ...instance(dict_output, dict))                  for tuple_value, dict_value in zip(tuple_output, dict_output.valu...

[View in documentation](test_modeling_mimi.py_docs.md)

### `unittest`

Occurrences: 10

Context: ... model."""  import inspect import tempfile import unittest  import numpy as np import pytest from datasets i...

[View in documentation](test_modeling_mimi.py_docs.md)

### `upsample_groups`

Occurrences: 5

Context: ...en_dimension=64,         codebook_dim=64,         upsample_groups=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_mimi.py_docs.md)

### `upsampling_ratios`

Occurrences: 5

Context: ...filters=8,         num_residual_layers=1,         upsampling_ratios=[8, 4],         codebook_size=64,         vector_...

[View in documentation](test_modeling_mimi.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ..._value_heads=2,         sliding_window=4,         use_cache=False,     ):         self.parent = parent       ...

[View in documentation](test_modeling_mimi.py_docs.md)

### `use_conv_shortcut`

Occurrences: 1

Context: ...tester.prepare_config_and_inputs()         config.use_conv_shortcut = False         self.model_tester.create_and_chec...

[View in documentation](test_modeling_mimi.py_docs.md)

### `use_streaming`

Occurrences: 1

Context: ...y_values=encoder_past_key_values,                 use_streaming=True,             )             encoder_past_key_...

[View in documentation](test_modeling_mimi.py_docs.md)

### `vector_quantization_hidden_dimension`

Occurrences: 5

Context: ..._ratios=[8, 4],         codebook_size=64,         vector_quantization_hidden_dimension=64,         codebook_dim=64,         upsample_gro...

[View in documentation](test_modeling_mimi.py_docs.md)

