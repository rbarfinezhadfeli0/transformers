# Keywords: test_modeling_unispeech_sat.py

**File**: `tests/models/unispeech_sat/test_modeling_unispeech_sat.py`
**Keywords extracted**: 170

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `CosineSimilarity`

Occurrences: 1

Context: ...mbeddings, dim=-1)          cosine_sim = torch.nn.CosineSimilarity(dim=-1)         # id10002 vs id10002         self...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch UniSpeechSat model."""  import math import unitte...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `UniSpeechSat`

Occurrences: 1

Context: ...der the License. """Testing suite for the PyTorch UniSpeechSat model."""  import math import unittest  import nu...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `UniSpeechSatConfig`

Occurrences: 4

Context: ...ets import load_dataset  from transformers import UniSpeechSatConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `UniSpeechSatForAudioFrameClassification`

Occurrences: 3

Context: ...ort torch      from transformers import (         UniSpeechSatForAudioFrameClassification,         UniSpeechSatForCTC,         UniSpeechSat...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `UniSpeechSatForPreTraining`

Occurrences: 3

Context: ...assification,         UniSpeechSatForCTC,         UniSpeechSatForPreTraining,         UniSpeechSatForSequenceClassification,  ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `UniSpeechSatForSequenceClassification`

Occurrences: 6

Context: ...rCTC,         UniSpeechSatForPreTraining,         UniSpeechSatForSequenceClassification,         UniSpeechSatForXVector,         UniSpeec...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `UniSpeechSatModel`

Occurrences: 10

Context: ...fication,         UniSpeechSatForXVector,         UniSpeechSatModel,         Wav2Vec2FeatureExtractor,         Wav2Ve...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `UniSpeechSatModelIntegrationTest`

Occurrences: 1

Context: ...   @require_torch @require_torchcodec @slow class UniSpeechSatModelIntegrationTest(unittest.TestCase):     def _load_datasamples(sel...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `UniSpeechSatModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class UniSpeechSatModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `UniSpeechSatModelTester`

Occurrences: 3

Context: ...tractor,         Wav2Vec2Processor,     )   class UniSpeechSatModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `UniSpeechSatRobustModelTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class UniSpeechSatRobustModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...fig.vocab_size + 100)          with pytest.raises(ValueError):             model(input_values, labels=labels) ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...r,     )   class UniSpeechSatModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `_load_datasamples`

Occurrences: 3

Context: ...tModelIntegrationTest(unittest.TestCase):     def _load_datasamples(self, num_samples):         ds = load_dataset("hf...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `_load_superb`

Occurrences: 3

Context: ...urn [x["array"] for x in speech_samples]      def _load_superb(self, task, num_samples):         ds = load_datas...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `_mock_init_weights`

Occurrences: 2

Context: ...    # overwrite from test_modeling_common     def _mock_init_weights(self, module):         if hasattr(module, "weight...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             UniSpeechSatForCTC,    ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...       )         # fmt: on          torch.testing.assert_close(             outputs.last_hidden_state[:, :2, -2:...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `attention_mask`

Occurrences: 48

Context: ....batch_size, self.seq_length], scale=1.0)         attention_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `batch_duration_in_seconds`

Occurrences: 10

Context: ...t", return_attention_mask=True         )          batch_duration_in_seconds = [1, 3, 2, 6]         input_features = [np.rando...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `batch_output`

Occurrences: 2

Context: ...model(input_slice).last_hidden_state              batch_output = batch_outputs[i : i + 1, : output.shape[1]]    ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `batch_outputs`

Occurrences: 2

Context: ...ention_mask[i, input_lengths[i] :] = 0.0          batch_outputs = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=1024,  # speech is longer ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `check_ctc_loss`

Occurrences: 3

Context: ...lclose(output, batch_output, atol=1e-3))      def check_ctc_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `check_ctc_training`

Occurrences: 3

Context: ...assertTrue(masked_loss != unmasked_loss)      def check_ctc_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `check_labels_out_of_vocab`

Occurrences: 3

