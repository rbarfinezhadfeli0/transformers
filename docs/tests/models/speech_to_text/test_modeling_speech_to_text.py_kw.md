# Keywords: test_modeling_speech_to_text.py

**File**: `tests/models/speech_to_text/test_modeling_speech_to_text.py`
**Keywords extracted**: 200

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Speech2Text model."""  import copy import inspect...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `Speech2TextConfig`

Occurrences: 3

Context: ...ets import load_dataset  from transformers import Speech2TextConfig from transformers.testing_utils import (     is_t...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `Speech2TextDecoder`

Occurrences: 2

Context: ...els.speech_to_text.modeling_speech_to_text import Speech2TextDecoder, Speech2TextEncoder   def prepare_speech_to_text_...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `Speech2TextForConditionalGeneration`

Occurrences: 5

Context: ...):     import torch      from transformers import Speech2TextForConditionalGeneration, Speech2TextModel, Speech2TextProcessor     from ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `Speech2TextModelIntegrationTests`

Occurrences: 1

Context: ...ken in a weird way. To investigate later.") class Speech2TextModelIntegrationTests(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `Speech2TextModelTest`

Occurrences: 1

Context: ...abs().max().item() < 1e-3)   @require_torch class Speech2TextModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `Speech2TextModelTester`

Occurrences: 2

Context: ...sk": attention_mask,     }   @require_torch class Speech2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Speech2TextModel, Spee...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...quire_torch class Speech2TextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...for_class(inputs_dict, model_class))              added_hidden_states = 2             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Speech2TextModel, Speech2TextForConditionalGen...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `attention_mask`

Occurrences: 28

Context: ...g,     input_features,     decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="relu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=20,         ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...es)         generated_transcript = self.processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...  eos_token_id=2,         pad_token_id=1,         bos_token_id=0,     ):         self.parent = parent         se...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-2))      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = Speec...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `cloned_embeddings`

Occurrences: 4

Context: ...ze_token_embeddings(model_vocab_size)             cloned_embeddings = model_embed.weight.clone()              # Check...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...set())      def test_model_forward(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Speech2TextConfig)         self.maxDiff = 3000   ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ester = Speech2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=Speech2TextConf...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `conv_channels`

Occurrences: 5

Context: ...yers=2,         conv_kernel_sizes=(5, 5),         conv_channels=32,         input_feat_per_channel=24,         in...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `conv_kernel_sizes`

Occurrences: 5

Context: ...ediate_size=4,         num_conv_layers=2,         conv_kernel_sizes=(5, 5),         conv_channels=32,         input_f...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `correct_outlen`

Occurrences: 4

Context: ...)             out_len = len(outputs)              correct_outlen = 5              # loss is at first position     ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...ue(last_hidden_state.shape, (13, 7, 16))      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = Speec...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `create_and_check_model_forward`

Occurrences: 2

Context: ...) // 2 + 1          return input_lengths      def create_and_check_model_forward(self, config, inputs_dict):         model = Speec...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ...    )              # cross attentions             cross_attentions = outputs.cross_attentions             self.asser...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ort inspect import tempfile import unittest  from datasets import load_dataset  from transformers import Spe...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `decoder_attention_mask`

Occurrences: 7

Context: ...  decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if attention_mask is None:         a...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...en)              # decoder attentions             decoder_attentions = outputs.decoder_attentions             self.ass...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             num_conv_laye...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ..._decoder:                 hidden_states = outputs.decoder_hidden_states                  self.assertIsInstance(hidden_sta...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `decoder_input_ids`

Occurrences: 19

Context: ..._inputs_dict(     config,     input_features,     decoder_input_ids,     attention_mask=None,     decoder_attention_m...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `decoder_key_length`

Occurrences: 3

Context: ...el_tester, "encoder_seq_length", seq_len)         decoder_key_length = getattr(self.model_tester, "decoder_key_length"...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `decoder_seq_length`

Occurrences: 8

Context: ...model_tester, "seq_length", None)                 decoder_seq_length = getattr(self.model_tester, "decoder_seq_length"...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...      model.generate(input_features, num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...rate(input_features, num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_forw...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `eating`

Occurrences: 1

Context: ...oming before us"             " similes drawn from eating and its results occur most readily to the mind", ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `encoder_attention_mask`

Occurrences: 3

Context: ..._pretrained(tmpdirname).to(torch_device)          encoder_attention_mask = encoder._get_feature_vector_attention_mask(    ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...t, model_class))             attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ...nputs_dict["decoder_attention_mask"],             encoder_hidden_states=encoder_last_hidden_state,             encoder_at...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `encoder_key_length`

Occurrences: 2

Context: ..."decoder_key_length", decoder_seq_length)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 5

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `encoder_outputs`

Occurrences: 1

Context: ...        ]             expected_arg_names.extend(["encoder_outputs"])             self.assertListEqual(arg_names[: l...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `encoder_seq_length`

Occurrences: 6

Context: ...yers)              if hasattr(self.model_tester, "encoder_seq_length"):                 seq_length = self.model_tester...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...ions=20,         max_target_positions=20,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `expected_arg_names`

Occurrences: 4

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = [                 "input_features",            ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...dirname)             encoder = Speech2TextEncoder.from_pretrained(tmpdirname).to(torch_device)          encoder_las...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `generated_ids`

Occurrences: 4

Context: ...rs="pt").input_features.to(torch_device)          generated_ids = self.model.generate(input_features)         gen...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `generated_transcript`

Occurrences: 2

Context: ...ids = self.model.generate(input_features)         generated_transcript = self.processor.batch_decode(generated_ids, skip...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `generated_transcripts`

Occurrences: 2

Context: ..._features, attention_mask=attention_mask)         generated_transcripts = self.processor.batch_decode(generated_ids, skip...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `get_config`

Occurrences: 2

Context: ... self.vocab_size).clamp(2)          config = self.get_config()         inputs_dict = prepare_speech_to_text_in...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...:         model = Speech2TextModel(config=config).get_decoder().to(torch_device).eval()         input_ids = inp...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `get_output_embeddings`

Occurrences: 3

Context: ...put embeddings -> leave test             if model.get_output_embeddings() is None:                 continue              ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `get_subsampled_output_lengths`

Occurrences: 1

Context: ...uts()         return config, inputs_dict      def get_subsampled_output_lengths(self, input_lengths):         """         Compute...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...per_channel=24,         input_channels=1,         hidden_act="relu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ut_channels=1,         hidden_act="relu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ... use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `ids_tensor`

