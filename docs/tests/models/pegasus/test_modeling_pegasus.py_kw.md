# Keywords: test_modeling_pegasus.py

**File**: `tests/models/pegasus/test_modeling_pegasus.py`
**Keywords extracted**: 171

---

## Keyword Index

### `AbstractSeq2SeqIntegrationTest`

Occurrences: 2

Context: ...sterMixin from ..mbart.test_modeling_mbart import AbstractSeq2SeqIntegrationTest   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ...          msg = prefix + ": " + msg         raise AssertionError(msg)   def _long_tensor(tok_lst):     return torc...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `AutoModelForSeq2SeqLM`

Occurrences: 4

Context: ...):     import torch      from transformers import AutoModelForSeq2SeqLM, PegasusForConditionalGeneration, PegasusModel   ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `PegasusConfig`

Occurrences: 6

Context: ... import cached_property  from transformers import PegasusConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `PegasusDecoder`

Occurrences: 5

Context: ...ansformers.models.pegasus.modeling_pegasus import PegasusDecoder, PegasusEncoder, PegasusForCausalLM   def prepare...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `PegasusEncoder`

Occurrences: 2

Context: ...s.pegasus.modeling_pegasus import PegasusDecoder, PegasusEncoder, PegasusForCausalLM   def prepare_pegasus_inputs_...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `PegasusForConditionalGeneration`

Occurrences: 6

Context: ...  from transformers import AutoModelForSeq2SeqLM, PegasusForConditionalGeneration, PegasusModel     from transformers.models.pegasu...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `PegasusModel`

Occurrences: 5

Context: ...delForSeq2SeqLM, PegasusForConditionalGeneration, PegasusModel     from transformers.models.pegasus.modeling_peg...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `PegasusModelTest`

Occurrences: 1

Context: ...abs().max().item() < 1e-3)   @require_torch class PegasusModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `PegasusModelTester`

Occurrences: 2

Context: ...er_attention_mask": attention_mask,     }   class PegasusModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `PegasusStandaloneDecoderModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class PegasusStandaloneDecoderModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `PegasusStandaloneDecoderModelTester`

Occurrences: 2

Context: ...-Dubz have revealed they were",         ]   class PegasusStandaloneDecoderModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `PegasusXSUMIntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class PegasusXSUMIntegrationTest(AbstractSeq2SeqIntegrationTest):     checkpoint_n...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin from ..mbart.test_modeling_mbart import AbstractS...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch PEGASUS model."""  import tempfile import unittes...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (PegasusModel, PegasusF...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...n_mask,     }   class PegasusModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `_long_tensor`

Occurrences: 1

Context: ...: " + msg         raise AssertionError(msg)   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (PegasusModel, PegasusForConditionalGeneration)...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `assert_tensors_close`

Occurrences: 1

