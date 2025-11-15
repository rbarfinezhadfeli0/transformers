# Keywords: test_modeling_pegasus_x.py

**File**: `tests/models/pegasus_x/test_modeling_pegasus_x.py`
**Keywords extracted**: 206

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...          msg = prefix + ": " + msg         raise AssertionError(msg)   def _long_tensor(tok_lst):     return torc...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `PegasusTokenizer`

Occurrences: 3

Context: ...):     import torch      from transformers import PegasusTokenizer, PegasusXConfig, PegasusXForConditionalGeneration...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `PegasusXDecoder`

Occurrences: 5

Context: ...ormers.models.pegasus_x.modeling_pegasus_x import PegasusXDecoder, PegasusXEncoder   def prepare_pegasus_x_inputs_d...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `PegasusXModelIntegrationTests`

Occurrences: 1

Context: ...ire_sentencepiece @require_tokenizers @slow class PegasusXModelIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `PegasusXModelTest`

Occurrences: 1

Context: ...abs().max().item() < 1e-3)   @require_torch class PegasusXModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `PegasusXModelTester`

Occurrences: 2

Context: ...sk": attention_mask,     }   @require_torch class PegasusXModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `PegasusXStandaloneDecoderModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class PegasusXStandaloneDecoderModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `PegasusXStandaloneDecoderModelTester`

Occurrences: 2

Context: ...   )         assert generated == EXPECTED   class PegasusXStandaloneDecoderModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch PEGASUS-X model."""  import copy import math impo...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (PegasusXModel, Pegasus...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...@require_torch class PegasusXModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `_check_encoder_attention_for_generate`

Occurrences: 1

Context: ...tokens,                 ],             )      def _check_encoder_attention_for_generate(self, attentions, batch_size, config, prompt_leng...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `_check_encoder_hidden_states_for_generate`

Occurrences: 1

Context: ...cted_shape] * len(attentions),         )      def _check_encoder_hidden_states_for_generate(self, hidden_states, batch_size, config, prompt_l...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `_check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def _check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `_long_tensor`

Occurrences: 5

Context: ...: " + msg         raise AssertionError(msg)   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `added_hidden_states`

Occurrences: 4

Context: ...ster, "num_hidden_states_types"):                 added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `all_model_classes`

Occurrences: 6

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (PegasusXModel, PegasusXForConditionalGeneratio...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...ice=torch_device         )          torch.testing.assert_close(output[:, :3, :3], expected_slice, rtol=TOLERANCE...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `assert_tensors_close`

Occurrences: 1

Context: ... n, k):         return math.ceil(n / k) * k   def assert_tensors_close(a, b, atol=1e-12, prefix=""):     """If tensors h...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `attention_mask`

Occurrences: 31

Context: ...config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=50,         ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `attn_mask`

Occurrences: 7

Context: ...).eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `base_model_out_len`

Occurrences: 1

Context: ...oder_key_length = decoder_seq_length         self.base_model_out_len = 2         self.decoder_attention_idx = 1      d...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...of two well -"         ]          generated = tok.batch_decode(             hypotheses_batch.tolist(), clean_up_...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...eses outside of the top n_beams         dct = tok.batch_encode_plus(             batch_input,             max_length=...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `batch_input`

Occurrences: 2

Context: ...from_pretrained("google/pegasus-x-base")          batch_input = [             "While large pretrained Transform...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `block_size`

Occurrences: 11

Context: ...      math.ceil(encoder_seq_length / model.config.block_size),                     model.config.block_size,   ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `bos_token_id`

Occurrences: 10

Context: ...  eos_token_id=2,         pad_token_id=1,         bos_token_id=0,     ):         self.parent = parent         se...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import is_torch_available from...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-2))      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = Pegas...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `chunk_length`

Occurrences: 6

