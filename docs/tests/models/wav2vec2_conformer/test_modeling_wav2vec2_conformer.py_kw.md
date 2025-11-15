# Keywords: test_modeling_wav2vec2_conformer.py

**File**: `tests/models/wav2vec2_conformer/test_modeling_wav2vec2_conformer.py`
**Keywords extracted**: 213

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Wav2Vec2-Conformer model."""  import math import ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...formerModel(config=config)          with tempfile.TemporaryDirectory() as tmpdirname:             model.save_pretraine...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ize + 100)          with self.parent.assertRaises(ValueError):             model(input_values, labels=labels) ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerConfig`

Occurrences: 4

Context: ...ets import load_dataset  from transformers import Wav2Vec2ConformerConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerModelIntegrationTest`

Occurrences: 1

Context: ...sequence_length, 1))   @require_torch @slow class Wav2Vec2ConformerModelIntegrationTest(unittest.TestCase):     def _load_datasamples(sel...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Wav2Vec2ConformerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerModelTester`

Occurrences: 2

Context: ...zer,         _compute_mask_indices,     )   class Wav2Vec2ConformerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerUtilsTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class Wav2Vec2ConformerUtilsTest(unittest.TestCase):     def test_compute_mask_ind...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...  )   class Wav2Vec2ConformerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `_load_datasamples`

Occurrences: 4

Context: ...rModelIntegrationTest(unittest.TestCase):     def _load_datasamples(self, num_samples):         ds = load_dataset("hf...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `_mock_init_weights`

Occurrences: 1

Context: ...    # overwrite from test_modeling_common     def _mock_init_weights(self, module):         if hasattr(module, "weight...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `_sample_negative_indices`

Occurrences: 3

Context: ...sformers.models.wav2vec2.modeling_wav2vec2 import _sample_negative_indices     from transformers.models.wav2vec2_conformer.m...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `adapter_output_seq_length`

Occurrences: 4

Context: ...seq_length = self.output_seq_length          self.adapter_output_seq_length = (self.output_seq_length - 1) // adapter_stride ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `adapter_stride`

Occurrences: 6

Context: ...norm=False,         num_adapter_layers=1,         adapter_stride=2,         tdnn_dim=(32, 32),         tdnn_kernel...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `add_adapter`

Occurrences: 3

Context: ...ig, input_values, attention_mask):         config.add_adapter = True         model = Wav2Vec2ConformerModel(con...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             Wav2Vec2ConformerForCTC...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `attention_mask`

Occurrences: 49

Context: ..._size, self.seq_length], self.vocab_size)         attention_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...gits, dim=-1)         predicted_trans = processor.batch_decode(predicted_ids)          EXPECTED_TRANSCRIPTIONS =...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `batch_duration_in_seconds`

Occurrences: 4

Context: ...r", return_attention_mask=True         )          batch_duration_in_seconds = [1, 3, 2, 6]         input_features = [np.rando...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `batch_size`

Occurrences: 38

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=1024,  # speech is longer ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `batch_sum`

Occurrences: 4

Context: ...gth`, but have to be smaller or equal         for batch_sum in mask.sum(axis=-1):             self.assertTrue...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `check_ctc_loss`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def check_ctc_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `check_ctc_training`

Occurrences: 2

Context: ...assertTrue(masked_loss != unmasked_loss)      def check_ctc_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `check_labels_out_of_vocab`

Occurrences: 2

Context: ...f(loss).item())          loss.backward()      def check_labels_out_of_vocab(self, config, input_values, *args):         model...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `check_seq_classifier_loss`

Occurrences: 2

Context: ...assertTrue(isinstance(mean_loss, float))      def check_seq_classifier_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `check_seq_classifier_training`

Occurrences: 2

Context: ...f(loss).item())          loss.backward()      def check_seq_classifier_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `check_xvector_training`

Occurrences: 2

Context: ...f(loss).item())          loss.backward()      def check_xvector_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `codevector_idx`

Occurrences: 1

Context: ...inputs)      @is_flaky(         description="The `codevector_idx` computed with `argmax()` in `Wav2Vec2ConformerGu...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `config_and_inputs`

Occurrences: 30

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Wav2Vec2ConformerConfig, hidden_size=37)      def...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...= Wav2Vec2ConformerModelTester(self)         self.config_tester = ConfigTester(self, config_class=Wav2Vec2Conform...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `conv_bias`

Occurrences: 5

Context: ...(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,       ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `conv_dim`

Occurrences: 5

Context: ...,         feat_extract_activation="gelu",         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),     ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `conv_kernel`

Occurrences: 6

Context: ..., 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_c...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `conv_stride`

Occurrences: 6

Context: ...on="gelu",         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),        ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `cosine_sim`

Occurrences: 2

Context: ...   )          # compute cosine similarity         cosine_sim = torch.cosine_similarity(outputs.projected_state...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `cosine_sim_masked`

Occurrences: 2

Context: ... # retrieve cosine sim of masked features         cosine_sim_masked = cosine_sim[mask_time_indices]          # ... no...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `cosine_sim_masked_rand`

Occurrences: 2

Context: ... # retrieve cosine sim of masked features         cosine_sim_masked_rand = cosine_sim_rand[mask_time_indices]          # a...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `cosine_sim_rand`

Occurrences: 2

Context: ...   )          # compute cosine similarity         cosine_sim_rand = torch.cosine_similarity(             outputs_ra...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `cosine_similarity`

Occurrences: 2

Context: ...pute cosine similarity         cosine_sim = torch.cosine_similarity(outputs.projected_states, outputs.projected_quant...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `count_dimensions_masked`

Occurrences: 3

Context: ...ask_prob = 0.05         mask_length = 10          count_dimensions_masked = 0         count_dimensions_not_masked = 0      ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `count_dimensions_not_masked`

Occurrences: 3

Context: ...= 10          count_dimensions_masked = 0         count_dimensions_not_masked = 0          for _ in range(n_trials):           ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `create_and_check_model`

Occurrences: 5

Context: ...type=position_embeddings_type,         )      def create_and_check_model(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `create_and_check_model_float16`

Occurrences: 3

Context: ...h, config.output_hidden_size),         )      def create_and_check_model_float16(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `create_and_check_model_with_adapter`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def create_and_check_model_with_adapter(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `create_and_check_model_with_adapter_for_ctc`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def create_and_check_model_with_adapter_for_ctc(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `create_and_check_model_with_adapter_proj_dim`

Occurrences: 2

Context: ...t_seq_length, self.vocab_size)         )      def create_and_check_model_with_adapter_proj_dim(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 2

Context: ...[i, input_lengths[i] :] = 0          model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, at...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 3

Context: ...elf, config, input_values, *args):         config.ctc_zero_infinity = True         model = Wav2Vec2ConformerForCTC(co...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from datasets import load_dataset  from transformers import Wav...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `do_lower_case`

Occurrences: 2

Context: ...cebook/wav2vec2-conformer-rel-pos-large-960h-ft", do_lower_case=True         )          input_speech = self._load...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 5

Context: ...ask_time_length=2,         vocab_size=32,         do_stable_layer_norm=False,         num_adapter_layers=1,         adap...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ... = int(math.ceil(output_seq_length))         self.encoder_seq_length = self.output_seq_length          self.adapter_ou...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `feat_extract_activation`

Occurrences: 5

Context: ...group",         feat_extract_dropout=0.0,         feat_extract_activation="gelu",         conv_dim=(32, 32, 32),         co...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `feat_extract_dropout`

Occurrences: 5

Context: ...ze=16,         feat_extract_norm="group",         feat_extract_dropout=0.0,         feat_extract_activation="gelu",     ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `feat_extract_norm`

Occurrences: 5

Context: ...s_training=False,         hidden_size=16,         feat_extract_norm="group",         feat_extract_dropout=0.0,       ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...t_features, padding=True, sampling_rate=processor.feature_extractor.sampling_rate, return_tensors="pt"         )     ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `feature_seq_length`

Occurrences: 2

Context: ...ze = inputs_dict["input_values"].shape[0]         feature_seq_length = int(model._get_feat_extract_output_lengths(inpu...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `features_shape`

Occurrences: 2

Context: ...s(inputs_dict["input_values"].shape[1]))          features_shape = (batch_size, feature_seq_length)          torch...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `freeze_base_model`

Occurrences: 2

Context: ...rything but the classification head         model.freeze_base_model()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 1

Context: ...)          # freeze feature encoder         model.freeze_feature_encoder()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `from_numpy`

Occurrences: 7

Context: ...th), mask_prob, mask_length)         mask = torch.from_numpy(mask).to(torch_device)          self.assertListEq...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `from_pretrained`

Occurrences: 13

Context: ...rname)             model = Wav2Vec2ConformerModel.from_pretrained(tmpdirname, dtype=torch.float16)          model.t...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size, self.seq_length])          config = self.get_config(position_embeddings_type=position_embeddings_type...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         m...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         hidden_dropout_prob=0.1,         intermediate_size=20,         layer_...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...eech is longer         is_training=False,         hidden_size=16,         feat_extract_norm="group",         fe...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...]          # Encoder-/Decoder-only models         hidden_states = outputs.hidden_states[0]         attentions = o...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `ids_tensor`

Occurrences: 8

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         mask_time_prob=0.5,         mask_ti...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `input_features`

Occurrences: 4

Context: ... batch_duration_in_seconds = [1, 3, 2, 6]         input_features = [np.random.random(16_000 * s) for s in batch_du...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...on="Wav2Vec2Conformer has input_values instead of input_ids")     def test_forward_signature(self):         p...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `input_lengths`

Occurrences: 23

Context: ..., device=torch_device, dtype=torch.long)          input_lengths = [input_values.shape[-1] // i for i in [4, 2, 1]...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `input_speech`

Occurrences: 6

Context: ...e-960h-ft", do_lower_case=True         )          input_speech = self._load_datasamples(2)          inputs = pro...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `input_values`

Occurrences: 80

Context: ...lf, position_embeddings_type="relative"):         input_values = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `inputs_dict`

Occurrences: 15

Context: ...n_mask = self.prepare_config_and_inputs()         inputs_dict = {"input_values": input_values, "attention_mask"...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ... @unittest.skip(reason="Wav2Vec2Conformer has not inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...heads=2,         hidden_dropout_prob=0.1,         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_a...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     is_flaky,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...from transformers import Wav2Vec2ConformerConfig, is_torch_available from transformers.testing_utils import (     is_f...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     seq_length=1024,  # speech is longer         is_training=False,         hidden_size=16,         feat_extra...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.output_seq_length, ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...t_prob=0.1,         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initiali...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...unittest  import numpy as np from datasets import load_dataset  from transformers import Wav2Vec2ConformerConfig...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...= (batch_size, feature_seq_length)          torch.manual_seed(0)         mask_time_indices = _compute_mask_indi...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...andom-wav2vec2-conformer", mask_feature_prob=0.2, mask_feature_length=2         )         model.to(torch_device).train(...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `mask_feature_prob`

Occurrences: 1

Context: ...internal-testing/tiny-random-wav2vec2-conformer", mask_feature_prob=0.2, mask_feature_length=2         )         mode...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `mask_length`

Occurrences: 10

Context: ...uence_length = 60         mask_prob = 0.5         mask_length = 1          mask = _compute_mask_indices((batch_...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `mask_prob`

Occurrences: 14

Context: ...tch_size = 4         sequence_length = 60         mask_prob = 0.5         mask_length = 1          mask = _co...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `mask_time_indices`

Occurrences: 9

Context: ...seq_length)          torch.manual_seed(0)         mask_time_indices = _compute_mask_indices(             features_sha...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `mask_time_length`

Occurrences: 7

Context: ...r_range=0.02,         mask_time_prob=0.5,         mask_time_length=2,         vocab_size=32,         do_stable_layer...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `mask_time_prob`

Occurrences: 7

Context: ...t="gelu",         initializer_range=0.02,         mask_time_prob=0.5,         mask_time_length=2,         vocab_si...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `masked_loss`

Occurrences: 3

Context: ...ttention_mask[i, input_lengths[i] :] = 0          masked_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `masked_spec_embed`

Occurrences: 3

Context: ...vectors.data.fill_(3)         if hasattr(module, "masked_spec_embed") and module.masked_spec_embed is not None:      ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `math`

Occurrences: 2

Context: ... the PyTorch Wav2Vec2-Conformer model."""  import math import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `max_length_labels`

