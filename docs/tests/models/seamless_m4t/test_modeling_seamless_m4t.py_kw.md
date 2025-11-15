# Keywords: test_modeling_seamless_m4t.py

**File**: `tests/models/seamless_m4t/test_modeling_seamless_m4t.py`
**Keywords extracted**: 221

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ...et_seed  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch SeamlessM4T model."""  import copy import tempfil...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TConfig`

Occurrences: 4

Context: ... import cached_property  from transformers import SeamlessM4TConfig, is_speech_available, is_torch_available from tra...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TGenerationTest`

Occurrences: 1

Context: ...eights(self):         pass   @require_torch class SeamlessM4TGenerationTest(unittest.TestCase):     # test that non-standard ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TModelIntegrationTest`

Occurrences: 1

Context: ...ext["input_ids"].shape[0])   @require_torch class SeamlessM4TModelIntegrationTest(unittest.TestCase):     repo_id = "facebook/hf-se...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TModelTester`

Occurrences: 5

Context: ... transformers import SeamlessM4TProcessor   class SeamlessM4TModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TModelWithSpeechInputTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SeamlessM4TModelWithSpeechInputTest(ModelTesterMixin, unittest.TestCase):     is_enco...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TModelWithTextInputTest`

Occurrences: 1

Context: ...hidden_states_attentions()   @require_torch class SeamlessM4TModelWithTextInputTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TProcessor`

Occurrences: 2

Context: ..._speech_available():     from transformers import SeamlessM4TProcessor   class SeamlessM4TModelTester:     def __init__(...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...delWithSpeechInputTest(ModelTesterMixin, unittest.TestCase):     is_encoder_decoder = True     test_missing_...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...Processor   class SeamlessM4TModelTester:     def __init__(         self,         parent,         input_moda...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `added_hidden_states`

Occurrences: 4

Context: ...ster, "num_hidden_states_types"):                 added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `all_generative_model_classes`

Occurrences: 2

Context: ... generation method with a different interface     all_generative_model_classes = ()      def setUp(self):         self.model_tes...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ... = False      test_resize_embeddings = False      all_model_classes = (         (             SeamlessM4TModel,      ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `assertListAlmostEqual`

Occurrences: 5

Context: ...o_id = "facebook/hf-seamless-m4t-medium"      def assertListAlmostEqual(self, list1, list2, tol=1e-3):         self.asser...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...:             result = model(input_ids=input_ids, attention_mask=input_mask, decoder_input_ids=decoder_input_ids) ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         initializer_range=0.02,         max_...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ... parent,         input_modality="speech",         batch_size=2,         seq_length=4,         is_training=True...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `cached_property`

Occurrences: 4

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import SeamlessM4TConfig, is_s...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `chunk_length`

Occurrences: 1

Context: ...ey_length", encoder_seq_length)         # no more chunk_length test          for model_class in self.all_model_c...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=SeamlessM4TConfig)      def test_config(self):   ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...ester(self, input_modality="speech")         self.config_tester = ConfigTester(self, config_class=SeamlessM4TConf...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `correct_outlen`

Occurrences: 4

Context: ...      if self.is_encoder_decoder:                 correct_outlen = 5                  # loss is at first position ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...en(decoder_past), config.decoder_layers)      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `create_and_check_model`

Occurrences: 3

Context: ...       encoder_attention_mask,         )      def create_and_check_model(self, config, input_ids, decoder_input_ids, input...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ...               # cross attentions                 cross_attentions = outputs.cross_attentions                 self.a...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...coder_attention_heads=self.num_heads,             decoder_attention_heads=self.num_heads,             t2u_encoder_attention...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `decoder_attention_mask`

Occurrences: 3

Context: ...  input_ids, decoder_input_ids=decoder_input_ids, decoder_attention_mask=input_mask, use_cache=True         )         past...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...             # decoder attentions                 decoder_attentions = outputs.decoder_attentions                 self...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 5

Context: ...oder_layers=2,         encoder_ffn_dim=6,         decoder_ffn_dim=6,         t2u_encoder_layers=2,         t2u_deco...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `decoder_hidden_states`

Occurrences: 2

Context: ...       output_from_no_past = output_from_no_past["decoder_hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `decoder_input_ids`

Occurrences: 30

Context: ...mask([self.batch_size, self.seq_length])          decoder_input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `decoder_key_length`

Occurrences: 3

Context: ...el_tester, "encoder_seq_length", seq_len)         decoder_key_length = getattr(self.model_tester, "decoder_key_length"...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `decoder_layers`

Occurrences: 6

Context: ...embeddings=256,         encoder_layers=2,         decoder_layers=2,         encoder_ffn_dim=6,         decoder_ffn...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `decoder_output`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))          decoder_output = result.logits         decoder_past = result.pas...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `decoder_past`

Occurrences: 3

Context: ...)          decoder_output = result.logits         decoder_past = result.past_key_values         encoder_output =...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `decoder_seq_length`

Occurrences: 5

Context: ...tr(self.model_tester, "seq_length", None)         decoder_seq_length = getattr(self.model_tester, "decoder_seq_length"...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `do_sample`

Occurrences: 6

Context: ...: "eng",             "num_beams": 2,             "do_sample": True,         }          return config, input_d...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...  num_attention_heads=self.num_heads,             encoder_attention_heads=self.num_heads,             decoder_attention_hea...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `encoder_attention_mask`

Occurrences: 3

Context: ...size, self.seq_length, self.hidden_size])         encoder_attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...t, model_class))             attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 5

Context: ...coder_layers=2,         decoder_layers=2,         encoder_ffn_dim=6,         decoder_ffn_dim=6,         t2u_encoder...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `encoder_hidden_states`

Occurrences: 3

Context: ...puts()          config.is_decoder = True          encoder_hidden_states = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `encoder_key_length`

Occurrences: 3

Context: ..."decoder_key_length", decoder_seq_length)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...t.past_key_values         encoder_output = result.encoder_last_hidden_state          if self.input_modality == "text":       ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...e=6,         max_position_embeddings=256,         encoder_layers=2,         decoder_layers=2,         encoder_ffn_...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `encoder_output`

Occurrences: 2

Context: ...    decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidden_state          if se...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `encoder_seq_length`

Occurrences: 5

Context: ...el_tester, "decoder_seq_length", seq_len)         encoder_seq_length = getattr(self.model_tester, "encoder_seq_length"...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `expected_text_tokens`

Occurrences: 6

Context: ...ce)          # test text - tgt lang: eng          expected_text_tokens = [3, 256047, 3291, 248116, 248066, 9, 7356, 2480...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `expected_unit_tokens`

Occurrences: 6

Context: ...8075, 3]  # fmt: skip          # fmt: off         expected_unit_tokens = [             2,10051,8980,8212,949,1270,4311,1...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `expected_wav_slice`

Occurrences: 6

Context: ...,8359,7699,2         ]         # fmt: on          expected_wav_slice = [-3e-05, -0.0004, -0.00037, -0.00013, -6e-05, 0...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `factory_generation_speech_test`

Occurrences: 9

Context: ... return config, input_speech, input_text      def factory_generation_speech_test(self, model, inputs):         set_seed(0)        ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `factory_test_task`

Occurrences: 5

Context: ...).to(             torch_device         )      def factory_test_task(self, class1, class2, inputs, class1_kwargs, clas...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `from_pretrained`

Occurrences: 14

Context: ...less-m4t-medium"         model = SeamlessM4TModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import copy import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `generate_speech`

Occurrences: 6

Context: ...         # to return speech         input_speech["generate_speech"] = False         input_text["generate_speech"] =...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `generation_config`

Occurrences: 8

Context: ...fra": 4,             "eng": 4,         }          generation_config = copy.deepcopy(model.generation_config)         ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.num_labels)          config = self.get_config()          return config, inputs, decoder_input_i...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...eed to change a bit this test         if not self.has_attentions:             self.skipTest(reason="Model does not...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...n_type_ids=True,         use_labels=True,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...e_labels=True,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...vocab_size=20,         t2u_vocab_size=20,         hidden_size=6,         num_hidden_layers=2,         intermedi...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `ids_tensor`

Occurrences: 9

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         initializer_range=0.02,         max_new_tokens=None,         num_la...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `input`

Occurrences: 4

Context: ...put_speech)          # test same text output from input text         self.assertListEqual(output_original...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `input_audio`

Occurrences: 4

Context: ...      return inputs      @cached_property     def input_audio(self):         set_seed(0)         seq_len = 2000...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `input_dict`

Occurrences: 4

Context: ...model_tester.prepare_config_and_inputs()          input_dict = {             "input_ids": inputs,             ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `input_features`

Occurrences: 10

Context: ...b_size))         else:             result = model(input_features=input_ids, attention_mask=input_mask, decoder_inp...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `input_ids`

Occurrences: 28

Context: ...(self):         (             config,             input_ids,             decoder_input_ids,             input...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `input_mask`

Occurrences: 22

Context: ...ngth, 160], self.vocab_size - 1).float()          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `input_modality`

Occurrences: 11

Context: ...f __init__(         self,         parent,         input_modality="speech",         batch_size=2,         seq_lengt...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `input_name`

Occurrences: 2

Context: ...lm_labels,         ) = config_and_inputs          input_name = "input_ids" if self.input_modality == "text" el...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `input_speech`

Occurrences: 16

Context: ...model_tester.prepare_config_and_inputs()          input_speech = {             "input_features": inputs,        ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `input_text`

Occurrences: 21

Context: ...model_tester.prepare_config_and_inputs()          input_text = {             "input_ids": inputs,             ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `inputs_dict`

Occurrences: 13

Context: ...modality == "text" else "input_features"          inputs_dict = {             input_name: input_ids,           ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...dden_size=6,         num_hidden_layers=2,         intermediate_size=6,         max_position_embeddings=256,         e...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ... self.prepare_config_and_inputs()          config.is_decoder = True          encoder_hidden_states = floats_te...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `is_encoder_decoder`

Occurrences: 7

Context: ...putTest(ModelTesterMixin, unittest.TestCase):     is_encoder_decoder = True     test_missing_keys = False      test_re...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `is_speech_available`

Occurrences: 2

Context: ...erty  from transformers import SeamlessM4TConfig, is_speech_available, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...rs import SeamlessM4TConfig, is_speech_available, is_torch_available from transformers.testing_utils import require_sp...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...      batch_size=2,         seq_length=4,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)         # no more chunk_len...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `lang_code_to_id`

Occurrences: 4

Context: ...      def update_generation(self, model):         lang_code_to_id = {             "fra": 4,             "eng": 4,  ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `lang_embed_dim`

Occurrences: 5

Context: ...t_embed_dim=25,         spkr_embed_dim=6,         lang_embed_dim=6,         num_conv_pos_embeddings=8,         uni...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `lm_labels`

Occurrences: 11

Context: ..., self.seq_length], self.vocab_size - 1)          lm_labels = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `max_new_tokens`

Occurrences: 5

Context: ...prob=0.1,         initializer_range=0.02,         max_new_tokens=None,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...en_layers=2,         intermediate_size=6,         max_position_embeddings=256,         encoder_layers=2,         decoder_la...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `model_class`

Occurrences: 11

Context: ...         # no more chunk_length test          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...    def test_model_from_pretrained(self):         model_name = "facebook/hf-seamless-m4t-medium"         model...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `model_tester`

Occurrences: 25

Context: ...l_classes = ()      def setUp(self):         self.model_tester = SeamlessM4TModelTester(self, input_modality="sp...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...[decoder_input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `next_tokens`

Occurrences: 4

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...m         self.num_heads = num_heads         self.num_attention_heads = num_heads          self.vocoder_num_spkrs = voc...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `num_beams`

Occurrences: 9

Context: ...mask,             "tgt_lang": "eng",             "num_beams": 2,             "do_sample": True,         }    ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `num_choices`

Occurrences: 3

Context: ...ax_new_tokens=None,         num_labels=3,         num_choices=4,         scope=None,         vocab_size=20,    ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...kr_embed_dim=6,         lang_embed_dim=6,         num_conv_pos_embeddings=8,         unit_hifi_gan_vocab_size=20,         t...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `num_heads`

Occurrences: 11

Context: ...ffn_dim=6,         t2u_decoder_ffn_dim=6,         num_heads=2,         vocoder_num_spkrs=5,         vocoder_n...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...t2u_vocab_size=20,         hidden_size=6,         num_hidden_layers=2,         intermediate_size=6,         max_posit...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `num_hidden_states_types`

Occurrences: 2

Context: ...ass))              if hasattr(self.model_tester, "num_hidden_states_types"):                 added_hidden_states = self.mod...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ..._range=0.02,         max_new_tokens=None,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...[1], self.vocab_size))         # There should be `num_layers` key value embeddings stored in decoder_past     ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `num_return_sequences`

Occurrences: 2

Context: ..._speech["do_sample"] = True         input_speech["num_return_sequences"] = 3          input_text["num_beams"] = 3       ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ....to(torch_device)          attention_mask = torch.ones_like(input_ids).to(torch_device)          inputs = {  ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...h, encoder_key_length],             )             out_len = len(outputs)              if self.is_encoder_de...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `output_from_no_past`

Occurrences: 4

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(             input_ids,             decod...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ..._from_no_past["decoder_hidden_states"][0]         output_from_past = model(             input_ids,             decod...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...r_attention_mask=next_attention_mask,             output_hidden_states=True,         )         output_from_no_past = out...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `output_original_speech`

Occurrences: 5

Context: ...generation_speech_test(model, input_text)         output_original_speech = self.factory_generation_speech_test(model, inpu...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `output_original_text`

Occurrences: 5

Context: ...el.to(torch_device)         model.eval()          output_original_text = self.factory_generation_speech_test(model, inpu...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `output_scores`

Occurrences: 2

Context: ...    "return_dict_in_generate": True,             "output_scores": True,         }         self.factory_test_task(...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `output_speech`

Occurrences: 5

Context: ...right_tensor.tolist(), f"Tensor {name}")          output_speech = self.factory_generation_speech_test(model, inpu...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `output_text`

Occurrences: 5

Context: ...(torch_device)         text_model.eval()          output_text = self.factory_generation_speech_test(model, inpu...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...input_ids = torch.clamp(decoder_input_ids, config.pad_token_id + 1)          # first forward pass         output...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `past_key_values`

Occurrences: 7

Context: ...put = result.logits         decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidd...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...terface     all_generative_model_classes = ()     pipeline_model_mapping = (         {             "automatic-speech-recog...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...    self.vocoder_offset = vocoder_offset      def prepare_config_and_inputs(self):         if self.input_modality == "text": ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 2

Context: ...er_offset=self.vocoder_offset,         )      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `prepare_speech_and_text_input`

Occurrences: 4

Context: ...    }          return config, input_dict      def prepare_speech_and_text_input(self):         config, inputs, decoder_input_ids,...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `prepare_speech_input`

Occurrences: 1

Context: ...    }          return config, input_dict      def prepare_speech_input(self):         config, inputs, decoder_input_ids,...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `prepare_text_input`

Occurrences: 1

Context: ...el.generation_config = generation_config      def prepare_text_input(self):         config, inputs, decoder_input_ids,...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `processor`

Occurrences: 2

Context: ...al(a, b, delta=tol)      @cached_property     def processor(self):         return SeamlessM4TProcessor.from_p...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ...ssM4TModelIntegrationTest(unittest.TestCase):     repo_id = "facebook/hf-seamless-m4t-medium"      def asse...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `require_speech`

Occurrences: 4

Context: ..._available from transformers.testing_utils import require_speech, require_torch, slow, torch_device from transform...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...transformers.testing_utils import require_speech, require_torch, slow, torch_device from transformers.trainer_uti...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_len = getattr(self.model_test...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `return_dict_in_generate`

Occurrences: 2

Context: ...       "output_hidden_states": True,             "return_dict_in_generate": True,             "output_scores": True,       ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `return_intermediate_token_ids`

Occurrences: 7

Context: ...e(**self.input_text, num_beams=1, tgt_lang="eng", return_intermediate_token_ids=True)          self.assertListEqual(expected_text...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ..._features.tolist()], sampling_rate=sampling_rate, return_tensors="pt").to(             torch_device         )     ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `right_tensor`

Occurrences: 6

Context: ...in speech_model.state_dict().items():             right_tensor = state_dict.get(name)             self.assertEqu...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `sampling_rate`

Occurrences: 3

Context: ...      set_seed(0)         seq_len = 20000         sampling_rate = 16000         input_features = torch.rand((2, s...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...ained from a checkpoint saved by SeamlessM4TModel.save_pretrained."     )     def test_model_weights_reload_no_miss...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...mmon()         config.return_dict = True          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `seq_length`

Occurrences: 17

Context: ..._modality="speech",         batch_size=2,         seq_length=4,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...ce     all_generative_model_classes = ()      def setUp(self):         self.model_tester = SeamlessM4TMod...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `set_seed`

Occurrences: 9

Context: ...rch_device from transformers.trainer_utils import set_seed  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `speech_encoder_attention_heads`

Occurrences: 1

Context: ...coder_attention_heads=self.num_heads,             speech_encoder_attention_heads=self.num_heads,             unit_hifigan_vocab_vi...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `speech_encoder_intermediate_size`

Occurrences: 1

Context: ...speech_encoder_layers=self.num_heads,             speech_encoder_intermediate_size=self.intermediate_size,             max_position_...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `speech_encoder_layers`

Occurrences: 1

Context: ...        hidden_size=self.hidden_size,             speech_encoder_layers=self.num_heads,             speech_encoder_interm...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `speech_model`

Occurrences: 11

Context: ...eneration_speech_test(model, input_text)          speech_model = SeamlessM4TForSpeechToSpeech.from_pretrained(se...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `speech_model_tester`

Occurrences: 3

Context: ...orTextToSpeech      def setUp(self):         self.speech_model_tester = SeamlessM4TModelTester(self, input_modality="sp...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `spkr_embed_dim`

Occurrences: 5

Context: ...al_channel=32,         unit_embed_dim=25,         spkr_embed_dim=6,         lang_embed_dim=6,         num_conv_pos...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `state_dict`

Occurrences: 10

Context: ...eration_speech_test(model, input_speech)          state_dict = model.state_dict()          text_model = Seamle...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `sub_sampled_length`

Occurrences: 2

Context: ....model_tester.num_hidden_layers)                  sub_sampled_length = (                     model._compute_sub_sample...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...PyTorch SeamlessM4T model."""  import copy import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...without_tied_weights(self):         pass      def test_attention_outputs(self):         # expected length is subsampled so...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...er(self, config_class=SeamlessM4TConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ansformers.trainer_utils import set_seed  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...st_forward_signature(self):         pass      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_forward_signature`

