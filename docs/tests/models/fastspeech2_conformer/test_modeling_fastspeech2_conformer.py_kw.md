# Keywords: test_modeling_fastspeech2_conformer.py

**File**: `tests/models/fastspeech2_conformer/test_modeling_fastspeech2_conformer.py`
**Keywords extracted**: 136

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerModel`

Occurrences: 15

Context: ...):     import torch      from transformers import FastSpeech2ConformerModel, FastSpeech2ConformerWithHifiGan, set_seed   clas...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerModelIntegrationTest`

Occurrences: 1

Context: ...pass   @require_torch @require_g2p_en @slow class FastSpeech2ConformerModelIntegrationTest(unittest.TestCase):     def test_inference_integr...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class FastSpeech2ConformerModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerModelTester`

Occurrences: 2

Context: ...FastSpeech2ConformerWithHifiGan, set_seed   class FastSpeech2ConformerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerWithHifiGanIntegrationTest`

Occurrences: 1

Context: ...pass   @require_torch @require_g2p_en @slow class FastSpeech2ConformerWithHifiGanIntegrationTest(unittest.TestCase):     def test_inference_integr...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerWithHifiGanTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class FastSpeech2ConformerWithHifiGanTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerWithHifiGanTester`

Occurrences: 2

Context: ...pe), (1, 219, model.config.num_mel_bins))   class FastSpeech2ConformerWithHifiGanTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...del.forward)         # signature.parameters is an OrderedDict => so arg_names order is deterministic         ar...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch FastSpeech2Conformer model."""  import inspect im...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...ech2ConformerModel(config)          with tempfile.TemporaryDirectory() as tmpdirname:             model.save_pretraine...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...ech2ConformerModelTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (FastSpeech2ConformerMo...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   class FastSpeech2ConformerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `_check_hidden_states_output`

Occurrences: 6

Context: ... def test_hidden_states_output(self):         def _check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `_prepare_for_class`

Occurrences: 13

Context: ...no_grad():                 outputs = model(**self._prepare_for_class(inputs_dict, model_class))              # duratio...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `added_hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              added_hidden_states = 2             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `all_model_classes`

Occurrences: 6

Context: ...delTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (FastSpeech2ConformerModel,) if is_torch_availa...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `arg_names`

Occurrences: 6

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic         arg_names = [*sign...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ..._device)         # fmt: on          torch.testing.assert_close(spectrogram[0, :10, :10], expected_mel_spectrogra...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...g_names = [             "input_ids",             "attention_mask",             "spectrogram_labels",             "...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `batch_size`

Occurrences: 27

Context: ...f __init__(         self,         parent,         batch_size=13,         num_hidden_layers=1,         num_atte...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=FastSpeech2ConformerConfig)      def test_config(...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...astSpeech2ConformerModelTester(self)         self.config_tester = ConfigTester(self, config_class=FastSpeech2Conf...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `correct_outlen`

Occurrences: 4

Context: ...)             out_len = len(outputs)              correct_outlen = 7             self.assertEqual(out_len, correct...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `create_and_check_model`

Occurrences: 4

Context: ...elf.duration_predictor_layers,         )      def create_and_check_model(self, config, input_ids, *args):         model = ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `decoder_attentions`

Occurrences: 8

Context: ...        encoder_attentions.retain_grad()          decoder_attentions = outputs.decoder_attentions[0]         decoder_a...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `decoder_hidden_states`

Occurrences: 10

Context: ...enumerate([outputs.encoder_hidden_states, outputs.decoder_hidden_states]):                 expected_num_layers = getattr(...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_linea...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `decoder_linear_units`

Occurrences: 10

Context: ...ngth=7,         encoder_linear_units=384,         decoder_linear_units=384,         is_training=False,         speech_de...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `duration_labels`

Occurrences: 6

Context: ...",             "spectrogram_labels",             "duration_labels",             "pitch_labels",             "energy...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `duration_outputs`

Occurrences: 4

Context: ...ength, 1)         self.parent.assertEqual(result["duration_outputs"].shape + (1,), result["pitch_outputs"].shape)   ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `duration_predictor_layers`

Occurrences: 10

Context: ...ers=1,         energy_predictor_layers=1,         duration_predictor_layers=1,         num_mel_bins=8,     ):         self.pa...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `encoder_attentions`

