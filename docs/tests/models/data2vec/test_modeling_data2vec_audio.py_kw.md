# Keywords: test_modeling_data2vec_audio.py

**File**: `tests/models/data2vec/test_modeling_data2vec_audio.py`
**Keywords extracted**: 177

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioConfig`

Occurrences: 3

Context: ...r, random_attention_mask from transformers import Data2VecAudioConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioModelIntegrationTest`

Occurrences: 1

Context: ...   @require_torch @require_torchcodec @slow class Data2VecAudioModelIntegrationTest(unittest.TestCase):     def _load_datasamples(sel...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Data2VecAudioModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioModelTester`

Occurrences: 2

Context: ...ta2vec_audio import _compute_mask_indices   class Data2VecAudioModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `Data2VecAudioUtilsTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class Data2VecAudioUtilsTest(unittest.TestCase):     def test_compute_mask_ind...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...delTesterMixin from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Data2VecAudio model."""  import math import unitt...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ize + 100)          with self.parent.assertRaises(ValueError):             model(input_values, labels=labels) ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...indices   class Data2VecAudioModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `_compute_mask_indices`

Occurrences: 6

Context: ...rs.models.data2vec.modeling_data2vec_audio import _compute_mask_indices   class Data2VecAudioModelTester:     def __init_...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `_load_datasamples`

Occurrences: 3

Context: ...oModelIntegrationTest(unittest.TestCase):     def _load_datasamples(self, num_samples):         ds = load_dataset("hf...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `_load_superb`

Occurrences: 1

Context: ...urn [x["array"] for x in speech_samples]      def _load_superb(self, task, num_samples):         ds = load_datas...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `_mock_init_weights`

Occurrences: 1

Context: ...    # overwrite from test_modeling_common     def _mock_init_weights(self, module):         if hasattr(module, "weight...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `adapter_output_seq_length`

Occurrences: 3

Context: ...seq_length = self.output_seq_length          self.adapter_output_seq_length = (self.output_seq_length - 1) // adapter_stride ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `adapter_stride`

Occurrences: 6

Context: ...ab_size=32,         num_adapter_layers=1,         adapter_stride=2,         tdnn_dim=(32, 32),         tdnn_kernel...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `add_adapter`

Occurrences: 2

Context: ...ig, input_values, attention_mask):         config.add_adapter = True         model = Data2VecAudioModel(config=...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             Data2VecAudioForCTC,   ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `attention_mask`

Occurrences: 39

Context: ....batch_size, self.seq_length], scale=1.0)         attention_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...gits, dim=-1)         predicted_trans = processor.batch_decode(predicted_ids)          EXPECTED_TRANSCRIPTIONS =...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `batch_duration_in_seconds`

Occurrences: 4

Context: ...2", return_attention_mask=True         )          batch_duration_in_seconds = [1, 3, 2, 6]         input_features = [np.rando...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=1024,  # speech is longer ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `batch_sum`

Occurrences: 4

Context: ...gth`, but have to be smaller or equal         for batch_sum in mask.sum(axis=-1):             self.assertTrue...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `check_ctc_loss`

Occurrences: 2

Context: ...h, config.output_hidden_size),         )      def check_ctc_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `check_ctc_training`

Occurrences: 2

Context: ...assertTrue(masked_loss != unmasked_loss)      def check_ctc_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `check_labels_out_of_vocab`

Occurrences: 2

Context: ...f(loss).item())          loss.backward()      def check_labels_out_of_vocab(self, config, input_values, *args):         model...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `check_seq_classifier_loss`

Occurrences: 2

Context: ...assertTrue(isinstance(mean_loss, float))      def check_seq_classifier_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `check_seq_classifier_training`

Occurrences: 2

Context: ...f(loss).item())          loss.backward()      def check_seq_classifier_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `check_xvector_training`

Occurrences: 2

Context: ...f(loss).item())          loss.backward()      def check_xvector_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `config_and_inputs`

Occurrences: 18

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Data2VecAudioConfig, hidden_size=37)      def tes...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ter = Data2VecAudioModelTester(self)         self.config_tester = ConfigTester(self, config_class=Data2VecAudioCo...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `conv_bias`

Occurrences: 5

Context: ...(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,       ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `conv_dim`

Occurrences: 5

Context: ...,         feat_extract_activation="gelu",         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),     ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `conv_kernel`

Occurrences: 6

Context: ..., 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_c...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `conv_stride`

Occurrences: 6

Context: ...on="gelu",         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),        ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `count_dimensions_masked`

Occurrences: 3

Context: ...ask_prob = 0.05         mask_length = 10          count_dimensions_masked = 0         count_dimensions_not_masked = 0      ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `count_dimensions_not_masked`

Occurrences: 3

Context: ...= 10          count_dimensions_masked = 0         count_dimensions_not_masked = 0          for _ in range(n_trials):           ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...t_dim=self.xvector_output_dim,         )      def create_and_check_model(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `create_and_check_model_with_adapter`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def create_and_check_model_with_adapter(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `create_and_check_model_with_adapter_proj_dim`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def create_and_check_model_with_adapter_proj_dim(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 2

Context: ...[i, input_lengths[i] :] = 0          model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, at...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 3

Context: ...elf, config, input_values, *args):         config.ctc_zero_infinity = True         model = Data2VecAudioForCTC(config...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ort math import unittest  import numpy as np from datasets import load_dataset  from tests.test_modeling_com...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `do_lower_case`

Occurrences: 2

Context: ...ained("hf-internal-testing/tiny-random-wav2vec2", do_lower_case=True)         input_speech = self._load_datasampl...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ... = int(math.ceil(output_seq_length))         self.encoder_seq_length = self.output_seq_length          self.adapter_ou...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `feat_extract_activation`

Occurrences: 5

Context: ...ize=16,         feat_extract_dropout=0.0,         feat_extract_activation="gelu",         conv_dim=(32, 32, 32),         co...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `feat_extract_dropout`

Occurrences: 5

Context: ...s_training=False,         hidden_size=16,         feat_extract_dropout=0.0,         feat_extract_activation="gelu",     ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...t_features, padding=True, sampling_rate=processor.feature_extractor.sampling_rate, return_tensors="pt"         )     ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...d_dataset  from tests.test_modeling_common import floats_tensor, ids_tensor, random_attention_mask from transform...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `freeze_base_model`

Occurrences: 2

Context: ...rything but the classification head         model.freeze_base_model()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 1

Context: ...)          # freeze feature encoder         model.freeze_feature_encoder()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `from_numpy`

Occurrences: 4

Context: ...th), mask_prob, mask_length)         mask = torch.from_numpy(mask).to(torch_device)          self.assertListEq...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...ob_ctc(self):         model = Data2VecAudioForCTC.from_pretrained(             "hf-internal-testing/tiny-random-dat...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size, self.seq_length])          config = self.get_config()          return config, input_values, attention...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         m...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         hidden_dropout_prob=0.1,         intermediate_size=20,         layer_...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...eech is longer         is_training=False,         hidden_size=16,         feat_extract_dropout=0.0,         fea...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...]          # Encoder-/Decoder-only models         hidden_states = outputs.hidden_states[0]         attentions = o...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `ids_tensor`

Occurrences: 8

Context: ... tests.test_modeling_common import floats_tensor, ids_tensor, random_attention_mask from transformers import D...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         mask_time_prob=0.5,         mask_ti...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `input_features`

Occurrences: 4

Context: ... batch_duration_in_seconds = [1, 3, 2, 6]         input_features = [np.random.random(16_000 * s) for s in batch_du...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...(self):         pass      @unittest.skip(reason="`input_ids` is renamed to `input_values`")     def test_forw...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `input_lengths`

Occurrences: 23

Context: ..., device=torch_device, dtype=torch.long)          input_lengths = [input_values.shape[-1] // i for i in [4, 2, 1]...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `input_speech`

Occurrences: 4

Context: ...iny-random-wav2vec2", do_lower_case=True)         input_speech = self._load_datasamples(1)          input_values...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `input_values`

Occurrences: 72

Context: ...     def prepare_config_and_inputs(self):         input_values = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `inputs_dict`

Occurrences: 8

Context: ...n_mask = self.prepare_config_and_inputs()         inputs_dict = {"input_values": input_values, "attention_mask"...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...      @unittest.skip(reason="Data2VecAudio has no inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...heads=2,         hidden_dropout_prob=0.1,         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_a...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ask from transformers import Data2VecAudioConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     seq_length=1024,  # speech is longer         is_training=False,         hidden_size=16,         feat_extra...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.output_seq_length, ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...t_prob=0.1,         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initiali...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...unittest  import numpy as np from datasets import load_dataset  from tests.test_modeling_common import floats_te...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...andom-data2vec-seq-class", mask_feature_prob=0.2, mask_feature_length=2         )         model.to(torch_device).train(...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `mask_feature_prob`

Occurrences: 1

Context: ...internal-testing/tiny-random-data2vec-seq-class", mask_feature_prob=0.2, mask_feature_length=2         )         mode...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `mask_length`

Occurrences: 10

Context: ...uence_length = 60         mask_prob = 0.5         mask_length = 1          mask = _compute_mask_indices((batch_...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `mask_prob`

Occurrences: 14

Context: ...tch_size = 4         sequence_length = 60         mask_prob = 0.5         mask_length = 1          mask = _co...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `mask_time_length`

Occurrences: 6

Context: ...r_range=0.02,         mask_time_prob=0.5,         mask_time_length=2,         vocab_size=32,         num_adapter_lay...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `mask_time_prob`

Occurrences: 6

Context: ...t="gelu",         initializer_range=0.02,         mask_time_prob=0.5,         mask_time_length=2,         vocab_si...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `masked_loss`

Occurrences: 3

Context: ...ttention_mask[i, input_lengths[i] :] = 0          masked_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `masked_spec_embed`

Occurrences: 3

Context: ...vectors.data.fill_(3)         if hasattr(module, "masked_spec_embed") and module.masked_spec_embed is not None:      ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `math`

Occurrences: 2

Context: ...e for the PyTorch Data2VecAudio model."""  import math import unittest  import numpy as np from datasets...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `max_length_labels`

Occurrences: 8

Context: ...values.shape[-1] // i for i in [4, 2, 1]]         max_length_labels = model._get_feat_extract_output_lengths(torch.te...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `mean_loss`

Occurrences: 2

Context: ... model.config.ctc_loss_reduction = "mean"         mean_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `min_masks`

Occurrences: 1

Context: ...prob, mask_length, attention_mask=attention_mask, min_masks=2         )          # make sure that non-padded ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...ferent heads yield the same functionality         model_class = self.all_model_classes[0]         model = model...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `model_tester`

