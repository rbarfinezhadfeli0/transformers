# Keywords: test_modeling_mvp.py

**File**: `tests/models/mvp/test_modeling_mvp.py`
**Keywords extracted**: 212

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...          msg = prefix + ": " + msg         raise AssertionError(msg)   def _long_tensor(tok_lst):     return torc...

[View in documentation](test_modeling_mvp.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mvp.py_docs.md)

### `DomDramg`

Occurrences: 1

Context: ...AIBox/mvp")         examples = [" Hello world", " DomDramg"]  # need leading spaces for equality         fai...

[View in documentation](test_modeling_mvp.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_mvp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_mvp.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_mvp.py_docs.md)

### `MvpConfig`

Occurrences: 8

Context: ...meout_decorator  # noqa  from transformers import MvpConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_mvp.py_docs.md)

### `MvpDecoder`

Occurrences: 5

Context: ... from transformers.models.mvp.modeling_mvp import MvpDecoder, MvpEncoder, shift_tokens_right   def prepare_mvp...

[View in documentation](test_modeling_mvp.py_docs.md)

### `MvpEncoder`

Occurrences: 2

Context: ...ormers.models.mvp.modeling_mvp import MvpDecoder, MvpEncoder, shift_tokens_right   def prepare_mvp_inputs_dict...

[View in documentation](test_modeling_mvp.py_docs.md)

### `MvpForConditionalGeneration`

Occurrences: 15

Context: ...sformers import (         MvpForCausalLM,         MvpForConditionalGeneration,         MvpForQuestionAnswering,         MvpForS...

[View in documentation](test_modeling_mvp.py_docs.md)

### `MvpForQuestionAnswering`

Occurrences: 5

Context: ...lLM,         MvpForConditionalGeneration,         MvpForQuestionAnswering,         MvpForSequenceClassification,         Mv...

[View in documentation](test_modeling_mvp.py_docs.md)

### `MvpForSequenceClassification`

Occurrences: 6

Context: ...eration,         MvpForQuestionAnswering,         MvpForSequenceClassification,         MvpModel,         MvpTokenizer,     )   ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `MvpHeadTests`

Occurrences: 1

Context: ...abs().max().item() < 1e-3)   @require_torch class MvpHeadTests(unittest.TestCase):     vocab_size = 99      def ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `MvpModel`

Occurrences: 7

Context: ...ng,         MvpForSequenceClassification,         MvpModel,         MvpTokenizer,     )     from transformer...

[View in documentation](test_modeling_mvp.py_docs.md)

### `MvpModelIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class MvpModelIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `MvpModelTest`

Occurrences: 1

Context: ...ut_new, output_new).all())   @require_torch class MvpModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_mvp.py_docs.md)

### `MvpModelTester`

Occurrences: 2

Context: ...er_attention_mask": attention_mask,     }   class MvpModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `MvpStandaloneDecoderModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MvpStandaloneDecoderModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_mvp.py_docs.md)

### `MvpStandaloneDecoderModelTester`

Occurrences: 2

Context: ...assertEqual(EXPECTED_SUMMARY, decoded[0])   class MvpStandaloneDecoderModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `MvpTokenizer`

Occurrences: 3

Context: ...SequenceClassification,         MvpModel,         MvpTokenizer,     )     from transformers.models.mvp.modeling_...

