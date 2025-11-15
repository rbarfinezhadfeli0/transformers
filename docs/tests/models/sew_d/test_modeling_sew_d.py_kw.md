# Keywords: test_modeling_sew_d.py

**File**: `tests/models/sew_d/test_modeling_sew_d.py`
**Keywords extracted**: 153

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Hubert model."""  import math import unittest  im...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `SEWDConfig`

Occurrences: 3

Context: ...unittest  import pytest  from transformers import SEWDConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `SEWDModelIntegrationTest`

Occurrences: 1

Context: ...   @require_torch @require_torchcodec @slow class SEWDModelIntegrationTest(unittest.TestCase):     def _load_datasamples(sel...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `SEWDModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SEWDModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `SEWDModelTester`

Occurrences: 2

Context: ...eling_hubert import _compute_mask_indices   class SEWDModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `SEWDUtilsTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class SEWDUtilsTest(unittest.TestCase):     def test_compute_mask_ind...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (SEWDForCTC, SEWDModel,...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...fig.vocab_size + 100)          with pytest.raises(ValueError):             model(input_values, labels=labels) ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ute_mask_indices   class SEWDModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `_compute_mask_indices`

Occurrences: 3

Context: ...transformers.models.hubert.modeling_hubert import _compute_mask_indices   class SEWDModelTester:     def __init__(       ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `_load_datasamples`

Occurrences: 3

Context: ...DModelIntegrationTest(unittest.TestCase):     def _load_datasamples(self, num_samples):         from datasets import ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `_mock_init_weights`

Occurrences: 1

Context: ...    # overwrite from test_modeling_common     def _mock_init_weights(self, module):         if hasattr(module, "weight...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (SEWDForCTC, SEWDModel, SEWDForSequenceClassifi...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...ed_output_sum = 54201.0469          torch.testing.assert_close(outputs[:, :4, :4], expected_outputs_first, rtol=...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `attention_mask`

Occurrences: 20

Context: ....batch_size, self.seq_length], scale=1.0)         attention_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...gits, dim=-1)         predicted_trans = processor.batch_decode(predicted_ids)          EXPECTED_TRANSCRIPTIONS =...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=1024,  # speech is longer ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `batch_sum`

Occurrences: 2

Context: ...gth`, but have to be smaller or equal         for batch_sum in mask.sum(axis=-1):             self.assertTrue...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `check_ctc_loss`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def check_ctc_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `check_ctc_training`

Occurrences: 2

Context: ...assertTrue(isinstance(mean_loss, float))      def check_ctc_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `check_labels_out_of_vocab`

Occurrences: 2

Context: ...f(loss).item())          loss.backward()      def check_labels_out_of_vocab(self, config, input_values, *args):         model...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `check_seq_classifier_loss`

Occurrences: 1

Context: ...f(loss).item())          loss.backward()      def check_seq_classifier_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `check_seq_classifier_training`

Occurrences: 1

Context: ...assertTrue(masked_loss != unmasked_loss)      def check_seq_classifier_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=SEWDConfig, hidden_size=37)      def test_config(...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = SEWDModelTester(self)         self.config_tester = ConfigTester(self, config_class=SEWDConfig, hid...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `conv_bias`

Occurrences: 5

Context: ...5, 2, 1),         conv_kernel=(10, 3, 1),         conv_bias=False,         num_conv_pos_embeddings=31,       ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `conv_dim`

Occurrences: 5

Context: ...,         feat_extract_activation="gelu",         conv_dim=(64, 32, 32),         conv_stride=(5, 2, 1),     ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `conv_kernel`

Occurrences: 6

Context: ..., 32, 32),         conv_stride=(5, 2, 1),         conv_kernel=(10, 3, 1),         conv_bias=False,         num_...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `conv_stride`

Occurrences: 6

Context: ...on="gelu",         conv_dim=(64, 32, 32),         conv_stride=(5, 2, 1),         conv_kernel=(10, 3, 1),       ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...   vocab_size=self.vocab_size,         )      def create_and_check_model(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 2

Context: ...[i, input_lengths[i] :] = 0          model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, at...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 2

Context: ...elf, config, input_values, *args):         config.ctc_zero_infinity = True         model = SEWDForCTC(config=config) ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...load_datasamples(self, num_samples):         from datasets import load_dataset          ds = load_dataset("h...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...rom_pretrained("asapp/sew-d-tiny-100k-ft-ls100h", do_lower_case=True)          input_speech = self._load_datasamp...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 3

Context: ...alizer_range=0.02,         vocab_size=32,         do_stable_layer_norm=False,         scope=None,     ):         self.pa...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ... = int(math.ceil(output_seq_length))         self.encoder_seq_length = self.output_seq_length // self.squeeze_factor  ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `expected_output_sum`

Occurrences: 2

Context: ...           device=torch_device,         )         expected_output_sum = 54201.0469          torch.testing.assert_close(...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `expected_outputs_first`

Occurrences: 2

Context: ...en from the original SEW-D implementation         expected_outputs_first = torch.tensor(             [                 [  ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `expected_outputs_last`

Occurrences: 2

Context: ...           device=torch_device,         )         expected_outputs_last = torch.tensor(             [                 [  ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `feat_extract_activation`

Occurrences: 5

Context: ...group",         feat_extract_dropout=0.0,         feat_extract_activation="gelu",         conv_dim=(64, 32, 32),         co...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `feat_extract_dropout`

Occurrences: 5

Context: ...ze=32,         feat_extract_norm="group",         feat_extract_dropout=0.0,         feat_extract_activation="gelu",     ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `feat_extract_norm`

Occurrences: 5

Context: ...s_training=False,         hidden_size=32,         feat_extract_norm="group",         feat_extract_dropout=0.0,       ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `freeze_base_model`

Occurrences: 1

Context: ...rything but the classification head         model.freeze_base_model()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 1

Context: ...)          # freeze feature encoder         model.freeze_feature_encoder()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...th), mask_prob, mask_length)         mask = torch.from_numpy(mask).to(torch_device)          self.assertListEq...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ..._from_pretrained(self):         model = SEWDModel.from_pretrained("asapp/sew-d-tiny-100k")         self.assertIsNot...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size, self.seq_length])          config = self.get_config()          return config, input_values, attention...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         v...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `hidden_dropout`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         hidden_dropout=0.1,         intermediate_size=20,         layer_...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...eech is longer         is_training=False,         hidden_size=32,         feat_extract_norm="group",         fe...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...]          # Encoder-/Decoder-only models         hidden_states = outputs.hidden_states[0]         attentions = o...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         vocab_size=32,         do_stable_la...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...st.skip(reason="Model has input_values instead of input_ids")     def test_forward_signature(self):         p...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `input_lengths`

Occurrences: 20

Context: ..., device=torch_device, dtype=torch.long)          input_lengths = [input_values.shape[-1] // i for i in [4, 2, 1]...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `input_speech`

Occurrences: 4

Context: ...from_pretrained("asapp/sew-d-tiny-100k")          input_speech = self._load_datasamples(2)          inputs = pro...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `input_values`

Occurrences: 57

Context: ...     def prepare_config_and_inputs(self):         input_values = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `inputs_dict`

Occurrences: 8

Context: ...n_mask = self.prepare_config_and_inputs()         inputs_dict = {"input_values": input_values, "attention_mask"...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ..._inputs)      @unittest.skip(reason="Model has no inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...tion_heads=2,         hidden_dropout=0.1,         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_a...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...port pytest  from transformers import SEWDConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     seq_length=1024,  # speech is longer         is_training=False,         hidden_size=32,         feat_extra...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.output_seq_length, ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...os_att_type=("p2c", "c2p"),         norm_rel_ebd="layer_norm",         num_hidden_layers=2,         num_attent...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...ropout=0.1,         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initiali...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...t          ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...(self, num_samples):         from datasets import load_dataset          ds = load_dataset("hf-internal-testing/l...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...uence_length = 60         mask_prob = 0.5         mask_length = 1          mask = _compute_mask_indices((batch_...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `mask_prob`

Occurrences: 7

Context: ...tch_size = 4         sequence_length = 60         mask_prob = 0.5         mask_length = 1          mask = _co...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `masked_loss`

Occurrences: 3

Context: ...ttention_mask[i, input_lengths[i] :] = 0          masked_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `masked_spec_embed`

Occurrences: 3

Context: ... module.bias.fill_(3)         if hasattr(module, "masked_spec_embed") and module.masked_spec_embed is not None:      ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `math`

Occurrences: 2

Context: ...ng suite for the PyTorch Hubert model."""  import math import unittest  import pytest  from transformers...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `max_length_labels`