Context: ...tester, "key_length", encoder_seq_length)         chunk_length = getattr(self.model_tester, "chunk_length", None...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(             hypotheses_batch.tolist(), clean_up_tokenization_spaces=True, skip_special_tokens=True         )         ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...coder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=PegasusXConfig)      def test_config(self):      ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...l_tester = PegasusXModelTester(self)         self.config_tester = ConfigTester(self, config_class=PegasusXConfig)...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `correct_outlen`

Occurrences: 4

Context: ...      if self.is_encoder_decoder:                 correct_outlen = 5                  # loss is at first position ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 2

Context: ...e, output_from_no_past_slice, atol=1e-3)      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ...n_mask,             lm_labels,         )      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...uts()         return config, inputs_dict      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = Pegas...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `cross_attentions`

Occurrences: 9

Context: ...               # cross attentions                 cross_attentions = outputs.cross_attentions                 self.a...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `d_model`

Occurrences: 7

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `decoder_attention_heads`

Occurrences: 7

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `decoder_attention_idx`

Occurrences: 1

Context: ...         self.base_model_out_len = 2         self.decoder_attention_idx = 1      def prepare_config_and_inputs(self):    ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...  decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if attention_mask is None:         a...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `decoder_attentions`

Occurrences: 9

Context: ...             # decoder attentions                 decoder_attentions = outputs.decoder_attentions                 self...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 6

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `decoder_hidden_states`

Occurrences: 5

Context: ..._decoder:                 hidden_states = outputs.decoder_hidden_states                  self.assertIsInstance(hidden_sta...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `decoder_input_ids`

Occurrences: 15

Context: ...sus_x_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_m...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `decoder_key_length`

Occurrences: 4

Context: ...el_tester, "encoder_seq_length", seq_len)         decoder_key_length = getattr(self.model_tester, "decoder_key_length"...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `decoder_layers`

Occurrences: 7

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `decoder_seq_length`

Occurrences: 16

Context: ...tr(self.model_tester, "seq_length", None)         decoder_seq_length = getattr(self.model_tester, "decoder_seq_length"...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...use_cache=False,         use_labels=True,         decoder_start_token_id=2,         decoder_ffn_dim=32,         decoder_la...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `default_tokenizer`

Occurrences: 1

Context: ...(unittest.TestCase):     @cached_property     def default_tokenizer(self):         return PegasusTokenizer.from_pretr...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...tention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...      model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_atte...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `encoder_attention_heads`

Occurrences: 6

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...den_states=encoder_last_hidden_state,             encoder_attention_mask=inputs_dict["attention_mask"],         )[0]      ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `encoder_attentions`

Occurrences: 9

Context: ...t, model_class))             attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `encoder_expected_shape`

Occurrences: 4

Context: ...ions, batch_size, config, prompt_length):         encoder_expected_shape = (             batch_size,             config.nu...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `encoder_hidden_states`

Occurrences: 6

Context: ...nputs_dict["decoder_attention_mask"],             encoder_hidden_states=encoder_last_hidden_state,             encoder_at...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `encoder_key_length`

Occurrences: 2

Context: ..."decoder_key_length", decoder_seq_length)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 4

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `encoder_seq_length`

Occurrences: 9

