# Keywords: test_modeling_speech_encoder_decoder.py

**File**: `tests/models/speech_encoder_decoder/test_modeling_speech_encoder_decoder.py`
**Keywords extracted**: 139

---

## Keyword Index

### `BaseModelOutput`

Occurrences: 2

Context: ...  )     from transformers.modeling_outputs import BaseModelOutput     from transformers.models.speech_to_text.model...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `BertModelTester`

Occurrences: 3

Context: ...ention_mask from ..bert.test_modeling_bert import BertModelTester from ..speech_to_text.test_modeling_speech_to_tex...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `EncoderDecoderMixin`

Occurrences: 3

Context: ... import Speech2TextEncoder   @require_torch class EncoderDecoderMixin:     def get_encoder_decoder_model(self, config, ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `SdpaAttention`

Occurrences: 1

Context: ... submodule.__class__.__name__                 if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_na...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `SdpaSelfAttention`

Occurrences: 1

Context: ...             if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_name:                     raise ValueEr...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `Speech2TextBertModelTest`

Occurrences: 1

Context: ...er_token_labels,         }   @require_torch class Speech2TextBertModelTest(EncoderDecoderMixin, unittest.TestCase):     def ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `Speech2TextEncoder`

Occurrences: 5

Context: ...els.speech_to_text.modeling_speech_to_text import Speech2TextEncoder   @require_torch class EncoderDecoderMixin:     d...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `Speech2TextModelTester`

Occurrences: 2

Context: ...peech_to_text.test_modeling_speech_to_text import Speech2TextModelTester from ..wav2vec2.test_modeling_wav2vec2 import Wav...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `SpeechEncoderDecoderConfig`

Occurrences: 3

Context: ...formers import (         BertLMHeadModel,         SpeechEncoderDecoderConfig,         SpeechEncoderDecoderModel,         Wav2V...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `SpeechEncoderDecoderModel`

Occurrences: 20

Context: ...odel,         SpeechEncoderDecoderConfig,         SpeechEncoderDecoderModel,         Wav2Vec2Model,     )     from transforme...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `TemporaryDirectory`

Occurrences: 5

Context: ...2[np.isnan(out_2)] = 0              with tempfile.TemporaryDirectory() as tmpdirname:                 enc_dec_model.sa...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...v2Vec2BertModelTest(EncoderDecoderMixin, unittest.TestCase):     def get_pretrained_model_and_inputs(self): ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...     else:                 with self.assertRaises(ValueError):                     model_sdpa_explicit = Speec...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `Wav2Vec2BertModelTest`

Occurrences: 1

Context: ...ve SDPA attention layers")   @require_torch class Wav2Vec2BertModelTest(EncoderDecoderMixin, unittest.TestCase):     def ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `Wav2Vec2ModelTester`

Occurrences: 2

Context: ...ter from ..wav2vec2.test_modeling_wav2vec2 import Wav2Vec2ModelTester   if is_torch_available():     import numpy as np...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `add_cross_attention`

Occurrences: 3