Context: ...ing_use_reentrant_false(self):         pass   def assert_tensors_close(a, b, atol=1e-12, prefix=""):     """If tensors h...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `attention_mask`

Occurrences: 31

Context: ...config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=20,         ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...).eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `base_model_out_len`

Occurrences: 1

Context: ...oder_key_length = decoder_seq_length         self.base_model_out_len = 2         self.decoder_attention_idx = 1      d...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...ts, num_beams=2)         decoded = self.tokenizer.batch_decode(translated_tokens, skip_special_tokens=True)     ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `bos_token_id`

Occurrences: 12

Context: ...  eos_token_id=2,         pad_token_id=1,         bos_token_id=0,     ):         self.parent = parent         se...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import PegasusConfig, is_torch...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = Pegas...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `checkpoint_name`

Occurrences: 4

Context: ...egrationTest(AbstractSeq2SeqIntegrationTest):     checkpoint_name = "google/pegasus-xsum"     src_text = [         ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...coder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=PegasusConfig)      def test_config(self):       ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...el_tester = PegasusModelTester(self)         self.config_tester = ConfigTester(self, config_class=PegasusConfig) ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 2

Context: ...e, output_from_no_past_slice, atol=1e-3)      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ...n_mask,             lm_labels,         )      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...uts()         return config, inputs_dict      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = Pegas...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `d_model`

Occurrences: 8

Context: ...usConfig(             vocab_size=200,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `decoder_attention_heads`

Occurrences: 8

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `decoder_attention_idx`

Occurrences: 1

Context: ...         self.base_model_out_len = 2         self.decoder_attention_idx = 1      def prepare_config_and_inputs(self):    ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...  decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if attention_mask is None:         a...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 7

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_pegasus.py_docs.md)

### `decoder_input_ids`

Occurrences: 7

Context: ...gasus_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_m...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `decoder_key_length`

Occurrences: 1

Context: ...r_decoder          self.scope = None         self.decoder_key_length = decoder_seq_length         self.base_model_out_...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `decoder_layers`

Occurrences: 9

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `decoder_seq_length`

Occurrences: 8

Context: ...       batch_size=13,         d_model=16,         decoder_seq_length=7,         is_training=True,         is_decoder=T...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...use_cache=False,         use_labels=True,         decoder_start_token_id=2,         decoder_ffn_dim=32,         decoder_la...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...orSeq2SeqLM.from_pretrained(self.checkpoint_name, device_map="auto")         assert torch.equal(             m...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...tention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...      model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      @unittest.ski...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `embed_positions`

Occurrences: 4

Context: ...al(             model_no_device_map.model.decoder.embed_positions.weight,             model_with_device_map.model.d...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `encoder_attention_heads`

Occurrences: 7

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...den_states=encoder_last_hidden_state,             encoder_attention_mask=inputs_dict["attention_mask"],         )[0]      ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...nputs_dict["decoder_attention_mask"],             encoder_hidden_states=encoder_last_hidden_state,             encoder_at...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 4

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `eos_token_id`

Occurrences: 13

Context: ...=0.1,         max_position_embeddings=20,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...(tmpdirname)             encoder = PegasusEncoder.from_pretrained(tmpdirname).to(torch_device)          encoder_las...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `functools`

Occurrences: 1

Context: ...S model."""  import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.vocab_size)          config = self.get_config()         inputs_dict = prepare_pegasus_inputs_di...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...ict):         model = PegasusModel(config=config).get_decoder().to(torch_device).eval()         input_ids = inp...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ..._ids)         return config, inputs_dict      def get_pipeline_config(self):         return PegasusConfig(             ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ... use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `ids_tensor`

Occurrences: 16

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...    def test_generate_fp16(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `input_ids`

Occurrences: 39

Context: ... def prepare_pegasus_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None, ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `inputs_dict`

Occurrences: 17

Context: ...size)          config = self.get_config()         inputs_dict = prepare_pegasus_inputs_dict(config, input_ids, ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...r_seq_length=7,         is_training=True,         is_decoder=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `is_encoder_decoder`

Occurrences: 7

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True     test_resize_position_embeddings = True...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...property  from transformers import PegasusConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `is_training`

Occurrences: 7

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_labels=False,         vocab_siz...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...t_input_ids, attention_mask=next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, a...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `lm_labels`

Occurrences: 6

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...f.src_text, return_tensors="pt", truncation=True, max_length=512, padding=True).to(             torch_device  ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `max_position_embeddings`

Occurrences: 11

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=20,         eos_token_id=2,         pad_token_id=...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_l...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `model`

Occurrences: 33

Context: ...License. """Testing suite for the PyTorch PEGASUS model."""  import tempfile import unittest from functoo...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `model_class`

Occurrences: 3

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...xsum_summary(self):         assert self.tokenizer.model_max_length == 512         inputs = self.tokenizer(self.src_t...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `model_no_device_map`

Occurrences: 3

Context: ...     @slow     def test_device_map(self):         model_no_device_map = AutoModelForSeq2SeqLM.from_pretrained(self.chec...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `model_tester`

Occurrences: 12

Context: ...g_keys = False      def setUp(self):         self.model_tester = PegasusModelTester(self)         self.config_te...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `model_with_device_map`

Occurrences: 3

Context: ...ed(self.checkpoint_name).to(torch_device)         model_with_device_map = AutoModelForSeq2SeqLM.from_pretrained(self.chec...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `modeling_pegasus`

Occurrences: 1

Context: ...PegasusModel     from transformers.models.pegasus.modeling_pegasus import PegasusDecoder, PegasusEncoder, PegasusFor...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `next_input_ids`

Occurrences: 11

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...ntion_mask=attention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_retu...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `num_hidden_layers`

Occurrences: 9

Context: ...   vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...um_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      @unittest.skip(         reason="This arch...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `pad_token_id`

Occurrences: 14

Context: ...one:         attention_mask = input_ids.ne(config.pad_token_id)     if decoder_attention_mask is None:         d...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `pct_different`

Occurrences: 2

Context: ...    raise Exception     except Exception:         pct_different = (torch.gt((a - b).abs(), atol)).float().mean()....

[View in documentation](test_modeling_pegasus.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...alGeneration) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": P...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...        self.bos_token_id = bos_token_id      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...ad_token_id=self.pad_token_id,         )      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `prepare_pegasus_inputs_dict`

Occurrences: 2

Context: ...Decoder, PegasusEncoder, PegasusForCausalLM   def prepare_pegasus_inputs_dict(     config,     input_ids,     decoder_input_ids...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     s...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...12         inputs = self.tokenizer(self.src_text, return_tensors="pt", truncation=True, max_length=512, padding=Tr...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = PegasusEncoder....

[View in documentation](test_modeling_pegasus.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_labels=F...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...gs = True      test_missing_keys = False      def setUp(self):         self.model_tester = PegasusModelTe...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ... = self.tokenizer.batch_decode(translated_tokens, skip_special_tokens=True)         assert self.tgt_text == decoded    ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `src_text`

Occurrences: 2

Context: ...:     checkpoint_name = "google/pegasus-xsum"     src_text = [         """ PG&E stated it scheduled the blac...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...g suite for the PyTorch PEGASUS model."""  import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...Tester(self, config_class=PegasusConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_decoder_model_attn_mask_past`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_attn_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_device_map`

Occurrences: 1

Context: ...ckpoint_name).to(torch_device)      @slow     def test_device_map(self):         model_no_device_map = AutoModelFor...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...p(reason="Decoder cannot keep gradients")     def test_flex_attention_with_grads():         return ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_generate_fp16`

Occurrences: 1

Context: ...nfig_and_inputs)      @require_torch_fp16     def test_generate_fp16(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...e     test_resize_position_embeddings = True      test_missing_keys = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_modeling_mbart`

Occurrences: 1

Context: ...ine_mixin import PipelineTesterMixin from ..mbart.test_modeling_mbart import AbstractSeq2SeqIntegrationTest   if is_tor...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_pegasus_xsum_summary`

Occurrences: 1

Context: ...     )      @slow     @require_torch_fp16     def test_pegasus_xsum_summary(self):         assert self.tokenizer.model_max_le...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin from ..mbart.test_mode...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_resize_position_embeddings`

Occurrences: 2

Context: ...  else {}     )     is_encoder_decoder = True     test_resize_position_embeddings = True      test_missing_keys = False      def se...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...p(reason="Decoder cannot keep gradients")     def test_retain_grad_hidden_states_attentions(self):         return      @unittest.skip(reason=...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass   def assert_tensors_close(a,...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...gasusConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `tgt_text`

Occurrences: 2

Context: ...Everywhere we go we smash it up!" """,     ]      tgt_text = [         "California's largest electricity pro...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `tok_lst`

Occurrences: 2

Context: ...     raise AssertionError(msg)   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=torch.lo...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `torch`

Occurrences: 19

Context: ...grationTest   if is_torch_available():     import torch      from transformers import AutoModelForSeq2Seq...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `torch_device`

Occurrences: 15

Context: ...uire_torch,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...ttest from functools import cached_property  from transformers import PegasusConfig, is_torch_available from tra...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `transformers.models.pegasus.modeling_pegasus`

Occurrences: 1

Context: ...usForConditionalGeneration, PegasusModel     from transformers.models.pegasus.modeling_pegasus import PegasusDecoder, PegasusEncoder, PegasusFor...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ers import PegasusConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `translated_tokens`

Occurrences: 2

Context: ...assert inputs.input_ids.shape == (2, 421)         translated_tokens = self.model.generate(**inputs, num_beams=2)     ...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...PyTorch PEGASUS model."""  import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `use_attention_mask`

Occurrences: 4

Context: ...s_training=True,         is_decoder=True,         use_attention_mask=True,         use_cache=False,         use_labels...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `use_cache`

Occurrences: 11

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_pegasus.py_docs.md)

### `use_labels`

Occurrences: 7

Context: ...  seq_length=7,         is_training=True,         use_labels=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_pegasus.py_docs.md)

### `vocab_size`

Occurrences: 21

Context: ..._training=True,         use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_la...

[View in documentation](test_modeling_pegasus.py_docs.md)