Occurrences: 8

Context: ...values.shape[-1] // i for i in [4, 2, 1]]         max_length_labels = model._get_feat_extract_output_lengths(torch.te...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...dding_groups=2,         squeeze_factor=2,         max_position_embeddings=512,         position_buckets=256,         share_...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `mean_loss`

Occurrences: 2

Context: ... model.config.ctc_loss_reduction = "mean"         mean_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...ferent heads yield the same functionality         model_class = self.all_model_classes[0]         model = model...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `model_tester`

Occurrences: 11

Context: ... else {}     )      def setUp(self):         self.model_tester = SEWDModelTester(self)         self.config_teste...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `modeling_hubert`

Occurrences: 1

Context: ...cessor,     )     from transformers.models.hubert.modeling_hubert import _compute_mask_indices   class SEWDModelTes...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...input_values.to(torch_device)          with torch.no_grad():             outputs = model(input_values).last...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `norm_rel_ebd`

Occurrences: 5

Context: ...lse,         pos_att_type=("p2c", "c2p"),         norm_rel_ebd="layer_norm",         num_hidden_layers=2,       ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...layer_norm",         num_hidden_layers=2,         num_attention_heads=2,         hidden_dropout=0.1,         intermedia...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 5

Context: ...alse,         num_conv_pos_embeddings=31,         num_conv_pos_embedding_groups=2,         squeeze_factor=2,         max_position...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...rnel=(10, 3, 1),         conv_bias=False,         num_conv_pos_embeddings=31,         num_conv_pos_embedding_groups=2,     ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...c2p"),         norm_rel_ebd="layer_norm",         num_hidden_layers=2,         num_attention_heads=2,         hidden_...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `num_samples`