Occurrences: 8

Context: ...values.shape[-1] // i for i in [4, 2, 1]]         max_length_labels = model._get_feat_extract_output_lengths(torch.te...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `mean_loss`

Occurrences: 2

Context: ... model.config.ctc_loss_reduction = "mean"         mean_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `min_masks`

Occurrences: 2

Context: ...prob, mask_length, attention_mask=attention_mask, min_masks=2         )          # make sure that non-padded ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...ferent heads yield the same functionality         model_class = self.all_model_classes[0]         model = model...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `model_rand`

Occurrences: 2

Context: ...cebook/wav2vec2-conformer-rel-pos-large")         model_rand = Wav2Vec2ConformerForPreTraining(config).to(torc...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `model_tester`

Occurrences: 33

Context: ... else {}     )      def setUp(self):         self.model_tester = Wav2Vec2ConformerModelTester(self)         self...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `n_trials`

Occurrences: 4

Context: ...her 5 out of 10, cases num_masked_spans=1         n_trials = 100         batch_size = 4         sequence_len...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ..._device)         model.eval()          with torch.no_grad():             result = model(input_values.type(d...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `num_adapter_layers`

Occurrences: 5

Context: ...e=32,         do_stable_layer_norm=False,         num_adapter_layers=1,         adapter_stride=2,         tdnn_dim=(32...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...ng_groups=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_dropout_prob=0.1,         inter...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 5

Context: ...alse,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...ernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,     ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...         num_conv_pos_embedding_groups=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `num_masked_spans`

Occurrences: 3

Context: ...ces_low_prob(self):         # with these settings num_masked_spans=0.5, which means probabilistic rounding         #...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `num_masks`

Occurrences: 2

Context: ...ch.from_numpy(mask).to(torch_device)              num_masks = torch.sum(mask).item()              if num_mask...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `num_negatives`

Occurrences: 8

Context: ...uence_length = 10         hidden_size = 4         num_negatives = 3          features = (torch.arange(sequence_le...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `num_samples`

Occurrences: 3

Context: ...ittest.TestCase):     def _load_datasamples(self, num_samples):         ds = load_dataset("hf-internal-testing/...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...port math import tempfile import unittest  import numpy as np from datasets import load_dataset  from tra...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ze)         inputs_dict["attention_mask"] = torch.ones_like(inputs_dict["attention_mask"])         inputs_dic...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...config.output_hidden_states = True         config.output_attentions = True          # no need to test all models as d...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `output_hidden_size`

Occurrences: 3

Context: ...         config.add_adapter = True         config.output_hidden_size = 2 * config.hidden_size         model = Wav2Vec2...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.output_hidden_states = True         config.output_attentions = True   ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ...torch.long, device=torch_device         )         output_lengths = model._get_feat_extract_output_lengths(input_le...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `output_seq_length`

Occurrences: 9

Context: ...beddings_type = position_embeddings_type          output_seq_length = self.seq_length         for kernel, stride in z...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `outputs_rand`

Occurrences: 3

Context: ...eval()          with torch.no_grad():             outputs_rand = model_rand(                 inputs_dict.input_v...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "audio-classification":...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `pos_bias_u`

Occurrences: 3

Context: ... module.bias.fill_(3)         if hasattr(module, "pos_bias_u") and module.pos_bias_u is not None:             ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `pos_bias_v`

Occurrences: 3

Context: ..._bias_u.data.fill_(3)         if hasattr(module, "pos_bias_v") and module.pos_bias_v is not None:             ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `position_embeddings_type`

Occurrences: 14

Context: ...on=(1, 2),         xvector_output_dim=32,         position_embeddings_type="relative",         scope=None,     ):         se...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `predicted_ids`

Occurrences: 4

Context: ...     logits = model(input_values).logits          predicted_ids = torch.argmax(logits, dim=-1)         predicted_...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `predicted_trans`

Occurrences: 4

Context: ...dicted_ids = torch.argmax(logits, dim=-1)         predicted_trans = processor.batch_decode(predicted_ids)          ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 17

Context: ...ut_seq_length - 1) // adapter_stride + 1      def prepare_config_and_inputs(self, position_embeddings_type="relative"):      ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...      model(input_values, labels=labels)      def prepare_config_and_inputs_for_common(self):         config, input_values, attention_ma...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `projected_quantized_states`

Occurrences: 2

Context: ...sine_similarity(outputs.projected_states, outputs.projected_quantized_states, dim=-1)          # retrieve cosine sim of masked...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `projected_states`

Occurrences: 2

Context: ...     cosine_sim = torch.cosine_similarity(outputs.projected_states, outputs.projected_quantized_states, dim=-1)     ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...sformers.testing_utils import (     is_flaky,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...ils import (     is_flaky,     require_torch,     require_torch_accelerator,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `retain_grad`

Occurrences: 2

Context: ...ns = outputs.attentions[0]          hidden_states.retain_grad()         attentions.retain_grad()          outpu...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(hidden_states...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `return_attention_mask`

Occurrences: 3

Context: ...internal-testing/tiny-random-wav2vec2-conformer", return_attention_mask=True         )          batch_duration_in_seconds...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...g_rate=processor.feature_extractor.sampling_rate, return_tensors="pt"         )          logits = model(          ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `sampled_negative_indices`

Occurrences: 8

Context: ...uous()          # sample negative indices         sampled_negative_indices = _sample_negative_indices((batch_size, sequence_...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...cessor(             input_features, padding=True, sampling_rate=processor.feature_extractor.sampling_rate, return...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...oraryDirectory() as tmpdirname:             model.save_pretrained(tmpdirname)             model = Wav2Vec2Conformer...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         seq_length=1024,  # speech is longer         is_training=Fal...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `sequence_length`

Occurrences: 36

Context: ...ask_indices(self):         batch_size = 4         sequence_length = 60         mask_prob = 0.5         mask_length ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = Wav2Vec2Confor...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `speech_samples`

Occurrences: 4

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id").filter(lambda x: x["id"] in [f"12...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `sum_loss`

Occurrences: 2

Context: ...  model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `tdnn_dilation`

Occurrences: 5

Context: ...dim=(32, 32),         tdnn_kernel=(5, 3),         tdnn_dilation=(1, 2),         xvector_output_dim=32,         po...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `tdnn_dim`

Occurrences: 5

Context: ...apter_layers=1,         adapter_stride=2,         tdnn_dim=(32, 32),         tdnn_kernel=(5, 3),         tdn...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `tdnn_kernel`

Occurrences: 5

Context: ...pter_stride=2,         tdnn_dim=(32, 32),         tdnn_kernel=(5, 3),         tdnn_dilation=(1, 2),         xve...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ... Wav2Vec2-Conformer model."""  import math import tempfile import unittest  import numpy as np from datasets...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...rQuantizer.forward` is not stable."     )     def test_batching_equivalence(self, atol=1e-4, rtol=1e-4):         super().test...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_compute_mask_indices`

Occurrences: 1

Context: ...ec2ConformerUtilsTest(unittest.TestCase):     def test_compute_mask_indices(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_compute_mask_indices_attn_mask_overlap`

Occurrences: 1

Context: ...tch_sum) <= mask_prob * sequence_length)      def test_compute_mask_indices_attn_mask_overlap(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_compute_mask_indices_low_prob`

Occurrences: 1

Context: ...ence_length for _ in range(batch_size)])      def test_compute_mask_indices_low_prob(self):         # with these settings num_masked_s...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_compute_mask_indices_overlap`

Occurrences: 1

Context: ...ensions_not_masked, int(n_trials * 0.1))      def test_compute_mask_indices_overlap(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_compute_mask_indices_short_audio`

Occurrences: 1

Context: ...[:2, sequence_length // 2 :].sum() == 0)      def test_compute_mask_indices_short_audio(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_compute_perplexity`

Occurrences: 1

Context: ...ion_mask[0].to(torch.bool).cpu()].any())      def test_compute_perplexity(self):         probs = torch.arange(100, device=t...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...Wav2Vec2ConformerConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...orch_fp16,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_ctc_loss_inference`

Occurrences: 1

Context: ..._check_model_float16(*config_and_inputs)      def test_ctc_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_ctc_train`

Occurrences: 1

Context: ..._seq_classifier_loss(*config_and_inputs)      def test_ctc_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...eed forward chunking is not implemented")     def test_feed_forward_chunking(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...r has input_values instead of input_ids")     def test_forward_signature(self):         pass      @unittest.skip(reason="W...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_inference_ctc_normal_batched_rel_pos`

Occurrences: 1

Context: ...urn [x["array"] for x in speech_samples]      def test_inference_ctc_normal_batched_rel_pos(self):         model = Wav2Vec2ConformerForCTC.fr...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_inference_ctc_normal_batched_rope`

Occurrences: 1

Context: ...redicted_trans, EXPECTED_TRANSCRIPTIONS)      def test_inference_ctc_normal_batched_rope(self):         model = Wav2Vec2ConformerForCTC.fr...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_inference_pretrained`

Occurrences: 1

Context: ...redicted_trans, EXPECTED_TRANSCRIPTIONS)      def test_inference_pretrained(self):         model = Wav2Vec2ConformerForPreTra...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...Wav2Vec2Conformer has not inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="W...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_labels_out_of_vocab`

Occurrences: 1

Context: ...eck_xvector_training(*config_and_inputs)      def test_labels_out_of_vocab(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_mask_feature_prob_ctc`

Occurrences: 1

Context: ...  module.masked_spec_embed.data.fill_(3)      def test_mask_feature_prob_ctc(self):         model = Wav2Vec2ConformerForCTC.fr...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_mask_time_prob_ctc`

Occurrences: 1

Context: ...assertEqual(logits.shape, (4, 1498, 32))      def test_mask_time_prob_ctc(self):         model = Wav2Vec2ConformerForCTC.fr...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_model_float16_with_relative`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_model_float16_with_relative(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_model_float16_with_rotary`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_model_float16_with_rotary(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...d_chunking(self):         pass      @slow     def test_model_from_pretrained(self):         model = Wav2Vec2ConformerModel.fro...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...Wav2Vec2Conformer has not inputs_embeds")     def test_model_get_set_embeddings(self):         pass      def test_retain_grad_hid...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_model_with_adapter`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_with_adapter(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_model_with_adapter_for_ctc`

Occurrences: 1

Context: ...k_model_with_adapter(*config_and_inputs)      def test_model_with_adapter_for_ctc(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_model_with_adapter_proj_dim`

Occurrences: 1

Context: ...with_adapter_for_ctc(*config_and_inputs)      def test_model_with_adapter_proj_dim(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_model_with_no_rel_pos`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_with_no_rel_pos(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_model_with_relative`

Occurrences: 1

Context: ...tching_equivalence(atol=atol, rtol=rtol)      def test_model_with_relative(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_model_with_rotary`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_with_rotary(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...2Vec2Conformer has not token embeddings")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip(reason="W...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_sample_negatives`

Occurrences: 1

Context: ...rtTrue(abs(ppl.item() - 58.6757) < 1e-3)      def test_sample_negatives(self):         batch_size = 2         sequence_le...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_sample_negatives_with_mask`

Occurrences: 1

Context: ...atives, batch_size, sequence_length, 1))      def test_sample_negatives_with_mask(self):         batch_size = 2         sequence_le...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_seq_classifier_loss_inference`

Occurrences: 1

Context: ...ester.check_ctc_loss(*config_and_inputs)      def test_seq_classifier_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_seq_classifier_train`

Occurrences: 1

Context: ...r.check_ctc_training(*config_and_inputs)      def test_seq_classifier_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `test_xvector_train`

Occurrences: 1

Context: ..._classifier_training(*config_and_inputs)      def test_xvector_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ormerConfig, is_torch_available from transformers.testing_utils import (     is_flaky,     require_torch,     req...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `torch`

Occurrences: 47

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         Wav2Vec2C...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `torch_device`

Occurrences: 46

Context: ...ccelerator,     require_torch_fp16,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...mpy as np from datasets import load_dataset  from transformers import Wav2Vec2ConformerConfig, is_torch_availabl...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2`

Occurrences: 1

Context: ...ractor,         Wav2Vec2Processor,     )     from transformers.models.wav2vec2.modeling_wav2vec2 import _sample_negative_indices     from transfor...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer`

Occurrences: 1

Context: ...wav2vec2 import _sample_negative_indices     from transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer import (         Wav2Vec2ConformerGumbelVectorQua...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... Wav2Vec2ConformerConfig, is_torch_available from transformers.testing_utils import (     is_flaky,     require_torch,     req...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...mer model."""  import math import tempfile import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `unmasked_loss`

Occurrences: 3

Context: ...ttention_mask, labels=labels).loss.item()         unmasked_loss = model(input_values, labels=labels).loss.item() ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `vocab_size`

Occurrences: 11

Context: ...ime_prob=0.5,         mask_time_length=2,         vocab_size=32,         do_stable_layer_norm=False,         n...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `weight_g`

Occurrences: 3

Context: ...odule.weight.fill_(3)         if hasattr(module, "weight_g") and module.weight_g is not None:             mo...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `weight_v`

Occurrences: 3

Context: ...eight_g.data.fill_(3)         if hasattr(module, "weight_v") and module.weight_v is not None:             mo...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

### `xvector_output_dim`

Occurrences: 5

Context: ...nel=(5, 3),         tdnn_dilation=(1, 2),         xvector_output_dim=32,         position_embeddings_type="relative", ...

[View in documentation](test_modeling_wav2vec2_conformer.py_docs.md)