Occurrences: 21

Context: ... else {}     )      def setUp(self):         self.model_tester = Data2VecAudioModelTester(self)         self.con...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `n_trials`

Occurrences: 4

Context: ...her 5 out of 10, cases num_masked_spans=1         n_trials = 100         batch_size = 4         sequence_len...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...input_values.to(torch_device)          with torch.no_grad():             logits = model(input_values).logit...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `num_adapter_layers`

Occurrences: 5

Context: ...ask_time_length=2,         vocab_size=32,         num_adapter_layers=1,         adapter_stride=2,         tdnn_dim=(32...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...ng_groups=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_dropout_prob=0.1,         inter...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 5

Context: ...alse,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...ernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,     ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...         num_conv_pos_embedding_groups=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `num_masked_spans`

Occurrences: 3

Context: ...ces_low_prob(self):         # with these settings num_masked_spans=0.5, which means probabilistic rounding         #...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `num_masks`

Occurrences: 2

Context: ...ch.from_numpy(mask).to(torch_device)              num_masks = torch.sum(mask).item()              if num_mask...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `num_samples`

Occurrences: 5

Context: ...ittest.TestCase):     def _load_datasamples(self, num_samples):         ds = load_dataset("hf-internal-testing/...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...io model."""  import math import unittest  import numpy as np from datasets import load_dataset  from tes...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ze)         inputs_dict["attention_mask"] = torch.ones_like(inputs_dict["attention_mask"])         inputs_dic...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...config.output_hidden_states = True         config.output_attentions = True          # force eager attention to suppor...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `output_hidden_size`