Occurrences: 3

Context: ...ittest.TestCase):     def _load_datasamples(self, num_samples):         from datasets import load_dataset      ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ze)         inputs_dict["attention_mask"] = torch.ones_like(inputs_dict["attention_mask"])         inputs_dic...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...config.output_hidden_states = True         config.output_attentions = True          # no need to test all models as d...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.output_hidden_states = True         config.output_attentions = True   ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ...torch.long, device=torch_device         )         output_lengths = model._get_feat_extract_output_lengths(input_le...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `output_seq_length`

Occurrences: 7

Context: ...le_layer_norm         self.scope = scope          output_seq_length = self.seq_length         for kernel, stride in z...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...assification) if is_torch_available() else ()     pipeline_model_mapping = (         {             "audio-classification":...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `pos_att_type`

Occurrences: 5

Context: ...rue,         position_biased_input=False,         pos_att_type=("p2c", "c2p"),         norm_rel_ebd="layer_norm"...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `position_biased_input`

Occurrences: 5

Context: ...ey=True,         relative_attention=True,         position_biased_input=False,         pos_att_type=("p2c", "c2p"),      ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `position_buckets`

Occurrences: 5

Context: ...r=2,         max_position_embeddings=512,         position_buckets=256,         share_att_key=True,         relative...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `predicted_ids`

Occurrences: 2

Context: ...     logits = model(input_values).logits          predicted_ids = torch.argmax(logits, dim=-1)         predicted_...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `predicted_trans`

Occurrences: 2

Context: ...dicted_ids = torch.argmax(logits, dim=-1)         predicted_trans = processor.batch_decode(predicted_ids)          ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ...output_seq_length // self.squeeze_factor      def prepare_config_and_inputs(self):         input_values = floats_tensor([self...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...      model(input_values, labels=labels)      def prepare_config_and_inputs_for_common(self):         config, input_values, attention_ma...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rt model."""  import math import unittest  import pytest  from transformers import SEWDConfig, is_torch_av...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `relative_attention`

Occurrences: 5

Context: ..._buckets=256,         share_att_key=True,         relative_attention=True,         position_biased_input=False,       ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ..._available from transformers.testing_utils import require_torch, require_torchcodec, slow, torch_device  from ......

[View in documentation](test_modeling_sew_d.py_docs.md)

### `require_torchcodec`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torchcodec, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `retain_grad`

Occurrences: 2

Context: ...ns = outputs.attentions[0]          hidden_states.retain_grad()         attentions.retain_grad()          outpu...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(hidden_states...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...ples(2)          inputs = processor(input_speech, return_tensors="pt", padding=True)          input_values = input...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         seq_length=1024,  # speech is longer         is_training=Fal...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...ask_indices(self):         batch_size = 4         sequence_length = 60         mask_prob = 0.5         mask_length ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = SEWDModelTeste...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `share_att_key`

Occurrences: 5

Context: ...ddings=512,         position_buckets=256,         share_att_key=True,         relative_attention=True,         po...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id").filter(             lambda x: x["...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `squeeze_factor`

Occurrences: 6

Context: ...         num_conv_pos_embedding_groups=2,         squeeze_factor=2,         max_position_embeddings=512,         p...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `sum_loss`

Occurrences: 2

Context: ...  model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_compute_mask_indices`

Occurrences: 1

Context: ...h class SEWDUtilsTest(unittest.TestCase):     def test_compute_mask_indices(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_compute_mask_indices_overlap`

Occurrences: 1

Context: ...ence_length for _ in range(batch_size)])      def test_compute_mask_indices_overlap(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...config_class=SEWDConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ..., require_torchcodec, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_ctc_loss_inference`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_ctc_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_ctc_train`

Occurrences: 1

Context: ...ester.check_ctc_loss(*config_and_inputs)      def test_ctc_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...eed forward chunking is not implemented")     def test_feed_forward_chunking(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...l has input_values instead of input_ids")     def test_forward_signature(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_inference_ctc_batched`

Occurrences: 1

Context: ...utputs.sum() - expected_output_sum) < 1)      def test_inference_ctc_batched(self):         model = SEWDForCTC.from_pretrained...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_inference_pretrained_batched`

Occurrences: 1

Context: ...urn [x["array"] for x in speech_samples]      def test_inference_pretrained_batched(self):         model = SEWDModel.from_pretrained(...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...skip(reason="Model has no inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_labels_out_of_vocab`

Occurrences: 1

Context: ...r.check_ctc_training(*config_and_inputs)      def test_labels_out_of_vocab(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...d_chunking(self):         pass      @slow     def test_model_from_pretrained(self):         model = SEWDModel.from_pretrained(...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...skip(reason="Model has no inputs_embeds")     def test_model_get_set_embeddings(self):         pass      def test_retain_grad_hid...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...(reason="Model has no tokens embeddings")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... SEWDConfig, is_torch_available from transformers.testing_utils import require_torch, require_torchcodec, slow, t...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `torch`

Occurrences: 22

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         SEWDForCT...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ...s import require_torch, require_torchcodec, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... import math import unittest  import pytest  from transformers import SEWDConfig, is_torch_available from transf...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `transformers.models.hubert.modeling_hubert`

Occurrences: 1

Context: ...ractor,         Wav2Vec2Processor,     )     from transformers.models.hubert.modeling_hubert import _compute_mask_indices   class SEWDModelTes...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers import SEWDConfig, is_torch_available from transformers.testing_utils import require_torch, require_torchcodec, slow, t...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `unittest`

Occurrences: 9

Context: ... the PyTorch Hubert model."""  import math import unittest  import pytest  from transformers import SEWDConf...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `unmasked_loss`

Occurrences: 3

Context: ...ttention_mask, labels=labels).loss.item()         unmasked_loss = model(input_values, labels=labels).loss.item() ...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...t="gelu",         initializer_range=0.02,         vocab_size=32,         do_stable_layer_norm=False,         s...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `weight_g`

Occurrences: 3

Context: ...odule.weight.fill_(3)         if hasattr(module, "weight_g") and module.weight_g is not None:             mo...

[View in documentation](test_modeling_sew_d.py_docs.md)

### `weight_v`

Occurrences: 3

Context: ...eight_g.data.fill_(3)         if hasattr(module, "weight_v") and module.weight_v is not None:             mo...

[View in documentation](test_modeling_sew_d.py_docs.md)