Occurrences: 20

Context: ...     decoder_hidden_states.retain_grad()          encoder_attentions = outputs.encoder_attentions[0]         encoder_a...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 10

Context: ...     for idx, hidden_states in enumerate([outputs.encoder_hidden_states, outputs.decoder_hidden_states]):                ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ...        hidden_size=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `encoder_linear_units`

Occurrences: 10

Context: ...    hidden_size=24,         seq_length=7,         encoder_linear_units=384,         decoder_linear_units=384,         is...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `energy_labels`

Occurrences: 5

Context: ...labels",             "pitch_labels",             "energy_labels",             "speaker_ids",             "lang_id...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `energy_outputs`

Occurrences: 4

Context: ...ssertEqual(result["pitch_outputs"].shape, result["energy_outputs"].shape)         # check predicted mel-spectrogra...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `energy_predictor_layers`

Occurrences: 10

Context: ...yers=2,         pitch_predictor_layers=1,         energy_predictor_layers=1,         duration_predictor_layers=1,         n...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `expected_arg_names`

Occurrences: 4

Context: ...g_names = [*signature.parameters.keys()]          expected_arg_names = [             "input_ids",             "attenti...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `expected_batch_size`

Occurrences: 4

Context: ...nce(hidden_states, (list, tuple))                 expected_batch_size, expected_seq_length, expected_hidden_size = hidd...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `expected_hidden_size`

Occurrences: 4

Context: ...        expected_batch_size, expected_seq_length, expected_hidden_size = hidden_states[0].shape                 self.ass...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `expected_loss`

Occurrences: 2

Context: ...orch_device,         )         # fmt: on          expected_loss = torch.tensor(74.127174, device=torch_device)   ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `expected_mel_spectrogram`

Occurrences: 4

Context: ...               ],             }         )         expected_mel_spectrogram = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 2

Context: ... getattr(                     self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `expected_num_layers`

Occurrences: 4

Context: ... outputs.decoder_hidden_states]):                 expected_num_layers = getattr(                     self.model_tester,...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `expected_seq_length`

Occurrences: 4

Context: ...ist, tuple))                 expected_batch_size, expected_seq_length, expected_hidden_size = hidden_states[0].shape   ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `expected_waveform`

Occurrences: 2

Context: ...eck first 100 elements         # fmt: off         expected_waveform = torch.tensor(             [-9.6345e-04,  1.3557...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...)             _, info = FastSpeech2ConformerModel.from_pretrained(tmpdirname, output_loading_info=True)         sel...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `get_config`

Occurrences: 4

Context: ...re_config_and_inputs(self):         config = self.get_config()         input_ids = ids_tensor([self.batch_size...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...ected_mel_spectrogram = torch.tensor(expectations.get_expectation()).to(torch_device)         # fmt: on          to...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ..._layers=1,         num_attention_heads=2,         hidden_size=24,         seq_length=7,         encoder_linear_...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...(inputs_dict, model_class))              for idx, hidden_states in enumerate([outputs.encoder_hidden_states, outp...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `input_ids`

Occurrences: 26

Context: ...self):         config = self.get_config()         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `inputs_dict`

Occurrences: 46

Context: ...ut_ids = self.prepare_config_and_inputs()         inputs_dict = {"input_ids": input_ids}         return config,...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...skip(reason="FastSpeech2Conformer does not accept inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...he PyTorch FastSpeech2Conformer model."""  import inspect import tempfile import unittest  from transformer...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...) else ()      test_resize_embeddings = False     is_encoder_decoder = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...r,     FastSpeech2ConformerWithHifiGanConfig,     is_torch_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `is_training`

Occurrences: 6

Context: ...ts=384,         decoder_linear_units=384,         is_training=False,         speech_decoder_postnet_units=128, ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `lang_ids`

Occurrences: 2

Context: ..._labels",             "speaker_ids",             "lang_ids",             "speaker_embedding",             "r...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `max_target_len`

Occurrences: 4

Context: ..., device=torch_device).clamp(1, 20).int()         max_target_len, _ = duration_labels.sum(dim=1).max(dim=0)       ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `max_text_len`

Occurrences: 4