Occurrences: 2

Context: ...         config.add_adapter = True         config.output_hidden_size = 8         model = Data2VecAudioModel(config=con...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.output_hidden_states = True         config.output_attentions = True   ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ...torch.long, device=torch_device         )         output_lengths = model._get_feat_extract_output_lengths(input_le...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `output_seq_length`

Occurrences: 8

Context: ....xvector_output_dim = xvector_output_dim          output_seq_length = self.seq_length         for kernel, stride in z...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "audio-classification":...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `predicted_ids`

Occurrences: 4

Context: ...     logits = model(input_values).logits          predicted_ids = torch.argmax(logits, dim=-1)         predicted_...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `predicted_trans`

Occurrences: 4

Context: ...dicted_ids = torch.argmax(logits, dim=-1)         predicted_trans = processor.batch_decode(predicted_ids)          ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 11

Context: ...ut_seq_length - 1) // adapter_stride + 1      def prepare_config_and_inputs(self):         input_values = floats_tensor([self...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...      model(input_values, labels=labels)      def prepare_config_and_inputs_for_common(self):         config, input_values, attention_ma...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...modeling_common import floats_tensor, ids_tensor, random_attention_mask from transformers import Data2VecAudioConfig, is_...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ..._available from transformers.testing_utils import require_torch, require_torchcodec, slow, torch_device  from ......

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `require_torchcodec`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torchcodec, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `retain_grad`

