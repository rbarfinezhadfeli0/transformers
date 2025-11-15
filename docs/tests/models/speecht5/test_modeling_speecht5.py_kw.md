# Keywords: test_modeling_speecht5.py

**File**: `tests/models/speecht5/test_modeling_speecht5.py`
**Keywords extracted**: 254

---

## Keyword Index

### `ConfigTester`

Occurrences: 6

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...rt set_seed  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `ModelTesterMixin`

Occurrences: 6

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `OrderedDict`

Occurrences: 5

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch SpeechT5 model."""  import copy import inspect im...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `SpeechT5Config`

Occurrences: 9

Context: ... import cached_property  from transformers import SpeechT5Config, SpeechT5HifiGanConfig from transformers.testing_...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `SpeechT5ForSpeechToSpeechIntegrationTests`

Occurrences: 1

Context: ...ire_sentencepiece @require_tokenizers @slow class SpeechT5ForSpeechToSpeechIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `SpeechT5ForSpeechToSpeechTest`

Occurrences: 1

Context: ...f.num_mel_bins),         )   @require_torch class SpeechT5ForSpeechToSpeechTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `SpeechT5ForSpeechToSpeechTester`

Occurrences: 2

Context: ...eneration.",             )   @require_torch class SpeechT5ForSpeechToSpeechTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `SpeechT5ForSpeechToTextIntegrationTests`

Occurrences: 1

Context: ...ire_sentencepiece @require_tokenizers @slow class SpeechT5ForSpeechToTextIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `SpeechT5ForSpeechToTextTest`

Occurrences: 1

Context: ...no_past_slice, atol=1e-2))   @require_torch class SpeechT5ForSpeechToTextTest(ModelTesterMixin, unittest.TestCase, GenerationTe...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `SpeechT5ForSpeechToTextTester`

Occurrences: 2

Context: ...ntions(self):         pass   @require_torch class SpeechT5ForSpeechToTextTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `SpeechT5ForTextToSpeechIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class SpeechT5ForTextToSpeechIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `SpeechT5ForTextToSpeechTest`

Occurrences: 1

Context: ...f.num_mel_bins),         )   @require_torch class SpeechT5ForTextToSpeechTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `SpeechT5ForTextToSpeechTester`

Occurrences: 2

Context: ..., EXPECTED_TRANSCRIPTIONS)   @require_torch class SpeechT5ForTextToSpeechTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `SpeechT5HifiGanTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SpeechT5HifiGanTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `SpeechT5HifiGanTester`

Occurrences: 2

Context: ...LessEqual(generated_speech.shape[0], 310)   class SpeechT5HifiGanTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `SpeechT5ModelTest`

Occurrences: 1

Context: ...length, self.hidden_size))   @require_torch class SpeechT5ModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `SpeechT5ModelTester`

Occurrences: 2

Context: ...oder_attention_mask,     }   @require_torch class SpeechT5ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `TestCase`

Occurrences: 8

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (SpeechT5Model,) if is_...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `__init__`

Occurrences: 5

Context: ...@require_torch class SpeechT5ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `_load_datasamples`

Occurrences: 5

Context: ...rom_pretrained("microsoft/speecht5_asr")      def _load_datasamples(self, num_samples):         from datasets import ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `_mock_init_weights`

Occurrences: 3

Context: ...    # overwrite from test_modeling_common     def _mock_init_weights(self, module):         if hasattr(module, "weight...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `actual_batch_size`

Occurrences: 4

Context: ... num_mel_bins = model.config.num_mel_bins         actual_batch_size, _, actual_num_mel_bins = spectrograms.shape     ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `actual_num_mel_bins`

Occurrences: 4

Context: ...config.num_mel_bins         actual_batch_size, _, actual_num_mel_bins = spectrograms.shape         self.assertEqual(act...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `added_hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              added_hidden_states = 2             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...extToSpeech,) if is_torch_available() else ()     all_generative_model_classes = ()     is_encoder_decoder = True      def setUp...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `all_model_classes`

Occurrences: 22

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (SpeechT5Model,) if is_torch_available() else (...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `arg_names`

Occurrences: 15

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `attention_mask`

Occurrences: 66

Context: ...nput_ids=None,     decoder_input_values=None,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ..._values)         generated_transcript = processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `batch_size`

Occurrences: 39

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Fal...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `batched_inputs`

Occurrences: 3

Context: ...rch_device)             model.eval()              batched_inputs = inputs["spectrogram"].unsqueeze(0).repeat(2, 1,...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `batched_outputs`

Occurrences: 2

Context: ...            with torch.no_grad():                 batched_outputs = model(batched_inputs.to(torch_device))         ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `cached_property`

Occurrences: 6

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import SpeechT5Config, SpeechT...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `can_generate`

Occurrences: 1

Context: ...l_class(config)             self.assertTrue(model.can_generate())      def test_save_load_strict(self):         ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `check_config_arguments_init`

Occurrences: 1

Context: ..._init_without_params()         self.config_tester.check_config_arguments_init()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `check_config_can_be_init_without_params`

Occurrences: 1

Context: ...nfig_with_num_labels()         self.config_tester.check_config_can_be_init_without_params()         self.config_tester.check_config_argumen...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `check_hidden_states_output`

Occurrences: 6

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `cloned_embeddings`

Occurrences: 4

Context: ...ze_token_embeddings(model_vocab_size)             cloned_embeddings = model_embed.weight.clone()              # Check...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...ests()      def test_model_forward(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `config_class`

Occurrences: 5

Context: ...)         self.config_tester = ConfigTester(self, config_class=SpeechT5Config, hidden_size=37)      def test_con...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `config_tester`

Occurrences: 16

Context: ...l_tester = SpeechT5ModelTester(self)         self.config_tester = ConfigTester(self, config_class=SpeechT5Config,...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `conv_bias`

Occurrences: 10

Context: ...(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,       ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `conv_dim`

Occurrences: 10

Context: ...ion_heads=2,         intermediate_size=4,         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),     ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `conv_kernel`

Occurrences: 10

Context: ..., 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_c...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `conv_stride`

Occurrences: 11

Context: ...te_size=4,         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),        ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `correct_outlen`

Occurrences: 8

Context: ...)             out_len = len(outputs)              correct_outlen = 5              # loss is at first position     ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...lf.decoder_seq_length, self.vocab_size))      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = Speec...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...  upsample_initial_channel=32,         )      def create_and_check_model(self, config, input_values):         model = Spee...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `create_and_check_model_forward`

Occurrences: 8

Context: ...fn_dim=self.intermediate_size,         )      def create_and_check_model_forward(self, config, inputs_dict):         model = Speec...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `create_and_test_config_from_and_save_pretrained`

Occurrences: 1

Context: ..._config_to_json_file()         self.config_tester.create_and_test_config_from_and_save_pretrained()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `create_and_test_config_from_and_save_pretrained_subfolder`

Occurrences: 1

Context: ..._and_save_pretrained()         self.config_tester.create_and_test_config_from_and_save_pretrained_subfolder()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `create_and_test_config_to_json_file`

Occurrences: 1

Context: ...onfig_to_json_string()         self.config_tester.create_and_test_config_to_json_file()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `create_and_test_config_to_json_string`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.create_and_test_config_to_json_string()         self.config_tester.create_and_test_conf...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `create_and_test_config_with_num_labels`

Occurrences: 1

Context: ...pretrained_subfolder()         self.config_tester.create_and_test_config_with_num_labels()         self.config_tester.check_config_can_be_...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `cross_attentions`

Occurrences: 10

Context: ...    )              # cross attentions             cross_attentions = outputs.cross_attentions             self.asser...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `current_speaker_embedding`

Occurrences: 3

Context: ...return_tensors="pt").to(torch_device)             current_speaker_embedding = speaker_embeddings[i].unsqueeze(0)             ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `datasets`

Occurrences: 2

Context: ...load_datasamples(self, num_samples):         from datasets import load_dataset          ds = load_dataset("h...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `decoder_attention_mask`

Occurrences: 28

Context: ...r_input_values=None,     attention_mask=None,     decoder_attention_mask=None, ):     if input_ids is not None:         en...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `decoder_attentions`

Occurrences: 10

Context: ...en)              # decoder attentions             decoder_attentions = outputs.decoder_attentions             self.ass...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `decoder_dict`

Occurrences: 3

Context: ...s}      if decoder_input_ids is not None:         decoder_dict = {"decoder_input_ids": decoder_input_ids}     el...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,         )      def create...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `decoder_hidden_states`

Occurrences: 2

Context: ..._decoder:                 hidden_states = outputs.decoder_hidden_states                  self.assertIsInstance(hidden_sta...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `decoder_input_ids`

Occurrences: 18

Context: ...g,     input_ids=None,     input_values=None,     decoder_input_ids=None,     decoder_input_values=None,     attentio...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `decoder_input_values`

Occurrences: 29

Context: ...nput_values=None,     decoder_input_ids=None,     decoder_input_values=None,     attention_mask=None,     decoder_attent...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `decoder_key_length`

Occurrences: 6

Context: ...el_tester, "encoder_seq_length", seq_len)         decoder_key_length = getattr(self.model_tester, "decoder_key_length"...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `decoder_seq_length`

Occurrences: 36

Context: ...oder_seq_length=1024,  # speech is longer         decoder_seq_length=7,         is_training=False,         hidden_size...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `default_model`

Occurrences: 4

Context: ...(unittest.TestCase):     @cached_property     def default_model(self):         return SpeechT5ForTextToSpeech.fro...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `default_processor`

Occurrences: 9

Context: ...(unittest.TestCase):     @cached_property     def default_processor(self):         return SpeechT5Processor.from_pret...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `default_vocoder`

Occurrences: 3

Context: ...ision="refs/pr/19")      @cached_property     def default_vocoder(self):         return SpeechT5HifiGan.from_pretra...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `eating`

Occurrences: 1

Context: ...ming before us"             " similars drawn from eating and its results occur most readily to the mind", ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `encoder_attention_heads`

Occurrences: 4

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `encoder_attentions`

Occurrences: 6

Context: ...t, model_class))             attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `encoder_dict`

Occurrences: 3

Context: ...sk=None, ):     if input_ids is not None:         encoder_dict = {"input_ids": input_ids}     else:         enco...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `encoder_key_length`

Occurrences: 4

Context: ..."decoder_key_length", decoder_seq_length)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `encoder_layers`

Occurrences: 4

Context: ...        hidden_size=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...        ]             expected_arg_names.extend(["encoder_outputs"])             self.assertListEqual(arg_names[: l...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `encoder_seq_length`

Occurrences: 27

Context: ...f,         parent,         batch_size=13,         encoder_seq_length=1024,  # speech is longer         decoder_seq_len...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `expected_arg_names`

Occurrences: 19

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = [                 "input_values",              ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `expected_batch_size`

Occurrences: 4

Context: ...Validate generated spectrogram dimensions         expected_batch_size = len(input_text)         num_mel_bins = model.co...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 2

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `expected_num_layers`

Occurrences: 6

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `floats_tensor`

Occurrences: 8

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...rname)                 model2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)            ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `functools`

Occurrences: 1

Context: ...port inspect import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `generate_speech`

Occurrences: 14

Context: ...inistic behavior         generated_speech = model.generate_speech(input_ids, speaker_embeddings=speaker_embeddings)...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `generated_ids`

Occurrences: 4

Context: ...sors="pt").input_values.to(torch_device)          generated_ids = model.generate(input_values)         generated_...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `generated_speech`

Occurrences: 7

Context: ...eed(555)  # Ensure deterministic behavior         generated_speech = model.generate_speech(input_ids, speaker_embedd...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `generated_speech_with_generate`

Occurrences: 2

Context: ...555)  # Reset seed for consistent results         generated_speech_with_generate = model.generate(             input_ids, attentio...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `generated_transcript`

Occurrences: 2

Context: ...erated_ids = model.generate(input_values)         generated_transcript = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `generated_transcripts`

Occurrences: 2

Context: ...ut_values, attention_mask=attention_mask)         generated_transcripts = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `get_config`

Occurrences: 10

Context: ...ch_size, self.seq_length])          config = self.get_config()         inputs_dict = prepare_inputs_dict(     ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `get_decoder`

Occurrences: 1

Context: ...   model = SpeechT5ForSpeechToText(config=config).get_decoder().to(torch_device).eval()         input_ids = inp...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `get_output_embeddings`

Occurrences: 3

Context: ...put embeddings -> leave test             if model.get_output_embeddings() is None:                 continue              ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `get_subsampled_output_lengths`

Occurrences: 1

Context: ...   vocab_size=self.vocab_size,         )      def get_subsampled_output_lengths(self, input_lengths):         """         Compute...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...g_keys = False     is_encoder_decoder = False     has_attentions = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `hidden_size`