Context: ...     self.assertTrue(enc_dec_model.config.decoder.add_cross_attention)         self.assertTrue(enc_dec_model.config.is_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `after_outputs`

Occurrences: 6

Context: ...  enc_dec_model.to(torch_device)                  after_outputs = enc_dec_model(                     input_values...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `attention_mask`

Occurrences: 40

Context: ...ed_configs(         self,         config,         attention_mask,         decoder_config,         decoder_input_id...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...chEncoderDecoderModel.from_pretrained(tmpdirname, attn_implementation="sdpa")                 model_sdpa_explicit = mod...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ..., "google-bert/bert-base-cased"         )         batch_size = 13         input_values = floats_tensor([batch_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `bert_model_tester`

Occurrences: 4

Context: ...     def prepare_config_and_inputs(self):         bert_model_tester = BertModelTester(self)         wav2vec2_model_te...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model`

Occurrences: 2

Context: ... (decoder_config.vocab_size,))         )      def check_encoder_decoder_model(         self,         config,         attention_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_from_pretrained`

Occurrences: 3

Context: ... (decoder_config.vocab_size,))         )      def check_encoder_decoder_model_from_pretrained(         self,         config,         attention_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_from_pretrained_configs`

Occurrences: 2

Context: ...ned_model_and_inputs(self):         pass      def check_encoder_decoder_model_from_pretrained_configs(         self,         config,         attention_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_generate`

Occurrences: 2

Context: ...ntion_input_seq_len, seq_len),         )      def check_encoder_decoder_model_generate(         self, config, decoder_config, input_valu...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_output_attentions`

Occurrences: 2

Context: ...    self.assertLessEqual(max_diff, 1e-5)      def check_encoder_decoder_model_output_attentions(         self,         config,         attention_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `check_encoder_decoder_model_with_inputs`

Occurrences: 2

Context: ... (decoder_config.vocab_size,))         )      def check_encoder_decoder_model_with_inputs(         self,         config,         attention_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `check_save_and_load`

Occurrences: 2

Context: ... (decoder_config.vocab_size,))         )      def check_save_and_load(         self,         config,         attention_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `check_save_and_load_encoder_decoder_model`

Occurrences: 2

Context: ...    self.assertLessEqual(max_diff, 1e-5)      def check_save_and_load_encoder_decoder_model(         self,         config,         attention_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `class_name`

Occurrences: 3

Context: ...e in model_eager.named_modules():                 class_name = submodule.__class__.__name__                 if...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `cross_attention_input_seq_len`

Occurrences: 2

Context: ...n(cross_attentions), num_decoder_layers)          cross_attention_input_seq_len = decoder_input_ids.shape[-1]         self.assert...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ... decoder_input_ids.shape[-1]),         )          cross_attentions = outputs_encoder_decoder["cross_attentions"]    ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_attention_mask`

Occurrences: 39

Context: ...ecoder_config,         decoder_input_ids,         decoder_attention_mask,         input_values=None,         input_feature...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_attentions`

Occurrences: 4

Context: ....num_attention_heads, seq_len, seq_len))          decoder_attentions = outputs_encoder_decoder["decoder_attentions"]  ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_attn`

Occurrences: 3

Context: ...l.encoder._supports_sdpa else "eager"             decoder_attn = "sdpa" if model.decoder._supports_sdpa else "ea...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_choice_labels`

Occurrences: 6

Context: ...ls,             decoder_token_labels,             decoder_choice_labels,             encoder_attention_mask,             ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_config`

Occurrences: 48

Context: ...:     def get_encoder_decoder_model(self, config, decoder_config):         pass      def prepare_config_and_inputs...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_config_and_inputs`

Occurrences: 4

Context: ..._model_tester.prepare_config_and_inputs()         decoder_config_and_inputs = bert_model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_input_ids`

Occurrences: 54

Context: ...  attention_mask,         decoder_config,         decoder_input_ids,         decoder_attention_mask,         input_va...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_input_mask`

Occurrences: 4

Context: ...,             decoder_token_type_ids,             decoder_input_mask,             decoder_sequence_labels,            ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_model`

Occurrences: 21

Context: ...,         **kwargs,     ):         encoder_model, decoder_model = self.get_encoder_decoder_model(config, decoder_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_pretrained_model_name_or_path`

Occurrences: 1

Context: ..._or_path=encoder_tmp_dirname,                     decoder_pretrained_model_name_or_path=decoder_tmp_dirname,                 )           ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_sequence_labels`

Occurrences: 6

Context: ..._ids,             decoder_input_mask,             decoder_sequence_labels,             decoder_token_labels,             de...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_start_token_id`

Occurrences: 2

Context: ...c_model.generate(             inputs,             decoder_start_token_id=enc_dec_model.config.decoder.pad_token_id,       ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_tmp_dirname`

Occurrences: 3

Context: ...                 tempfile.TemporaryDirectory() as decoder_tmp_dirname,             ):                 enc_dec_model.enc...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_token_labels`

Occurrences: 8

Context: ...             decoder_sequence_labels,             decoder_token_labels,             decoder_choice_labels,             e...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `decoder_token_type_ids`

Occurrences: 6

Context: ...onfig,             decoder_input_ids,             decoder_token_type_ids,             decoder_input_mask,             deco...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `enc_dec_model`

Occurrences: 50

Context: ...coder_decoder_config.decoder.is_decoder)          enc_dec_model = SpeechEncoderDecoderModel(encoder_decoder_confi...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `encoder_attention_mask`

Occurrences: 2

Context: ...s,             decoder_choice_labels,             encoder_attention_mask,             _,         ) = decoder_config_and_in...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `encoder_attentions`

Occurrences: 4

Context: ...put_features is None else input_features          encoder_attentions = outputs_encoder_decoder["encoder_attentions"]  ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `encoder_attn`

Occurrences: 3

Context: ...below that `SDPA` layers are present)             encoder_attn = "sdpa" if model.encoder._supports_sdpa else "ea...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `encoder_config`