Occurrences: 2

Context: ...l can takes input_ids or input_features")     def test_forward_signature(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_generation`

Occurrences: 1

Context: ...olist(), output_speech.ravel().tolist())      def test_generation(self):         config, input_speech, input_text =...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...Encoder doesn't have an embedding layer")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...Encoder doesn't have an embedding layer")     def test_inputs_embeds_matches_input_ids(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 2

Context: ...pull/31771#issuecomment-2210915245"     )     def test_load_save_without_tied_weights(self):         pass      def test_attention_outpu...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_missing_keys`

Occurrences: 2

Context: ...test.TestCase):     is_encoder_decoder = True     test_missing_keys = False      test_resize_embeddings = False      ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 2

Context: ...heck_model(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "facebook/hf-seamless...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_model_weights_reload_no_missing_tied_weights`

Occurrences: 2

Context: ... SeamlessM4TModel.save_pretrained."     )     def test_model_weights_reload_no_missing_tied_weights(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...decoder = True     test_missing_keys = False      test_resize_embeddings = False      all_model_classes = (         (     ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 3

Context: ...ngth, encoder_key_length],             )      def test_retain_grad_hidden_states_attentions(self):         # When training the model, the fir...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_speech_generation`

Occurrences: 1

Context: ...generate(**inputs)         return output      def test_speech_generation(self):         config, input_speech, input_text =...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_speech_to_speech_model`

Occurrences: 1

Context: ..., kwargs2)      @require_speech     @slow     def test_speech_to_speech_model(self):         kwargs1 = {"tgt_lang": "eng", "ret...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_speech_to_text_model`