Occurrences: 31

Context: ...is_training=False,         vocab_size=81,         hidden_size=24,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `hidden_states`

Occurrences: 16

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `input_embeds`

Occurrences: 7

Context: ...g_names)      @unittest.skip(reason="Model has no input_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `input_ids`

Occurrences: 42

Context: ...     )   def prepare_inputs_dict(     config,     input_ids=None,     input_values=None,     decoder_input_id...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `input_lengths`

Occurrences: 4

Context: ...   )      def get_subsampled_output_lengths(self, input_lengths):         """         Computes the output length ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `input_speech`

Occurrences: 6

Context: ...      processor = self.default_processor          input_speech = self._load_datasamples(1)          input_values...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `input_text`

Occurrences: 11

Context: ...      processor = self.default_processor          input_text = "Mister Quilter is the apostle of the middle cl...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `input_values`

Occurrences: 42

Context: ..._inputs_dict(     config,     input_ids=None,     input_values=None,     decoder_input_ids=None,     decoder_inp...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `inputs_dict`

Occurrences: 95

Context: ...gth])          config = self.get_config()         inputs_dict = prepare_inputs_dict(             config,       ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ct, config, model_class)      # this model has no inputs_embeds     @unittest.skip(reason="Model has no input_emb...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `inspect`

Occurrences: 6

Context: ...he PyTorch SpeechT5 model."""  import copy import inspect import tempfile import unittest from functools im...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `intermediate_size`