[View in documentation](test_modeling_mvp.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch MVP model."""  import copy import tempfile import...

[View in documentation](test_modeling_mvp.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_mvp.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...e-3)   @require_torch class MvpHeadTests(unittest.TestCase):     vocab_size = 99      def _get_config_and_da...

[View in documentation](test_modeling_mvp.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ntion_mask,     }   class MvpModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_mvp.py_docs.md)

### `_get_config_and_data`

Occurrences: 7

Context: ...(unittest.TestCase):     vocab_size = 99      def _get_config_and_data(self):         input_ids = torch.tensor(         ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `_get_embs`

Occurrences: 3

Context: ...ids, _ = self._get_config_and_data()          def _get_embs(m):             return (m.get_input_embeddings()....

[View in documentation](test_modeling_mvp.py_docs.md)

### `_long_tensor`

Occurrences: 3

Context: ...ze = self._get_config_and_data()         labels = _long_tensor([2] * batch_size).to(torch_device)         config...

[View in documentation](test_modeling_mvp.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (MvpModel, MvpForConditionalGeneratio...

[View in documentation](test_modeling_mvp.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...vice=torch_device         )         torch.testing.assert_close(output[:, :3, :3], expected_slice, rtol=1e-3, ato...

[View in documentation](test_modeling_mvp.py_docs.md)

### `assert_tensors_close`

Occurrences: 2

Context: ...de(ex, return_tensors="pt").squeeze()             assert_tensors_close(desired_result.long(), mvp_toks, prefix=ex)      ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_mvp.py_docs.md)

### `attention_mask`

Occurrences: 39

Context: ...g,     input_ids,     decoder_input_ids=None,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=20,         ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...).eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_mvp.py_docs.md)

### `base_model_out_len`

Occurrences: 1

Context: ...oder_key_length = decoder_seq_length         self.base_model_out_len = 2         self.decoder_attention_idx = 1      d...

[View in documentation](test_modeling_mvp.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ch = model.generate(**dct)          decoded = tok.batch_decode(hypotheses_batch, skip_special_tokens=True)      ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ... the radio.\nUse the Internet."         dct = tok.batch_encode_plus(             [PGE_ARTICLE],             return_te...

[View in documentation](test_modeling_mvp.py_docs.md)

### `batch_size`

Occurrences: 30

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_mvp.py_docs.md)

### `bos_token_id`

Occurrences: 12

Context: ...  eos_token_id=2,         pad_token_id=1,         bos_token_id=0,     ):         self.parent = parent         se...

[View in documentation](test_modeling_mvp.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...rt tempfile import unittest from functools import cached_property  import timeout_decorator  # noqa  from transform...

[View in documentation](test_modeling_mvp.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = MvpMo...

[View in documentation](test_modeling_mvp.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...coder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_mvp.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ....model_tester = MvpModelTester(self)         self.config_tester = ConfigTester(self, config_class=MvpConfig)     ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_mvp.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 2

Context: ...e, output_from_no_past_slice, atol=1e-3)      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_mvp.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ...n_mask,             lm_labels,         )      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_mvp.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...uts()         return config, inputs_dict      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = MvpMo...

[View in documentation](test_modeling_mvp.py_docs.md)

### `d_model`

Occurrences: 12

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_mvp.py_docs.md)

### `decoder_attention_heads`

Occurrences: 10

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_mvp.py_docs.md)

### `decoder_attention_idx`

Occurrences: 1

Context: ...         self.base_model_out_len = 2         self.decoder_attention_idx = 1      def prepare_config_and_inputs(self):    ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...oder_input_ids=None,     attention_mask=None,     decoder_attention_mask=None, ):     if attention_mask is None:         a...

[View in documentation](test_modeling_mvp.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 9

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_mvp.py_docs.md)

### `decoder_input_ids`

Occurrences: 13

Context: ...e_mvp_inputs_dict(     config,     input_ids,     decoder_input_ids=None,     attention_mask=None,     decoder_attent...

[View in documentation](test_modeling_mvp.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_mvp.py_docs.md)

### `decoder_key_length`

Occurrences: 1

Context: ...r_decoder          self.scope = None         self.decoder_key_length = decoder_seq_length         self.base_model_out_...

[View in documentation](test_modeling_mvp.py_docs.md)

### `decoder_layers`

Occurrences: 11

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_mvp.py_docs.md)

### `decoder_seq_length`

Occurrences: 10

Context: ...       batch_size=13,         d_model=16,         decoder_seq_length=7,         is_training=True,         is_decoder=T...

[View in documentation](test_modeling_mvp.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...use_cache=False,         use_labels=True,         decoder_start_token_id=2,         decoder_ffn_dim=32,         decoder_la...

[View in documentation](test_modeling_mvp.py_docs.md)

### `default_tokenizer`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_tokenizer(self):         return MvpTokenizer.from_pretraine...

[View in documentation](test_modeling_mvp.py_docs.md)

### `desired_result`

Occurrences: 2

Context: ...9, 495, 4040, 571, 2]),         ]         for ex, desired_result in zip(examples, fairseq_results):             mv...

[View in documentation](test_modeling_mvp.py_docs.md)

### `do_sample`

Occurrences: 3

Context: ...erate(             input_ids.clone(),             do_sample=True,             num_return_sequences=1,        ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `dummy_inputs`

Occurrences: 1

Context: ...ig).eval().to(torch_device)         model(**model.dummy_inputs)      def test_resize_tokens_embeddings_more(self...

[View in documentation](test_modeling_mvp.py_docs.md)

### `early_stopping`

Occurrences: 2

Context: ...      model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_dumm...

[View in documentation](test_modeling_mvp.py_docs.md)

### `encoder_attention_heads`

Occurrences: 9

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_mvp.py_docs.md)

### `encoder_attention_mask`

Occurrences: 3

Context: ...den_states=encoder_last_hidden_state,             encoder_attention_mask=inputs_dict["attention_mask"],         )[0]      ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_mvp.py_docs.md)

### `encoder_hidden_states`

Occurrences: 3

Context: ...nputs_dict["decoder_attention_mask"],             encoder_hidden_states=encoder_last_hidden_state,             encoder_at...

[View in documentation](test_modeling_mvp.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_mvp.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 4

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_mvp.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_mvp.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...nput_ids.shape)         self.assertEqual(outputs["end_logits"].shape, input_ids.shape)         self.assertIsIn...

[View in documentation](test_modeling_mvp.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )          self.assertEq...

[View in documentation](test_modeling_mvp.py_docs.md)

### `eos_token_id`

Occurrences: 13

Context: ...=0.1,         max_position_embeddings=20,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](test_modeling_mvp.py_docs.md)

### `expected_shape`

Occurrences: 8

Context: ...coder_input_ids=input_ids, labels=labels)         expected_shape = torch.Size((batch_size, config.num_labels))    ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...assertEqual(output.shape, expected_shape)         expected_slice = torch.tensor(             [[0.3461, 0.3624, 0.2...

[View in documentation](test_modeling_mvp.py_docs.md)

### `fairseq_results`

Occurrences: 2

Context: ...amg"]  # need leading spaces for equality         fairseq_results = [             torch.tensor([0, 20920, 232, 2]),...

[View in documentation](test_modeling_mvp.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if (     ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_mvp.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...ined(tmpdirname)             encoder = MvpEncoder.from_pretrained(tmpdirname).to(torch_device)          encoder_las...

[View in documentation](test_modeling_mvp.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import copy import tempfile import unittest from functools import cached_property  import timeout_decorator ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...  lm_model.eval()          max_length = 5         generated_ids = lm_model.generate(             input_ids.clone(...

[View in documentation](test_modeling_mvp.py_docs.md)

### `get_config`

Occurrences: 3

Context: ..._length], self.vocab_size)          config = self.get_config()         inputs_dict = prepare_mvp_inputs_dict(c...

[View in documentation](test_modeling_mvp.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...ts_dict):         model = MvpModel(config=config).get_decoder().to(torch_device).eval()         input_ids = inp...

[View in documentation](test_modeling_mvp.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_mvp.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...          def _get_embs(m):             return (m.get_input_embeddings().weight.data.clone(), m.get_output_embeddings()....

[View in documentation](test_modeling_mvp.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ... (m.get_input_embeddings().weight.data.clone(), m.get_output_embeddings().weight.data.clone())          model = MvpForCon...

[View in documentation](test_modeling_mvp.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...ad_token_id=self.pad_token_id,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_mvp.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ... use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_mvp.py_docs.md)

### `hypotheses_batch`

Occurrences: 2

Context: ...tensors="pt",         ).to(torch_device)          hypotheses_batch = model.generate(**dct)          decoded = tok.ba...

[View in documentation](test_modeling_mvp.py_docs.md)

### `ids_tensor`

Occurrences: 19

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_mvp.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_mvp.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...    def test_generate_fp16(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `input_ids`

Occurrences: 79

Context: ...ht   def prepare_mvp_inputs_dict(     config,     input_ids,     decoder_input_ids=None,     attention_mask=N...

[View in documentation](test_modeling_mvp.py_docs.md)

### `input_new`

Occurrences: 3

Context: ...l.resize_token_embeddings(new_vocab_size)         input_new, output_new = _get_embs(model)         self.asser...

[View in documentation](test_modeling_mvp.py_docs.md)

### `inputs_dict`

Occurrences: 19

Context: ...size)          config = self.get_config()         inputs_dict = prepare_mvp_inputs_dict(config, input_ids, deco...

[View in documentation](test_modeling_mvp.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...  # MvpForSequenceClassification does not support inputs_embeds     def test_inputs_embeds(self):         config,...

[View in documentation](test_modeling_mvp.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_mvp.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...r_seq_length=7,         is_training=True,         is_decoder=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_mvp.py_docs.md)

### `is_encoder_decoder`

Occurrences: 9

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True      test_missing_keys = False      # TODO...

[View in documentation](test_modeling_mvp.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...= False      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...ator  # noqa  from transformers import MvpConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `is_training`

Occurrences: 7

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_labels=False,         vocab_siz...

[View in documentation](test_modeling_mvp.py_docs.md)

### `last_hidden_state`

Occurrences: 10

Context: ...t_input_ids, attention_mask=next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, a...

[View in documentation](test_modeling_mvp.py_docs.md)

### `lm_labels`

Occurrences: 10

Context: ... batch_size = self._get_config_and_data()         lm_labels = ids_tensor([batch_size, input_ids.shape[1]], se...

[View in documentation](test_modeling_mvp.py_docs.md)

### `lm_model`

Occurrences: 8

Context: ...pe[1]], self.vocab_size).to(torch_device)         lm_model = MvpForConditionalGeneration(config)         lm_...

[View in documentation](test_modeling_mvp.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...to(torch_device)         lm_model.eval()          max_length = 5         generated_ids = lm_model.generate(   ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `max_position_embeddings`

Occurrences: 14

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=20,         eos_token_id=2,         pad_token_id=...

[View in documentation](test_modeling_mvp.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_l...

[View in documentation](test_modeling_mvp.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_mvp.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_mvp.py_docs.md)

### `model_tester`

Occurrences: 13

Context: ...  return False      def setUp(self):         self.model_tester = MvpModelTester(self)         self.config_tester...

[View in documentation](test_modeling_mvp.py_docs.md)

### `modeling_mvp`

Occurrences: 1

Context: ...Tokenizer,     )     from transformers.models.mvp.modeling_mvp import MvpDecoder, MvpEncoder, shift_tokens_right...

[View in documentation](test_modeling_mvp.py_docs.md)

### `mvp_toks`

Occurrences: 2

Context: ...lt in zip(examples, fairseq_results):             mvp_toks = tokenizer.encode(ex, return_tensors="pt").squee...

[View in documentation](test_modeling_mvp.py_docs.md)

### `n_pad_after`

Occurrences: 2

Context: ...ad_before = input_ids.eq(1).float().sum()         n_pad_after = shifted.eq(1).float().sum()         self.assert...

[View in documentation](test_modeling_mvp.py_docs.md)

### `n_pad_before`

Occurrences: 2

Context: ...ted = shift_tokens_right(input_ids, 1, 2)         n_pad_before = input_ids.eq(1).float().sum()         n_pad_aft...

[View in documentation](test_modeling_mvp.py_docs.md)

### `new_vocab_size`

Occurrences: 4

Context: ...assertTrue(torch.eq(input, output).all())         new_vocab_size = 45         model.resize_token_embeddings(new_vo...

[View in documentation](test_modeling_mvp.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_mvp.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `next_input_ids`

Occurrences: 11

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_mvp.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_mvp.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      @requi...

[View in documentation](test_modeling_mvp.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 1

Context: ...sequences=1,             num_beams=2,             no_repeat_ngram_size=3,             max_length=max_length,         )  ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_mvp.py_docs.md)

### `num_beams`

Occurrences: 3

Context: ...,             num_return_sequences=1,             num_beams=2,             no_repeat_ngram_size=3,           ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...   vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_mvp.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...[2] * batch_size).to(torch_device)         config.num_labels = 3         model = MvpForSequenceClassification(...

[View in documentation](test_modeling_mvp.py_docs.md)

### `num_return_sequences`

Occurrences: 3

Context: ....clone(),             do_sample=True,             num_return_sequences=1,             num_beams=2,             no_repeat...

[View in documentation](test_modeling_mvp.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_mvp.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_mvp.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_mvp.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_mvp.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_mvp.py_docs.md)

### `output_new`

Occurrences: 3

Context: ...ken_embeddings(new_vocab_size)         input_new, output_new = _get_embs(model)         self.assertEqual(input...

[View in documentation](test_modeling_mvp.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_mvp.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_mvp.py_docs.md)

### `pad_token_id`

Occurrences: 15

Context: ...one:         attention_mask = input_ids.ne(config.pad_token_id)     if decoder_attention_mask is None:         d...

[View in documentation](test_modeling_mvp.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_mvp.py_docs.md)

### `pct_different`

Occurrences: 2

Context: ...    raise Exception     except Exception:         pct_different = (torch.gt((a - b).abs(), atol)).float().mean()....

[View in documentation](test_modeling_mvp.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": M...

[View in documentation](test_modeling_mvp.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_mvp.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ...        self.bos_token_id = bos_token_id      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_mvp.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...g.vocab_size = 300         return config      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_mvp.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 1

Context: ...n_mask,             lm_labels,         )      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `prepare_mvp_inputs_dict`

Occurrences: 2

Context: ... MvpDecoder, MvpEncoder, shift_tokens_right   def prepare_mvp_inputs_dict(     config,     input_ids,     decoder_input_ids...

[View in documentation](test_modeling_mvp.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if (             pipeline_test_ca...

[View in documentation](test_modeling_mvp.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_mvp.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_mvp.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_mvp.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     s...

[View in documentation](test_modeling_mvp.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_mvp.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ....all())         new_vocab_size = 45         model.resize_token_embeddings(new_vocab_size)         input_new, output_new = _...

[View in documentation](test_modeling_mvp.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...lts):             mvp_toks = tokenizer.encode(ex, return_tensors="pt").squeeze()             assert_tensors_close(...

[View in documentation](test_modeling_mvp.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_mvp.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = MvpEncoder.from...

[View in documentation](test_modeling_mvp.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_labels=F...

[View in documentation](test_modeling_mvp.py_docs.md)

### `sequence_labels`

Occurrences: 3

Context: ... batch_size = self._get_config_and_data()         sequence_labels = ids_tensor([batch_size], 2).to(torch_device)   ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...       return True          return False      def setUp(self):         self.model_tester = MvpModelTester...

[View in documentation](test_modeling_mvp.py_docs.md)

### `shift_tokens_right`

Occurrences: 2

Context: ...s.mvp.modeling_mvp import MvpDecoder, MvpEncoder, shift_tokens_right   def prepare_mvp_inputs_dict(     config,     in...

[View in documentation](test_modeling_mvp.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...     decoded = tok.batch_decode(hypotheses_batch, skip_special_tokens=True)         self.assertEqual(EXPECTED_SUMMARY, ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...els,         )          self.assertEqual(outputs["start_logits"].shape, input_ids.shape)         self.assertEqua...

[View in documentation](test_modeling_mvp.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...del(             input_ids=input_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_mvp.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...for the PyTorch MVP model."""  import copy import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...nfigTester(self, config_class=MvpConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_decoder_model_attn_mask_past`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_attn_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_dummy_inputs`

Occurrences: 1

Context: ..._stopping=False, num_return_sequences=3)      def test_dummy_inputs(self):         config, *_ = self._get_config_and_...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_generate_beam_search`

Occurrences: 1

Context: ...outputs["logits"].shape, expected_shape)      def test_generate_beam_search(self):         input_ids = torch.tensor([[71, 82,...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_generate_fp16`

Occurrences: 2

Context: ...toks, prefix=ex)      @require_torch_fp16     def test_generate_fp16(self):         config, input_ids, batch_size = se...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...rom_pretrained("RUCAIBox/mvp")      @slow     def test_inference_no_head(self):         model = MvpModel.from_pretrained("...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...sification does not support inputs_embeds     def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_lm_forward`

Occurrences: 1

Context: ...float)      @timeout_decorator.timeout(1)     def test_lm_forward(self):         config, input_ids, batch_size = se...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_lm_uneven_forward`

Occurrences: 1

Context: ...sInstance(outputs["loss"].item(), float)      def test_lm_uneven_forward(self):         config = MvpConfig(             vo...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ... else {}     )     is_encoder_decoder = True      test_missing_keys = False      # TODO: Fix the failed tests     def...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_question_answering_forward`

