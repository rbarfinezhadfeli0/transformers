# Keywords: test_modeling_mbart.py

**File**: `tests/models/mbart/test_modeling_mbart.py`
**Keywords extracted**: 198

---

## Keyword Index

### `AbstractSeq2SeqIntegrationTest`

Occurrences: 3

Context: ... @require_sentencepiece @require_tokenizers class AbstractSeq2SeqIntegrationTest(unittest.TestCase):     maxDiff = 1000  # longer ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `AssertionError`

Occurrences: 2

Context: ...          msg = prefix + ": " + msg         raise AssertionError(msg)   def _long_tensor(tok_lst):     return torc...

[View in documentation](test_modeling_mbart.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ort torch      from transformers import (         AutoTokenizer,         BatchEncoding,         MBartForCausalLM,...

[View in documentation](test_modeling_mbart.py_docs.md)

### `BatchEncoding`

Occurrences: 3

Context: ...nsformers import (         AutoTokenizer,         BatchEncoding,         MBartForCausalLM,         MBartForCondit...

[View in documentation](test_modeling_mbart.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mbart.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_mbart.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_mbart.py_docs.md)

### `MBartCC25IntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class MBartCC25IntegrationTest(AbstractSeq2SeqIntegrationTest):     checkpoint_n...

[View in documentation](test_modeling_mbart.py_docs.md)

### `MBartConfig`

Occurrences: 7

Context: ... import cached_property  from transformers import MBartConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_mbart.py_docs.md)

### `MBartDecoder`

Occurrences: 5

Context: ...m transformers.models.mbart.modeling_mbart import MBartDecoder, MBartEncoder   def prepare_mbart_inputs_dict(   ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `MBartEnroIntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class MBartEnroIntegrationTest(AbstractSeq2SeqIntegrationTest):     checkpoint_n...

[View in documentation](test_modeling_mbart.py_docs.md)

### `MBartModelTest`

Occurrences: 1

Context: ...abs().max().item() < 1e-3)   @require_torch class MBartModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_mbart.py_docs.md)

### `MBartModelTester`

Occurrences: 2

Context: ...er_attention_mask": attention_mask,     }   class MBartModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `MBartStandaloneDecoderModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MBartStandaloneDecoderModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_mbart.py_docs.md)

### `MBartStandaloneDecoderModelTester`

Occurrences: 2

Context: ...iction, "of the best books I ever read!")   class MBartStandaloneDecoderModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_mbart.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch MBART model."""  import copy import tempfile impo...

[View in documentation](test_modeling_mbart.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_mbart.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (MBartModel, ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ion_mask,     }   class MBartModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_mbart.py_docs.md)

### `_long_tensor`

Occurrences: 1

Context: ...: " + msg         raise AssertionError(msg)   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=...

[View in documentation](test_modeling_mbart.py_docs.md)

### `add_final_layer_norm`

Occurrences: 1

Context: ...          max_position_embeddings=48,             add_final_layer_norm=True,         )         lm_model = MBartForCondit...

[View in documentation](test_modeling_mbart.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (MBartModel, MBartForConditionalGener...

[View in documentation](test_modeling_mbart.py_docs.md)

### `assert_tensors_close`

Occurrences: 1

Context: ...)         self.assertIs(old_type, new_type)   def assert_tensors_close(a, b, atol=1e-12, prefix=""):     """If tensors h...

[View in documentation](test_modeling_mbart.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_mbart.py_docs.md)

### `attention_mask`

Occurrences: 31

Context: ...config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=100,        ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...).eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_mbart.py_docs.md)

### `base_model`

Occurrences: 4

Context: ...gs().weight.data_ptr(),                     model.base_model.decoder.embed_tokens.weight.data_ptr(),          ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `base_model_out_len`

Occurrences: 1

Context: ...oder_key_length = decoder_seq_length         self.base_model_out_len = 2         self.decoder_attention_idx = 1      d...

[View in documentation](test_modeling_mbart.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ...enerate(**batch)         decoded = self.tokenizer.batch_decode(translated_tokens, skip_special_tokens=True)     ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_mbart.py_docs.md)

