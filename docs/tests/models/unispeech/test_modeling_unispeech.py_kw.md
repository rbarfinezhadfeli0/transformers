# Keywords: test_modeling_unispeech.py

**File**: `tests/models/unispeech/test_modeling_unispeech.py`
**Keywords extracted**: 162

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch UniSpeech model."""  import math import unittest ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (UniSpeechFor...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `UniSpeech`

Occurrences: 7

Context: ...der the License. """Testing suite for the PyTorch UniSpeech model."""  import math import unittest  import nu...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `UniSpeechConfig`

Occurrences: 3

Context: ...ets import load_dataset  from transformers import UniSpeechConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `UniSpeechForPreTraining`

Occurrences: 3

Context: ...formers import (         UniSpeechForCTC,         UniSpeechForPreTraining,         UniSpeechForSequenceClassification,     ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `UniSpeechForSequenceClassification`

Occurrences: 5

Context: ...hForCTC,         UniSpeechForPreTraining,         UniSpeechForSequenceClassification,         UniSpeechModel,         Wav2Vec2FeatureE...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `UniSpeechGumbelVectorQuantizer`

Occurrences: 1

Context: ...The `codevector_idx` computed with `argmax()` in `UniSpeechGumbelVectorQuantizer.forward` is not stable."     )     def test_batch...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `UniSpeechModel`

Occurrences: 6

Context: ...      UniSpeechForSequenceClassification,         UniSpeechModel,         Wav2Vec2FeatureExtractor,         Wav2Ve...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `UniSpeechModelIntegrationTest`

Occurrences: 1

Context: ...   @require_torch @require_torchcodec @slow class UniSpeechModelIntegrationTest(unittest.TestCase):     def _load_datasamples(sel...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `UniSpeechModelTester`

Occurrences: 2

Context: ...tractor,         Wav2Vec2Processor,     )   class UniSpeechModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `UniSpeechRobustModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class UniSpeechRobustModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...fig.vocab_size + 100)          with pytest.raises(ValueError):             model(input_values, labels=labels) ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ssor,     )   class UniSpeechModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `_load_datasamples`

Occurrences: 2

Context: ...hModelIntegrationTest(unittest.TestCase):     def _load_datasamples(self, num_samples):         ds = load_dataset("hf...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `_load_superb`

Occurrences: 1

Context: ...urn [x["array"] for x in speech_samples]      def _load_superb(self, task, num_samples):         ds = load_datas...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `_mock_init_weights`

Occurrences: 1

Context: ...    # overwrite from test_modeling_common     def _mock_init_weights(self, module):         if hasattr(module, "weight...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (UniSpeechForCTC, UniSpeechModel, Uni...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...       )         # fmt: on          torch.testing.assert_close(cosine_sim[:, :5], expected_cosine_sim_slice, rto...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `attention_mask`

Occurrences: 32

Context: ....batch_size, self.seq_length], scale=1.0)         attention_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `batch_duration_in_seconds`

Occurrences: 6

Context: ...h", return_attention_mask=True         )          batch_duration_in_seconds = [1, 3, 2, 6]         input_features = [np.rando...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `batch_output`

Occurrences: 2

Context: ...model(input_slice).last_hidden_state              batch_output = batch_outputs[i : i + 1, : output.shape[1]]    ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `batch_outputs`

Occurrences: 2

Context: ...ention_mask[i, input_lengths[i] :] = 0.0          batch_outputs = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=1024,  # speech is longer ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `check_ctc_loss`

Occurrences: 2

Context: ...lclose(output, batch_output, atol=1e-3))      def check_ctc_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `check_ctc_training`

Occurrences: 2

Context: ...assertTrue(masked_loss != unmasked_loss)      def check_ctc_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `check_labels_out_of_vocab`

Occurrences: 2

Context: ...f(loss).item())          loss.backward()      def check_labels_out_of_vocab(self, config, input_values, *args):         model...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `check_seq_classifier_loss`

Occurrences: 2

Context: ...assertTrue(isinstance(mean_loss, float))      def check_seq_classifier_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `check_seq_classifier_training`

Occurrences: 2

Context: ...f(loss).item())          loss.backward()      def check_seq_classifier_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `codevector_idx`

Occurrences: 1

Context: ...inputs)      @is_flaky(         description="The `codevector_idx` computed with `argmax()` in `UniSpeechGumbelVect...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=UniSpeechConfig, hidden_size=37)      def test_co...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ... do_stable_layer_norm=True         )         self.config_tester = ConfigTester(self, config_class=UniSpeechConfig...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `conv_bias`

Occurrences: 5

Context: ...(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,       ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `conv_dim`

Occurrences: 5

Context: ...,         feat_extract_activation="gelu",         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),     ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `conv_kernel`

Occurrences: 6

Context: ..., 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_c...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `conv_stride`

Occurrences: 7

Context: ...on="gelu",         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),        ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `cosine_sim`

Occurrences: 3

Context: ...   )          # compute cosine similarity         cosine_sim = torch.cosine_similarity(outputs.projected_state...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `cosine_similarity`

Occurrences: 1

Context: ...pute cosine similarity         cosine_sim = torch.cosine_similarity(outputs.projected_states, outputs.projected_quant...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `create_and_check_batch_inference`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def create_and_check_batch_inference(self, config, input_values, *args):         # tes...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...   vocab_size=self.vocab_size,         )      def create_and_check_model(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 2

Context: ...[i, input_lengths[i] :] = 0          model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, at...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 2

Context: ...elf, config, input_values, *args):         config.ctc_zero_infinity = True         model = UniSpeechForCTC(config=con...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...t unittest  import numpy as np import pytest from datasets import load_dataset  from transformers import Uni...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 4

Context: ...alizer_range=0.02,         vocab_size=32,         do_stable_layer_norm=False,         scope=None,     ):         self.pa...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ... = int(math.ceil(output_seq_length))         self.encoder_seq_length = self.output_seq_length      def prepare_config_...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `expected_cosine_sim_slice`

Occurrences: 2

Context: ...ine_sim.mean() > 0.5)          # fmt: off         expected_cosine_sim_slice = torch.tensor(             [[0.8290, 0.8335, 0.8...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `feat_extract_activation`

Occurrences: 5

Context: ...group",         feat_extract_dropout=0.0,         feat_extract_activation="gelu",         conv_dim=(32, 32, 32),         co...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `feat_extract_dropout`

Occurrences: 5

Context: ...ze=16,         feat_extract_norm="group",         feat_extract_dropout=0.0,         feat_extract_activation="gelu",     ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `feat_extract_norm`

Occurrences: 6

Context: ...s_training=False,         hidden_size=16,         feat_extract_norm="group",         feat_extract_dropout=0.0,       ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `feature_extractor`

Occurrences: 5

Context: ...t_features, padding=True, sampling_rate=processor.feature_extractor.sampling_rate, return_tensors="pt"         )     ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `freeze_base_model`

Occurrences: 1

Context: ...rything but the classification head         model.freeze_base_model()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 1

Context: ...)          # freeze feature encoder         model.freeze_feature_encoder()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...e_prob_ctc(self):         model = UniSpeechForCTC.from_pretrained(             "hf-internal-testing/tiny-random-uni...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size, self.seq_length])          config = self.get_config()          return config, input_values, attention...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `group_norm`

Occurrences: 1

Context: ...   # test does not pass for models making use of `group_norm`         # check: https://github.com/pytorch/fair...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         v...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         hidden_dropout_prob=0.1,  # this is most likely not correctly set yet...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...eech is longer         is_training=False,         hidden_size=16,         feat_extract_norm="group",         fe...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...]          # Encoder-/Decoder-only models         hidden_states = outputs.hidden_states[0]         attentions = o...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         vocab_size=32,         do_stable_la...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `input_features`

Occurrences: 6

Context: ... batch_duration_in_seconds = [1, 3, 2, 6]         input_features = [np.random.random(16_000 * s) for s in batch_du...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ef test_inputs_embeds(self):         pass      # `input_ids` is renamed to `input_values`     @unittest.skip(...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `input_lengths`

Occurrences: 25

Context: ..., device=torch_device, dtype=torch.bool)          input_lengths = [input_values.shape[-1] // i for i in [4, 2, 1]...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `input_slice`

Occurrences: 2

Context: ...or i in range(input_values.shape[0]):             input_slice = input_values[i : i + 1, : input_lengths[i]]    ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `input_speech`

Occurrences: 2

Context: ...rained("facebook/wav2vec2-large-xlsr-53")         input_speech = self._load_datasamples(2)          inputs_dict ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `input_values`

Occurrences: 67

Context: ...     def prepare_config_and_inputs(self):         input_values = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `inputs_dict`

Occurrences: 11

Context: ...n_mask = self.prepare_config_and_inputs()         inputs_dict = {"input_values": input_values, "attention_mask"...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ...vocab(*config_and_inputs)      # UniSpeech has no inputs_embeds     @unittest.skip(reason="UniSpeech has no input...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...this is most likely not correctly set yet         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_a...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ..._available from transformers.testing_utils import is_flaky, require_torch, require_torchcodec, slow, torch_d...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ataset  from transformers import UniSpeechConfig, is_torch_available from transformers.testing_utils import is_flaky, ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     seq_length=1024,  # speech is longer         is_training=False,         hidden_size=16,         feat_extra...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.output_seq_length, ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...tly set yet         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initiali...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...rt numpy as np import pytest from datasets import load_dataset  from transformers import UniSpeechConfig, is_tor...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...          with torch.no_grad():             torch.manual_seed(0)             outputs = model(                 i...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `mask_feature_length`

Occurrences: 2

Context: ...ng/tiny-random-unispeech", mask_feature_prob=0.2, mask_feature_length=2         )         model.to(torch_device).train(...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `mask_feature_prob`

Occurrences: 2

Context: ...     "hf-internal-testing/tiny-random-unispeech", mask_feature_prob=0.2, mask_feature_length=2         )         mode...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `mask_time_length`

Occurrences: 2

Context: ...sting/tiny-random-unispeech", mask_time_prob=0.2, mask_time_length=2         )         model.to(torch_device).train(...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `mask_time_prob`

Occurrences: 2

Context: ...     "hf-internal-testing/tiny-random-unispeech", mask_time_prob=0.2, mask_time_length=2         )         model.t...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `masked_loss`

Occurrences: 3

Context: ...ttention_mask[i, input_lengths[i] :] = 0          masked_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `masked_spec_embed`

Occurrences: 3

Context: ...vectors.data.fill_(3)         if hasattr(module, "masked_spec_embed") and module.masked_spec_embed is not None:      ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `math`

Occurrences: 2

Context: ...suite for the PyTorch UniSpeech model."""  import math import unittest  import numpy as np import pytest...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `max_length_labels`

