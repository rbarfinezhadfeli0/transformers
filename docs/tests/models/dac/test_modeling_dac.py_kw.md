# Keywords: test_modeling_dac.py

**File**: `tests/models/dac/test_modeling_dac.py`
**Keywords extracted**: 156

---

## Keyword Index

### `Audio`

Occurrences: 4

Context: ...unittest  import numpy as np from datasets import Audio, load_dataset from parameterized import parameter...

[View in documentation](test_modeling_dac.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...ed import parameterized  from transformers import AutoProcessor, DacConfig, DacModel from transformers.testing_ut...

[View in documentation](test_modeling_dac.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_dac.py_docs.md)

### `DacConfig`

Occurrences: 3

Context: ...eterized  from transformers import AutoProcessor, DacConfig, DacModel from transformers.testing_utils import ...

[View in documentation](test_modeling_dac.py_docs.md)

### `DacIntegrationTest`

Occurrences: 1

Context: ...2310622, } # fmt: on   @slow @require_torch class DacIntegrationTest(unittest.TestCase):     @parameterized.expand([(m...

[View in documentation](test_modeling_dac.py_docs.md)

### `DacModel`

Occurrences: 13

Context: ...rom transformers import AutoProcessor, DacConfig, DacModel from transformers.testing_utils import is_torch_a...

[View in documentation](test_modeling_dac.py_docs.md)

### `DacModelTest`

Occurrences: 1

Context: ..._encodec.EncodecModelTest with Encodec->Dac class DacModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_dac.py_docs.md)

### `DacModelTester`

Occurrences: 2

Context: ...ncodec.EncodecModelTester with Encodec->Dac class DacModelTester:     # Ignore copy     def __init__(         self...

[View in documentation](test_modeling_dac.py_docs.md)

### `EncodecModelTest`

Occurrences: 1