Occurrences: 2

Context: ...ns = outputs.attentions[0]          hidden_states.retain_grad()         attentions.retain_grad()          outpu...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(hidden_states...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `return_attention_mask`

Occurrences: 2

Context: ...      "hf-internal-testing/tiny-random-wav2vec2", return_attention_mask=True         )          batch_duration_in_seconds...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...g_rate=processor.feature_extractor.sampling_rate, return_tensors="pt"         )          logits = model(          ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...cessor(             input_features, padding=True, sampling_rate=processor.feature_extractor.sampling_rate, return...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         seq_length=1024,  # speech is longer         is_training=Fal...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `sequence_length`

Occurrences: 18

Context: ...ask_indices(self):         batch_size = 4         sequence_length = 60         mask_prob = 0.5         mask_length ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = Data2VecAudioM...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id").filter(             lambda x: x["...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `sum_loss`

Occurrences: 2

Context: ...  model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `superb_dummy`

Occurrences: 1

Context: ... num_samples):         ds = load_dataset("anton-l/superb_dummy", task, split="test")          return ds[:num_sam...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `tdnn_dilation`

Occurrences: 5

Context: ...dim=(32, 32),         tdnn_kernel=(5, 3),         tdnn_dilation=(1, 2),         xvector_output_dim=32,         sc...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `tdnn_dim`

Occurrences: 5

Context: ...apter_layers=1,         adapter_stride=2,         tdnn_dim=(32, 32),         tdnn_kernel=(5, 3),         tdn...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `tdnn_kernel`

Occurrences: 5

Context: ...pter_stride=2,         tdnn_dim=(32, 32),         tdnn_kernel=(5, 3),         tdnn_dilation=(1, 2),         xve...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_compute_mask_indices`

Occurrences: 1

Context: ...ata2VecAudioUtilsTest(unittest.TestCase):     def test_compute_mask_indices(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_compute_mask_indices_attn_mask_overlap`

Occurrences: 1

Context: ...tch_sum) <= mask_prob * sequence_length)      def test_compute_mask_indices_attn_mask_overlap(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_compute_mask_indices_low_prob`

Occurrences: 1

Context: ...ence_length for _ in range(batch_size)])      def test_compute_mask_indices_low_prob(self):         # with these settings num_masked_s...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_compute_mask_indices_overlap`

Occurrences: 1

Context: ...ensions_not_masked, int(n_trials * 0.1))      def test_compute_mask_indices_overlap(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_compute_mask_indices_short_audio`

Occurrences: 1

Context: ...[:2, sequence_length // 2 :].sum() == 0)      def test_compute_mask_indices_short_audio(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ass=Data2VecAudioConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ..., require_torchcodec, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_ctc_loss_inference`

Occurrences: 1

Context: ...ith_adapter_proj_dim(*config_and_inputs)      def test_ctc_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_ctc_train`

Occurrences: 1

Context: ..._seq_classifier_loss(*config_and_inputs)      def test_ctc_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...eed forward chunking is not implemented")     def test_feed_forward_chunking(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...input_ids` is renamed to `input_values`")     def test_forward_signature(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_inference_ctc_batched`

Occurrences: 1

Context: ...redicted_trans, EXPECTED_TRANSCRIPTIONS)      def test_inference_ctc_batched(self):         model = Data2VecAudioForCTC.from_p...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_inference_ctc_normal`

Occurrences: 1

Context: ..."test")          return ds[:num_samples]      def test_inference_ctc_normal(self):         model = Data2VecAudioForCTC.from_p...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...son="Data2VecAudio has no inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="`...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_labels_out_of_vocab`

Occurrences: 1

Context: ...eck_xvector_training(*config_and_inputs)      def test_labels_out_of_vocab(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_mask_feature_prob_ctc`