Context: ...f(loss).item())          loss.backward()      def check_labels_out_of_vocab(self, config, input_values, *args):         model...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `check_seq_classifier_loss`

Occurrences: 3

Context: ...assertTrue(isinstance(mean_loss, float))      def check_seq_classifier_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `check_seq_classifier_training`

Occurrences: 3

Context: ...f(loss).item())          loss.backward()      def check_seq_classifier_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `check_xvector_training`

Occurrences: 2

Context: ...f(loss).item())          loss.backward()      def check_xvector_training(self, config, *args):         config.ctc_zero_inf...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `config_and_inputs`

Occurrences: 28

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=UniSpeechSatConfig, hidden_size=37)      def test...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...ster = UniSpeechSatModelTester(self)         self.config_tester = ConfigTester(self, config_class=UniSpeechSatCon...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `conv_bias`

Occurrences: 5

Context: ...(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,       ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `conv_dim`

Occurrences: 5

Context: ...,         feat_extract_activation="gelu",         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),     ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `conv_kernel`

Occurrences: 6

Context: ..., 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_c...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `conv_stride`

Occurrences: 7

Context: ...on="gelu",         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),        ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `cosine_sim`

Occurrences: 4

Context: ...al.normalize(outputs.embeddings, dim=-1)          cosine_sim = torch.nn.CosineSimilarity(dim=-1)         # id1...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `create_and_check_batch_inference`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def create_and_check_batch_inference(self, config, input_values, *args):         # tes...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `create_and_check_model`

Occurrences: 3

Context: ...t_dim=self.xvector_output_dim,         )      def create_and_check_model(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 2

Context: ...[i, input_lengths[i] :] = 0          model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, at...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 3

Context: ...elf, config, input_values, *args):         config.ctc_zero_infinity = True         model = UniSpeechSatForCTC(config=...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...t unittest  import numpy as np import pytest from datasets import load_dataset  from transformers import Uni...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 4

Context: ...ask_time_length=2,         vocab_size=32,         do_stable_layer_norm=False,         tdnn_dim=(32, 32),         tdnn_ke...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ... = int(math.ceil(output_seq_length))         self.encoder_seq_length = self.output_seq_length      def prepare_config_...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `expected_hidden_states_slice`

Occurrences: 4

Context: ...evice),             )          # fmt: off         expected_hidden_states_slice = torch.tensor(             [[[-0.0743, 0.1384], ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `expected_logits`

Occurrences: 2

Context: ...        # s3prl logits for the same batch         expected_logits = torch.tensor(             [                 [[-...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `feat_extract_activation`

Occurrences: 5

Context: ...group",         feat_extract_dropout=0.0,         feat_extract_activation="gelu",         conv_dim=(32, 32, 32),         co...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `feat_extract_dropout`

Occurrences: 5

Context: ...ze=16,         feat_extract_norm="group",         feat_extract_dropout=0.0,         feat_extract_activation="gelu",     ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `feat_extract_norm`

Occurrences: 6

Context: ...s_training=False,         hidden_size=16,         feat_extract_norm="group",         feat_extract_dropout=0.0,       ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `feature_extractor`

Occurrences: 9

Context: ...t_features, padding=True, sampling_rate=processor.feature_extractor.sampling_rate, return_tensors="pt"         )     ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `freeze_base_model`

Occurrences: 2

Context: ...rything but the classification head         model.freeze_base_model()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 1

Context: ...)          # freeze feature encoder         model.freeze_feature_encoder()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `from_pretrained`

Occurrences: 20

