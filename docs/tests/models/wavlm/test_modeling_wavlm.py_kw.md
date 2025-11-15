# Keywords: test_modeling_wavlm.py

**File**: `tests/models/wavlm/test_modeling_wavlm.py`
**Keywords extracted**: 148

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `CosineSimilarity`

Occurrences: 1

Context: ...mbeddings, dim=-1)          cosine_sim = torch.nn.CosineSimilarity(dim=-1)         # id10002 vs id10002         self...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...tions under the License. """Testing suite for the PyTorch WavLM model."""  import math import unittest  imp...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (WavLMForCTC,...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...fig.vocab_size + 100)          with pytest.raises(ValueError):             model(input_values, labels=labels) ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `WavLMConfig`

Occurrences: 3

Context: ...ets import load_dataset  from transformers import WavLMConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `WavLMModelIntegrationTest`

Occurrences: 1

Context: ...   @require_torch @require_torchaudio @slow class WavLMModelIntegrationTest(unittest.TestCase):     def _load_datasamples(sel...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `WavLMModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class WavLMModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `WavLMModelTester`

Occurrences: 2

Context: ...avLMForXVector,         WavLMModel,     )   class WavLMModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...vLMModel,     )   class WavLMModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `_load_datasamples`

Occurrences: 3

Context: ...MModelIntegrationTest(unittest.TestCase):     def _load_datasamples(self, num_samples):         ds = load_dataset("hf...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `_load_superb`

Occurrences: 3

Context: ...urn [x["array"] for x in speech_samples]      def _load_superb(self, task, num_samples):         ds = load_datas...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `_mock_init_weights`

Occurrences: 1

Context: ...    # overwrite from test_modeling_common     def _mock_init_weights(self, module):         if hasattr(module, "weight...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (WavLMForCTC, WavLMModel, WavLMForAud...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...0.0059, 0.0605]]]         )         torch.testing.assert_close(hidden_states_slice, EXPECTED_HIDDEN_STATES_SLICE...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `attention_mask`

Occurrences: 39

Context: ....batch_size, self.seq_length], scale=1.0)         attention_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=1024,  # speech is longer ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `check_ctc_loss`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def check_ctc_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `check_ctc_training`

Occurrences: 2

Context: ...assertTrue(masked_loss != unmasked_loss)      def check_ctc_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `check_labels_out_of_vocab`

Occurrences: 2

Context: ....assertTrue(len(outputs.attentions) > 0)      def check_labels_out_of_vocab(self, config, input_values, *args):         model...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `check_output_attentions`

Occurrences: 2

Context: ...f(loss).item())          loss.backward()      def check_output_attentions(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `check_seq_classifier_loss`

Occurrences: 2

Context: ...assertTrue(isinstance(mean_loss, float))      def check_seq_classifier_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `check_seq_classifier_training`

Occurrences: 2

Context: ...f(loss).item())          loss.backward()      def check_seq_classifier_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=WavLMConfig, hidden_size=37)      def test_config...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...odel_tester = WavLMModelTester(self)         self.config_tester = ConfigTester(self, config_class=WavLMConfig, hi...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `conv_bias`

Occurrences: 5

Context: ...(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,       ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `conv_dim`

Occurrences: 5

Context: ...,         feat_extract_activation="gelu",         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),     ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `conv_kernel`

Occurrences: 6

Context: ..., 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_c...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `conv_stride`

Occurrences: 6

Context: ...on="gelu",         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),        ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `cosine_sim`

Occurrences: 4

Context: ...al.normalize(outputs.embeddings, dim=-1)          cosine_sim = torch.nn.CosineSimilarity(dim=-1)         # id1...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...t_dim=self.xvector_output_dim,         )      def create_and_check_model(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 2

Context: ...[i, input_lengths[i] :] = 0          model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, at...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 2

Context: ...elf, config, input_values, *args):         config.ctc_zero_infinity = True         model = WavLMForCTC(config=config)...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...  import math import unittest  import pytest from datasets import load_dataset  from transformers import Wav...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 3

Context: ...alizer_range=0.02,         vocab_size=32,         do_stable_layer_norm=False,         tdnn_dim=(32, 32),         tdnn_ke...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ... = int(math.ceil(output_seq_length))         self.encoder_seq_length = self.output_seq_length      def prepare_config_...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `expected_logits`

Occurrences: 2

Context: ...        # s3prl logits for the same batch         expected_logits = torch.tensor(             [                 [[-...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `feat_extract_activation`

Occurrences: 5

Context: ...group",         feat_extract_dropout=0.0,         feat_extract_activation="gelu",         conv_dim=(32, 32, 32),         co...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `feat_extract_dropout`

Occurrences: 5

Context: ...ze=16,         feat_extract_norm="group",         feat_extract_dropout=0.0,         feat_extract_activation="gelu",     ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `feat_extract_norm`

Occurrences: 5

Context: ...s_training=False,         hidden_size=16,         feat_extract_norm="group",         feat_extract_dropout=0.0,       ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...rosoft/wavlm-base-plus").to(torch_device)         feature_extractor = Wav2Vec2FeatureExtractor.from_pretrained(      ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `freeze_base_model`

Occurrences: 1

Context: ...rything but the classification head         model.freeze_base_model()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 1

Context: ...)          # freeze feature encoder         model.freeze_feature_encoder()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...from_pretrained(self):         model = WavLMModel.from_pretrained("microsoft/wavlm-base-plus")         self.assertI...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size, self.seq_length])          config = self.get_config()          return config, input_values, attention...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         v...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         hidden_dropout_prob=0.1,  # this is most likely not correctly set yet...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...eech is longer         is_training=False,         hidden_size=16,         feat_extract_norm="group",         fe...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...]          # Encoder-/Decoder-only models         hidden_states = outputs.hidden_states[0]         hidden_states....

[View in documentation](test_modeling_wavlm.py_docs.md)

### `hidden_states_slice`

Occurrences: 4

Context: ...evice)          with torch.no_grad():             hidden_states_slice = (                 model(input_values, attention...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         vocab_size=32,         do_stable_la...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `input_data`

Occurrences: 4

Context: ...retrained("microsoft/wavlm-base-plus-sd")         input_data = self._load_superb("sd", 4)         inputs = pro...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...ef test_inputs_embeds(self):         pass      # `input_ids` is renamed to `input_values`     @unittest.skip(...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `input_lengths`

Occurrences: 20

Context: ..., device=torch_device, dtype=torch.long)          input_lengths = [input_values.shape[-1] // i for i in [4, 2, 1]...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `input_speech`

Occurrences: 4

Context: ...s", return_attention_mask=True         )          input_speech = self._load_datasamples(2)          inputs = fea...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `input_values`

Occurrences: 65

Context: ...     def prepare_config_and_inputs(self):         input_values = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `inputs_dict`

Occurrences: 8

Context: ...n_mask = self.prepare_config_and_inputs()         inputs_dict = {"input_values": input_values, "attention_mask"...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ..._inputs)      @unittest.skip(reason="WavLM has no inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...this is most likely not correctly set yet         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_a...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ad_dataset  from transformers import WavLMConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     seq_length=1024,  # speech is longer         is_training=False,         hidden_size=16,         feat_extra...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.output_seq_length, ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...tly set yet         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initiali...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...port unittest  import pytest from datasets import load_dataset  from transformers import WavLMConfig, is_torch_a...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `masked_loss`

Occurrences: 3

Context: ...ttention_mask[i, input_lengths[i] :] = 0          masked_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `masked_spec_embed`

Occurrences: 3

Context: ...vectors.data.fill_(3)         if hasattr(module, "masked_spec_embed") and module.masked_spec_embed is not None:      ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `math`

Occurrences: 2

Context: ...ing suite for the PyTorch WavLM model."""  import math import unittest  import pytest from datasets impo...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `max_length_labels`

Occurrences: 8

Context: ...values.shape[-1] // i for i in [4, 2, 1]]         max_length_labels = model._get_feat_extract_output_lengths(torch.te...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `mean_loss`

Occurrences: 2

Context: ... model.config.ctc_loss_reduction = "mean"         mean_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...ferent heads yield the same functionality         model_class = self.all_model_classes[0]         model = model...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `model_tester`

Occurrences: 17

Context: ... else {}     )      def setUp(self):         self.model_tester = WavLMModelTester(self)         self.config_test...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...tention_mask.to(torch_device)          with torch.no_grad():             hidden_states_slice = (           ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...ng_groups=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_dropout_prob=0.1,  # this is mo...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 5

Context: ...alse,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...ernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,     ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...sk)         # labels is a one-hot array of shape (num_frames, num_speakers)         labels = (outputs.logits >...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...         num_conv_pos_embedding_groups=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `num_samples`

Occurrences: 5

Context: ...ittest.TestCase):     def _load_datasamples(self, num_samples):         ds = load_dataset("hf-internal-testing/...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `num_speakers`

Occurrences: 1

Context: ...# labels is a one-hot array of shape (num_frames, num_speakers)         labels = (outputs.logits > 0).long()    ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ze)         inputs_dict["attention_mask"] = torch.ones_like(inputs_dict["attention_mask"])         inputs_dic...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...odel(input_values, attention_mask=attention_mask, output_attentions=True)         self.parent.assertTrue(len(outputs....

[View in documentation](test_modeling_wavlm.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.output_hidden_states = True         config.output_attentions = True   ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ...torch.long, device=torch_device         )         output_lengths = model._get_feat_extract_output_lengths(input_le...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `output_seq_length`

Occurrences: 7

Context: ...or_output_dim         self.scope = scope          output_seq_length = self.seq_length         for kernel, stride in z...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "audio-classification":...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...oder_seq_length = self.output_seq_length      def prepare_config_and_inputs(self):         input_values = floats_tensor([self...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...      model(input_values, labels=labels)      def prepare_config_and_inputs_for_common(self):         config, input_values, attention_ma...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...LM model."""  import math import unittest  import pytest from datasets import load_dataset  from transform...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, require_torchaudio, slow, torch_device  from ......

[View in documentation](test_modeling_wavlm.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torchaudio, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `retain_grad`

Occurrences: 1

Context: ... = outputs.hidden_states[0]         hidden_states.retain_grad()          output.flatten()[0].backward(retain_gr...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(hidden_states...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `return_attention_mask`

Occurrences: 2

Context: ...trained(             "microsoft/wavlm-base-plus", return_attention_mask=True         )          input_speech = self._load...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...         inputs = feature_extractor(input_speech, return_tensors="pt", padding=True)          input_values = input...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...ata["speech"], return_tensors="pt", padding=True, sampling_rate=16_000)          input_values = inputs.input_valu...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         seq_length=1024,  # speech is longer         is_training=Fal...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = WavLMModelTest...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id").filter(             lambda x: x["...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `sum_loss`

Occurrences: 2

Context: ...  model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `superb_dummy`

Occurrences: 1

Context: ... num_samples):         ds = load_dataset("anton-l/superb_dummy", task, split="test")          return ds[:num_sam...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `tdnn_dilation`

Occurrences: 5

Context: ...dim=(32, 32),         tdnn_kernel=(3, 3),         tdnn_dilation=(1, 1),         xvector_output_dim=32,         sc...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `tdnn_dim`

Occurrences: 5

Context: ...e=32,         do_stable_layer_norm=False,         tdnn_dim=(32, 32),         tdnn_kernel=(3, 3),         tdn...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `tdnn_kernel`

Occurrences: 5

Context: ...er_norm=False,         tdnn_dim=(32, 32),         tdnn_kernel=(3, 3),         tdnn_dilation=(1, 1),         xve...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...onfig_class=WavLMConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ..., require_torchaudio, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_ctc_loss_inference`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_ctc_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_ctc_train`

Occurrences: 1

Context: ..._seq_classifier_loss(*config_and_inputs)      def test_ctc_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...d chunking is not implemented for WavLM")     def test_feed_forward_chunking(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...est.skip(reason="WavLM has no input_ids")     def test_forward_signature(self):         pass      @unittest.skip(reason="W...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_inference_base`

Occurrences: 1

Context: ..."test")          return ds[:num_samples]      def test_inference_base(self):         model = WavLMModel.from_pretrained...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_inference_diarization`

Occurrences: 1

Context: ...DDEN_STATES_SLICE, rtol=5e-2, atol=5e-2)      def test_inference_diarization(self):         model = WavLMForAudioFrameClassifi...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_inference_large`