Occurrences: 5

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `input_channels`

Occurrences: 5

Context: ...ls=32,         input_feat_per_channel=24,         input_channels=1,         hidden_act="relu",         hidden_drop...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `input_dict`

Occurrences: 3

Context: ...    def test_generate_fp16(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `input_feat_per_channel`

Occurrences: 6

Context: ...l_sizes=(5, 5),         conv_channels=32,         input_feat_per_channel=24,         input_channels=1,         hidden_act=...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `input_features`

Occurrences: 25

Context: ...epare_speech_to_text_inputs_dict(     config,     input_features,     decoder_input_ids,     attention_mask=None, ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ....ne(config.pad_token_id)      return {         # "input_ids": input_features,         "input_features": input...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `input_lengths`

Occurrences: 4

Context: ...dict      def get_subsampled_output_lengths(self, input_lengths):         """         Computes the output length ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `input_speech`

Occurrences: 4

Context: ...   def test_generation_librispeech(self):         input_speech = [self.dataset[0]]         input_features = self...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `inputs_dict`

Occurrences: 45

Context: ...mp(2)          config = self.get_config()         inputs_dict = prepare_speech_to_text_inputs_dict(            ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...PyTorch Speech2Text model."""  import copy import inspect import tempfile import unittest  from datasets im...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         num_conv_layers=2,         conv_kernel...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `is_encoder_decoder`

Occurrences: 6

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True     test_missing_keys = False      def set...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...nfig from transformers.testing_utils import (     is_torch_available,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_labels=False,         vocab_siz...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)          for model_class in...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...input_ids"]          # first forward pass         last_hidden_state = model(input_features, decoder_input_ids=decoder...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...es         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         speech_sam...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...rt tempfile import unittest  from datasets import load_dataset  from transformers import Speech2TextConfig from ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=20,         max_source_positions=20,         max_...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `max_source_positions`

Occurrences: 5

Context: ...=0.1,         max_position_embeddings=20,         max_source_positions=20,         max_target_positions=20,         eos_...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `max_target_positions`

Occurrences: 5

Context: ...ings=20,         max_source_positions=20,         max_target_positions=20,         eos_token_id=2,         pad_token_id=...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_model_forward(self):     ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `model_class`

Occurrences: 26

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `model_embed`

Occurrences: 7

Context: ...trieve the embeddings and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...    @classmethod     def setUpClass(cls):         model_name = "facebook/s2t-small-librispeech-asr"         cl...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `model_tester`

Occurrences: 38

Context: ...g_keys = False      def setUp(self):         self.model_tester = Speech2TextModelTester(self)         self.confi...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `model_vocab_size`

Occurrences: 17

Context: ... False:                 model.eval()              model_vocab_size = config.vocab_size             # Retrieve the em...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `modeling_speech_to_text`

Occurrences: 1

Context: ...essor     from transformers.models.speech_to_text.modeling_speech_to_text import Speech2TextDecoder, Speech2TextEncoder   d...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `models_equal`

Occurrences: 3

Context: ...e first part of the embedding matrix.             models_equal = True             for p1, p2 in zip(cloned_embed...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...tch_size, 3), config.vocab_size).clamp(2)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `next_tokens`

Occurrences: 4

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         num_conv_...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...tion_mask)         model.generate(input_features, num_beams=4, do_sample=True, early_stopping=False, num_retu...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `num_conv_layers`

Occurrences: 6

Context: ...ion_heads=4,         intermediate_size=4,         num_conv_layers=2,         conv_kernel_sizes=(5, 5),         conv...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `num_hidden_layers`

Occurrences: 11

Context: ...   vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...um_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_forward_signature(self):        ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `original_config`

Occurrences: 6

Context: ...ze_tokens_embeddings(self):         (             original_config,             inputs_dict,         ) = self.model_...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...ed_encoder_key_length],             )             out_len = len(outputs)              correct_outlen = 5   ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `output_embeds`