Occurrences: 8

Context: ...values.shape[-1] // i for i in [4, 2, 1]]         max_length_labels = model._get_feat_extract_output_lengths(torch.te...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `mean_loss`

Occurrences: 2

Context: ... model.config.ctc_loss_reduction = "mean"         mean_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...ferent heads yield the same functionality         model_class = self.all_model_classes[0]         model = model...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `model_tester`

Occurrences: 17

Context: ... else {}     )      def setUp(self):         self.model_tester = UniSpeechModelTester(             self, conv_st...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...n_tensors="pt", padding=True)          with torch.no_grad():             torch.manual_seed(0)             o...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...ng_groups=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_dropout_prob=0.1,  # this is mo...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 5

Context: ...alse,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...ernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,     ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...         num_conv_pos_embedding_groups=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `num_samples`

Occurrences: 5

Context: ...ittest.TestCase):     def _load_datasamples(self, num_samples):         ds = load_dataset("hf-internal-testing/...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ch model."""  import math import unittest  import numpy as np import pytest from datasets import load_dat...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ze)         inputs_dict["attention_mask"] = torch.ones_like(inputs_dict["attention_mask"])         inputs_dic...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...config.output_hidden_states = True         config.output_attentions = True          # force eager attention to suppor...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.output_hidden_states = True         config.output_attentions = True   ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ...torch.long, device=torch_device         )         output_lengths = model._get_feat_extract_output_lengths(input_le...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `output_seq_length`