Occurrences: 1

Context: ...  module.masked_spec_embed.data.fill_(3)      def test_mask_feature_prob_ctc(self):         model = Data2VecAudioForCTC.from_p...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_mask_time_prob_ctc`

Occurrences: 1

Context: ...assertEqual(logits.shape, (4, 1498, 32))      def test_mask_time_prob_ctc(self):         model = Data2VecAudioForCTC.from_p...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...d_chunking(self):         pass      @slow     def test_model_from_pretrained(self):         model = Data2VecAudioModel.from_pr...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...son="Data2VecAudio has no inputs_embeds")     def test_model_get_set_embeddings(self):         pass      def test_retain_grad_hid...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_model_with_adapter`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_with_adapter(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_model_with_adapter_proj_dim`

Occurrences: 1

Context: ...k_model_with_adapter(*config_and_inputs)      def test_model_with_adapter_proj_dim(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_modeling_common`

Occurrences: 3

Context: ... np from datasets import load_dataset  from tests.test_modeling_common import floats_tensor, ids_tensor, random_attentio...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...t_modeling_common import ModelTesterMixin from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ..."Data2VecAudio has no tokens embeddings")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_seq_classifier_loss_inference`

Occurrences: 1

Context: ...ester.check_ctc_loss(*config_and_inputs)      def test_seq_classifier_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_seq_classifier_train`

Occurrences: 1

Context: ...r.check_ctc_training(*config_and_inputs)      def test_seq_classifier_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `test_xvector_train`

Occurrences: 1

Context: ..._classifier_training(*config_and_inputs)      def test_xvector_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...AudioConfig, is_torch_available from transformers.testing_utils import require_torch, require_torchcodec, slow, t...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `tests.test_modeling_common`

Occurrences: 1

Context: ...mpy as np from datasets import load_dataset  from tests.test_modeling_common import floats_tensor, ids_tensor, random_attentio...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `torch`

Occurrences: 28

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         Data2VecA...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `torch_device`

Occurrences: 30

Context: ...s import require_torch, require_torchcodec, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ts_tensor, ids_tensor, random_attention_mask from transformers import Data2VecAudioConfig, is_torch_available fr...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `transformers.models.data2vec.modeling_data2vec_audio`

Occurrences: 1

Context: ...oModel,         Wav2Vec2Processor,     )     from transformers.models.data2vec.modeling_data2vec_audio import _compute_mask_indices   class Data2VecAudi...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port Data2VecAudioConfig, is_torch_available from transformers.testing_utils import require_torch, require_torchcodec, slow, t...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...Torch Data2VecAudio model."""  import math import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `unmasked_loss`

Occurrences: 3

Context: ...ttention_mask, labels=labels).loss.item()         unmasked_loss = model(input_values, labels=labels).loss.item() ...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...ime_prob=0.5,         mask_time_length=2,         vocab_size=32,         num_adapter_layers=1,         adapter...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `weight_g`

Occurrences: 3

Context: ...odule.weight.fill_(3)         if hasattr(module, "weight_g") and module.weight_g is not None:             mo...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `weight_v`

Occurrences: 3

Context: ...eight_g.data.fill_(3)         if hasattr(module, "weight_v") and module.weight_v is not None:             mo...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

### `xvector_output_dim`

Occurrences: 5

Context: ...nel=(5, 3),         tdnn_dilation=(1, 2),         xvector_output_dim=32,         scope=None,     ):         self.paren...

[View in documentation](test_modeling_data2vec_audio.py_docs.md)