### `bos_token_id`

Occurrences: 10

Context: ...  eos_token_id=2,         pad_token_id=1,         bos_token_id=0,     ):         self.parent = parent         se...

[View in documentation](test_modeling_mbart.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import MBartConfig, is_torch_a...

[View in documentation](test_modeling_mbart.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = MBart...

[View in documentation](test_modeling_mbart.py_docs.md)

### `checkpoint_name`

Occurrences: 5

Context: ...ff = 1000  # longer string compare tracebacks     checkpoint_name = None      @classmethod     def setUpClass(cls):...

[View in documentation](test_modeling_mbart.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...self.tokenizer.batch_decode(             outputs, clean_up_tokenization_spaces=True, skip_special_tokens=True         )[0]      ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...coder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_mbart.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...odel_tester = MBartModelTester(self)         self.config_tester = ConfigTester(self, config_class=MBartConfig)   ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_mbart.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 2

Context: ...e, output_from_no_past_slice, atol=1e-3)      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_mbart.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ...n_mask,             lm_labels,         )      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_mbart.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...uts()         return config, inputs_dict      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = MBart...

[View in documentation](test_modeling_mbart.py_docs.md)

### `d_model`

Occurrences: 8

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_mbart.py_docs.md)

### `data_ptr`

Occurrences: 8

Context: ...             model.get_output_embeddings().weight.data_ptr(),                     model.get_input_embeddings...

[View in documentation](test_modeling_mbart.py_docs.md)

### `decoder_attention_heads`

Occurrences: 8

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_mbart.py_docs.md)

### `decoder_attention_idx`

Occurrences: 1

Context: ...         self.base_model_out_len = 2         self.decoder_attention_idx = 1      def prepare_config_and_inputs(self):    ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...  decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if attention_mask is None:         a...

[View in documentation](test_modeling_mbart.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 7

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_mbart.py_docs.md)

### `decoder_input_ids`

Occurrences: 12

Context: ...mbart_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_m...

[View in documentation](test_modeling_mbart.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_mbart.py_docs.md)

### `decoder_key_length`

Occurrences: 1

Context: ...r_decoder          self.scope = None         self.decoder_key_length = decoder_seq_length         self.base_model_out_...

[View in documentation](test_modeling_mbart.py_docs.md)

### `decoder_layers`

Occurrences: 9

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_mbart.py_docs.md)

### `decoder_seq_length`

Occurrences: 8

Context: ...       batch_size=13,         d_model=16,         decoder_seq_length=7,         is_training=True,         is_decoder=T...

[View in documentation](test_modeling_mbart.py_docs.md)

### `decoder_start_token_id`

Occurrences: 7

Context: ...inputs["input_ids"].to(torch_device),             decoder_start_token_id=self.tokenizer.lang_code_to_id["ro_RO"],         ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...tention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=...

[View in documentation](test_modeling_mbart.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...      model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_ensu...

[View in documentation](test_modeling_mbart.py_docs.md)

### `embed_tokens`

Occurrences: 6

Context: ...r(),                     model.base_model.decoder.embed_tokens.weight.data_ptr(),                     model.base...

[View in documentation](test_modeling_mbart.py_docs.md)

### `encoder_attention_heads`

Occurrences: 7

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_mbart.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...den_states=encoder_last_hidden_state,             encoder_attention_mask=inputs_dict["attention_mask"],         )[0]      ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_mbart.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...nputs_dict["decoder_attention_mask"],             encoder_hidden_states=encoder_last_hidden_state,             encoder_at...

[View in documentation](test_modeling_mbart.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_mbart.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 4

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_mbart.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_mbart.py_docs.md)

### `eos_token_id`

Occurrences: 11

Context: ...0.1,         max_position_embeddings=100,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](test_modeling_mbart.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...ecoder_input_ids=summary, labels=summary)         expected_shape = (*summary.shape, config.vocab_size)         sel...

[View in documentation](test_modeling_mbart.py_docs.md)

### `expected_src_tokens`

Occurrences: 1