Occurrences: 1

Context: ...sInstance(outputs["loss"].item(), float)      def test_question_answering_forward(self):         config, input_ids, batch_size = se...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_resize_tokens_embeddings_more`

Occurrences: 1

Context: ...ice)         model(**model.dummy_inputs)      def test_resize_tokens_embeddings_more(self):         config, input_ids, _ = self._get_c...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...p(reason="Decoder cannot keep gradients")     def test_retain_grad_hidden_states_attentions(self):         return ...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_sequence_classification_forward`

Occurrences: 1

Context: ...    return config, input_ids, batch_size      def test_sequence_classification_forward(self):         config, input_ids, batch_size = se...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_shift_tokens_right`

Occurrences: 1

Context: ...shape, (input_ids.shape[0], max_length))      def test_shift_tokens_right(self):         input_ids = torch.tensor([[71, 82,...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_summarization_inference`

Occurrences: 1

Context: ...d_slice, rtol=1e-3, atol=1e-3)      @slow     def test_summarization_inference(self):         model = MvpForConditionalGeneratio...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_tokenization`

Occurrences: 1

Context: ...ch.eq(shifted[:, 0], 2).all())      @slow     def test_tokenization(self):         tokenizer = MvpTokenizer.from_pret...

[View in documentation](test_modeling_mvp.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_mvp.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t MvpConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_mvp.py_docs.md)

### `timeout_decorator`

Occurrences: 2

Context: ...est from functools import cached_property  import timeout_decorator  # noqa  from transformers import MvpConfig, is_t...

[View in documentation](test_modeling_mvp.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_mvp.py_docs.md)

### `tok_lst`

Occurrences: 2

Context: ...     raise AssertionError(msg)   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=torch.lo...

[View in documentation](test_modeling_mvp.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_mvp.py_docs.md)

### `torch`

Occurrences: 38

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MvpForCau...

[View in documentation](test_modeling_mvp.py_docs.md)

### `torch_device`

Occurrences: 33

Context: ...uire_torch,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_mvp.py_docs.md)

### `transformers`

Occurrences: 4

Context: ..._property  import timeout_decorator  # noqa  from transformers import MvpConfig, is_torch_available from transfo...

[View in documentation](test_modeling_mvp.py_docs.md)

### `transformers.models.mvp.modeling_mvp`

Occurrences: 1

Context: ...   MvpModel,         MvpTokenizer,     )     from transformers.models.mvp.modeling_mvp import MvpDecoder, MvpEncoder, shift_tokens_right...

[View in documentation](test_modeling_mvp.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...formers import MvpConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_mvp.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...MVP model."""  import copy import tempfile import unittest from functools import cached_property  import tim...

[View in documentation](test_modeling_mvp.py_docs.md)

### `use_attention_mask`

Occurrences: 4

Context: ...s_training=True,         is_decoder=True,         use_attention_mask=True,         use_cache=False,         use_labels...

[View in documentation](test_modeling_mvp.py_docs.md)

### `use_cache`

Occurrences: 11

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_mvp.py_docs.md)

### `use_labels`

Occurrences: 7

Context: ...  seq_length=7,         is_training=True,         use_labels=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_mvp.py_docs.md)

### `vocab_size`

Occurrences: 32

Context: ..._training=True,         use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_la...

[View in documentation](test_modeling_mvp.py_docs.md)