Occurrences: 7

Context: ...le_layer_norm         self.scope = scope          output_seq_length = self.seq_length         for kernel, stride in z...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "audio-classification":...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...oder_seq_length = self.output_seq_length      def prepare_config_and_inputs(self):         input_values = floats_tensor([self...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...      model(input_values, labels=labels)      def prepare_config_and_inputs_for_common(self):         config, input_values, attention_ma...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `projected_quantized_states`

Occurrences: 1

Context: ...sine_similarity(outputs.projected_states, outputs.projected_quantized_states, dim=-1)          # pretrained model should have ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `projected_states`

Occurrences: 1

Context: ...     cosine_sim = torch.cosine_similarity(outputs.projected_states, outputs.projected_quantized_states, dim=-1)     ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...t math import unittest  import numpy as np import pytest from datasets import load_dataset  from transform...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... from transformers.testing_utils import is_flaky, require_torch, require_torchcodec, slow, torch_device  from ......

[View in documentation](test_modeling_unispeech.py_docs.md)

### `require_torchcodec`

Occurrences: 2

Context: ...ers.testing_utils import is_flaky, require_torch, require_torchcodec, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `retain_grad`

Occurrences: 2

Context: ...ns = outputs.attentions[0]          hidden_states.retain_grad()         attentions.retain_grad()          outpu...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(hidden_states...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `return_attention_mask`

Occurrences: 3

Context: ...     "hf-internal-testing/tiny-random-unispeech", return_attention_mask=True         )          batch_duration_in_seconds...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...g_rate=processor.feature_extractor.sampling_rate, return_tensors="pt"         )          logits = model(          ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `sampling_rate`

Occurrences: 6

Context: ...cessor(             input_features, padding=True, sampling_rate=processor.feature_extractor.sampling_rate, return...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         seq_length=1024,  # speech is longer         is_training=Fal...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = UniSpeechModel...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id").filter(             lambda x: x["...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `sum_loss`

Occurrences: 2

Context: ...  model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `superb_dummy`

Occurrences: 1

Context: ... num_samples):         ds = load_dataset("anton-l/superb_dummy", task, split="test")          return ds[:num_sam...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_batched_inference`

Occurrences: 1

Context: ...     super().test_batching_equivalence()      def test_batched_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...rQuantizer.forward` is not stable."     )     def test_batching_equivalence(self):         super().test_batching_equivalence(...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...g_class=UniSpeechConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ..., require_torchcodec, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_ctc_loss_inference`

Occurrences: 1

Context: ...heck_batch_inference(*config_and_inputs)      def test_ctc_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_ctc_train`

Occurrences: 1

Context: ..._seq_classifier_loss(*config_and_inputs)      def test_ctc_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...eed forward chunking is not implemented")     def test_feed_forward_chunking(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...(reason="UniSpeech has no inputs_embeds")     def test_forward_signature(self):         pass      # UniSpeech cannot resiz...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_inference_pretraining`

Occurrences: 1

Context: ..."test")          return ds[:num_samples]      def test_inference_pretraining(self):         model = UniSpeechForPreTraining.fr...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...(reason="UniSpeech has no inputs_embeds")     def test_inputs_embeds(self):         pass      # `input_ids` is renamed...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_labels_out_of_vocab`

Occurrences: 1

Context: ..._classifier_training(*config_and_inputs)      def test_labels_out_of_vocab(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_mask_feature_prob_ctc`

Occurrences: 1

Context: ...  module.masked_spec_embed.data.fill_(3)      def test_mask_feature_prob_ctc(self):         model = UniSpeechForCTC.from_pretr...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_mask_time_feature_prob_ctc_single_batch`

Occurrences: 1

Context: ...assertEqual(logits.shape, (4, 1498, 32))      def test_mask_time_feature_prob_ctc_single_batch(self):         model = UniSpeechForCTC.from_pretr...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_mask_time_prob_ctc`

Occurrences: 1

Context: ...assertEqual(logits.shape, (4, 1498, 32))      def test_mask_time_prob_ctc(self):         model = UniSpeechForCTC.from_pretr...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...d_chunking(self):         pass      @slow     def test_model_from_pretrained(self):         model = UniSpeechModel.from_pretra...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...(reason="UniSpeech has no inputs_embeds")     def test_model_get_set_embeddings(self):         pass      def test_retain_grad_hid...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...(reason="UniSpeech has no tokens embeds")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip(reason="U...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_seq_classifier_loss_inference`

Occurrences: 1

Context: ...ester.check_ctc_loss(*config_and_inputs)      def test_seq_classifier_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `test_seq_classifier_train`

Occurrences: 1

Context: ...r.check_ctc_training(*config_and_inputs)      def test_seq_classifier_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...peechConfig, is_torch_available from transformers.testing_utils import is_flaky, require_torch, require_torchcode...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `torch`

Occurrences: 21

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         UniSpeech...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `torch_device`

Occurrences: 26

Context: ...s_flaky, require_torch, require_torchcodec, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...rt pytest from datasets import load_dataset  from transformers import UniSpeechConfig, is_torch_available from t...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...s import UniSpeechConfig, is_torch_available from transformers.testing_utils import is_flaky, require_torch, require_torchcode...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...e PyTorch UniSpeech model."""  import math import unittest  import numpy as np import pytest from datasets i...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `unmasked_loss`

Occurrences: 3

Context: ...ttention_mask, labels=labels).loss.item()         unmasked_loss = model(input_values, labels=labels).loss.item() ...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...t="gelu",         initializer_range=0.02,         vocab_size=32,         do_stable_layer_norm=False,         s...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `weight_g`

Occurrences: 3

Context: ...odule.weight.fill_(3)         if hasattr(module, "weight_g") and module.weight_g is not None:             mo...

[View in documentation](test_modeling_unispeech.py_docs.md)

### `weight_v`

Occurrences: 3

Context: ...eight_g.data.fill_(3)         if hasattr(module, "weight_v") and module.weight_v is not None:             mo...

[View in documentation](test_modeling_unispeech.py_docs.md)