Occurrences: 3

Context: ...s_dict = self.prepare_config_and_inputs()         encoder_config, decoder_config = inputs_dict["config"], inputs_d...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `encoder_config_and_inputs`

Occurrences: 4

Context: ..._model_tester = Wav2Vec2ModelTester(self)         encoder_config_and_inputs = wav2vec2_model_tester.prepare_config_and_inputs...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `encoder_decoder_config`

Occurrences: 3

Context: ...t_features=None,         **kwargs,     ):         encoder_decoder_config = SpeechEncoderDecoderConfig.from_encoder_decoder...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...lOutput(last_hidden_state=outputs_encoder_decoder.encoder_hidden_states[-1])         outputs_encoder_decoder = enc_dec_mo...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `encoder_model`

Occurrences: 21

Context: ...t_features=None,         **kwargs,     ):         encoder_model, decoder_model = self.get_encoder_decoder_model(c...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...+ (decoder_config.vocab_size,))         )         encoder_outputs = BaseModelOutput(last_hidden_state=outputs_encod...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `encoder_pretrained_model_name_or_path`

Occurrences: 1

Context: ...m_encoder_decoder_pretrained(                     encoder_pretrained_model_name_or_path=encoder_tmp_dirname,                     decoder_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `encoder_tmp_dirname`

Occurrences: 3

Context: ...                 tempfile.TemporaryDirectory() as encoder_tmp_dirname,                 tempfile.TemporaryDirectory() as...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...eration         if hasattr(enc_dec_model.config, "eos_token_id"):             enc_dec_model.config.eos_token_id ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ...ch_device, )  from ...test_modeling_common import floats_tensor, ids_tensor, random_attention_mask from ..bert.te...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `from_encoder_decoder_configs`

Occurrences: 2

Context: ...coder_decoder_config = SpeechEncoderDecoderConfig.from_encoder_decoder_configs(config, decoder_config)         self.assertTrue(e...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `from_encoder_decoder_pretrained`

Occurrences: 4

Context: ...        enc_dec_model = SpeechEncoderDecoderModel.from_encoder_decoder_pretrained(**kwargs)         enc_dec_model.to(torch_device) ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...        enc_dec_model = SpeechEncoderDecoderModel.from_pretrained(tmpdirname)                 enc_dec_model.to(torc...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `generated_output`

Occurrences: 2

Context: ...bos token id, so use pad_token_id instead         generated_output = enc_dec_model.generate(             inputs,    ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ..._token_id = None         if hasattr(enc_dec_model.generation_config, "eos_token_id"):             enc_dec_model.gener...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `get_encoder_decoder_model`

Occurrences: 11

Context: ...@require_torch class EncoderDecoderMixin:     def get_encoder_decoder_model(self, config, decoder_config):         pass      ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `get_pretrained_model_and_inputs`

Occurrences: 4

Context: ...re_config_and_inputs(self):         pass      def get_pretrained_model_and_inputs(self):         pass      def check_encoder_decode...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...torch_device)         model.train()         model.gradient_checkpointing_enable()         model.config.decoder_start_token_id = 0...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...rom ...test_modeling_common import floats_tensor, ids_tensor, random_attention_mask from ..bert.test_modeling_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `input_features`

Occurrences: 39

Context: ...ttention_mask,         input_values=None,         input_features=None,         **kwargs,     ):         encoder_de...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `input_ids_dict`

Occurrences: 18

Context: ...    def test_encoder_decoder_model(self):         input_ids_dict = self.prepare_config_and_inputs()         self.c...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `input_mask`

Occurrences: 4

Context: ...    config,             input_values,             input_mask,         ) = encoder_config_and_inputs         ( ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `input_values`

Occurrences: 34

Context: ...nput_ids,         decoder_attention_mask,         input_values=None,         input_features=None,         **kwar...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `inputs_dict`

Occurrences: 12

Context: ...st_training_gradient_checkpointing(self):         inputs_dict = self.prepare_config_and_inputs()         encode...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...   self.assertTrue(encoder_decoder_config.decoder.is_decoder)          enc_dec_model = SpeechEncoderDecoderMod...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...l()          self.assertTrue(enc_dec_model.config.is_encoder_decoder)         self.assertFalse(enc_dec_model.config.ti...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...empfile import unittest  from transformers import is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      )         encoder_outputs = BaseModelOutput(last_hidden_state=outputs_encoder_decoder.encoder_hidden_states[-1]...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `max_diff`

Occurrences: 6

Context: ...       out_1[np.isnan(out_1)] = 0                 max_diff = np.amax(np.abs(out_1 - out_2))                 ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...ec_model.config.decoder.pad_token_id,             max_length=decoder_config.max_length,         )         self...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `model_eager`

Occurrences: 7

Context: ...ntation="sdpa"                     )              model_eager = SpeechEncoderDecoderModel.from_pretrained(     ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ... 0         model.config.pad_token_id = 0          model_inputs = {             "attention_mask": inputs_dict["at...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `model_sdpa`

Occurrences: 6

Context: ...    model.save_pretrained(tmpdirname)             model_sdpa = SpeechEncoderDecoderModel.from_pretrained(tmpdi...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `model_sdpa_explicit`

Occurrences: 5

Context: ...sdpa" and decoder_attn == "sdpa":                 model_sdpa_explicit = SpeechEncoderDecoderModel.from_pretrained(tmpdi...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...       Wav2Vec2Model,     )     from transformers.modeling_outputs import BaseModelOutput     from transformers.mode...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `modeling_speech_to_text`

Occurrences: 1

Context: ...utput     from transformers.models.speech_to_text.modeling_speech_to_text import Speech2TextEncoder   @require_torch class ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...)              for name, submodule in model_eager.named_modules():                 class_name = submodule.__class...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...)         enc_dec_model.eval()         with torch.no_grad():             outputs = enc_dec_model(          ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...rtEqual(encoder_attentions[0].shape[-3:], (config.num_attention_heads, seq_len, seq_len))          decoder_attentions =...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `num_decoder_layers`

Occurrences: 5

Context: ...uts_encoder_decoder["decoder_attentions"]         num_decoder_layers = (             decoder_config.num_decoder_layers...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ... self.assertEqual(len(encoder_attentions), config.num_hidden_layers)          seq_len = enc_dec_model.encoder._get_fe...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `numpy`

Occurrences: 7

Context: ...ModelTester   if is_torch_available():     import numpy as np     import torch      from transformers imp...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...ttention_mask=decoder_attention_mask,             output_attentions=True,         )          inputs = input_values if...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ...ttention_mask=decoder_attention_mask,             output_hidden_states=True,         )         self.assertEqual(        ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `outputs_encoder_decoder`

Occurrences: 15

Context: ...nc_dec_model.config.tie_word_embeddings)          outputs_encoder_decoder = enc_dec_model(             input_values=input_v...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `outputs_encoder_decoder_kwarg`

Occurrences: 2

Context: ...+ (decoder_config.vocab_size,))         )         outputs_encoder_decoder_kwarg = enc_dec_model(             inputs=inputs,      ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...      # Bert does not have a bos token id, so use pad_token_id instead         generated_output = enc_dec_model....

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 16

Context: ...f, config, decoder_config):         pass      def prepare_config_and_inputs(self):         pass      def get_pretrained_model...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 2

Context: ...    decoder_config_and_inputs = bert_model_tester.prepare_config_and_inputs_for_decoder()         (             config,             input...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `random_attention_mask`

Occurrences: 5

Context: ...modeling_common import floats_tensor, ids_tensor, random_attention_mask from ..bert.test_modeling_bert import BertModelTe...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `require_deterministic_for_xpu`

Occurrences: 4

Context: ...able from transformers.testing_utils import (     require_deterministic_for_xpu,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...s import (     require_deterministic_for_xpu,     require_torch,     slow,     torch_device, )  from ...test_mode...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...nput_ids,         decoder_attention_mask,         return_dict,         input_values=None,         input_feature...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `save_pretrained`

Occurrences: 5

Context: ...ry() as tmpdirname:                 enc_dec_model.save_pretrained(tmpdirname)                 enc_dec_model = Speec...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...r_attentions), config.num_hidden_layers)          seq_len = enc_dec_model.encoder._get_feat_extract_output_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `speech_to_text`

Occurrences: 2

Context: ....test_modeling_bert import BertModelTester from ..speech_to_text.test_modeling_speech_to_text import Speech2TextMo...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `tempfile`

Occurrences: 6

Context: ...ons and # limitations under the License.   import tempfile import unittest  from transformers import is_torc...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model`

Occurrences: 1

Context: ...ape[0],) + (decoder_config.max_length,))      def test_encoder_decoder_model(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_from_pretrained`

Occurrences: 1

Context: ...rom_pretrained_configs(**input_ids_dict)      def test_encoder_decoder_model_from_pretrained(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_from_pretrained_configs`

Occurrences: 2

Context: ...oder_model_with_inputs(**input_ids_dict)      def test_encoder_decoder_model_from_pretrained_configs(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_from_pretrained_return_dict`

Occurrences: 1

Context: ...ned(**input_ids_dict, return_dict=False)      def test_encoder_decoder_model_from_pretrained_return_dict(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_generate`

Occurrences: 1

Context: ...odel_output_attentions(**input_ids_dict)      def test_encoder_decoder_model_generate(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_output_attentions`

Occurrences: 1

Context: ..._encoder_decoder_model(**input_ids_dict)      def test_encoder_decoder_model_output_attentions(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_encoder_decoder_model_with_inputs`

Occurrences: 1

Context: ..._encoder_decoder_model(**input_ids_dict)      def test_encoder_decoder_model_with_inputs(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_modeling_bert`

Occurrences: 1

Context: ...or, ids_tensor, random_attention_mask from ..bert.test_modeling_bert import BertModelTester from ..speech_to_text.test...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...test_modeling_common import floats_tensor, ids_tensor, random_attentio...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_modeling_speech_to_text`

Occurrences: 1

Context: ...bert import BertModelTester from ..speech_to_text.test_modeling_speech_to_text import Speech2TextModelTester from ..wav2vec2.tes...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_real_model_save_load_from_pretrained`

Occurrences: 2

Context: ... @slow     @require_deterministic_for_xpu     def test_real_model_save_load_from_pretrained(self):         model_2, inputs = self.get_pretrai...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_save_and_load_from_encoder_decoder_pretrained`

Occurrences: 1

Context: ...lf.check_save_and_load(**input_ids_dict)      def test_save_and_load_from_encoder_decoder_pretrained(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_save_and_load_from_pretrained`

Occurrences: 2

Context: ...ined(**input_ids_dict, return_dict=True)      def test_save_and_load_from_pretrained(self):         input_ids_dict = self.prepare_conf...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...p for now because I don't understand it")     def test_sdpa_can_dispatch_composite_models(self):         inputs_dict = self.prepare_config_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...decoder_model_generate(**input_ids_dict)      def test_training_gradient_checkpointing(self):         inputs_dict = self.prepare_config_...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     require_deterministic_for_xpu,     r...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...er)         self.assertFalse(enc_dec_model.config.tie_word_embeddings)          outputs_encoder_decoder = enc_dec_model...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `tmp_dirname`

Occurrences: 3

Context: ...            with tempfile.TemporaryDirectory() as tmp_dirname:                 model_2.save_pretrained(tmp_dirn...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `torch`

Occurrences: 4

Context: ...ch_available():     import numpy as np     import torch      from transformers import (         BertLMHea...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...inistic_for_xpu,     require_torch,     slow,     torch_device, )  from ...test_modeling_common import floats_te...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `transformers`

Occurrences: 6

Context: ... License.   import tempfile import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ...coderModel,         Wav2Vec2Model,     )     from transformers.modeling_outputs import BaseModelOutput     from transformers.mode...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `transformers.models.speech_to_text.modeling_speech_to_text`

Occurrences: 1

Context: ....modeling_outputs import BaseModelOutput     from transformers.models.speech_to_text.modeling_speech_to_text import Speech2TextEncoder   @require_torch class ...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     require_deterministic_for_xpu,     r...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...tions under the License.   import tempfile import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...shape, (decoder_input_ids.shape + (decoder_config.vocab_size,))         )      def check_encoder_decoder_model...

[View in documentation](test_modeling_speech_encoder_decoder.py_docs.md)