Context: ...el_tester, "decoder_seq_length", seq_len)         encoder_seq_length = getattr(self.model_tester, "encoder_seq_length"...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `eos_token_id`

Occurrences: 11

Context: ...=0.1,         max_position_embeddings=50,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...         output = model(**inputs_dict)[0]         expected_shape = torch.Size((1, 11, 768))         self.assertEqu...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...         # change to expected output here         expected_slice = torch.tensor(             [[[0.0702, -0.1552, 0...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...tmpdirname)             encoder = PegasusXEncoder.from_pretrained(tmpdirname).to(torch_device)          encoder_las...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import math import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...ct):         model = PegasusXModel(config=config).get_decoder().to(torch_device).eval()         input_ids = inp...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ecoder_input_ids", None)              wte = model.get_input_embeddings()             if not self.is_encoder_decoder:    ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `has_attentions`

Occurrences: 5

Context: ...es = True         config.output_attentions = self.has_attentions          # no need to test all models as differen...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ... use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `hidden_states`

Occurrences: 17

Context: ...f _check_encoder_hidden_states_for_generate(self, hidden_states, batch_size, config, prompt_length):         enco...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `hypotheses_batch`

Occurrences: 2

Context: ...          return_tensors="pt",         )          hypotheses_batch = hf.generate(             input_ids=dct["input_i...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `ids_tensor`

Occurrences: 15

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...    def test_generate_fp16(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `input_ids`

Occurrences: 49

Context: ...ef prepare_pegasus_x_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None, ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `inputs_dict`

Occurrences: 42

Context: ...    stagger_local_blocks=False,         )         inputs_dict = prepare_pegasus_x_inputs_dict(config, input_ids...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ... self.is_encoder_decoder:                 inputs["inputs_embeds"] = wte(input_ids)             else:             ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...r_seq_length=7,         is_training=True,         is_decoder=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `is_encoder_decoder`

Occurrences: 17

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True      test_missing_keys = False      def se...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ... import cached_property  from transformers import is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `is_training`

Occurrences: 7

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_labels=False,         vocab_siz...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)         chunk_length = geta...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...t_input_ids, attention_mask=next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, a...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `layer_attentions`

Occurrences: 2

Context: ...tuple)         self.assertListEqual(             [layer_attentions["local"].shape for layer_attentions in attentions...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `layer_hidden_states`

Occurrences: 2

Context: ... level         self.assertListEqual(             [layer_hidden_states.shape for layer_hidden_states in hidden_states[:-...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `lm_labels`

Occurrences: 6

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `math`

Occurrences: 5

Context: ...e PyTorch PEGASUS-X model."""  import copy import math import tempfile import unittest from functools im...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...encode_plus(             batch_input,             max_length=512,             padding="max_length",           ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `max_position_embeddings`

Occurrences: 10

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=50,         eos_token_id=2,         pad_token_id=...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_l...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `model_class`

Occurrences: 22

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `model_tester`

Occurrences: 47

Context: ...g_keys = False      def setUp(self):         self.model_tester = PegasusXModelTester(self)         self.config_t...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `modeling_pegasus_x`

Occurrences: 1

Context: ...asusXModel     from transformers.models.pegasus_x.modeling_pegasus_x import PegasusXDecoder, PegasusXEncoder   def pre...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `n_beams`

Occurrences: 1

Context: ...at we don't add any hypotheses outside of the top n_beams         dct = tok.batch_encode_plus(             ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `next_input_ids`

Occurrences: 11

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      @requi...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `num_attention_heads`

Occurrences: 11

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...ntion_mask=attention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_retu...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `num_global_tokens`

Occurrences: 3

Context: ...           model.config.block_size + model.config.num_global_tokens,                 ],             )             out...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `num_hashes`

Occurrences: 2

Context: ...ength is not None and hasattr(self.model_tester, "num_hashes"):             encoder_seq_length = encoder_seq_l...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ...   vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `num_hidden_states_types`

Occurrences: 2

Context: ...ass))              if hasattr(self.model_tester, "num_hidden_states_types"):                 added_hidden_states = self.mod...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...um_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_attention_outputs(self):        ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `only_first`

Occurrences: 1

Context: ...    padding="max_length",             truncation="only_first",             return_tensors="pt",         )     ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...ens,                 ],             )             out_len = len(outputs)              if self.is_encoder_de...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `pad_token_id`

Occurrences: 12

Context: ...one:         attention_mask = input_ids.ne(config.pad_token_id)     if decoder_attention_mask is None:         d...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `past_key_values`

Occurrences: 13

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `pct_different`

Occurrences: 2

Context: ...    raise Exception     except Exception:         pct_different = (torch.gt((a - b).abs(), atol)).float().mean()....

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `pegasus_x`

Occurrences: 1

Context: ...ation, PegasusXModel     from transformers.models.pegasus_x.modeling_pegasus_x import PegasusXDecoder, Pegasu...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...alGeneration) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": P...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...        self.bos_token_id = bos_token_id      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ..._ids)         return config, inputs_dict      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `prepare_pegasus_x_inputs_dict`

Occurrences: 4

Context: ...s_x import PegasusXDecoder, PegasusXEncoder   def prepare_pegasus_x_inputs_dict(     config,     input_ids,     decoder_input_ids...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `prompt_length`

Occurrences: 5

Context: ...or_generate(self, attentions, batch_size, config, prompt_length):         encoder_expected_shape = (             ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     s...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `retain_grad`

Occurrences: 8

Context: ...idden_states[0]             encoder_hidden_states.retain_grad()              decoder_hidden_states = outputs.de...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `retain_graph`

Occurrences: 2

Context: ..._grad()              output.flatten()[0].backward(retain_graph=True)              self.assertIsNotNone(encoder_h...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_len = getattr(self.model_test...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...             truncation="only_first",             return_tensors="pt",         )          hypotheses_batch = hf.ge...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `round_up`

Occurrences: 3

Context: ...       encoder_expected_shape = (batch_size, self.round_up(prompt_length, config.block_size), config.hidden_...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = PegasusXEncoder...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...mmon()         config.return_dict = True          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `seq_length`

Occurrences: 14

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_labels=F...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...er = True      test_missing_keys = False      def setUp(self):         self.model_tester = PegasusXModelT...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...atch.tolist(), clean_up_tokenization_spaces=True, skip_special_tokens=True         )         assert generated == EXPECT...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `stagger_local_blocks`

Occurrences: 1

Context: ...      pad_token_id=self.pad_token_id,             stagger_local_blocks=False,         )         inputs_dict = prepare_pe...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...GASUS-X model."""  import copy import math import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ..._stopping=False, num_return_sequences=3)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...ester(self, config_class=PegasusXConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_decoder_model_attn_mask_past`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_attn_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...p(reason="Decoder cannot keep gradients")     def test_flex_attention_with_grads():         return ...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_generate_fp16`

Occurrences: 1

Context: ...del(**inputs)[0]      @require_torch_fp16     def test_generate_fp16(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...t_length, config.hidden_size),         )      def test_hidden_states_output(self):         def _check_hidden_states_output(in...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_inference_head`

Occurrences: 1

Context: ...d_slice, rtol=TOLERANCE, atol=TOLERANCE)      def test_inference_head(self):         model = PegasusXForConditionalGene...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...from_pretrained("google/pegasus-x-base")      def test_inference_no_head(self):         model = PegasusXModel.from_pretrai...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...der_model_standalone(*config_and_inputs)      def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ... else {}     )     is_encoder_decoder = True      test_missing_keys = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...output(inputs_dict, config, model_class)      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_seq_to_seq_generation`

Occurrences: 1

Context: ...d_slice, rtol=TOLERANCE, atol=TOLERANCE)      def test_seq_to_seq_generation(self):         hf = PegasusXForConditionalGenerat...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `tok_lst`

Occurrences: 2

Context: ...     raise AssertionError(msg)   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=torch.lo...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `torch`

Occurrences: 30

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import PegasusTokenizer, P...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `torch_device`

Occurrences: 25

Context: ...uire_torch,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ttest from functools import cached_property  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `transformers.models.pegasus_x.modeling_pegasus_x`

Occurrences: 1

Context: ...XForConditionalGeneration, PegasusXModel     from transformers.models.pegasus_x.modeling_pegasus_x import PegasusXDecoder, PegasusXEncoder   def pre...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `unittest`

Occurrences: 6

Context: ..."  import copy import math import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `use_attention_mask`

Occurrences: 4

Context: ...s_training=True,         is_decoder=True,         use_attention_mask=True,         use_cache=False,         use_labels...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `use_cache`

Occurrences: 11

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `use_labels`

Occurrences: 7

Context: ...  seq_length=7,         is_training=True,         use_labels=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

### `vocab_size`

Occurrences: 20

Context: ..._training=True,         use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_la...

[View in documentation](test_modeling_pegasus_x.py_docs.md)