Context: ... transformers.tests.encodec.test_modeling_encodec.EncodecModelTest with Encodec->Dac class DacModelTest(ModelTesterM...

[View in documentation](test_modeling_dac.py_docs.md)

### `EncodecModelTester`

Occurrences: 1

Context: ... transformers.tests.encodec.test_modeling_encodec.EncodecModelTester with Encodec->Dac class DacModelTester:     # Ign...

[View in documentation](test_modeling_dac.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_dac.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_dac.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_dac.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch   @re...

[View in documentation](test_modeling_dac.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Dac model."""  import inspect import unittest  im...

[View in documentation](test_modeling_dac.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (DacModel,) if is_torch...

[View in documentation](test_modeling_dac.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...c class DacModelTester:     # Ignore copy     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_dac.py_docs.md)

### `_prepare_for_class`

Occurrences: 6

Context: ...acModel} if is_torch_available() else {}      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_dac.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_dac.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (DacModel,) if is_torch_available() else ()    ...

[View in documentation](test_modeling_dac.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_dac.py_docs.md)

### `assert_close`

Occurrences: 12

Context: ...inputs["input_values"])             torch.testing.assert_close(                 encoder_outputs[0].squeeze().ite...

[View in documentation](test_modeling_dac.py_docs.md)

### `audio_sample`

Occurrences: 6

Context: ...o(sampling_rate=processor.sampling_rate))         audio_sample = librispeech_dummy[0]["audio"]["array"]         ...

[View in documentation](test_modeling_dac.py_docs.md)

### `audio_samples`

Occurrences: 2

Context: ...o(sampling_rate=processor.sampling_rate))         audio_samples = [np.array([audio_sample["array"]])[0] for audio...

[View in documentation](test_modeling_dac.py_docs.md)

### `audio_values`

Occurrences: 9

Context: ...ut_values)         self.parent.assertEqual(result.audio_values.shape, (self.batch_size, self.intermediate_size))...

[View in documentation](test_modeling_dac.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=3,         num_channels=1,         is_training=Fa...

[View in documentation](test_modeling_dac.py_docs.md)

### `cast_column`

Occurrences: 3

Context: ...n")         librispeech_dummy = librispeech_dummy.cast_column("audio", Audio(sampling_rate=processor.sampling_r...

[View in documentation](test_modeling_dac.py_docs.md)

### `check_determinism`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def check_determinism(first, second):             # outputs are not ten...

[View in documentation](test_modeling_dac.py_docs.md)

### `check_equivalence`

Occurrences: 2

Context: ...  t[t != t] = 0             return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_dac.py_docs.md)

### `codebook_dim`

Occurrences: 7

Context: ...n_codebooks=6,         codebook_size=512,         codebook_dim=4,         quantizer_dropout=0.0,         commitm...

[View in documentation](test_modeling_dac.py_docs.md)

### `codebook_loss_weight`

Occurrences: 5

Context: ...0.0,         commitment_loss_weight=0.25,         codebook_loss_weight=1.0,         sample_rate=16000,     ):         se...

[View in documentation](test_modeling_dac.py_docs.md)

### `codebook_size`

Occurrences: 5

Context: ...er_hidden_size=16,         n_codebooks=6,         codebook_size=512,         codebook_dim=4,         quantizer_dr...

[View in documentation](test_modeling_dac.py_docs.md)

### `codec_err`

Occurrences: 4

Context: ...    # compare codec error / lossiness             codec_err = compute_rmse(decoded_outputs["audio_values"], i...

[View in documentation](test_modeling_dac.py_docs.md)

### `commitment_loss_weight`

Occurrences: 5

Context: ...ook_dim=4,         quantizer_dropout=0.0,         commitment_loss_weight=0.25,         codebook_loss_weight=1.0,         s...

[View in documentation](test_modeling_dac.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...    self, config_class=DacConfig, hidden_size=37, common_properties=[], has_text_modality=False         )      def te...

[View in documentation](test_modeling_dac.py_docs.md)

### `compute_rmse`

Occurrences: 4

Context: ... transformers.tests.encodec.test_modeling_encodec.compute_rmse def compute_rmse(arr1, arr2):     arr1_np = arr1....

[View in documentation](test_modeling_dac.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...ests()      def test_model_forward(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_dac.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=DacConfig, hidden_size=37, common_properties=[], ...

[View in documentation](test_modeling_dac.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = DacModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Da...

[View in documentation](test_modeling_dac.py_docs.md)

### `create_and_check_model_forward`

Occurrences: 3

Context: ...loss_weight,         )      # Ignore copy     def create_and_check_model_forward(self, config, inputs_dict):         model = DacMo...

[View in documentation](test_modeling_dac.py_docs.md)

### `dac_layer_by_layer_debugging`

Occurrences: 1

Context: ...com/ebezzam/bb315efa7a416db6336a6b2a2d424ffa#file-dac_layer_by_layer_debugging-py """  # fmt: off # -- test_integration EXPECTED...

[View in documentation](test_modeling_dac.py_docs.md)

### `datasets`

Occurrences: 1

Context: ... inspect import unittest  import numpy as np from datasets import Audio, load_dataset from parameterized imp...

[View in documentation](test_modeling_dac.py_docs.md)

### `decode_latents`

Occurrences: 1

Context: ... be caused by `indices` computed with `max()` in `decode_latents`")     def test_batching_equivalence(self):      ...

[View in documentation](test_modeling_dac.py_docs.md)

### `decoded_outputs`

Occurrences: 8

Context: ...            # compare decoder outputs             decoded_outputs = model.decode(encoder_outputs[1])             to...

[View in documentation](test_modeling_dac.py_docs.md)

### `decoder_hidden_size`

Occurrences: 5

Context: ...6,         downsampling_ratios=[2, 4, 4],         decoder_hidden_size=16,         n_codebooks=6,         codebook_size=...

[View in documentation](test_modeling_dac.py_docs.md)

### `dict_inputs`

Occurrences: 4

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_dac.py_docs.md)

### `dict_iterable_value`

Occurrences: 4

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_dac.py_docs.md)

### `dict_object`

Occurrences: 7

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_dac.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_dac.py_docs.md)

### `downsampling_ratios`

Occurrences: 5

Context: ...ize=1024,         encoder_hidden_size=16,         downsampling_ratios=[2, 4, 4],         decoder_hidden_size=16,       ...

[View in documentation](test_modeling_dac.py_docs.md)

### `enc_dec`

Occurrences: 4

Context: ... forward and decode gives same result             enc_dec = model(inputs["input_values"])[1]             to...

[View in documentation](test_modeling_dac.py_docs.md)

### `encoder_hidden_size`

Occurrences: 5