Occurrences: 1

Context: ...DDEN_STATES_SLICE, rtol=5e-2, atol=5e-2)      def test_inference_large(self):         model = WavLMModel.from_pretrained...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_inference_speaker_verification`

Occurrences: 1

Context: ..., expected_logits, rtol=1e-2, atol=1e-2)      def test_inference_speaker_verification(self):         model = WavLMForXVector.from_pretr...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...skip(reason="WavLM has no inputs_embeds")     def test_inputs_embeds(self):         pass      # `input_ids` is renamed...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_labels_out_of_vocab`

Occurrences: 1

Context: ...ck_output_attentions(*config_and_inputs)      def test_labels_out_of_vocab(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...d_chunking(self):         pass      @slow     def test_model_from_pretrained(self):         model = WavLMModel.from_pretrained...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...ze_tokens_embeddings(self):         pass      def test_model_get_set_embeddings(self):         pass      # WavLM uses PyTorch's m...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_output_attentions`

Occurrences: 1

Context: ..._classifier_training(*config_and_inputs)      def test_output_attentions(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...p(reason="WavLM has no token embeddings")     def test_resize_tokens_embeddings(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...thus can't retain gradients on attentions     def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_seq_classifier_loss_inference`

Occurrences: 1

Context: ...ester.check_ctc_loss(*config_and_inputs)      def test_seq_classifier_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `test_seq_classifier_train`

Occurrences: 1

Context: ...r.check_ctc_training(*config_and_inputs)      def test_seq_classifier_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...WavLMConfig, is_torch_available from transformers.testing_utils import require_torch, require_torchaudio, slow, t...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `torch`

Occurrences: 26

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         Wav2Vec2F...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `torch_device`

Occurrences: 26

Context: ...s import require_torch, require_torchaudio, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...rt pytest from datasets import load_dataset  from transformers import WavLMConfig, is_torch_available from trans...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rmers import WavLMConfig, is_torch_available from transformers.testing_utils import require_torch, require_torchaudio, slow, t...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...r the PyTorch WavLM model."""  import math import unittest  import pytest from datasets import load_dataset ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `unmasked_loss`

Occurrences: 3

Context: ...ttention_mask, labels=labels).loss.item()         unmasked_loss = model(input_values, labels=labels).loss.item() ...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...t="gelu",         initializer_range=0.02,         vocab_size=32,         do_stable_layer_norm=False,         t...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `weight_g`

Occurrences: 3

Context: ...odule.weight.fill_(3)         if hasattr(module, "weight_g") and module.weight_g is not None:             mo...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `weight_v`

Occurrences: 3

Context: ...eight_g.data.fill_(3)         if hasattr(module, "weight_v") and module.weight_v is not None:             mo...

[View in documentation](test_modeling_wavlm.py_docs.md)

### `xvector_output_dim`

Occurrences: 5

Context: ...nel=(3, 3),         tdnn_dilation=(1, 1),         xvector_output_dim=32,         scope=None,     ):         self.paren...

[View in documentation](test_modeling_wavlm.py_docs.md)