Occurrences: 1

Context: ..., kwargs2)      @require_speech     @slow     def test_speech_to_text_model(self):         kwargs1 = {"tgt_lang": "eng", "ret...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_text_generation`

Occurrences: 1

Context: ...eech generated was different",         )      def test_text_generation(self):         config, input_speech, input_text =...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_text_to_speech_model`

Occurrences: 1

Context: ...input_audio, kwargs1, kwargs1)      @slow     def test_text_to_speech_model(self):         kwargs1 = {"tgt_lang": "eng", "ret...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_text_to_text_model`

Occurrences: 1

Context: ...orm.squeeze().tolist()[50:60])      @slow     def test_text_to_text_model(self):         kwargs1 = {"tgt_lang": "eng", "ret...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_to_eng_text`

Occurrences: 1

Context: ...put_2[key].squeeze().tolist())      @slow     def test_to_eng_text(self):         model = SeamlessM4TModel.from_pret...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_to_rus_speech`

Occurrences: 1

Context: ...()[50:60])      @require_speech     @slow     def test_to_rus_speech(self):         model = SeamlessM4TModel.from_pret...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_to_swh_text`

Occurrences: 1

Context: ...orm.squeeze().tolist()[50:60])      @slow     def test_to_swh_text(self):         model = SeamlessM4TModel.from_pret...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...h_available, is_torch_available from transformers.testing_utils import require_speech, require_torch, slow, torch...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `text_decoder_lang_to_code_id`