Occurrences: 8

Context: ...ig.vocab_size, model_vocab_size + 10)             output_embeds = model.get_output_embeddings()             self....

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...oder_attention_mask = decoder_input_ids.ne(config.pad_token_id)      return {         # "input_ids": input_featu...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...alGeneration) if is_torch_available() else ()     pipeline_model_mapping = (         {"automatic-speech-recognition": Spee...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ...        self.bos_token_id = bos_token_id      def prepare_config_and_inputs(self):         input_features = floats_tensor(   ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ...ad_token_id=self.pad_token_id,         )      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `prepare_speech_to_text_inputs_dict`

Occurrences: 2

Context: ...port Speech2TextDecoder, Speech2TextEncoder   def prepare_speech_to_text_inputs_dict(     config,     input_features,     decoder_inpu...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...esting_utils import (     is_torch_available,     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...s_torch_available,     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     r...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     require_torchaudio, ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ...s,     require_torch,     require_torch_fp16,     require_torchaudio,     torch_device, )  from ...generation.test_uti...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `resize_token_embeddings`

Occurrences: 5

Context: ...s and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)             cloned_embeddings =...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_len = getattr(self.model_test...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...    input_features = self.processor(input_speech, return_tensors="pt").input_features.to(torch_device)          ge...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = Speech2TextEnco...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...den_states), expected_num_layers)                 seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_labels=F...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...der = True     test_missing_keys = False      def setUp(self):         self.model_tester = Speech2TextMod...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ests(unittest.TestCase):     @classmethod     def setUpClass(cls):         model_name = "facebook/s2t-small-li...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...ript = self.processor.batch_decode(generated_ids, skip_special_tokens=True)          EXPECTED_TRANSCRIPTIONS = [       ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ..._asr_dummy", "clean", split="validation")         speech_samples = ds.sort("id").select(range(4))[:4]["audio"]    ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `speech_to_text`