Context: ... deps required (librosa, MFA)         batch_size, max_text_len = input_ids.shape         pitch_labels = torch.ra...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `max_text_length`

Occurrences: 4

Context: ...propriate shapes         # duration: (batch_size, max_text_length), pitch and energy: (batch_size, max_text_length,...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...loading_info=True)         self.assertEqual(info["missing_keys"], set())      def test_forward_signature(self): ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `model_class`

Occurrences: 27

Context: ...eq_len = self.model_tester.seq_length         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `model_config`

Occurrences: 11

Context: ...input_ids      def get_config(self):         self.model_config = FastSpeech2ConformerConfig(             hidden_...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `model_in_dim`

Occurrences: 1

Context: ... = FastSpeech2ConformerHifiGanConfig(             model_in_dim=self.num_mel_bins, upsample_initial_channel=self....

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `model_tester`

Occurrences: 48

Context: ...decoder = True      def setUp(self):         self.model_tester = FastSpeech2ConformerModelTester(self)         s...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `no_grad`

Occurrences: 10

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...tch_size=13,         num_hidden_layers=1,         num_attention_heads=2,         hidden_size=24,         seq_length=7, ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 18

Context: ...f,         parent,         batch_size=13,         num_hidden_layers=1,         num_attention_heads=2,         hidden_...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `num_mel_bins`

Occurrences: 16

Context: ...s=1,         duration_predictor_layers=1,         num_mel_bins=8,     ):         self.parent = parent         se...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `out_len`

Occurrences: 6

Context: ...ads, seq_len, seq_len],             )             out_len = len(outputs)              correct_outlen = 7   ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...bedding",             "return_dict",             "output_attentions",             "output_hidden_states",         ]  ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `output_hidden_states`

Occurrences: 16

