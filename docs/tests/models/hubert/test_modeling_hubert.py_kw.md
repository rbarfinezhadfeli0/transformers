# Keywords: test_modeling_hubert.py

**File**: `tests/models/hubert/test_modeling_hubert.py`
**Keywords extracted**: 183

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_hubert.py_docs.md)

### `HubertConfig`

Occurrences: 4

Context: ...unittest  import pytest  from transformers import HubertConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_hubert.py_docs.md)

### `HubertForSequenceClassification`

Occurrences: 10

Context: ...ansformers import (         HubertForCTC,         HubertForSequenceClassification,         HubertModel,         Wav2Vec2FeatureExtr...

[View in documentation](test_modeling_hubert.py_docs.md)

### `HubertModel`

Occurrences: 10

Context: ...         HubertForSequenceClassification,         HubertModel,         Wav2Vec2FeatureExtractor,         Wav2Ve...

[View in documentation](test_modeling_hubert.py_docs.md)

### `HubertModelIntegrationTest`

Occurrences: 1

Context: ...   @require_torch @require_torchcodec @slow class HubertModelIntegrationTest(unittest.TestCase):     def _load_datasamples(sel...

[View in documentation](test_modeling_hubert.py_docs.md)

### `HubertModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class HubertModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_hubert.py_docs.md)

### `HubertModelTester`

Occurrences: 3

Context: ...eling_hubert import _compute_mask_indices   class HubertModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `HubertRobustModelTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class HubertRobustModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_hubert.py_docs.md)

### `HubertUtilsTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class HubertUtilsTest(unittest.TestCase):     def test_compute_mask_ind...

[View in documentation](test_modeling_hubert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_hubert.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_hubert.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Hubert model."""  import math import unittest  im...

[View in documentation](test_modeling_hubert.py_docs.md)

### `SpeechEncoder`

Occurrences: 1

Context: ... textlesslib implementation by:         # model = SpeechEncoder.by_name(dense_model_name='mhubert-base-25hz', qua...

[View in documentation](test_modeling_hubert.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (HubertForCTC, HubertFo...

[View in documentation](test_modeling_hubert.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...fig.vocab_size + 100)          with pytest.raises(ValueError):             model(input_values, labels=labels) ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...e_mask_indices   class HubertModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_hubert.py_docs.md)

### `_compute_mask_indices`

Occurrences: 3

Context: ...transformers.models.hubert.modeling_hubert import _compute_mask_indices   class HubertModelTester:     def __init__(     ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `_load_datasamples`

Occurrences: 4

Context: ...tModelIntegrationTest(unittest.TestCase):     def _load_datasamples(self, num_samples):         from datasets import ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `_load_superb`

Occurrences: 5

Context: ...urn [x["array"] for x in speech_samples]      def _load_superb(self, task, num_samples):         from datasets i...

[View in documentation](test_modeling_hubert.py_docs.md)

### `_mock_init_weights`

Occurrences: 2

Context: ...    # overwrite from test_modeling_common     def _mock_init_weights(self, module):         if hasattr(module, "weight...

[View in documentation](test_modeling_hubert.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (HubertForCTC, HubertForSequenceClassification,...

[View in documentation](test_modeling_hubert.py_docs.md)

### `assert_close`

Occurrences: 10

Context: ....tolist(), expected_labels)         torch.testing.assert_close(predicted_logits, expected_logits, rtol=3e-2, ato...

[View in documentation](test_modeling_hubert.py_docs.md)

### `attention_mask`

Occurrences: 43

Context: ....batch_size, self.seq_length], scale=1.0)         attention_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_hubert.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...gits, dim=-1)         predicted_trans = processor.batch_decode(predicted_ids)          EXPECTED_TRANSCRIPTIONS =...

[View in documentation](test_modeling_hubert.py_docs.md)

### `batch_output`

Occurrences: 2

Context: ...model(input_slice).last_hidden_state              batch_output = batch_outputs[i : i + 1, : output.shape[1]]    ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `batch_outputs`

Occurrences: 2

Context: ...ention_mask[i, input_lengths[i] :] = 0.0          batch_outputs = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_hubert.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=1024,  # speech is longer ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `batch_sum`

Occurrences: 2

Context: ...gth`, but have to be smaller or equal         for batch_sum in mask.sum(axis=-1):             self.assertTrue...

[View in documentation](test_modeling_hubert.py_docs.md)

### `by_name`

Occurrences: 1

Context: ...mplementation by:         # model = SpeechEncoder.by_name(dense_model_name='mhubert-base-25hz', quantizer_m...

[View in documentation](test_modeling_hubert.py_docs.md)

### `check_ctc_loss`

Occurrences: 3

Context: ...lclose(output, batch_output, atol=1e-3))      def check_ctc_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_hubert.py_docs.md)

### `check_ctc_training`

Occurrences: 3

Context: ...assertTrue(masked_loss != unmasked_loss)      def check_ctc_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_hubert.py_docs.md)

### `check_labels_out_of_vocab`

Occurrences: 3

Context: ...f(loss).item())          loss.backward()      def check_labels_out_of_vocab(self, config, input_values, *args):         model...

[View in documentation](test_modeling_hubert.py_docs.md)

### `check_seq_classifier_loss`

Occurrences: 3

Context: ...assertTrue(isinstance(mean_loss, float))      def check_seq_classifier_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_hubert.py_docs.md)

### `check_seq_classifier_training`

Occurrences: 3

Context: ...f(loss).item())          loss.backward()      def check_seq_classifier_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_hubert.py_docs.md)

### `config_and_inputs`

Occurrences: 26

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=HubertConfig, hidden_size=37)      def test_confi...

[View in documentation](test_modeling_hubert.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...del_tester = HubertModelTester(self)         self.config_tester = ConfigTester(self, config_class=HubertConfig, h...

[View in documentation](test_modeling_hubert.py_docs.md)

### `conv_bias`

Occurrences: 5

Context: ...(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,       ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `conv_dim`

Occurrences: 5

Context: ...,         feat_extract_activation="gelu",         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),     ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `conv_kernel`

Occurrences: 6

Context: ..., 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_c...

[View in documentation](test_modeling_hubert.py_docs.md)

### `conv_stride`

Occurrences: 7

Context: ...on="gelu",         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),        ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `create_and_check_batch_inference`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def create_and_check_batch_inference(self, config, input_values, *args):         # tes...

[View in documentation](test_modeling_hubert.py_docs.md)

### `create_and_check_model`

Occurrences: 3

Context: ...orm=self.do_stable_layer_norm,         )      def create_and_check_model(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 2

Context: ...[i, input_lengths[i] :] = 0          model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, at...

[View in documentation](test_modeling_hubert.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 2

Context: ...elf, config, input_values, *args):         config.ctc_zero_infinity = True         model = HubertForCTC(config=config...

[View in documentation](test_modeling_hubert.py_docs.md)

### `datasets`

Occurrences: 2

Context: ...load_datasamples(self, num_samples):         from datasets import load_dataset          ds = load_dataset("h...

[View in documentation](test_modeling_hubert.py_docs.md)

### `dense_model_name`

Occurrences: 1

Context: ...ation by:         # model = SpeechEncoder.by_name(dense_model_name='mhubert-base-25hz', quantizer_model_name='kmeans...

[View in documentation](test_modeling_hubert.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...from_pretrained("facebook/hubert-large-ls960-ft", do_lower_case=True)          input_speech = self._load_datasamp...

[View in documentation](test_modeling_hubert.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 6

Context: ...alizer_range=0.02,         vocab_size=32,         do_stable_layer_norm=False,         scope=None,     ):         self.pa...

[View in documentation](test_modeling_hubert.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ... = int(math.ceil(output_seq_length))         self.encoder_seq_length = self.output_seq_length      def prepare_config_...

[View in documentation](test_modeling_hubert.py_docs.md)

### `expected_labels`

Occurrences: 6

Context: ..._ids = torch.max(outputs.logits, dim=-1)          expected_labels = [2, 6, 10, 9]         # s3prl logits for the sa...

[View in documentation](test_modeling_hubert.py_docs.md)

### `expected_labels_action`

Occurrences: 2

Context: ...ch.max(outputs.logits[:, 20:24], dim=-1)          expected_labels_action = [1, 0, 4, 3]         expected_logits_action = t...

[View in documentation](test_modeling_hubert.py_docs.md)

### `expected_labels_location`

Occurrences: 2

Context: ...ch.float16, device=torch_device         )         expected_labels_location = [0, 0, 0, 1]         expected_logits_location =...

[View in documentation](test_modeling_hubert.py_docs.md)

### `expected_labels_object`

Occurrences: 2

Context: ...ch.float16, device=torch_device         )         expected_labels_object = [1, 10, 3, 4]         expected_logits_object = ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `expected_logits`

Occurrences: 6

Context: ...        # s3prl logits for the same batch         expected_logits = torch.tensor([7.6692, 17.7795, 11.1562, 11.8232...

[View in documentation](test_modeling_hubert.py_docs.md)

### `expected_logits_action`

Occurrences: 2

Context: ...    expected_labels_action = [1, 0, 4, 3]         expected_logits_action = torch.tensor(             [5.9052, 12.5865, 4.4...

[View in documentation](test_modeling_hubert.py_docs.md)

### `expected_logits_location`

Occurrences: 2

Context: ...  expected_labels_location = [0, 0, 0, 1]         expected_logits_location = torch.tensor(             [5.2053, 8.9577, 10.0...

[View in documentation](test_modeling_hubert.py_docs.md)

### `expected_logits_object`

Occurrences: 2

Context: ...   expected_labels_object = [1, 10, 3, 4]         expected_logits_object = torch.tensor(             [5.5316, 11.7946, 8.1...

[View in documentation](test_modeling_hubert.py_docs.md)

### `expected_output_sum`

Occurrences: 4

Context: ...           device=torch_device,         )         expected_output_sum = -3776.0730          torch.testing.assert_close(...

[View in documentation](test_modeling_hubert.py_docs.md)

### `expected_outputs_first`

Occurrences: 4

Context: ...aken from the original SEW implementation         expected_outputs_first = torch.tensor(             [                 [  ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `expected_outputs_last`

Occurrences: 4

Context: ...           device=torch_device,         )         expected_outputs_last = torch.tensor(             [                 [  ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `feat_extract_activation`

Occurrences: 5

Context: ...group",         feat_extract_dropout=0.0,         feat_extract_activation="gelu",         conv_dim=(32, 32, 32),         co...

[View in documentation](test_modeling_hubert.py_docs.md)

### `feat_extract_dropout`

Occurrences: 5

Context: ...ze=16,         feat_extract_norm="group",         feat_extract_dropout=0.0,         feat_extract_activation="gelu",     ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `feat_extract_norm`

Occurrences: 6

Context: ...s_training=False,         hidden_size=16,         feat_extract_norm="group",         feat_extract_dropout=0.0,       ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_hubert.py_docs.md)

### `freeze_base_model`

Occurrences: 1

Context: ...rything but the classification head         model.freeze_base_model()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 1

Context: ...)          # freeze feature encoder         model.freeze_feature_encoder()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...th), mask_prob, mask_length)         mask = torch.from_numpy(mask).to(torch_device)          self.assertListEq...

[View in documentation](test_modeling_hubert.py_docs.md)

### `from_pretrained`

Occurrences: 15

Context: ...rom_pretrained(self):         model = HubertModel.from_pretrained("facebook/hubert-base-ls960")         self.assert...

[View in documentation](test_modeling_hubert.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size, self.seq_length])          config = self.get_config()          return config, input_values, attention...

[View in documentation](test_modeling_hubert.py_docs.md)

### `group_norm`

Occurrences: 1

Context: ...   # test does not pass for models making use of `group_norm`         # check: https://github.com/pytorch/fair...

[View in documentation](test_modeling_hubert.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         v...

[View in documentation](test_modeling_hubert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         hidden_dropout_prob=0.1,  # this is most likely not correctly set yet...

[View in documentation](test_modeling_hubert.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...eech is longer         is_training=False,         hidden_size=16,         feat_extract_norm="group",         fe...

[View in documentation](test_modeling_hubert.py_docs.md)

### `hidden_states`

Occurrences: 9

Context: ...]          # Encoder-/Decoder-only models         hidden_states = outputs.hidden_states[0]         attentions = o...

[View in documentation](test_modeling_hubert.py_docs.md)

### `ids_tensor`

Occurrences: 8

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_hubert.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         vocab_size=32,         do_stable_la...

[View in documentation](test_modeling_hubert.py_docs.md)

### `input_data`

Occurrences: 8

Context: ...retrained("superb/hubert-base-superb-ks")         input_data = self._load_superb("ks", 4)         inputs = pro...

[View in documentation](test_modeling_hubert.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...t.skip(reason="Hubert has input_values instead of input_ids")     def test_forward_signature(self):         p...

[View in documentation](test_modeling_hubert.py_docs.md)

### `input_lengths`

Occurrences: 27

Context: ..., device=torch_device, dtype=torch.bool)          input_lengths = [input_values.shape[-1] // i for i in [4, 2, 1]...

[View in documentation](test_modeling_hubert.py_docs.md)

### `input_slice`

Occurrences: 2

Context: ...or i in range(input_values.shape[0]):             input_slice = input_values[i : i + 1, : input_lengths[i]]    ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `input_speech`

Occurrences: 6

Context: ...ert-large-ls960-ft", do_lower_case=True)          input_speech = self._load_datasamples(2)          inputs = pro...

[View in documentation](test_modeling_hubert.py_docs.md)

### `input_values`

Occurrences: 81

Context: ...     def prepare_config_and_inputs(self):         input_values = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_hubert.py_docs.md)

### `inputs_dict`

Occurrences: 14

Context: ...n_mask = self.prepare_config_and_inputs()         inputs_dict = {"input_values": input_values, "attention_mask"...

[View in documentation](test_modeling_hubert.py_docs.md)

### `inputs_embeds`

Occurrences: 5

Context: ...inputs)      @unittest.skip(reason="Hubert has no inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...this is most likely not correctly set yet         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_a...

[View in documentation](test_modeling_hubert.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...rt pytest  from transformers import HubertConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_hubert.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     seq_length=1024,  # speech is longer         is_training=False,         hidden_size=16,         feat_extra...

[View in documentation](test_modeling_hubert.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.output_seq_length, ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...tly set yet         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initiali...

[View in documentation](test_modeling_hubert.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...t          ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_modeling_hubert.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...(self, num_samples):         from datasets import load_dataset          ds = load_dataset("hf-internal-testing/l...

[View in documentation](test_modeling_hubert.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...uence_length = 60         mask_prob = 0.5         mask_length = 1          mask = _compute_mask_indices((batch_...

[View in documentation](test_modeling_hubert.py_docs.md)

### `mask_prob`

Occurrences: 7

Context: ...tch_size = 4         sequence_length = 60         mask_prob = 0.5         mask_length = 1          mask = _co...

[View in documentation](test_modeling_hubert.py_docs.md)

### `masked_loss`

Occurrences: 3

Context: ...ttention_mask[i, input_lengths[i] :] = 0          masked_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_hubert.py_docs.md)

### `masked_spec_embed`

Occurrences: 6

Context: ... module.bias.fill_(3)         if hasattr(module, "masked_spec_embed") and module.masked_spec_embed is not None:      ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `math`

Occurrences: 2

Context: ...ng suite for the PyTorch Hubert model."""  import math import unittest  import pytest  from transformers...

[View in documentation](test_modeling_hubert.py_docs.md)

### `max_length_labels`

Occurrences: 8

Context: ...values.shape[-1] // i for i in [4, 2, 1]]         max_length_labels = model._get_feat_extract_output_lengths(torch.te...

[View in documentation](test_modeling_hubert.py_docs.md)

### `mean_loss`

Occurrences: 2

Context: ... model.config.ctc_loss_reduction = "mean"         mean_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_hubert.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...ferent heads yield the same functionality         model_class = self.all_model_classes[0]         model = model...

[View in documentation](test_modeling_hubert.py_docs.md)

### `model_tester`

Occurrences: 32

Context: ... else {}     )      def setUp(self):         self.model_tester = HubertModelTester(self)         self.config_tes...

[View in documentation](test_modeling_hubert.py_docs.md)

### `modeling_hubert`

Occurrences: 1

Context: ...cessor,     )     from transformers.models.hubert.modeling_hubert import _compute_mask_indices   class HubertModelT...

[View in documentation](test_modeling_hubert.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ...tention_mask.to(torch_device)          with torch.no_grad():             logits = model(input_values, atten...

[View in documentation](test_modeling_hubert.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...ng_groups=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_dropout_prob=0.1,  # this is mo...

[View in documentation](test_modeling_hubert.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 5

Context: ...alse,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_hubert.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...ernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,     ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...         num_conv_pos_embedding_groups=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_...

[View in documentation](test_modeling_hubert.py_docs.md)

### `num_samples`

Occurrences: 5

Context: ...ittest.TestCase):     def _load_datasamples(self, num_samples):         from datasets import load_dataset      ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...ze)         inputs_dict["attention_mask"] = torch.ones_like(inputs_dict["attention_mask"])         inputs_dic...

[View in documentation](test_modeling_hubert.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...config.output_hidden_states = True         config.output_attentions = True          # force eager attention to suppor...

[View in documentation](test_modeling_hubert.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...are_config_and_inputs_for_common()         config.output_hidden_states = True         config.output_attentions = True   ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `output_lengths`

Occurrences: 4

Context: ...torch.long, device=torch_device         )         output_lengths = model._get_feat_extract_output_lengths(input_le...

[View in documentation](test_modeling_hubert.py_docs.md)

### `output_logits`

Occurrences: 5

Context: ... input_data = self._load_superb("si", 4)          output_logits = []         with torch.no_grad():             fo...

[View in documentation](test_modeling_hubert.py_docs.md)

### `output_seq_length`

Occurrences: 7

Context: ...le_layer_norm         self.scope = scope          output_seq_length = self.seq_length         for kernel, stride in z...

[View in documentation](test_modeling_hubert.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... HubertModel) if is_torch_available() else ()     pipeline_model_mapping = (         {             "audio-classification":...

[View in documentation](test_modeling_hubert.py_docs.md)

### `predicted_ids`

Occurrences: 8

Context: ...s, attention_mask=attention_mask).logits          predicted_ids = torch.argmax(logits, dim=-1)         predicted_...

[View in documentation](test_modeling_hubert.py_docs.md)

### `predicted_ids_action`

Occurrences: 2

Context: ...attention_mask)          predicted_logits_action, predicted_ids_action = torch.max(outputs.logits[:, :6], dim=-1)       ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `predicted_ids_location`

Occurrences: 2

Context: ...6:20], dim=-1)         predicted_logits_location, predicted_ids_location = torch.max(outputs.logits[:, 20:24], dim=-1)    ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `predicted_ids_object`

Occurrences: 2

Context: ...[:, :6], dim=-1)         predicted_logits_object, predicted_ids_object = torch.max(outputs.logits[:, 6:20], dim=-1)     ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `predicted_logits`

Occurrences: 6

Context: ...ut_values, attention_mask=attention_mask)         predicted_logits, predicted_ids = torch.max(outputs.logits, dim=-1...

[View in documentation](test_modeling_hubert.py_docs.md)

### `predicted_logits_action`

Occurrences: 2

Context: ...t_values, attention_mask=attention_mask)          predicted_logits_action, predicted_ids_action = torch.max(outputs.logits[...

[View in documentation](test_modeling_hubert.py_docs.md)

### `predicted_logits_location`

Occurrences: 2

Context: ...orch.max(outputs.logits[:, 6:20], dim=-1)         predicted_logits_location, predicted_ids_location = torch.max(outputs.logit...

[View in documentation](test_modeling_hubert.py_docs.md)

### `predicted_logits_object`

Occurrences: 2

Context: ... torch.max(outputs.logits[:, :6], dim=-1)         predicted_logits_object, predicted_ids_object = torch.max(outputs.logits[...

[View in documentation](test_modeling_hubert.py_docs.md)

### `predicted_trans`

Occurrences: 2

Context: ...dicted_ids = torch.argmax(logits, dim=-1)         predicted_trans = processor.batch_decode(predicted_ids)          ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 15

Context: ...oder_seq_length = self.output_seq_length      def prepare_config_and_inputs(self):         input_values = floats_tensor([self...

[View in documentation](test_modeling_hubert.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...      model(input_values, labels=labels)      def prepare_config_and_inputs_for_common(self):         config, input_values, attention_ma...

[View in documentation](test_modeling_hubert.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rt model."""  import math import unittest  import pytest  from transformers import HubertConfig, is_torch_...

[View in documentation](test_modeling_hubert.py_docs.md)

### `quantizer_model_name`

Occurrences: 1

Context: ...der.by_name(dense_model_name='mhubert-base-25hz', quantizer_model_name='kmeans',         # vocab_size=500, deduplicate=F...

[View in documentation](test_modeling_hubert.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_hubert.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ..._available from transformers.testing_utils import require_torch, require_torchcodec, slow, torch_device  from ......

[View in documentation](test_modeling_hubert.py_docs.md)

### `require_torchcodec`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torchcodec, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_hubert.py_docs.md)

### `retain_grad`

Occurrences: 4

Context: ...ns = outputs.attentions[0]          hidden_states.retain_grad()         attentions.retain_grad()          outpu...

[View in documentation](test_modeling_hubert.py_docs.md)

### `retain_graph`

Occurrences: 2

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(hidden_states...

[View in documentation](test_modeling_hubert.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...ples(2)          inputs = processor(input_speech, return_tensors="pt", padding=True)          input_values = input...

[View in documentation](test_modeling_hubert.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_hubert.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         seq_length=1024,  # speech is longer         is_training=Fal...

[View in documentation](test_modeling_hubert.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...ask_indices(self):         batch_size = 4         sequence_length = 60         mask_prob = 0.5         mask_length ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `setUp`

Occurrences: 2

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = HubertModelTes...

[View in documentation](test_modeling_hubert.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id").filter(             lambda x: x["...

[View in documentation](test_modeling_hubert.py_docs.md)

### `sum_loss`

Occurrences: 2

Context: ...  model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_hubert.py_docs.md)

### `superb_dummy`

Occurrences: 1

Context: ... load_dataset          ds = load_dataset("anton-l/superb_dummy", task, split="test")          return ds[:num_sam...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_batched_inference`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_batched_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_compute_mask_indices`

Occurrences: 1

Context: ...class HubertUtilsTest(unittest.TestCase):     def test_compute_mask_indices(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_compute_mask_indices_overlap`

Occurrences: 1

Context: ...ence_length for _ in range(batch_size)])      def test_compute_mask_indices_overlap(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...nfig_class=HubertConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ..., require_torchcodec, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_ctc_loss_inference`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_ctc_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_ctc_train`

Occurrences: 2

Context: ..._seq_classifier_loss(*config_and_inputs)      def test_ctc_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 2

Context: ...eed forward chunking is not implemented")     def test_feed_forward_chunking(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_forward_signature`

Occurrences: 2

Context: ...kip(reason="Hubert has no inputs_embeds")     def test_forward_signature(self):         pass      # Hubert cannot resize t...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_inference_ctc_batched`

Occurrences: 1

Context: ..."test")          return ds[:num_samples]      def test_inference_ctc_batched(self):         model = HubertForCTC.from_pretrain...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_inference_distilhubert`

Occurrences: 1

Context: ..., expected_logits, rtol=1e-1, atol=1e-1)      def test_inference_distilhubert(self):         model = HubertModel.from_pretraine...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_inference_emotion_recognition`

Occurrences: 1

Context: ...gits, expected_logits, rtol=10, atol=10)      def test_inference_emotion_recognition(self):         model = HubertForSequenceClassific...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_inference_hubert_25hz`

Occurrences: 1

Context: ...puts.sum() - expected_output_sum) < 0.1)      def test_inference_hubert_25hz(self):         model = HubertModel.from_pretraine...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_inference_intent_classification`

Occurrences: 1

Context: ..., expected_logits, rtol=3e-2, atol=3e-2)      def test_inference_intent_classification(self):         model = HubertForSequenceClassific...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_inference_keyword_spotting`

Occurrences: 1

Context: ...redicted_trans, EXPECTED_TRANSCRIPTIONS)      def test_inference_keyword_spotting(self):         model = HubertForSequenceClassific...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_inference_speaker_identification`

Occurrences: 1

Context: ...d_logits_location, rtol=3e-1, atol=3e-1)      def test_inference_speaker_identification(self):         model = HubertForSequenceClassific...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_inputs_embeds`

Occurrences: 2

Context: ...kip(reason="Hubert has no inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="H...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_labels_out_of_vocab`

Occurrences: 2

Context: ..._classifier_training(*config_and_inputs)      def test_labels_out_of_vocab(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 2

Context: ...d_chunking(self):         pass      @slow     def test_model_from_pretrained(self):         model = HubertModel.from_pretraine...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...kip(reason="Hubert has no inputs_embeds")     def test_model_get_set_embeddings(self):         pass      def test_retain_grad_hid...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_modeling_common`

Occurrences: 3

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 2

Context: ...reason="Hubert has no tokens embeddings")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip(reason="H...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...l_get_set_embeddings(self):         pass      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_seq_classifier_loss_inference`

Occurrences: 2

Context: ...ester.check_ctc_loss(*config_and_inputs)      def test_seq_classifier_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_hubert.py_docs.md)

### `test_seq_classifier_train`

Occurrences: 2

Context: ...r.check_ctc_training(*config_and_inputs)      def test_seq_classifier_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_hubert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ubertConfig, is_torch_available from transformers.testing_utils import require_torch, require_torchcodec, slow, t...

[View in documentation](test_modeling_hubert.py_docs.md)

### `torch`

Occurrences: 69

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         HubertFor...

[View in documentation](test_modeling_hubert.py_docs.md)

### `torch_device`

Occurrences: 45

Context: ...s import require_torch, require_torchcodec, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_hubert.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... import math import unittest  import pytest  from transformers import HubertConfig, is_torch_available from tran...

[View in documentation](test_modeling_hubert.py_docs.md)

### `transformers.models.hubert.modeling_hubert`

Occurrences: 1

Context: ...ractor,         Wav2Vec2Processor,     )     from transformers.models.hubert.modeling_hubert import _compute_mask_indices   class HubertModelT...

[View in documentation](test_modeling_hubert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mers import HubertConfig, is_torch_available from transformers.testing_utils import require_torch, require_torchcodec, slow, t...

[View in documentation](test_modeling_hubert.py_docs.md)

### `unittest`

Occurrences: 15

Context: ... the PyTorch Hubert model."""  import math import unittest  import pytest  from transformers import HubertCo...

[View in documentation](test_modeling_hubert.py_docs.md)

### `unmasked_loss`

Occurrences: 3

Context: ...ttention_mask, labels=labels).loss.item()         unmasked_loss = model(input_values, labels=labels).loss.item() ...

[View in documentation](test_modeling_hubert.py_docs.md)

### `vocab_size`

Occurrences: 11

Context: ...t="gelu",         initializer_range=0.02,         vocab_size=32,         do_stable_layer_norm=False,         s...

[View in documentation](test_modeling_hubert.py_docs.md)

### `weight_g`

Occurrences: 6

Context: ...odule.weight.fill_(3)         if hasattr(module, "weight_g") and module.weight_g is not None:             mo...

[View in documentation](test_modeling_hubert.py_docs.md)

### `weight_v`

Occurrences: 6

Context: ...eight_g.data.fill_(3)         if hasattr(module, "weight_v") and module.weight_v is not None:             mo...

[View in documentation](test_modeling_hubert.py_docs.md)

