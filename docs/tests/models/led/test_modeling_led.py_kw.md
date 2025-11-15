# Keywords: test_modeling_led.py

**File**: `tests/models/led/test_modeling_led.py`
**Keywords extracted**: 203

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...          msg = prefix + ": " + msg         raise AssertionError(msg)   def _long_tensor(tok_lst):     return torc...

[View in documentation](test_modeling_led.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_led.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_led.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...z Beltagy, Matthew E. Peters, Arman Cohan and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_led.py_docs.md)

### `LEDConfig`

Occurrences: 3

Context: ... import cached_property  from transformers import LEDConfig, is_torch_available from transformers.models.auto...

[View in documentation](test_modeling_led.py_docs.md)

### `LEDDecoder`

Occurrences: 2

Context: ... from transformers.models.led.modeling_led import LEDDecoder, LEDEncoder   def prepare_led_inputs_dict(     co...

[View in documentation](test_modeling_led.py_docs.md)

### `LEDModelIntegrationTests`

Occurrences: 1

Context: ...ire_sentencepiece @require_tokenizers @slow class LEDModelIntegrationTests(unittest.TestCase):     """All the below results ...

[View in documentation](test_modeling_led.py_docs.md)

### `LEDModelTest`

Occurrences: 1

Context: ...obal_attention),         )   @require_torch class LEDModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_led.py_docs.md)

### `LEDModelTester`

Occurrences: 2

Context: ...tion_mask": decoder_attention_mask,     }   class LEDModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_led.py_docs.md)

### `LongformerSelfAttention`

Occurrences: 1

Context: ...ads, encoder_seq_length, encoder_key_length], but LongformerSelfAttention         # returns attention of shape [num_attenti...

[View in documentation](test_modeling_led.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_led.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_led.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch LED model."""  import copy import tempfile import...

[View in documentation](test_modeling_led.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_led.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (LEDModel, LE...

[View in documentation](test_modeling_led.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ntion_mask,     }   class LEDModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_led.py_docs.md)

### `_check_encoder_attention_for_generate`

Occurrences: 1

Context: ...length,                 ],             )      def _check_encoder_attention_for_generate(self, attentions, batch_size, config, prompt_leng...

[View in documentation](test_modeling_led.py_docs.md)

### `_long_tensor`

Occurrences: 5

Context: ...: " + msg         raise AssertionError(msg)   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=...

[View in documentation](test_modeling_led.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (LEDModel, LEDForConditionalGeneratio...

[View in documentation](test_modeling_led.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...vice=torch_device         )         torch.testing.assert_close(output[:, :3, :3], expected_slice, rtol=TOLERANCE...

[View in documentation](test_modeling_led.py_docs.md)

### `assert_tensors_close`

Occurrences: 1

Context: ...xpected_shape] * len(attentions),         )   def assert_tensors_close(a, b, atol=1e-12, prefix=""):     """If tensors h...

[View in documentation](test_modeling_led.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_led.py_docs.md)

### `attention_mask`

Occurrences: 26

Context: ...config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_led.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=32,         ...

[View in documentation](test_modeling_led.py_docs.md)

### `attention_window`

Occurrences: 10

Context: ...  pad_token_id=1,         bos_token_id=0,         attention_window=4,     ):         self.parent = parent         se...

[View in documentation](test_modeling_led.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_led.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ewood model. "         )          generated = tok.batch_decode(             hypotheses_batch.tolist(), clean_up_...

[View in documentation](test_modeling_led.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...rant no . 2012hastit029 ) ."""          dct = tok.batch_encode_plus(             [ARTICLE_LEP, ARTICLE_MAGNET],      ...

[View in documentation](test_modeling_led.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=11,         is_training=Tr...

[View in documentation](test_modeling_led.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...  eos_token_id=2,         pad_token_id=1,         bos_token_id=0,         attention_window=4,     ):         sel...

[View in documentation](test_modeling_led.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import LEDConfig, is_torch_ava...

[View in documentation](test_modeling_led.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-2))      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = LEDMo...

[View in documentation](test_modeling_led.py_docs.md)

### `check_global_attention`

Occurrences: 2

Context: ...hidden_state).abs().max().item() < 1e-3)      def check_global_attention(self, config, inputs_dict):         model = LEDMo...

[View in documentation](test_modeling_led.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(             hypotheses_batch.tolist(), clean_up_tokenization_spaces=True, skip_special_tokens=True         )         ...

[View in documentation](test_modeling_led.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...coder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_led.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_led.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = LEDModelTester(self)         self.config_tester = ConfigTester(self, config_class=LEDConfig)     ...

[View in documentation](test_modeling_led.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_led.py_docs.md)

### `correct_outlen`

Occurrences: 5

Context: ...tputs are added as well => so +1 here             correct_outlen = 6              # loss is at first position     ...

[View in documentation](test_modeling_led.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...mask          return config, inputs_dict      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = LEDMo...

[View in documentation](test_modeling_led.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ...    )              # cross attentions             cross_attentions = outputs.cross_attentions             self.asser...

[View in documentation](test_modeling_led.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_led.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_led.py_docs.md)

### `decoder_attention_mask`

Occurrences: 6

Context: ...  decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if attention_mask is None:         a...

[View in documentation](test_modeling_led.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...en)              # decoder attentions             decoder_attentions = outputs.decoder_attentions             self.ass...

[View in documentation](test_modeling_led.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_led.py_docs.md)

### `decoder_input_ids`

Occurrences: 15

Context: ...e_led_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_m...

[View in documentation](test_modeling_led.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_led.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_led.py_docs.md)

### `default_tokenizer`

Occurrences: 1

Context: ...-544709661.     """      @cached_property     def default_tokenizer(self):         return LEDTokenizer.from_pretraine...

[View in documentation](test_modeling_led.py_docs.md)

### `different`

Occurrences: 19

Context: ...    # because of padding `encoder_seq_length`, is different from `seq_length`. Relevant for         # the `te...

[View in documentation](test_modeling_led.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...tention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=...

[View in documentation](test_modeling_led.py_docs.md)

### `each`

Occurrences: 2

Context: ...tive motion of electrons are truly separated from each other . the couplings between the two emerge only...

[View in documentation](test_modeling_led.py_docs.md)

### `early_stopping`

Occurrences: 2

Context: ...      model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      @unittest.ski...

[View in documentation](test_modeling_led.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_led.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...den_states=encoder_last_hidden_state,             encoder_attention_mask=inputs_dict["attention_mask"],         )[0]      ...

[View in documentation](test_modeling_led.py_docs.md)

### `encoder_attentions`

Occurrences: 2

Context: ...t, model_class))             attentions = outputs.encoder_attentions             self.assertEqual(len(attentions), sel...

[View in documentation](test_modeling_led.py_docs.md)

### `encoder_expected_shape`

Occurrences: 2

Context: ...e (bs, num_heads, seq_len, seq_len) shape         encoder_expected_shape = (             batch_size,             config.nu...

[View in documentation](test_modeling_led.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_led.py_docs.md)

### `encoder_global_attentions`

Occurrences: 2

Context: ...dict)         self.parent.assertIsNotNone(outputs.encoder_global_attentions)          # setting `num_tokens_with_global_atten...

[View in documentation](test_modeling_led.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...nputs_dict["decoder_attention_mask"],             encoder_hidden_states=encoder_last_hidden_state,             encoder_at...

[View in documentation](test_modeling_led.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_led.py_docs.md)

### `encoder_key_length`

Occurrences: 5

Context: ...      # [num_attention_heads, encoder_seq_length, encoder_key_length], but LongformerSelfAttention         # returns a...

[View in documentation](test_modeling_led.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 4

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_led.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_led.py_docs.md)

### `encoder_seq_length`

Occurrences: 8

Context: ...ors to be of size         # [num_attention_heads, encoder_seq_length, encoder_key_length], but LongformerSelfAttention...

[View in documentation](test_modeling_led.py_docs.md)

### `end_logits`

Occurrences: 2

Context: ...Question Answering model returns start_logits and end_logits             if model_class in get_values(MODEL_FO...

[View in documentation](test_modeling_led.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...=0.1,         max_position_embeddings=32,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](test_modeling_led.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ... = model(**inputs_dict).last_hidden_state         expected_shape = torch.Size((1, 1024, 768))         self.assertE...

[View in documentation](test_modeling_led.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...         # change to expected output here         expected_slice = torch.tensor(             [[2.3050, 2.8279, 0.6...

[View in documentation](test_modeling_led.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_led.py_docs.md)

### `fig.`

Occurrences: 4

Context: ...math164 . in our analysis , we use the results of fig.8 in the second paper of @xcite to excluded the un...

[View in documentation](test_modeling_led.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...ined(tmpdirname)             encoder = LEDEncoder.from_pretrained(tmpdirname).to(torch_device)          encoder_las...

[View in documentation](test_modeling_led.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import copy import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_led.py_docs.md)

### `get_config`

Occurrences: 3

Context: ..._length], self.vocab_size)          config = self.get_config()         inputs_dict = prepare_led_inputs_dict(c...

[View in documentation](test_modeling_led.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...ts_dict):         model = LEDModel(config=config).get_decoder().to(torch_device).eval()         input_ids = inp...

[View in documentation](test_modeling_led.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_led.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ecoder_input_ids", None)              wte = model.get_input_embeddings()             if not self.is_encoder_decoder:    ...

[View in documentation](test_modeling_led.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ..._window=self.attention_window,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_led.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...ch_available from transformers.models.auto import get_values from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_led.py_docs.md)

### `global_attention`

Occurrences: 1

Context: ...ike(attention_mask)          # set some tokens to global_attention         num_tokens_with_global_attention = 2     ...

[View in documentation](test_modeling_led.py_docs.md)

### `global_attention_mask`

Occurrences: 11

Context: ...s_dict = self.prepare_config_and_inputs()         global_attention_mask = torch.zeros_like(inputs_dict["input_ids"])     ...

[View in documentation](test_modeling_led.py_docs.md)

### `global_attentions`

Occurrences: 1

Context: ...  # setting `num_tokens_with_global_attention` to global_attentions yields         # makes last dim to be of `num_tok...

[View in documentation](test_modeling_led.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_led.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_led.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_led.py_docs.md)

### `higgs`

Occurrences: 78

Context: ...s the fc processes , the @xmath1-decay into light higgs boson(s ) is another type of rare process that wa...

[View in documentation](test_modeling_led.py_docs.md)

### `https`

Occurrences: 2

Context: ...h the original checkpoints and code     base from https://github.com/allenai/longformer.     IMPORTANT: N...

[View in documentation](test_modeling_led.py_docs.md)

### `hypotheses_batch`

Occurrences: 2

Context: ...          return_tensors="pt",         )          hypotheses_batch = hf.generate(             input_ids=dct["input_i...

[View in documentation](test_modeling_led.py_docs.md)

### `ids_tensor`

Occurrences: 8

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_led.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_led.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...    def test_generate_fp16(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_led.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ...er   def prepare_led_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None, ...

[View in documentation](test_modeling_led.py_docs.md)

### `inputs_dict`

Occurrences: 39

Context: ...size)          config = self.get_config()         inputs_dict = prepare_led_inputs_dict(config, input_ids, deco...

[View in documentation](test_modeling_led.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...  # LEDForSequenceClassification does not support inputs_embeds     def test_inputs_embeds(self):         config,...

[View in documentation](test_modeling_led.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_led.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True      test_missing_keys = False      # TODO...

[View in documentation](test_modeling_led.py_docs.md)

### `is_global`

Occurrences: 1

Context: ...mputes attention scores based on mask indices if `is_global`         inputs_dict.pop("global_attention_mask")...

[View in documentation](test_modeling_led.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...led tests when this model gets more usage     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_led.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...hed_property  from transformers import LEDConfig, is_torch_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_led.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    batch_size=13,         seq_length=11,         is_training=True,         use_labels=False,         vocab_siz...

[View in documentation](test_modeling_led.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...t_input_ids, attention_mask=next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, a...

[View in documentation](test_modeling_led.py_docs.md)

### `layer_attentions`

Occurrences: 2

Context: ...tuple)         self.assertListEqual(             [layer_attentions.shape for layer_attentions in attentions],       ...

[View in documentation](test_modeling_led.py_docs.md)

### `lower`

Occurrences: 10

Context: ... studies . so far there is no model - independent lower bound on the lightest higgs boson mass . in the s...

[View in documentation](test_modeling_led.py_docs.md)

### `many`

Occurrences: 6

Context: ...refully the constraints on the light @xmath0 from many latest experimental results . this work is organi...

[View in documentation](test_modeling_led.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...       [ARTICLE_LEP, ARTICLE_MAGNET],             max_length=6144,             padding="max_length",          ...

[View in documentation](test_modeling_led.py_docs.md)

### `max_position_embeddings`

Occurrences: 6

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=32,         eos_token_id=2,         pad_token_id=...

[View in documentation](test_modeling_led.py_docs.md)

### `microscopic`

Occurrences: 2

Context: ...ving linear spectrum.@xcite ignoring the concrete microscopic mechanism , they attributed this unusual mr to th...

[View in documentation](test_modeling_led.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_l...

[View in documentation](test_modeling_led.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_led.py_docs.md)

### `model_class`

Occurrences: 12

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_led.py_docs.md)

### `model_tester`

Occurrences: 22

Context: ...  return False      def setUp(self):         self.model_tester = LEDModelTester(self)         self.config_tester...

[View in documentation](test_modeling_led.py_docs.md)

### `modeling_led`

Occurrences: 1

Context: ...Tokenizer,     )     from transformers.models.led.modeling_led import LEDDecoder, LEDEncoder   def prepare_led_i...

[View in documentation](test_modeling_led.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_led.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_led.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_led.py_docs.md)

### `next_tokens`

Occurrences: 4

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_led.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      @requi...

[View in documentation](test_modeling_led.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 1

Context: ...512,             early_stopping=True,             no_repeat_ngram_size=3,         )          EXPECTED_LEP = (           ...

[View in documentation](test_modeling_led.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_led.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...ntion_mask=attention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_retu...

[View in documentation](test_modeling_led.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...       # overwrite because LED does not have (bs, num_heads, seq_len, seq_len) shape         encoder_expected...

[View in documentation](test_modeling_led.py_docs.md)

### `num_hidden_layers`

Occurrences: 9

Context: ...   vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_led.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...um_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      @unittest.skip(reason="Longformer cannot ...

[View in documentation](test_modeling_led.py_docs.md)

### `num_tokens_with_global_attention`

Occurrences: 6

Context: ...    # set some tokens to global_attention         num_tokens_with_global_attention = 2          attention_mask[:, 2 : 2 + num_tokens...

[View in documentation](test_modeling_led.py_docs.md)

### `optical`

Occurrences: 4

Context: ...nd the dominant inelastic contribution comes from optical phonons . for this polar material , the scatterin...

[View in documentation](test_modeling_led.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...h, encoder_key_length],             )             out_len = len(outputs)              # global attention ou...

[View in documentation](test_modeling_led.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ...fig).to(torch_device).eval()         model.config.output_attentions = True         attention_mask = ids_tensor(inputs...

[View in documentation](test_modeling_led.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_led.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_led.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_led.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_led.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_led.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_led.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...one:         attention_mask = input_ids.ne(config.pad_token_id)     if decoder_attention_mask is None:         d...

[View in documentation](test_modeling_led.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_led.py_docs.md)

### `pct_different`

Occurrences: 2

Context: ...    raise Exception     except Exception:         pct_different = (torch.gt((a - b).abs(), atol)).float().mean()....

[View in documentation](test_modeling_led.py_docs.md)

### `perturbativity`

Occurrences: 2

Context: ...om lower bound on chargnio mass ) and @xmath111 ( perturbativity bound ) . like the other supersymmetric models , ...

[View in documentation](test_modeling_led.py_docs.md)

### `phonon`

Occurrences: 14

Context: ...ace . the hamiltonian of this many - electron and phonon system consists of an electron part @xmath15 , a ...

[View in documentation](test_modeling_led.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": L...

[View in documentation](test_modeling_led.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_led.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...NT: Note that the original checkpoints include a `position_embeddings` "hack"     and have to be cut to have the correc...

[View in documentation](test_modeling_led.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...elf.encoder_seq_length = self.seq_length      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_led.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...g.vocab_size = 300         return config      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_led.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 2

Context: ...eck_global_attention(*config_and_inputs)      def prepare_config_and_inputs_for_generate(self, *args, **kwargs):         config, inputs_di...

[View in documentation](test_modeling_led.py_docs.md)

### `prepare_led_inputs_dict`

Occurrences: 4

Context: ....modeling_led import LEDDecoder, LEDEncoder   def prepare_led_inputs_dict(     config,     input_ids,     decoder_input_ids...

[View in documentation](test_modeling_led.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "QA...

[View in documentation](test_modeling_led.py_docs.md)

### `prompt_length`

Occurrences: 2

Context: ...or_generate(self, attentions, batch_size, config, prompt_length):         # overwrite because LED does not have (...

[View in documentation](test_modeling_led.py_docs.md)

### `quark`

Occurrences: 6

Context: ...n flavor violation decays @xcite and @xmath20 for quark flavor violation decays @xcite . besides the fc p...

[View in documentation](test_modeling_led.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_led.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...lues from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_led.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     s...

[View in documentation](test_modeling_led.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_led.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_length = self.model_tester.se...

[View in documentation](test_modeling_led.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...length",             truncation=True,             return_tensors="pt",         )          hypotheses_batch = hf.ge...

[View in documentation](test_modeling_led.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_led.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = LEDEncoder.from...

[View in documentation](test_modeling_led.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...erwrite because LED does not have (bs, num_heads, seq_len, seq_len) shape         encoder_expected_shape = ...

[View in documentation](test_modeling_led.py_docs.md)

### `seq_length`

Occurrences: 14

Context: ...f,         parent,         batch_size=13,         seq_length=11,         is_training=True,         use_labels=...

[View in documentation](test_modeling_led.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...       return True          return False      def setUp(self):         self.model_tester = LEDModelTester...

[View in documentation](test_modeling_led.py_docs.md)

### `sigma_j`

Occurrences: 1

Context: ...}2\,{\rm i}\,\varepsi lon_{\beta_1\beta_2\beta_3}\sigma_j^{\beta_3}$ ] with @xmath53 . therefore , for a ma...

[View in documentation](test_modeling_led.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...atch.tolist(), clean_up_tokenization_spaces=True, skip_special_tokens=True         )         assert generated == [EXPEC...

[View in documentation](test_modeling_led.py_docs.md)

### `squarks`

Occurrences: 7

Context: ...comparison , the interactions of @xmath0 with the squarks are given by@xcite @xmath85 i.e. the interaction ...

[View in documentation](test_modeling_led.py_docs.md)

### `start_logits`

Occurrences: 2

Context: ...ng             # Question Answering model returns start_logits and end_logits             if model_class in get_...

[View in documentation](test_modeling_led.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...for the PyTorch LED model."""  import copy import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_led.py_docs.md)

### `test_attention_outputs`

Occurrences: 3

Context: ...w = attention_window          # `ModelTesterMixin.test_attention_outputs` is expecting attention tensors to be of size    ...

[View in documentation](test_modeling_led.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...nfigTester(self, config_class=LEDConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_led.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_led.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_led.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_led.py_docs.md)

### `test_generate_fp16`

Occurrences: 1

Context: ...del(**inputs)[0]      @require_torch_fp16     def test_generate_fp16(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_led.py_docs.md)

### `test_global_attention`

Occurrences: 1

Context: ...der_model_standalone(*config_and_inputs)      def test_global_attention(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_led.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...t for         # the `test_attention_outputs` and `test_hidden_states_output` tests         self.encoder_seq_length = self.seq...

[View in documentation](test_modeling_led.py_docs.md)

### `test_inference_head`

Occurrences: 1

Context: ...d_slice, rtol=TOLERANCE, atol=TOLERANCE)      def test_inference_head(self):         model = LEDForConditionalGeneratio...

[View in documentation](test_modeling_led.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...rom_pretrained("allenai/led-base-16384")      def test_inference_no_head(self):         model = LEDModel.from_pretrained("...

[View in documentation](test_modeling_led.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...sification does not support inputs_embeds     def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_led.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ... else {}     )     is_encoder_decoder = True      test_missing_keys = False      # TODO: Fix the failed tests when th...

[View in documentation](test_modeling_led.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_led.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_led.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...radients in attentions or hidden states")     def test_retain_grad_hidden_states_attentions(self):         return      def test_attention_out...

[View in documentation](test_modeling_led.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_led.py_docs.md)

### `test_seq_to_seq_generation`

Occurrences: 1

Context: ...d_slice, rtol=TOLERANCE, atol=TOLERANCE)      def test_seq_to_seq_generation(self):         # this test requires 16GB of RAM  ...

[View in documentation](test_modeling_led.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_led.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_led.py_docs.md)

### `that`

Occurrences: 91

Context: ...shape[1] == next_tokens.shape[1])          # test that outputs are equal for slice         self.parent.a...

[View in documentation](test_modeling_led.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_led.py_docs.md)

### `tok_lst`

Occurrences: 2

Context: ...     raise AssertionError(msg)   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=torch.lo...

[View in documentation](test_modeling_led.py_docs.md)

### `tokenizer_name`

Occurrences: 2

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_led.py_docs.md)

### `torch`

Occurrences: 21

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MODEL_FOR...

[View in documentation](test_modeling_led.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ...uire_torch,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_led.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ttest from functools import cached_property  from transformers import LEDConfig, is_torch_available from transfo...

[View in documentation](test_modeling_led.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...formers import LEDConfig, is_torch_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_led.py_docs.md)

### `transformers.models.led.modeling_led`

Occurrences: 1

Context: ...   LEDModel,         LEDTokenizer,     )     from transformers.models.led.modeling_led import LEDDecoder, LEDEncoder   def prepare_led_i...

[View in documentation](test_modeling_led.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_led.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...LED model."""  import copy import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_led.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_led.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ... seq_length=11,         is_training=True,         use_labels=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_led.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ..._training=True,         use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_la...

[View in documentation](test_modeling_led.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...nd_inputs()         global_attention_mask = torch.zeros_like(inputs_dict["input_ids"])         global_attentio...

[View in documentation](test_modeling_led.py_docs.md)