Context: ...rob_ctc(self):         model = UniSpeechSatForCTC.from_pretrained(             "hf-internal-testing/tiny-random-uni...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size, self.seq_length])          config = self.get_config()          return config, input_values, attention...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `group_norm`

Occurrences: 1

Context: ...   # test does not pass for models making use of `group_norm`         # check: https://github.com/pytorch/fair...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         m...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         hidden_dropout_prob=0.1,  # this is most likely not correctly set yet...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...eech is longer         is_training=False,         hidden_size=16,         feat_extract_norm="group",         fe...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...]          # Encoder-/Decoder-only models         hidden_states = outputs.hidden_states[0]         attentions = o...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `ids_tensor`

Occurrences: 9

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         mask_time_prob=0.5,         mask_ti...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `input_data`

Occurrences: 4

Context: ...d("microsoft/unispeech-sat-base-plus-sd")         input_data = self._load_superb("sd", 4)         inputs = pro...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `input_embeds`

Occurrences: 4

Context: ..._inputs)      @unittest.skip(reason="Model has no input_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `input_features`

Occurrences: 10

Context: ... batch_duration_in_seconds = [1, 3, 2, 6]         input_features = [np.random.random(16_000 * s) for s in batch_du...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...st.skip(reason="Model has input_values instead of input_ids")     def test_forward_signature(self):         p...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `input_lengths`

Occurrences: 30

Context: ..., device=torch_device, dtype=torch.bool)          input_lengths = [input_values.shape[-1] // i for i in [4, 2, 1]...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `input_slice`

Occurrences: 2

Context: ...or i in range(input_values.shape[0]):             input_slice = input_values[i : i + 1, : input_lengths[i]]    ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `input_speech`

Occurrences: 4

Context: ...se", return_attention_mask=True         )         input_speech = self._load_datasamples(2)          inputs_dict ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `input_values`

Occurrences: 89

Context: ...     def prepare_config_and_inputs(self):         input_values = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `inputs_dict`

Occurrences: 20

Context: ...n_mask = self.prepare_config_and_inputs()         inputs_dict = {"input_values": input_values, "attention_mask"...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...this is most likely not correctly set yet         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_a...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...set  from transformers import UniSpeechSatConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     seq_length=1024,  # speech is longer         is_training=False,         hidden_size=16,         feat_extra...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.output_seq_length, ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...tly set yet         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initiali...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...rt numpy as np import pytest from datasets import load_dataset  from transformers import UniSpeechSatConfig, is_...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `mask_feature_length`

Occurrences: 3

Context: ...iny-random-unispeech-sat", mask_feature_prob=0.2, mask_feature_length=2         )         model.to(torch_device).train(...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `mask_feature_prob`

Occurrences: 3

Context: ... "hf-internal-testing/tiny-random-unispeech-sat", mask_feature_prob=0.2, mask_feature_length=2         )         mode...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `mask_time_length`

Occurrences: 8

Context: ...r_range=0.02,         mask_time_prob=0.5,         mask_time_length=2,         vocab_size=32,         do_stable_layer...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `mask_time_prob`

Occurrences: 8

Context: ...t="gelu",         initializer_range=0.02,         mask_time_prob=0.5,         mask_time_length=2,         vocab_si...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `masked_loss`

Occurrences: 3

Context: ...ttention_mask[i, input_lengths[i] :] = 0          masked_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `masked_spec_embed`

Occurrences: 6

Context: ...vectors.data.fill_(3)         if hasattr(module, "masked_spec_embed") and module.masked_spec_embed is not None:      ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `math`

Occurrences: 2

Context: ...te for the PyTorch UniSpeechSat model."""  import math import unittest  import numpy as np import pytest...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `max_length_labels`

Occurrences: 8

Context: ...values.shape[-1] // i for i in [4, 2, 1]]         max_length_labels = model._get_feat_extract_output_lengths(torch.te...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `mean_loss`

Occurrences: 2

Context: ... model.config.ctc_loss_reduction = "mean"         mean_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...ferent heads yield the same functionality         model_class = self.all_model_classes[0]         model = model...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `model_tester`

Occurrences: 34

Context: ... else {}     )      def setUp(self):         self.model_tester = UniSpeechSatModelTester(self)         self.conf...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...n_tensors="pt", padding=True)          with torch.no_grad():             outputs = model(                 i...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...ng_groups=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_dropout_prob=0.1,  # this is mo...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 5

Context: ...alse,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...ernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,     ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...sk)         # labels is a one-hot array of shape (num_frames, num_speakers)         labels = (outputs.logits >...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...         num_conv_pos_embedding_groups=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `num_samples`

Occurrences: 5

Context: ...ittest.TestCase):     def _load_datasamples(self, num_samples):         ds = load_dataset("hf-internal-testing/...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `num_speakers`

Occurrences: 1

Context: ...# labels is a one-hot array of shape (num_frames, num_speakers)         labels = (outputs.logits > 0).long()    ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...at model."""  import math import unittest  import numpy as np import pytest from datasets import load_dat...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...ze)         inputs_dict["attention_mask"] = torch.ones_like(inputs_dict["attention_mask"])         inputs_dic...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...config.output_hidden_states = True         config.output_attentions = True          # force eager attention to suppor...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.output_hidden_states = True         config.output_attentions = True   ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `output_lengths`

Occurrences: 4

Context: ...torch.long, device=torch_device         )         output_lengths = model._get_feat_extract_output_lengths(input_le...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `output_seq_length`

Occurrences: 7

Context: ...or_output_dim         self.scope = scope          output_seq_length = self.seq_length         for kernel, stride in z...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "audio-classification":...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 16

Context: ...oder_seq_length = self.output_seq_length      def prepare_config_and_inputs(self):         input_values = floats_tensor([self...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...      model(input_values, labels=labels)      def prepare_config_and_inputs_for_common(self):         config, input_values, attention_ma...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...t math import unittest  import numpy as np import pytest from datasets import load_dataset  from transform...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ..._available from transformers.testing_utils import require_torch, require_torchcodec, slow, torch_device  from ......

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `require_torchcodec`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torchcodec, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `retain_grad`

Occurrences: 4

Context: ...ns = outputs.attentions[0]          hidden_states.retain_grad()         attentions.retain_grad()          outpu...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `retain_graph`

Occurrences: 2

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(hidden_states...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `return_attention_mask`

Occurrences: 6

Context: ... "hf-internal-testing/tiny-random-unispeech-sat", return_attention_mask=True         )          batch_duration_in_seconds...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...g_rate=processor.feature_extractor.sampling_rate, return_tensors="pt"         )         logits = model(           ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `sampling_rate`

Occurrences: 11

Context: ...cessor(             input_features, padding=True, sampling_rate=processor.feature_extractor.sampling_rate, return...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...f,         parent,         batch_size=13,         seq_length=1024,  # speech is longer         is_training=Fal...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `setUp`

Occurrences: 2

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = UniSpeechSatMo...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id").filter(             lambda x: x["...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `sum_loss`

Occurrences: 2

Context: ...  model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `superb_dummy`

Occurrences: 1

Context: ... num_samples):         ds = load_dataset("anton-l/superb_dummy", task, split="test")          return ds[:num_sam...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `tdnn_dilation`

Occurrences: 5

Context: ...dim=(32, 32),         tdnn_kernel=(3, 3),         tdnn_dilation=(1, 1),         xvector_output_dim=32,         sc...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `tdnn_dim`

Occurrences: 5

Context: ...e=32,         do_stable_layer_norm=False,         tdnn_dim=(32, 32),         tdnn_kernel=(3, 3),         tdn...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `tdnn_kernel`

Occurrences: 5

Context: ...er_norm=False,         tdnn_dim=(32, 32),         tdnn_kernel=(3, 3),         tdnn_dilation=(1, 1),         xve...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_batched_inference`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_batched_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...lass=UniSpeechSatConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ..., require_torchcodec, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_ctc_loss_inference`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_ctc_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_ctc_train`

Occurrences: 2

Context: ..._seq_classifier_loss(*config_and_inputs)      def test_ctc_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 2

Context: ...eed forward chunking is not implemented")     def test_feed_forward_chunking(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_forward_signature`

Occurrences: 2

Context: ...l has input_values instead of input_ids")     def test_forward_signature(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_inference_diarization`

Occurrences: 1

Context: ...es_slice, rtol=1e-3, atol=1e-3         )      def test_inference_diarization(self):         model = UniSpeechSatForAudioFrameC...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_inference_encoder_base`

Occurrences: 1

Context: ..."test")          return ds[:num_samples]      def test_inference_encoder_base(self):         model = UniSpeechSatModel.from_pre...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_inference_encoder_large`

Occurrences: 1

Context: ...es_slice, rtol=1e-3, atol=1e-3         )      def test_inference_encoder_large(self):         model = UniSpeechSatModel.from_pre...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_inference_speaker_verification`

Occurrences: 1

Context: ..., expected_logits, rtol=1e-2, atol=1e-2)      def test_inference_speaker_verification(self):         model = UniSpeechSatForXVector.fro...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_inputs_embeds`

Occurrences: 2

Context: ....skip(reason="Model has no input_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_labels_out_of_vocab`

Occurrences: 2

Context: ...eck_xvector_training(*config_and_inputs)      def test_labels_out_of_vocab(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_mask_feature_prob_ctc`

Occurrences: 2

Context: ...  module.masked_spec_embed.data.fill_(3)      def test_mask_feature_prob_ctc(self):         model = UniSpeechSatForCTC.from_pr...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_mask_time_feature_prob_ctc_single_batch`

Occurrences: 1

Context: ...assertEqual(logits.shape, (4, 1498, 32))      def test_mask_time_feature_prob_ctc_single_batch(self):         model = UniSpeechSatForCTC.from_pr...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_mask_time_prob_ctc`

Occurrences: 2

Context: ...assertEqual(logits.shape, (4, 1498, 32))      def test_mask_time_prob_ctc(self):         model = UniSpeechSatForCTC.from_pr...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 2

Context: ...d_chunking(self):         pass      @slow     def test_model_from_pretrained(self):         model = UniSpeechSatModel.from_pre...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ....skip(reason="Model has no input_embeds")     def test_model_get_set_embeddings(self):         pass      def test_retain_grad_hid...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_modeling_common`

Occurrences: 3

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 2

Context: ...(reason="Model has no tokens embeddings")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...l_get_set_embeddings(self):         pass      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_seq_classifier_loss_inference`

Occurrences: 2

Context: ...ester.check_ctc_loss(*config_and_inputs)      def test_seq_classifier_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_seq_classifier_train`

Occurrences: 2

Context: ...r.check_ctc_training(*config_and_inputs)      def test_seq_classifier_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `test_xvector_train`

Occurrences: 1

Context: ..._classifier_training(*config_and_inputs)      def test_xvector_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...chSatConfig, is_torch_available from transformers.testing_utils import require_torch, require_torchcodec, slow, t...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `torch`

Occurrences: 33

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         UniSpeech...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `torch_device`

Occurrences: 47

Context: ...s import require_torch, require_torchcodec, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...rt pytest from datasets import load_dataset  from transformers import UniSpeechSatConfig, is_torch_available fro...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mport UniSpeechSatConfig, is_torch_available from transformers.testing_utils import require_torch, require_torchcodec, slow, t...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `unittest`

Occurrences: 14

Context: ...yTorch UniSpeechSat model."""  import math import unittest  import numpy as np import pytest from datasets i...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `unmasked_loss`

Occurrences: 3

Context: ...ttention_mask, labels=labels).loss.item()         unmasked_loss = model(input_values, labels=labels).loss.item() ...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...ime_prob=0.5,         mask_time_length=2,         vocab_size=32,         do_stable_layer_norm=False,         t...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `weight_g`

Occurrences: 6

Context: ...odule.weight.fill_(3)         if hasattr(module, "weight_g") and module.weight_g is not None:             mo...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `weight_v`

Occurrences: 6

Context: ...eight_g.data.fill_(3)         if hasattr(module, "weight_v") and module.weight_v is not None:             mo...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

### `xvector_output_dim`

Occurrences: 5

Context: ...nel=(3, 3),         tdnn_dilation=(1, 1),         xvector_output_dim=32,         scope=None,     ):         self.paren...

[View in documentation](test_modeling_unispeech_sat.py_docs.md)