Context: ...ng=False,         intermediate_size=1024,         encoder_hidden_size=16,         downsampling_ratios=[2, 4, 4],       ...

[View in documentation](test_modeling_dac.py_docs.md)

### `encoder_outputs`

Occurrences: 12

Context: ...      )         with torch.no_grad():             encoder_outputs = model.encode(inputs_dict["input_values"])      ...

[View in documentation](test_modeling_dac.py_docs.md)

### `expected_arg_names`

Occurrences: 3

Context: ...rs.keys()]              # Ignore copy             expected_arg_names = ["input_values", "n_quantizers", "return_dict"]...

[View in documentation](test_modeling_dac.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_dac.py_docs.md)

### `force_download`

Occurrences: 1

Context: ...       model = DacModel.from_pretrained(model_id, force_download=True).to(torch_device).eval()         processor =...

[View in documentation](test_modeling_dac.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ...but list (since each sequence don't have the same frame_length)             out_1 = first.cpu().numpy()         ...

[View in documentation](test_modeling_dac.py_docs.md)

### `from_latents`

Occurrences: 3

Context: ...presentation, quantized_latents = model.quantizer.from_latents(latents=latents)          self.assertIsInstance(q...

[View in documentation](test_modeling_dac.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...f"descript/{model_name}"         model = DacModel.from_pretrained(model_id, force_download=True).to(torch_device).e...

[View in documentation](test_modeling_dac.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...ermediate_size], scale=1.0)         config = self.get_config()         inputs_dict = {"input_values": input_va...

[View in documentation](test_modeling_dac.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...=DacConfig, hidden_size=37, common_properties=[], has_text_modality=False         )      def test_config(self):      ...

[View in documentation](test_modeling_dac.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...Tester(             self, config_class=DacConfig, hidden_size=37, common_properties=[], has_text_modality=False...

[View in documentation](test_modeling_dac.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...nsformers based, thus it does not have the usual `hidden_states` logic")     def test_hidden_states_output(self):...

[View in documentation](test_modeling_dac.py_docs.md)

### `input_values`

Occurrences: 23

Context: ...     def prepare_config_and_inputs(self):         input_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_dac.py_docs.md)

### `inputs_dict`

Occurrences: 26

Context: ...e=1.0)         config = self.get_config()         inputs_dict = {"input_values": input_values}         return c...

[View in documentation](test_modeling_dac.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...is not transformers based, thus it does not have `inputs_embeds` logics")     def test_inputs_embeds(self):      ...

[View in documentation](test_modeling_dac.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...sting suite for the PyTorch Dac model."""  import inspect import unittest  import numpy as np from datasets...

[View in documentation](test_modeling_dac.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ...um_channels=1,         is_training=False,         intermediate_size=1024,         encoder_hidden_size=16,         dow...

[View in documentation](test_modeling_dac.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...= (DacModel,) if is_torch_available() else ()     is_encoder_decoder = True      test_resize_embeddings = False     pi...

[View in documentation](test_modeling_dac.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ..., DacModel from transformers.testing_utils import is_torch_available, require_torch, slow, torch_device  from ...test_...

[View in documentation](test_modeling_dac.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    batch_size=3,         num_channels=1,         is_training=False,         intermediate_size=1024,         en...

[View in documentation](test_modeling_dac.py_docs.md)

### `latents`

Occurrences: 9

Context: ...l.encode(inputs_dict["input_values"])             latents = encoder_outputs.projected_latents             q...

[View in documentation](test_modeling_dac.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 3

Context: ...ispeech_dummy = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         librispeec...

[View in documentation](test_modeling_dac.py_docs.md)

### `librispeech_dummy`

Occurrences: 12

Context: ...ed(model_id)          # load audio sample         librispeech_dummy = load_dataset("hf-internal-testing/librispeech_a...

[View in documentation](test_modeling_dac.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...t  import numpy as np from datasets import Audio, load_dataset from parameterized import parameterized  from tra...

[View in documentation](test_modeling_dac.py_docs.md)

### `max_diff`

Occurrences: 2

Context: ...      out_2 = out_2[~np.isnan(out_2)]             max_diff = np.amax(np.abs(out_1 - out_2))             self...

[View in documentation](test_modeling_dac.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...()     arr2_np = arr2.cpu().numpy().squeeze()     max_length = min(arr1.shape[-1], arr2.shape[-1])     arr1_np...

[View in documentation](test_modeling_dac.py_docs.md)

### `model_class`

Occurrences: 13

Context: ...f prepare_config_and_inputs_for_model_class(self, model_class):         input_values = floats_tensor([self.batc...

[View in documentation](test_modeling_dac.py_docs.md)

### `model_id`

Occurrences: 9

Context: ...name):         # load model and processor         model_id = f"descript/{model_name}"         model = DacMod...

[View in documentation](test_modeling_dac.py_docs.md)

### `model_name`

Occurrences: 28

Context: ...t(unittest.TestCase):     @parameterized.expand([(model_name,) for model_name in EXPECTED_PREPROC_SHAPE.keys()...

[View in documentation](test_modeling_dac.py_docs.md)

### `model_tester`

Occurrences: 9

Context: ...rn inputs_dict      def setUp(self):         self.model_tester = DacModelTester(self)         self.config_tester...

[View in documentation](test_modeling_dac.py_docs.md)

### `n_codebooks`

Occurrences: 5

Context: ...2, 4, 4],         decoder_hidden_size=16,         n_codebooks=6,         codebook_size=512,         codebook_di...

[View in documentation](test_modeling_dac.py_docs.md)

### `n_quantizers`

Occurrences: 1

Context: ...           expected_arg_names = ["input_values", "n_quantizers", "return_dict"]             self.assertListEqual...

[View in documentation](test_modeling_dac.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...)             model.eval()             with torch.no_grad():                 first = model(**self._prepare_...

[View in documentation](test_modeling_dac.py_docs.md)

### `normalize`

Occurrences: 4

Context: ... transformers.tests.encodec.test_modeling_encodec.normalize def normalize(arr):     norm = np.linalg.norm(arr...

[View in documentation](test_modeling_dac.py_docs.md)

### `normalized_arr`

Occurrences: 2

Context: ...ormalize(arr):     norm = np.linalg.norm(arr)     normalized_arr = arr / norm     return normalized_arr   # Copied...

[View in documentation](test_modeling_dac.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...lf,         parent,         batch_size=3,         num_channels=1,         is_training=False,         intermediat...

[View in documentation](test_modeling_dac.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...model."""  import inspect import unittest  import numpy as np from datasets import Audio, load_dataset fr...

[View in documentation](test_modeling_dac.py_docs.md)

### `original_reconstructed`

Occurrences: 2

Context: ...io_values              # forward pass             original_reconstructed = model(input_values).audio_values          # ens...

[View in documentation](test_modeling_dac.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...l_class, return_labels=return_labels)         if "output_attentions" in inputs_dict:             inputs_dict.pop("out...

[View in documentation](test_modeling_dac.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ... inputs_dict.pop("output_attentions")         if "output_hidden_states" in inputs_dict:             inputs_dict.pop("out...

[View in documentation](test_modeling_dac.py_docs.md)

### `parameterized`

Occurrences: 5

Context: ... np from datasets import Audio, load_dataset from parameterized import parameterized  from transformers import Au...

[View in documentation](test_modeling_dac.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...er = True      test_resize_embeddings = False     pipeline_model_mapping = {"feature-extraction": DacModel} if is_torch_av...

[View in documentation](test_modeling_dac.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...ebook_loss_weight = codebook_loss_weight      def prepare_config_and_inputs(self):         input_values = floats_tensor([self...

[View in documentation](test_modeling_dac.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...lues}         return config, inputs_dict      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_dac.py_docs.md)

### `prepare_config_and_inputs_for_model_class`

Occurrences: 1

Context: ...uts()         return config, inputs_dict      def prepare_config_and_inputs_for_model_class(self, model_class):         input_values = floats...

[View in documentation](test_modeling_dac.py_docs.md)

### `projected_latents`

Occurrences: 2

Context: ...t_values"])             latents = encoder_outputs.projected_latents             quantizer_representation, quantized_l...

[View in documentation](test_modeling_dac.py_docs.md)

### `quantized_latents`

Occurrences: 5

Context: ...ted_latents             quantizer_representation, quantized_latents = model.quantizer.from_latents(latents=latents)  ...

[View in documentation](test_modeling_dac.py_docs.md)

### `quantized_representation`

Occurrences: 1

Context: ...latents)             reconstructed = model.decode(quantized_representation=quantizer_representation).audio_values           ...

[View in documentation](test_modeling_dac.py_docs.md)

### `quantizer_dropout`

Occurrences: 5

Context: ...odebook_size=512,         codebook_dim=4,         quantizer_dropout=0.0,         commitment_loss_weight=0.25,        ...

[View in documentation](test_modeling_dac.py_docs.md)

### `quantizer_outputs`

Occurrences: 6

Context: ...          # compare quantizer outputs             quantizer_outputs = model.quantizer(encoder_outputs[1])            ...

[View in documentation](test_modeling_dac.py_docs.md)

### `quantizer_representation`

Occurrences: 4

Context: ...s = encoder_outputs.projected_latents             quantizer_representation, quantized_latents = model.quantizer.from_latents...

[View in documentation](test_modeling_dac.py_docs.md)

### `raw_audio`

Occurrences: 3

Context: ...dio shape         inputs = processor(             raw_audio=audio_sample,             sampling_rate=processor...

[View in documentation](test_modeling_dac.py_docs.md)

### `recursive_check`

Occurrences: 4

Context: ...dditional_kwargs).to_tuple()                  def recursive_check(tuple_object, dict_object):                     i...

[View in documentation](test_modeling_dac.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...sformers.testing_utils import is_torch_available, require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_dac.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ...ted_arg_names = ["input_values", "n_quantizers", "return_dict"]             self.assertListEqual(arg_names[: le...

[View in documentation](test_modeling_dac.py_docs.md)

### `return_labels`

Occurrences: 3

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         # model does not have attention a...

[View in documentation](test_modeling_dac.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...ampling_rate=processor.sampling_rate,             return_tensors="pt",         ).to(torch_device)         torch.eq...

[View in documentation](test_modeling_dac.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model_forward(self):         conf...

[View in documentation](test_modeling_dac.py_docs.md)

### `sample_rate`

Occurrences: 3

Context: ...t=0.25,         codebook_loss_weight=1.0,         sample_rate=16000,     ):         self.parent = parent       ...

[View in documentation](test_modeling_dac.py_docs.md)

### `sampling_rate`

Occurrences: 12

Context: ...my = librispeech_dummy.cast_column("audio", Audio(sampling_rate=processor.sampling_rate))         audio_sample = ...

[View in documentation](test_modeling_dac.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...dden_states")         return inputs_dict      def setUp(self):         self.model_tester = DacModelTester...

[View in documentation](test_modeling_dac.py_docs.md)

### `set_nan_tensor_to_zero`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def set_nan_tensor_to_zero(t):             t[t != t] = 0             return ...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...es not have the usual `attention` logic")     def test_attention_outputs(self):         pass      @unittest.skip("The DacM...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_batch`

Occurrences: 2

Context: ...315efa7a416db6336a6b2a2d424ffa#file-test_dac-py - test_batch: https://gist.github.com/ebezzam/bb315efa7a416db6...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...mputed with `max()` in `decode_latents`")     def test_batching_equivalence(self):         super().test_batching_equivalence(...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...es=[], has_text_modality=False         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...lable, require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_dac`

Occurrences: 1

Context: ...com/ebezzam/bb315efa7a416db6336a6b2a2d424ffa#file-test_dac-py - test_batch: https://gist.github.com/ebezzam/...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_dac_batch`

Occurrences: 1

Context: ...com/ebezzam/bb315efa7a416db6336a6b2a2d424ffa#file-test_dac_batch-py  See https://github.com/huggingface/transforme...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_determinism`

Occurrences: 1

Context: ...hidden_states_output(self):         pass      def test_determinism(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...     super().test_batching_equivalence()      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...ot have the usual `hidden_states` logic")     def test_hidden_states_output(self):         pass      def test_determinism(sel...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_identity_shortcut`

Occurrences: 1

Context: ...alence(model, tuple_inputs, dict_inputs)      def test_identity_shortcut(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...it does not have `inputs_embeds` logics")     def test_inputs_embeds(self):         pass      @unittest.skip("The DacM...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_integration`

Occurrences: 3

Context: ...reproducing expected outputs can be found here: - test_integration: https://gist.github.com/ebezzam/bb315efa7a416db6...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_integration_batch`

Occurrences: 1

Context: ... in EXPECTED_PREPROC_SHAPE_BATCH.keys()])     def test_integration_batch(self, model_name):         # load model and proce...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_model_forward`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...it does not have `inputs_embeds` logics")     def test_model_get_set_embeddings(self):         pass      @unittest.skip("The DacM...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...        check_determinism(first, second)      def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_modeling_encodec`

Occurrences: 4

Context: ...re_torch # Copied from transformers.tests.encodec.test_modeling_encodec.EncodecModelTester with Encodec->Dac class DacMod...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_quantizer_from_latents`

Occurrences: 1

Context: ...check_model_forward(config, inputs_dict)      def test_quantizer_from_latents(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_quantizer_from_latents_integration`

Occurrences: 1

Context: ... in EXPECTED_PREPROC_SHAPE_BATCH.keys()])     def test_quantizer_from_latents_integration(self, model_name):         model_id = f"descript/...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...able() else ()     is_encoder_decoder = True      test_resize_embeddings = False     pipeline_model_mapping = {"feature-ex...

[View in documentation](test_modeling_dac.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...es not have the usual `attention` logic")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip("The DacM...

[View in documentation](test_modeling_dac.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...oProcessor, DacConfig, DacModel from transformers.testing_utils import is_torch_available, require_torch, slow, t...

[View in documentation](test_modeling_dac.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ct_inputs, return_dict=True, **additional_kwargs).to_tuple()                  def recursive_check(tuple_obje...

[View in documentation](test_modeling_dac.py_docs.md)

### `torch`

Occurrences: 51

Context: ...TesterMixin   if is_torch_available():     import torch   @require_torch # Copied from transformers.tests...

[View in documentation](test_modeling_dac.py_docs.md)

### `torch_device`

Occurrences: 23

Context: ...s import is_torch_available, require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_dac.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...set from parameterized import parameterized  from transformers import AutoProcessor, DacConfig, DacModel from tr...

[View in documentation](test_modeling_dac.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rs import AutoProcessor, DacConfig, DacModel from transformers.testing_utils import is_torch_available, require_torch, slow, t...

[View in documentation](test_modeling_dac.py_docs.md)

### `transformers.tests.encodec.test_modeling_encodec.EncodecModelTest`

Occurrences: 1

Context: ...ntermediate_size))   @require_torch # Copied from transformers.tests.encodec.test_modeling_encodec.EncodecModelTest with Encodec->Dac class DacModelTest(ModelTesterM...

[View in documentation](test_modeling_dac.py_docs.md)

### `transformers.tests.encodec.test_modeling_encodec.EncodecModelTester`

Occurrences: 1

Context: ...:     import torch   @require_torch # Copied from transformers.tests.encodec.test_modeling_encodec.EncodecModelTester with Encodec->Dac class DacModelTester:     # Ign...

[View in documentation](test_modeling_dac.py_docs.md)

### `transformers.tests.encodec.test_modeling_encodec.compute_rmse`

Occurrences: 1

Context: ... / norm     return normalized_arr   # Copied from transformers.tests.encodec.test_modeling_encodec.compute_rmse def compute_rmse(arr1, arr2):     arr1_np = arr1....

[View in documentation](test_modeling_dac.py_docs.md)

### `transformers.tests.encodec.test_modeling_encodec.normalize`

Occurrences: 1

Context: ...tents.shape[1], latents.shape[1])   # Copied from transformers.tests.encodec.test_modeling_encodec.normalize def normalize(arr):     norm = np.linalg.norm(arr...

[View in documentation](test_modeling_dac.py_docs.md)

### `tuple_inputs`

Occurrences: 4

Context: ...   return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_dac.py_docs.md)

### `tuple_iterable_value`

Occurrences: 4

Context: ...ject, (list, tuple)):                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_dac.py_docs.md)

### `tuple_object`

Occurrences: 10

Context: ...).to_tuple()                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_dac.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_dac.py_docs.md)

### `unittest`

Occurrences: 9

Context: ... the PyTorch Dac model."""  import inspect import unittest  import numpy as np from datasets import Audio, l...

[View in documentation](test_modeling_dac.py_docs.md)

### `use_conv_shortcut`

Occurrences: 1

Context: ...tester.prepare_config_and_inputs()         config.use_conv_shortcut = False         self.model_tester.create_and_chec...

[View in documentation](test_modeling_dac.py_docs.md)