Occurrences: 1

Context: ...n_config)          generation_config.__setattr__("text_decoder_lang_to_code_id", lang_code_to_id)         generation_config.__se...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `text_model`

Occurrences: 10

Context: ...         state_dict = model.state_dict()          text_model = SeamlessM4TForTextToSpeech.from_pretrained(self...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `text_model_tester`

Occurrences: 3

Context: ...ester(self, input_modality="speech")         self.text_model_tester = SeamlessM4TModelTester(self, input_modality="te...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `tgt_lang`

Occurrences: 13

Context: ...       "attention_mask": input_mask,             "tgt_lang": "eng",             "num_beams": 2,             ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `torch`

Occurrences: 12

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         SeamlessM...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `torch_device`

Occurrences: 22

Context: ...utils import require_speech, require_torch, slow, torch_device from transformers.trainer_utils import set_seed  ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...quire_torch, slow, torch_device from transformers.trainer_utils import set_seed  from ...test_configuration_commo...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `transformers`

Occurrences: 13

Context: ...ttest from functools import cached_property  from transformers import SeamlessM4TConfig, is_speech_available, is...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fig, is_speech_available, is_torch_available from transformers.testing_utils import require_speech, require_torch, slow, torch...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...re_speech, require_torch, slow, torch_device from transformers.trainer_utils import set_seed  from ...test_configuration_commo...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `unit_embed_dim`

Occurrences: 5

Context: ...s=5,         upsample_initial_channel=32,         unit_embed_dim=25,         spkr_embed_dim=6,         lang_embed_...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `unit_hifi_gan_vocab_size`

Occurrences: 5

Context: ...dim=6,         num_conv_pos_embeddings=8,         unit_hifi_gan_vocab_size=20,         t2u_num_langs=0,         t2u_max_new_...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `unit_hifigan_vocab_vise`

Occurrences: 1

Context: ...coder_attention_heads=self.num_heads,             unit_hifigan_vocab_vise=self.t2u_vocab_size,             vocoder_num_spkr...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `unit_sequences`

Occurrences: 3

Context: ...assertListEqual(expected_unit_tokens[:10], output.unit_sequences.squeeze().tolist()[:10])          self.assertList...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `unittest`

Occurrences: 20

Context: ...M4T model."""  import copy import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `update_generation`

Occurrences: 9

Context: ...    self.tmpdirname = tempfile.mkdtemp()      def update_generation(self, model):         lang_code_to_id = {        ...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `upsample_initial_channel`

Occurrences: 5

Context: ...num_spkrs=5,         vocoder_num_langs=5,         upsample_initial_channel=32,         unit_embed_dim=25,         spkr_embed...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...der_input_ids, decoder_attention_mask=input_mask, use_cache=True         )         past_key_values = outputs....

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=4,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         hidden_act="gelu",         hidden_d...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         hidden_act...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ...       num_choices=4,         scope=None,         vocab_size=20,         t2u_vocab_size=20,         hidden_siz...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `vocoder_lang_code_to_id`

Occurrences: 1

Context: ...ode_to_id)         generation_config.__setattr__("vocoder_lang_code_to_id", lang_code_to_id)          generation_config._fr...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `vocoder_num_langs`

Occurrences: 5

Context: ...num_heads=2,         vocoder_num_spkrs=5,         vocoder_num_langs=5,         upsample_initial_channel=32,         u...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `vocoder_num_spkrs`

Occurrences: 5

Context: ...u_decoder_ffn_dim=6,         num_heads=2,         vocoder_num_spkrs=5,         vocoder_num_langs=5,         upsample_...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

### `vocoder_offset`

Occurrences: 5

Context: ...tokens=25,         t2u_offset_tgt_lang=0,         vocoder_offset=0,     ):         self.parent = parent         se...

[View in documentation](test_modeling_seamless_m4t.py_docs.md)