Occurrences: 20

Context: ..._layers=2,         num_attention_heads=2,         intermediate_size=4,     ):         self.parent = parent         se...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `is_encoder_decoder`

Occurrences: 15

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True      test_resize_embeddings = False      d...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `is_torch_available`

Occurrences: 8

Context: ...nfig from transformers.testing_utils import (     is_torch_available,     require_deterministic_for_xpu,     require_s...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `is_training`

Occurrences: 16

Context: ...     batch_size=13,         seq_length=7,         is_training=False,         vocab_size=81,         hidden_size...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `key_length`

Occurrences: 2

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)          for model_class in...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...ut_values)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 2

Context: ...t          ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...(self, num_samples):         from datasets import load_dataset          ds = load_dataset("hf-internal-testing/l...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `masked_spec_embed`

Occurrences: 6

Context: ... module.bias.fill_(3)         if hasattr(module, "masked_spec_embed") and module.masked_spec_embed is not None:      ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `max_length`

Occurrences: 8

Context: ...     inputs = processor(text=input_text, padding="max_length", max_length=128, return_tensors="pt").to(torch_d...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_model_forward(self):     ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `model_class`

Occurrences: 59

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `model_embed`

Occurrences: 7

Context: ...trieve the embeddings and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `model_in_dim`

Occurrences: 1

Context: ...        return SpeechT5HifiGanConfig(             model_in_dim=self.num_mel_bins,             upsample_initial_c...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `model_tester`

Occurrences: 89

Context: ...ddings = False      def setUp(self):         self.model_tester = SpeechT5ModelTester(self)         self.config_t...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `model_vocab_size`

Occurrences: 17

Context: ...size increases the model's vocab size             model_vocab_size = config.vocab_size             model.resize_toke...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `models_equal`

Occurrences: 3

Context: ...e first part of the embedding matrix.             models_equal = True             for p1, p2 in zip(cloned_embed...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...tch_size, 3), config.vocab_size).clamp(2)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `next_tokens`

Occurrences: 4

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `no_grad`

Occurrences: 10

Context: ..._key_length             )              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `num_attention_heads`

Occurrences: 28

Context: ...den_size=24,         num_hidden_layers=2,         num_attention_heads=2,         intermediate_size=4,     ):         se...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 10