Context: ...şi mizeria pentru milioane de oameni.",     ]     expected_src_tokens = [8274, 127873, 25916, 7, 8622, 2071, 438, 67485...

[View in documentation](test_modeling_mbart.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_mbart.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...ed(tmpdirname)             encoder = MBartEncoder.from_pretrained(tmpdirname).to(torch_device)          encoder_las...

[View in documentation](test_modeling_mbart.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import copy import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.vocab_size)          config = self.get_config()         inputs_dict = prepare_mbart_inputs_dict...

[View in documentation](test_modeling_mbart.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ..._dict):         model = MBartModel(config=config).get_decoder().to(torch_device).eval()         input_ids = inp...

[View in documentation](test_modeling_mbart.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_mbart.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...ecoder_input_ids", None)              wte = model.get_input_embeddings()             if not self.is_encoder_decoder:    ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ... len(                 {                     model.get_output_embeddings().weight.data_ptr(),                     model.ge...

[View in documentation](test_modeling_mbart.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_mbart.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ... use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_mbart.py_docs.md)

### `ids_tensor`

Occurrences: 16

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_mbart.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_mbart.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...    def test_generate_fp16(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `input_ids`

Occurrences: 48

Context: ...   def prepare_mbart_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None, ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `inputs_dict`

Occurrences: 21

Context: ...size)          config = self.get_config()         inputs_dict = prepare_mbart_inputs_dict(config, input_ids, de...

[View in documentation](test_modeling_mbart.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...# MBartForSequenceClassification does not support inputs_embeds     def test_inputs_embeds(self):         config,...

[View in documentation](test_modeling_mbart.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_mbart.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...r_seq_length=7,         is_training=True,         is_decoder=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_mbart.py_docs.md)

### `is_encoder_decoder`

Occurrences: 9

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True      test_missing_keys = False      # TODO...

[View in documentation](test_modeling_mbart.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...= False      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...d_property  from transformers import MBartConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `is_training`

Occurrences: 7

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_labels=False,         vocab_siz...

[View in documentation](test_modeling_mbart.py_docs.md)

### `lang_code_to_id`

Occurrences: 2

Context: ...            decoder_start_token_id=self.tokenizer.lang_code_to_id["ro_RO"],         )         decoded = self.tokeni...

[View in documentation](test_modeling_mbart.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...t_input_ids, attention_mask=next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, a...

[View in documentation](test_modeling_mbart.py_docs.md)

### `lm_labels`

Occurrences: 6

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_mbart.py_docs.md)

### `lm_model`

Occurrences: 2

Context: ...     add_final_layer_norm=True,         )         lm_model = MBartForConditionalGeneration(config).to(torch_...

[View in documentation](test_modeling_mbart.py_docs.md)

### `max_position_embeddings`

Occurrences: 11

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=100,         eos_token_id=2,         pad_token_id...

[View in documentation](test_modeling_mbart.py_docs.md)

### `mbart_models`

Occurrences: 2

Context: ...ed      def test_mbart_enro_config(self):         mbart_models = ["facebook/mbart-large-en-ro"]         expected...

[View in documentation](test_modeling_mbart.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_l...

[View in documentation](test_modeling_mbart.py_docs.md)

### `model`

Occurrences: 56

Context: ...e License. """Testing suite for the PyTorch MBART model."""  import copy import tempfile import unittest ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_mbart.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_mbart.py_docs.md)

### `model_tester`

Occurrences: 15

Context: ...  return False      def setUp(self):         self.model_tester = MBartModelTester(self)         self.config_test...

[View in documentation](test_modeling_mbart.py_docs.md)

### `modeling_mbart`

Occurrences: 1

Context: ...rtModel,     )     from transformers.models.mbart.modeling_mbart import MBartDecoder, MBartEncoder   def prepare_m...

[View in documentation](test_modeling_mbart.py_docs.md)

### `new_num_tokens`

Occurrences: 1

Context: ...ed_tokens)          model.resize_token_embeddings(new_num_tokens=config.vocab_size)          new_type = type(model...

[View in documentation](test_modeling_mbart.py_docs.md)

### `new_type`

Occurrences: 2

Context: ...ddings(new_num_tokens=config.vocab_size)          new_type = type(model.model.decoder.embed_tokens)         ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_mbart.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `next_input_ids`

Occurrences: 11

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_mbart.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_mbart.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      @requi...

[View in documentation](test_modeling_mbart.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_mbart.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...ntion_mask=attention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_retu...

[View in documentation](test_modeling_mbart.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...   vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_mbart.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...um_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_ensure_weights_are_shared(self):...

[View in documentation](test_modeling_mbart.py_docs.md)

### `old_type`

Occurrences: 2

Context: ...l = MBartForConditionalGeneration(config)         old_type = type(model.model.decoder.embed_tokens)         ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_mbart.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_mbart.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_mbart.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_mbart.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_mbart.py_docs.md)

### `output_past`

Occurrences: 1

Context: ...o"]         expected = {"scale_embedding": True, "output_past": True}         for name in mbart_models:        ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_mbart.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_mbart.py_docs.md)

### `pad_token_id`

Occurrences: 12

Context: ...one:         attention_mask = input_ids.ne(config.pad_token_id)     if decoder_attention_mask is None:         d...

[View in documentation](test_modeling_mbart.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_mbart.py_docs.md)

### `pct_different`

Occurrences: 2

Context: ...    raise Exception     except Exception:         pct_different = (torch.gt((a - b).abs(), atol)).float().mean()....

[View in documentation](test_modeling_mbart.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": M...

[View in documentation](test_modeling_mbart.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_mbart.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 11

Context: ...        self.bos_token_id = bos_token_id      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_mbart.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...ad_token_id=self.pad_token_id,         )      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_mbart.py_docs.md)

### `prepare_mbart_inputs_dict`

Occurrences: 2

Context: ...ing_mbart import MBartDecoder, MBartEncoder   def prepare_mbart_inputs_dict(     config,     input_ids,     decoder_input_ids...

[View in documentation](test_modeling_mbart.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "QA...

[View in documentation](test_modeling_mbart.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_mbart.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_mbart.py_docs.md)

### `require_sentencepiece`

Occurrences: 4

Context: ...able from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_mbart.py_docs.md)

### `require_tokenizers`

Occurrences: 4

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     s...

[View in documentation](test_modeling_mbart.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_mbart.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...(model.model.decoder.embed_tokens)          model.resize_token_embeddings(new_num_tokens=config.vocab_size)          new_ty...

[View in documentation](test_modeling_mbart.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...ef Says There Is No Military Solution in Syria"], return_tensors="pt"         ).to(torch_device)         translate...

[View in documentation](test_modeling_mbart.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_mbart.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = MBartEncoder.fr...

[View in documentation](test_modeling_mbart.py_docs.md)

### `scale_embedding`

Occurrences: 2

Context: ...ester.prepare_config_and_inputs()          config.scale_embedding = True         model = MBartForConditionalGenerat...

[View in documentation](test_modeling_mbart.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_labels=F...

[View in documentation](test_modeling_mbart.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...       return True          return False      def setUp(self):         self.model_tester = MBartModelTest...

[View in documentation](test_modeling_mbart.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ... checkpoint_name = None      @classmethod     def setUpClass(cls):         cls.tokenizer = AutoTokenizer.from_...

[View in documentation](test_modeling_mbart.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ... = self.tokenizer.batch_decode(translated_tokens, skip_special_tokens=True)         self.assertEqual(self.tgt_text[0], ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `src_text`

Occurrences: 4

Context: ...heckpoint_name = "facebook/mbart-large-en-ro"     src_text = [         " UN Chief Says There Is No Military ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...r the PyTorch MBART model."""  import copy import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_cc25_generate`

Occurrences: 1

Context: ...test is broken, still generates english")     def test_cc25_generate(self):         inputs = self.tokenizer([self.src_...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...igTester(self, config_class=MBartConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_decoder_model_attn_mask_past`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_attn_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_enro_generate_batch`

Occurrences: 1

Context: ...(self.tgt_text[1], decoded[1])      @slow     def test_enro_generate_batch(self):         batch: BatchEncoding = self.tokeni...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_enro_generate_one`

Occurrences: 1

Context: ... 187895, 23, 51712, 2, 250004]      @slow     def test_enro_generate_one(self):         batch: BatchEncoding = self.tokeni...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_ensure_weights_are_shared`

Occurrences: 1

Context: ..._stopping=False, num_return_sequences=3)      def test_ensure_weights_are_shared(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_fill_mask`

Occurrences: 1

Context: ...(self.tgt_text[0], decoded[0])      @slow     def test_fill_mask(self):         inputs = self.tokenizer(["One of t...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...reason="Decoder cannot retain gradients")     def test_flex_attention_with_grads(self):         return ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_generate_fp16`

Occurrences: 1

Context: ...del(**inputs)[0]      @require_torch_fp16     def test_generate_fp16(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...sification does not support inputs_embeds     def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 1

Context: ...pull/31771#issuecomment-2210915245"     )     def test_load_save_without_tied_weights(self):         pass      def test_resize_embeddin...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_mbart_enro_config`

Occurrences: 1

Context: ...         assert self.tgt_text == decoded      def test_mbart_enro_config(self):         mbart_models = ["facebook/mbart-la...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_mbart_fast_forward`

Occurrences: 1

Context: ...s += (name, k)                     raise      def test_mbart_fast_forward(self):         config = MBartConfig(             ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ... else {}     )     is_encoder_decoder = True      test_missing_keys = False      # TODO: Fix the failed tests     def...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_resize_embeddings_persists_embeddings_type`

Occurrences: 1

Context: ...without_tied_weights(self):         pass      def test_resize_embeddings_persists_embeddings_type(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...reason="Decoder cannot retain gradients")     def test_retain_grad_hidden_states_attentions(self):         return      @unittest.skip(reason=...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_mbart.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_mbart.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...MBartConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_mbart.py_docs.md)

### `tgt_text`

Occurrences: 6

Context: ... and misery for millions of people.""",     ]     tgt_text = [         "Şeful ONU declară că nu există o sol...

[View in documentation](test_modeling_mbart.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...ester.prepare_config_and_inputs()          config.tie_word_embeddings = True         model = MBartForConditionalGenerat...

[View in documentation](test_modeling_mbart.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_mbart.py_docs.md)

### `tok_lst`

Occurrences: 2

Context: ...     raise AssertionError(msg)   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=torch.lo...

[View in documentation](test_modeling_mbart.py_docs.md)

### `tokenizer_name`

Occurrences: 2

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_mbart.py_docs.md)

### `torch`

Occurrences: 24

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_mbart.py_docs.md)

### `torch_device`

Occurrences: 23

Context: ...uire_torch,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_mbart.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers import MBartConfig, is_torch_available from trans...

[View in documentation](test_modeling_mbart.py_docs.md)

### `transformers.models.mbart.modeling_mbart`

Occurrences: 1

Context: ...lassification,         MBartModel,     )     from transformers.models.mbart.modeling_mbart import MBartDecoder, MBartEncoder   def prepare_m...

[View in documentation](test_modeling_mbart.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rmers import MBartConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_mbart.py_docs.md)

### `translated_tokens`

Occurrences: 6

Context: ...n_tensors="pt"         ).to(torch_device)         translated_tokens = self.model.generate(**batch)         decoded = ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...ART model."""  import copy import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_mbart.py_docs.md)

### `use_attention_mask`

Occurrences: 4

Context: ...s_training=True,         is_decoder=True,         use_attention_mask=True,         use_cache=False,         use_labels...

[View in documentation](test_modeling_mbart.py_docs.md)

### `use_cache`

Occurrences: 11

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_mbart.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...utoTokenizer.from_pretrained(cls.checkpoint_name, use_fast=False)         return cls      @cached_property  ...

[View in documentation](test_modeling_mbart.py_docs.md)

### `use_labels`

Occurrences: 7

Context: ...  seq_length=7,         is_training=True,         use_labels=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_mbart.py_docs.md)

### `vocab_size`

Occurrences: 23

Context: ..._training=True,         use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_la...

[View in documentation](test_modeling_mbart.py_docs.md)