Occurrences: 1

Context: ...Speech2TextProcessor     from transformers.models.speech_to_text.modeling_speech_to_text import Speech2TextDecoder...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `subsampled_encoder_key_length`

Occurrences: 4

Context: ...ct_output_lengths(encoder_seq_length)             subsampled_encoder_key_length = model._get_feat_extract_output_lengths(encoder_...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `subsampled_encoder_seq_length`

Occurrences: 3

Context: ...rch_device)             model.eval()              subsampled_encoder_seq_length = model._get_feat_extract_output_lengths(encoder_...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `subsampled_seq_length`

Occurrences: 2

Context: ...ength = self.model_tester.seq_length              subsampled_seq_length = model._get_feat_extract_output_lengths(seq_leng...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...Text model."""  import copy import inspect import tempfile import unittest  from datasets import load_datase...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...2TextConfig)         self.maxDiff = 3000      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ..._check_model_forward(*config_and_inputs)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ..._stopping=False, num_return_sequences=3)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_generate_fp16`

Occurrences: 1

Context: ...f):         pass      @require_torch_fp16     def test_generate_fp16(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...s_dict, model_class))      @unittest.skip     def test_generate_without_input_ids(self):         pass   @require_torch @require_tor...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_generation_librispeech`

Occurrences: 1

Context: ...t = [x["array"] for x in speech_samples]      def test_generation_librispeech(self):         input_speech = [self.dataset[0]]  ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_generation_librispeech_batched`

Occurrences: 1

Context: ...ted_transcript, EXPECTED_TRANSCRIPTIONS)      def test_generation_librispeech_batched(self):         input_speech = self.dataset       ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...xpected_arg_names)], expected_arg_names)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ....skip(reason="Not implemented currently")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...  else {}     )     is_encoder_decoder = True     test_missing_keys = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_model_forward`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_model_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_resize_embeddings`

Occurrences: 4

Context: ...onfig_and_inputs_for_common()         if not self.test_resize_embeddings:             self.skipTest(reason="test_resize_em...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 1

Context: ...           self.assertTrue(models_equal)      def test_resize_embeddings_untied(self):         (             original_config,    ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...mpled_encoder_key_length],             )      def test_resize_tokens_embeddings(self):         (             original_config,    ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...p(reason="Training is not supported yet")     def test_training(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...g(self):         pass      @unittest.skip     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @require_torch_fp16     ...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...rchaudio,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ormers import Speech2TextConfig from transformers.testing_utils import (     is_torch_available,     require_sent...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...ddings is set to False")          original_config.tie_word_embeddings = False          # if model cannot untied embeddi...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `torch`

Occurrences: 10

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import Speech2TextForCondi...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `torch_device`

Occurrences: 17

Context: ...  require_torch_fp16,     require_torchaudio,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...unittest  from datasets import load_dataset  from transformers import Speech2TextConfig from transformers.testin...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `transformers.models.speech_to_text.modeling_speech_to_text`

Occurrences: 1

Context: ..., Speech2TextModel, Speech2TextProcessor     from transformers.models.speech_to_text.modeling_speech_to_text import Speech2TextDecoder, Speech2TextEncoder   d...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...  from transformers import Speech2TextConfig from transformers.testing_utils import (     is_torch_available,     require_sent...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...import copy import inspect import tempfile import unittest  from datasets import load_dataset  from transfor...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...  seq_length=7,         is_training=True,         use_labels=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `use_safetensors`

Occurrences: 1

Context: ...ConditionalGeneration.from_pretrained(model_name, use_safetensors=False)         cls.processor = Speech2TextProcess...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ..._training=True,         use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_la...

[View in documentation](test_modeling_speech_to_text.py_docs.md)