Context: ...alse,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,         vocab_size=81,     ):         self.par...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 10

Context: ...ernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,     ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `num_hidden_layers`

Occurrences: 32

Context: ...   vocab_size=81,         hidden_size=24,         num_hidden_layers=2,         num_attention_heads=2,         interme...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `num_mel_bins`

Occurrences: 31

Context: ...termediate_size=4,         vocab_size=81,         num_mel_bins=20,         reduction_factor=2,         speech_de...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `num_samples`

Occurrences: 4

Context: ...t/speecht5_asr")      def _load_datasamples(self, num_samples):         from datasets import load_dataset      ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `original_config`

Occurrences: 6

Context: ... def test_resize_embeddings_untied(self):         original_config, inputs_dict = self.model_tester.prepare_config_a...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `out_len`

Occurrences: 6

Context: ...ed_encoder_key_length],             )             out_len = len(outputs)              correct_outlen = 5   ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `output_attentions`

Occurrences: 10

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `output_embeds`

Occurrences: 8

Context: ...ig.vocab_size, model_vocab_size + 10)             output_embeds = model.get_output_embeddings()             self....

[View in documentation](test_modeling_speecht5.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(             next_tokens, attention_mask=...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `output_hidden_states`

Occurrences: 12

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `output_loading_info`

Occurrences: 3

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `past_key_values`

Occurrences: 7

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...eechT5Model,) if is_torch_available() else ()     pipeline_model_mapping = (         {"automatic-speech-recognition": Spee...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 22

Context: ...lf.intermediate_size = intermediate_size      def prepare_config_and_inputs(self):         input_values = floats_tensor([self...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 18

Context: ...    )         return config, inputs_dict      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `prepare_inputs_dict`

Occurrences: 5

Context: ...chT5Model,         SpeechT5Processor,     )   def prepare_inputs_dict(     config,     input_ids=None,     input_values...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `random_attention_mask`

Occurrences: 9

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...en_state"]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `reduction_factor`

Occurrences: 12

Context: ...  vocab_size=81,         num_mel_bins=20,         reduction_factor=2,         speech_decoder_postnet_layers=2,      ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `require_deterministic_for_xpu`

Occurrences: 3

Context: ...esting_utils import (     is_torch_available,     require_deterministic_for_xpu,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `require_sentencepiece`

Occurrences: 4

Context: ...available,     require_deterministic_for_xpu,     require_sentencepiece,     require_tokenizers,     require_torch,     s...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `require_tokenizers`

Occurrences: 4

Context: ...rministic_for_xpu,     require_sentencepiece,     require_tokenizers,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `require_torch`

Occurrences: 13

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_speecht5.py_docs.md)

### `resize_token_embeddings`

Occurrences: 5

Context: ..._vocab_size = config.vocab_size             model.resize_token_embeddings(model_vocab_size + 10)             self.assertEqu...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_len = getattr(self.model_test...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `return_output_lengths`

Occurrences: 6

Context: ...ention_mask=inputs["attention_mask"],             return_output_lengths=True,         )          # Validate generated spe...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...     input_values = processor(audio=input_speech, return_tensors="pt").input_values.to(torch_device)          gene...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `run_common_tests`

Occurrences: 4

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model_forward(self):         conf...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model2, info = model_...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `self_attentions`

Occurrences: 6

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `seq_len`

Occurrences: 10

Context: ...mmon()         config.return_dict = True          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `seq_length`

Occurrences: 25

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=False,         vocab_size=...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `setUp`

Occurrences: 5

Context: ...True      test_resize_embeddings = False      def setUp(self):         self.model_tester = SpeechT5ModelT...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `set_seed`

Occurrences: 14

Context: ..._device, ) from transformers.trainer_utils import set_seed  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...ranscript = processor.batch_decode(generated_ids, skip_special_tokens=True)          EXPECTED_TRANSCRIPTIONS = [       ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `speaker_embeddings`

Occurrences: 29

Context: ..._tensors="pt").input_ids.to(torch_device)         speaker_embeddings = torch.zeros((1, 512), device=torch_device)     ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `spectrogram_lengths`

Occurrences: 8

Context: ...sure deterministic behavior         spectrograms, spectrogram_lengths = model.generate_speech(             input_ids=in...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `speech_decoder_postnet_layers`

Occurrences: 10

Context: ..._mel_bins=20,         reduction_factor=2,         speech_decoder_postnet_layers=2,         speech_decoder_postnet_units=32,      ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `speech_decoder_postnet_units`

Occurrences: 10

Context: ...         speech_decoder_postnet_layers=2,         speech_decoder_postnet_units=32,         speech_decoder_prenet_units=32,     )...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `speech_decoder_prenet_units`

Occurrences: 10

Context: ...         speech_decoder_postnet_units=32,         speech_decoder_prenet_units=32,     ):         self.parent = parent         s...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `speech_samples`

Occurrences: 4

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id")[:num_samples]["audio"]          r...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `subsampled_encoder_key_length`

Occurrences: 8

Context: ...     encoder_seq_length             )             subsampled_encoder_key_length = model.speecht5.encoder.prenet._get_feat_extract...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `subsampled_encoder_seq_length`

Occurrences: 6

Context: ...rch_device)             model.eval()              subsampled_encoder_seq_length = model.speecht5.encoder.prenet._get_feat_extract...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `subsampled_seq_length`