Context: ...fig_and_inputs_for_common()          inputs_dict["output_hidden_states"] = True         _check_hidden_states_output(inpu...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `output_loading_info`

Occurrences: 2

Context: ...Speech2ConformerModel.from_pretrained(tmpdirname, output_loading_info=True)         self.assertEqual(info["missing_keys...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `outputs_dict`

Occurrences: 5

Context: ...sors="pt").to(torch_device)["input_ids"]          outputs_dict = model(input_ids)         spectrogram = outputs_...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `pitch_labels`

Occurrences: 5

Context: ...els",             "duration_labels",             "pitch_labels",             "energy_labels",             "speak...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `pitch_outputs`

Occurrences: 6

Context: ...(result["duration_outputs"].shape + (1,), result["pitch_outputs"].shape)         self.parent.assertEqual(result["...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `pitch_predictor_layers`

Occurrences: 10

Context: ...         speech_decoder_postnet_layers=2,         pitch_predictor_layers=1,         energy_predictor_layers=1,         dur...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 8

Context: ...        self.num_mel_bins = num_mel_bins      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 12

Context: ...am"].size(2), model.config.num_mel_bins)      def prepare_config_and_inputs_for_common(self):         config, input_ids = self.prepare_c...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...mport (     Expectations,     require_g2p_en,     require_torch,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `retain_grad`

Occurrences: 8

Context: ...er_hidden_states[0]         encoder_hidden_states.retain_grad()          decoder_hidden_states = outputs.decode...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `retain_graph`

Occurrences: 2

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(encoder_hidde...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `return_dict`

Occurrences: 11

Context: ...   model.eval()         result = model(input_ids, return_dict=True)          # total of 5 keys in result       ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `return_labels`

Occurrences: 1

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         return inputs_dict      def test_...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...rates speech"         input_ids = tokenizer(text, return_tensors="pt").to(torch_device)["input_ids"]          outp...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...oraryDirectory() as tmpdirname:             model.save_pretrained(tmpdirname)             _, info = FastSpeech2Conf...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `self_attentions`

Occurrences: 6

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions             self.ass...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `seq_len`

Occurrences: 18

Context: ...mmon()         config.return_dict = True          seq_len = self.model_tester.seq_length         for model_...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `seq_length`

Occurrences: 18

Context: ...ttention_heads=2,         hidden_size=24,         seq_length=7,         encoder_linear_units=384,         deco...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...gs = False     is_encoder_decoder = True      def setUp(self):         self.model_tester = FastSpeech2Con...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...2ConformerModel, FastSpeech2ConformerWithHifiGan, set_seed   class FastSpeech2ConformerModelTester:     def ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `speaker_embedding`

Occurrences: 2

Context: ...peaker_ids",             "lang_ids",             "speaker_embedding",             "return_dict",             "output_...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `speaker_ids`

Occurrences: 2

Context: ...abels",             "energy_labels",             "speaker_ids",             "lang_ids",             "speaker_em...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `spectrogram_labels`

Occurrences: 5

Context: ..._ids",             "attention_mask",             "spectrogram_labels",             "duration_labels",             "pit...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `speech_decoder_postnet_layers`

Occurrences: 10

Context: ...        speech_decoder_postnet_units=128,         speech_decoder_postnet_layers=2,         pitch_predictor_layers=1,         ener...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `speech_decoder_postnet_units`

Occurrences: 10

Context: ...ear_units=384,         is_training=False,         speech_decoder_postnet_units=128,         speech_decoder_postnet_layers=2,    ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...Speech2Conformer model."""  import inspect import tempfile import unittest  from transformers import (     F...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_attention_outputs`

Occurrences: 4

Context: ...assertIsNotNone(decoder_attentions.grad)      def test_attention_outputs(self):         """         Custom `test_attention...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...nt durations, due to `torch.round`"     )     def test_batching_equivalence(self):         pass   @require_torch @require_g2p...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...config_class=FastSpeech2ConformerConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_duration_energy_pitch_output`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_duration_energy_pitch_output(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_forward_signature`

Occurrences: 2

Context: ...assertEqual(info["missing_keys"], set())      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_hidden_states_output`

Occurrences: 2

Context: ...lf.model_tester.batch_size, seq_len, 1])      def test_hidden_states_output(self):         def _check_hidden_states_output(in...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_inference_integration`

Occurrences: 2

Context: ...rModelIntegrationTest(unittest.TestCase):     def test_inference_integration(self):         model = FastSpeech2ConformerModel....

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_inputs_embeds`

Occurrences: 2

Context: ...Conformer does not accept inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="F...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 2

Context: ...q_len, seq_len],             )      @slow     def test_model_from_pretrained(self):         model = FastSpeech2ConformerModel....

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...peech2Conformer has no input embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor   if is_torch...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...ormerModel,) if is_torch_available() else ()      test_resize_embeddings = False     is_encoder_decoder = True      def se...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...onformer does not output cross attentions     def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_save_load_strict`

Occurrences: 2

Context: ...dict, config, FastSpeech2ConformerModel)      def test_save_load_strict(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `test_training_integration`

Occurrences: 1

Context: ...pe, (1, 205, model.config.num_mel_bins))      def test_training_integration(self):         model = FastSpeech2ConformerModel....

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nfig,     is_torch_available, ) from transformers.testing_utils import (     Expectations,     require_g2p_en,   ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...onfig(             model_config=self.model_config.to_dict(), vocoder_config=self.vocoder_config.to_dict()  ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `torch`

Occurrences: 28

Context: ... ids_tensor   if is_torch_available():     import torch      from transformers import FastSpeech2Conforme...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `torch_device`

Occurrences: 29

Context: ... require_g2p_en,     require_torch,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ort inspect import tempfile import unittest  from transformers import (     FastSpeech2ConformerConfig,     Fast...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...WithHifiGanConfig,     is_torch_available, ) from transformers.testing_utils import (     Expectations,     require_g2p_en,   ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `unittest`

Occurrences: 11

Context: ... model."""  import inspect import tempfile import unittest  from transformers import (     FastSpeech2Confor...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `upsample_initial_channel`

Occurrences: 5

Context: ...edictor_layers=1,         num_mel_bins=8,         upsample_initial_channel=64,     ):         self.parent = parent         s...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...      self.is_training = is_training         self.vocab_size = hidden_size         self.hidden_size = hidden_s...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

### `vocoder_config`

Occurrences: 3

Context: ...duration_predictor_layers,         )         self.vocoder_config = FastSpeech2ConformerHifiGanConfig(             ...

[View in documentation](test_modeling_fastspeech2_conformer.py_docs.md)