Occurrences: 4

Context: ...ength = self.model_tester.seq_length              subsampled_seq_length = model.speecht5.encoder.prenet._get_feat_extract...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...chT5 model."""  import copy import inspect import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ...batching_equivalence(self):         pass      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_batch_generation`

Occurrences: 1

Context: ...    )      @require_deterministic_for_xpu     def test_batch_generation(self):         model = self.default_model        ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_batched_inputs_outputs`

Occurrences: 1

Context: ...en_states_attentions(self):         pass      def test_batched_inputs_outputs(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_batching_equivalence`

Occurrences: 3

Context: ...skip(reason="skipped because of dropout")     def test_batching_equivalence(self):         pass      def test_attention_outpu...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_config`

Occurrences: 5

Context: ...ig_class=SpeechT5Config, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 3

Context: ..._check_model_forward(*config_and_inputs)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_determinism`

Occurrences: 2

Context: ... present in SpeechT5SpeechDecoderPrenet")     def test_determinism(self):         pass      @unittest.skip(reason="s...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_forward_signature`

Occurrences: 5

Context: ..._check_model_forward(*config_and_inputs)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_generate_continue_from_past_key_values`

Occurrences: 1

Context: ...joao, eustache): have a look at this test     def test_generate_continue_from_past_key_values(self):         pass   @require_torch @require_sen...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...joao, eustache): have a look at this test     def test_generate_without_input_ids(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_generation`

Occurrences: 1

Context: ..., revision="refs/pr/1").to(torch_device)      def test_generation(self):         model = self.default_model        ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_generation_librispeech`

Occurrences: 2

Context: ...urn [x["array"] for x in speech_samples]      def test_generation_librispeech(self):         model = SpeechT5ForSpeechToText.fr...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_generation_librispeech_batched`

Occurrences: 1

Context: ...ted_transcript, EXPECTED_TRANSCRIPTIONS)      def test_generation_librispeech_batched(self):         model = SpeechT5ForSpeechToText.fr...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_hidden_states_output`

Occurrences: 3

Context: ...xpected_arg_names)], expected_arg_names)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_inputs_embeds`

Occurrences: 5

Context: ....skip(reason="Model has no input_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_mismatched_shapes`

Occurrences: 1

Context: ...e     test_resize_position_embeddings = False     test_mismatched_shapes = False     test_missing_keys = False     is_enco...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...gs = False     test_mismatched_shapes = False     test_missing_keys = False     is_encoder_decoder = False     has_at...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...fig_tester.check_config_arguments_init()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_model_can_generate`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model_can_generate(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_model_forward`

Occurrences: 4

Context: ...   self.config_tester.run_common_tests()      def test_model_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_model_forward_with_labels`

Occurrences: 2

Context: ..._check_model_forward(*config_and_inputs)      def test_model_forward_with_labels(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 3

Context: ....skip(reason="Model has no input_embeds")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 3

Context: ... present in SpeechT5SpeechDecoderPrenet")     def test_model_outputs_equivalence(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_modeling_common`

Occurrences: 4

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_one_to_many_generation`

Occurrences: 1

Context: ...    )      @require_deterministic_for_xpu     def test_one_to_many_generation(self):         model = self.default_model        ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_resize_embeddings`

Occurrences: 7

Context: ... else {}     )     is_encoder_decoder = True      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_resize_embeddings_untied(self):         original_config, inputs_dict = sel...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_resize_position_embeddings`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     test_resize_position_embeddings = False     test_mismatched_shapes = False     te...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...are_for_class(inputs_dict, model_class))      def test_resize_tokens_embeddings(self):         original_config, inputs_dict = sel...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 5

Context: ...p(reason="Decoder cannot keep gradients")     def test_retain_grad_hidden_states_attentions(self):         pass   @require_torch class Speech...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_save_load`

Occurrences: 2

Context: ... present in SpeechT5SpeechDecoderPrenet")     def test_save_load(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_save_load_strict`

Occurrences: 3

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_training`

Occurrences: 3

Context: ...p(reason="Training is not supported yet")     def test_training(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 3

Context: ...p(reason="Training is not supported yet")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 3

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 3

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      # overwrite from test_mo...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_unbatched_inputs_outputs`

Occurrences: 1

Context: ...dims for input and output"             )      def test_unbatched_inputs_outputs(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...trainer_utils import set_seed  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...T5Config, SpeechT5HifiGanConfig from transformers.testing_utils import (     is_torch_available,     require_dete...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...ddings is set to False")          original_config.tie_word_embeddings = False          # if model cannot untied embeddi...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `torch`

Occurrences: 24

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         SpeechT5F...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `torch_device`

Occurrences: 41

Context: ...uire_tokenizers,     require_torch,     slow,     torch_device, ) from transformers.trainer_utils import set_see...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...,     slow,     torch_device, ) from transformers.trainer_utils import set_seed  from ...generation.test_utils im...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...ttest from functools import cached_property  from transformers import SpeechT5Config, SpeechT5HifiGanConfig from...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...import SpeechT5Config, SpeechT5HifiGanConfig from transformers.testing_utils import (     is_torch_available,     require_dete...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...require_torch,     slow,     torch_device, ) from transformers.trainer_utils import set_seed  from ...generation.test_utils im...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `unittest`

Occurrences: 49

Context: ...import copy import inspect import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `upsample_initial_channel`

Occurrences: 1

Context: ...      model_in_dim=self.num_mel_bins,             upsample_initial_channel=32,         )      def create_and_check_model(sel...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_speecht5.py_docs.md)

### `vocab_size`

Occurrences: 30

Context: ... seq_length=7,         is_training=False,         vocab_size=81,         hidden_size=24,         num_hidden_la...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `waveform_lengths`

Occurrences: 6

Context: ...        waveforms = vocoder(spectrograms)         waveform_lengths = [int(waveforms.size(1) / max(spectrogram_length...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `waveform_lengths_with_vocoder`

Occurrences: 4

Context: ...onsistent results         waveforms_with_vocoder, waveform_lengths_with_vocoder = model.generate_speech(             input_ids=in...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `waveform_with_integrated_vocoder`

Occurrences: 4

Context: ...  # Reset seed for consistent results             waveform_with_integrated_vocoder = model.generate_speech(                 input_id...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `waveforms_with_vocoder`

Occurrences: 6

Context: ...555)  # Reset seed for consistent results         waveforms_with_vocoder, waveform_lengths_with_vocoder = model.generate_s...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `waveforms_with_vocoder_no_lengths`

Occurrences: 4

Context: ...555)  # Reset seed for consistent results         waveforms_with_vocoder_no_lengths = model.generate_speech(             input_ids=in...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `weight_g`

Occurrences: 9

Context: ...odule.weight.fill_(3)         if hasattr(module, "weight_g") and module.weight_g is not None:             mo...

[View in documentation](test_modeling_speecht5.py_docs.md)

### `weight_v`

Occurrences: 9

Context: ...eight_g.data.fill_(3)         if hasattr(module, "weight_v") and module.weight_v is not None:             mo...

[View in documentation](test_modeling_speecht5.py_docs.md)

