# Keywords: test_modeling_bigbird_pegasus.py

**File**: `tests/models/bigbird_pegasus/test_modeling_bigbird_pegasus.py`
**Keywords extracted**: 215

---

## Keyword Index

### `BigBird`

Occurrences: 1

Context: ...  self.skipTest(                 "Cannot pass for BigBird-block-sparse attention since input_ids must be mu...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasus`

Occurrences: 1

Context: ...der the License. """Testing suite for the PyTorch BigBirdPegasus model."""  import copy import tempfile import uni...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusConfig`

Occurrences: 5

Context: ...empfile import unittest  from transformers import BigBirdPegasusConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusDecoder`

Occurrences: 5

Context: ...pegasus.modeling_bigbird_pegasus import (         BigBirdPegasusDecoder,         BigBirdPegasusEncoder,     )  MODEL_ID =...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusEncoder`

Occurrences: 2

Context: ...s import (         BigBirdPegasusDecoder,         BigBirdPegasusEncoder,     )  MODEL_ID = "google/bigbird-pegasus-large-...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusForConditionalGeneration`

Occurrences: 14

Context: ...port (         BigBirdPegasusForCausalLM,         BigBirdPegasusForConditionalGeneration,         BigBirdPegasusForQuestionAnswering,     ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusForQuestionAnswering`

Occurrences: 4

Context: ...  BigBirdPegasusForConditionalGeneration,         BigBirdPegasusForQuestionAnswering,         BigBirdPegasusForSequenceClassification,...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusForSequenceClassification`

Occurrences: 5

Context: ...      BigBirdPegasusForQuestionAnswering,         BigBirdPegasusForSequenceClassification,         BigBirdPegasusModel,         PegasusToke...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusModel`

Occurrences: 7

Context: ... BigBirdPegasusForSequenceClassification,         BigBirdPegasusModel,         PegasusTokenizer,     )     from transfo...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusModelIntegrationTests`

Occurrences: 1

Context: ...ire_sentencepiece @require_tokenizers @slow class BigBirdPegasusModelIntegrationTests(unittest.TestCase):     def _get_dummy_input_ids(...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusModelTest`

Occurrences: 1

Context: ...length, self.hidden_size))   @require_torch class BigBirdPegasusModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusModelTester`

Occurrences: 2

Context: ...or k in input_dict}     return input_dict   class BigBirdPegasusModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusStandaloneDecoderModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BigBirdPegasusStandaloneDecoderModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `BigBirdPegasusStandaloneDecoderModelTester`

Occurrences: 2

Context: ...rated == [EXPECTED_LEP, EXPECTED_MAGNET])   class BigBirdPegasusStandaloneDecoderModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `PegasusTokenizer`

Occurrences: 2

Context: ...ssification,         BigBirdPegasusModel,         PegasusTokenizer,     )     from transformers.models.bigbird_pegas...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch BigBirdPegasus model."""  import copy import temp...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...t_dict   class BigBirdPegasusModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `_check_batched_forward`

Occurrences: 3

Context: ...batched_forward_original_full(self):         self._check_batched_forward(attn_type="original_full")      @slow     def tes...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `_get_dummy_input_ids`

Occurrences: 3

Context: ...ModelIntegrationTests(unittest.TestCase):     def _get_dummy_input_ids(self):         # fmt: off         ids = torch.ten...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `_get_dummy_target_ids`

Occurrences: 3

Context: ...  )         # fmt: on         return ids      def _get_dummy_target_ids(self):         # fmt: off         ids = torch.ten...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             BigBirdPegasusModel,   ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ... labels=labels[:1]).logits          torch.testing.assert_close(logits_batched[0, -3:], logits_single_first[0, -3...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `attention_mask`

Occurrences: 35

Context: ...config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...u_fast",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=260,        ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `attention_type`

Occurrences: 18

Context: ...  pad_token_id=0,         bos_token_id=2,         attention_type="block_sparse",         use_bias=False,         b...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `attn_mask`

Occurrences: 7

Context: ...).eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `attn_type`

Occurrences: 4

Context: ...l_full(self):         self._check_batched_forward(attn_type="original_full")      @slow     def test_batched_...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `base_model_out_len`

Occurrences: 1

Context: ...oder_key_length = decoder_seq_length         self.base_model_out_len = 2         self.decoder_attention_idx = 1       ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ibbons."         )          generated = tokenizer.batch_decode(             hypotheses_batch.tolist(), clean_up_...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...f __init__(         self,         parent,         batch_size=7,         seq_length=256,         is_training=Tr...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `bigbird_pegasus`

Occurrences: 1

Context: ...asusTokenizer,     )     from transformers.models.bigbird_pegasus.modeling_bigbird_pegasus import (         BigBird...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `block_size`

Occurrences: 14

Context: ...e="block_sparse",         use_bias=False,         block_size=16,         num_random_blocks=3,         scale_em...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `block_sparse`

Occurrences: 7

Context: ...,         bos_token_id=2,         attention_type="block_sparse",         use_bias=False,         block_size=16, ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `bos_token_id`

Occurrences: 10

Context: ...  eos_token_id=1,         pad_token_id=0,         bos_token_id=2,         attention_type="block_sparse",        ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-2))      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = BigBi...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `chunk_length`

Occurrences: 8

Context: ...g).to(torch_device)         model.eval()          chunk_length = 32          sample_with_padding = [3, 8, 11] * ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(             hypotheses_batch.tolist(), clean_up_tokenization_spaces=True, skip_special_tokens=True         )         ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `config_and_inputs`

Occurrences: 13

Context: ...coder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...er = BigBirdPegasusModelTester(self)         self.config_tester = ConfigTester(self, config_class=BigBirdPegasusC...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 2

Context: ...e, output_from_no_past_slice, atol=1e-3)      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ...n_mask,             lm_labels,         )      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...uts()         return config, inputs_dict      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = BigBi...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...hidden_state).abs().max().item() < 1e-3)      def create_and_check_model(self, config, inputs_dict):         model = BigBi...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `d_model`

Occurrences: 7

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `decoder_attention_heads`

Occurrences: 7

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `decoder_attention_idx`

Occurrences: 1

Context: ...         self.base_model_out_len = 2         self.decoder_attention_idx = 1          self.attention_type = attention_type...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `decoder_attention_mask`

Occurrences: 6

Context: ...  decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if attention_mask is None:         a...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 6

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `decoder_input_ids`

Occurrences: 21

Context: ...gasus_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_m...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `decoder_key_length`

Occurrences: 1

Context: ...r_decoder          self.scope = None         self.decoder_key_length = decoder_seq_length         self.base_model_out_...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `decoder_layers`

Occurrences: 8

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `decoder_seq_length`

Occurrences: 8

Context: ...        batch_size=7,         d_model=32,         decoder_seq_length=7,         is_training=True,         is_decoder=T...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...use_cache=False,         use_labels=True,         decoder_start_token_id=2,         decoder_ffn_dim=32,         decoder_la...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `different`

Occurrences: 16

Context: ... due to the cancelation of the contributions from different @xmath119 in fig.[fig3 ] ( a ) and also due to th...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...*input_dict)         model.generate(**input_dict, do_sample=True, early_stopping=False, num_return_sequences=...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `each`

Occurrences: 2

Context: ...tive motion of electrons are truly separated from each other . the couplings between the two emerge only...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...     model.generate(**input_dict, do_sample=True, early_stopping=False, num_return_sequences=3)      @slow     def...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `encoder_attention_heads`

Occurrences: 6

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...den_states=encoder_last_hidden_state,             encoder_attention_mask=inputs_dict["attention_mask"],         )[0]      ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...nputs_dict["decoder_attention_mask"],             encoder_hidden_states=encoder_last_hidden_state,             encoder_at...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 4

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `eos_token_id`

Occurrences: 11

Context: ...0.1,         max_position_embeddings=260,         eos_token_id=1,         pad_token_id=0,         bos_token_id=2...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `expected_prediction_logits_slice`

Occurrences: 4

Context: ....Size((1, 16, 96103)))         # fmt: off         expected_prediction_logits_slice = torch.tensor(             [[1.5118, 5.5227, 4.8...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `fig.`

Occurrences: 4

Context: ...math164 . in our analysis , we use the results of fig.8 in the second paper of @xcite to excluded the un...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...name)             encoder = BigBirdPegasusEncoder.from_pretrained(tmpdirname).to(torch_device)          encoder_las...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `gelu_fast`

Occurrences: 1

Context: ...        intermediate_size=31,         hidden_act="gelu_fast",         hidden_dropout_prob=0.1,         attent...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.vocab_size)          config = self.get_config()         inputs_dict = prepare_bigbird_pegasus_i...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...       model = BigBirdPegasusModel(config=config).get_decoder().to(torch_device).eval()         input_ids = inp...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ecoder_input_ids", None)              wte = model.get_input_embeddings()             if not self.is_encoder_decoder:    ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...on_heads=4,         intermediate_size=31,         hidden_act="gelu_fast",         hidden_dropout_prob=0.1,    ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ..._size=31,         hidden_act="gelu_fast",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ... use_labels=False,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `higgs`

Occurrences: 77

Context: ...s the fc processes , the @xmath1-decay into light higgs boson(s ) is another type of rare process that wa...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `hypotheses_batch`

Occurrences: 2

Context: ...uts[k].to(torch_device) for k in inputs}          hypotheses_batch = model.generate(**inputs)          EXPECTED_LEP ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `ids_tensor`

Occurrences: 16

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `input_dict`

Occurrences: 13

Context: ... = decoder_input_ids.ne(config.pad_token_id)      input_dict = {         "input_ids": input_ids,         "deco...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `input_ids`

Occurrences: 63

Context: ...pare_bigbird_pegasus_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None, ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `inputs_dict`

Occurrences: 22

Context: ...size)          config = self.get_config()         inputs_dict = prepare_bigbird_pegasus_inputs_dict(config, inp...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...PegasusForSequenceClassification does not support inputs_embeds     def test_inputs_embeds(self):         config,...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=31,         hidden_act="gelu_fast",         hidde...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...r_seq_length=7,         is_training=True,         is_decoder=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `is_encoder_decoder`

Occurrences: 9

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True     test_missing_keys = False      # TODO:...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...= False      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...t  from transformers import BigBirdPegasusConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `is_training`

Occurrences: 7

Context: ...    batch_size=7,         seq_length=256,         is_training=True,         use_labels=False,         vocab_siz...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `last_hidden_state`

Occurrences: 10

Context: ...t_input_ids, attention_mask=next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, a...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `lm_labels`

Occurrences: 6

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ion(config).eval().to(torch_device)         model.load_state_dict(state_dict)         outputs2 = model(**input_dict...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `logits_batched`

Occurrences: 3

Context: ...     )          with torch.no_grad():             logits_batched = model(input_ids=input_ids, attention_mask=atten...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `logits_single_first`

Occurrences: 2

Context: ...logits          with torch.no_grad():             logits_single_first = model(input_ids=input_ids[:1, :-chunk_length], ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `logits_single_second`

Occurrences: 2

Context: ...rance)          with torch.no_grad():             logits_single_second = model(input_ids=input_ids[1:], labels=labels[1:...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `lower`

Occurrences: 10

Context: ... studies . so far there is no model - independent lower bound on the lightest higgs boson mass . in the s...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `many`

Occurrences: 8

Context: ...tting returned) can't have gradients (& just 0 at many locations)             self.skipTest(reason="Cann...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...       [ARTICLE_LEP, ARTICLE_MAGNET],             max_length=1024,             padding="max_length",          ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `max_position_embeddings`

Occurrences: 11

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=260,         eos_token_id=1,         pad_token_id...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `microscopic`

Occurrences: 2

Context: ...ving linear spectrum.@xcite ignoring the concrete microscopic mechanism , they attributed this unusual mr to th...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_l...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `model_tester`

Occurrences: 21

Context: ...  return False      def setUp(self):         self.model_tester = BigBirdPegasusModelTester(self)         self.co...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `modeling_bigbird_pegasus`

Occurrences: 1

Context: ...   )     from transformers.models.bigbird_pegasus.modeling_bigbird_pegasus import (         BigBirdPegasusDecoder,         B...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...pe=torch.long)         attention_mask = input_ids.new_ones(input_ids.shape)         decoder_input_ids = torc...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `next_input_ids`

Occurrences: 11

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      @requi...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=31,         hidden_a...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `num_random_blocks`

Occurrences: 11

Context: ...   use_bias=False,         block_size=16,         num_random_blocks=3,         scale_embedding=True,     ):         s...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...input_dict, do_sample=True, early_stopping=False, num_return_sequences=3)      @slow     def test_batched_forward_origin...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `optical`

Occurrences: 4

Context: ...nd the dominant inelastic contribution comes from optical phonons . for this polar material , the scatterin...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `original_full`

Occurrences: 5

Context: ...prepare_config_and_inputs()         for type in ["original_full", "block_sparse"]:             config_and_inputs[...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `pad_token_id`

Occurrences: 12

Context: ...one:         attention_mask = input_ids.ne(config.pad_token_id)     if decoder_attention_mask is None:         d...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `perturbativity`

Occurrences: 2

Context: ...om lower bound on chargnio mass ) and @xmath111 ( perturbativity bound ) . like the other supersymmetric models , ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `phonon`

Occurrences: 14

Context: ...ace . the hamiltonian of this many - electron and phonon system consists of an electron part @xmath15 , a ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": B...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `prediction_logits`

Occurrences: 6

Context: ...uts = model(input_ids, labels=target_ids)         prediction_logits = outputs.logits          self.assertEqual(predic...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `prepare_bigbird_pegasus_inputs_dict`

Occurrences: 2

Context: ..._ID = "google/bigbird-pegasus-large-pubmed"   def prepare_bigbird_pegasus_inputs_dict(     config,     input_ids,     decoder_input_ids...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 13

Context: ...  self.scale_embedding = scale_embedding      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...mbedding=self.scale_embedding,         )      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "QA...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `quark`

Occurrences: 6

Context: ...n flavor violation decays @xcite and @xmath20 for quark flavor violation decays @xcite . besides the fc p...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     s...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...length",             truncation=True,             return_tensors="pt",         )         inputs = {k: inputs[k].to...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `sample_with_padding`

Occurrences: 2

Context: ... model.eval()          chunk_length = 32          sample_with_padding = [3, 8, 11] * chunk_length + [0] * chunk_length ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `sample_without_padding`

Occurrences: 2

Context: ..., 11] * chunk_length + [0] * chunk_length         sample_without_padding = [4, 7, 9, 13] * chunk_length         target_ids...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = BigBirdPegasusE...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `scale_embedding`

Occurrences: 5

Context: ...ock_size=16,         num_random_blocks=3,         scale_embedding=True,     ):         self.parent = parent        ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...lf,         parent,         batch_size=7,         seq_length=256,         is_training=True,         use_labels...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...       return True          return False      def setUp(self):         self.model_tester = BigBirdPegasus...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `sigma_j`

Occurrences: 1

Context: ...}2\,{\rm i}\,\varepsi lon_{\beta_1\beta_2\beta_3}\sigma_j^{\beta_3}$ ] with @xmath53 . therefore , for a ma...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...atch.tolist(), clean_up_tokenization_spaces=True, skip_special_tokens=True         )          self.assertTrue(generated...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `squarks`

Occurrences: 7

Context: ...comparison , the interactions of @xmath0 with the squarks are given by@xcite @xmath85 i.e. the interaction ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...eneration(config).eval().to(torch_device)         state_dict = model.state_dict()         outputs1 = model(**i...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `target_ids`

Occurrences: 4

Context: ...  input_ids = self._get_dummy_input_ids()         target_ids = self._get_dummy_target_ids()          outputs =...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `target_ids_with_padding`

Occurrences: 2

Context: ...  target_ids_without_padding = [2, 3] * 8         target_ids_with_padding = [7, 8] * 6 + 4 * [-100]          attention_mask...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `target_ids_without_padding`

Occurrences: 2

Context: ...ut_padding = [4, 7, 9, 13] * chunk_length         target_ids_without_padding = [2, 3] * 8         target_ids_with_padding = [7...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...orch BigBirdPegasus model."""  import copy import tempfile import unittest  from transformers import BigBird...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_auto_padding`

Occurrences: 1

Context: ...[0, :3], rtol=tolerance, atol=tolerance)      def test_auto_padding(self):         ids = [[7, 6, 9] * 65]         con...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_batched_forward_block_sparse`

Occurrences: 1

Context: ...ard(attn_type="original_full")      @slow     def test_batched_forward_block_sparse(self):         self._check_batched_forward(attn_t...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_batched_forward_original_full`

Occurrences: 1

Context: ...False, num_return_sequences=3)      @slow     def test_batched_forward_original_full(self):         self._check_batched_forward(attn_t...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...self, config_class=BigBirdPegasusConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_decoder_model_attn_mask_past`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_attn_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_for_change_to_full_attn`

Occurrences: 1

Context: ...(output1, output2, rtol=1e-5, atol=1e-5)      def test_for_change_to_full_attn(self):         self.model_tester.seq_length = 9  ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_generate_fp16`

Occurrences: 1

Context: ...del(**inputs)[0]      @require_torch_fp16     def test_generate_fp16(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_generate_without_input_ids(self):         if self.model_tester.attention_typ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_inference_block_sparse`

Occurrences: 1

Context: ...  )         # fmt: on         return ids      def test_inference_block_sparse(self):         model = BigBirdPegasusForCondition...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_inference_full_attn`

Occurrences: 1

Context: ...ts_slice, rtol=1e-4, atol=1e-4         )      def test_inference_full_attn(self):         model = BigBirdPegasusForCondition...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...sification does not support inputs_embeds     def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 1

Context: ...pull/31771#issuecomment-2210915245"     )     def test_load_save_without_tied_weights(self):         pass   @require_torch @require_sen...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...  else {}     )     is_encoder_decoder = True     test_missing_keys = False      # TODO: Fix the failed tests     def...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_model_various_attn_type`

Occurrences: 1

Context: ...der_model_standalone(*config_and_inputs)      def test_model_various_attn_type(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 3

Context: ...uper().test_generate_without_input_ids()      def test_retain_grad_hidden_states_attentions(self):         if self.model_tester.attention_typ...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_seq_to_seq_generation`

Occurrences: 1

Context: ...ts_slice, rtol=1e-4, atol=1e-4         )      def test_seq_to_seq_generation(self):         MODEL_ID = "google/bigbird-pegasus...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...gasusConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `that`

Occurrences: 90

Context: ...shape[1] == next_tokens.shape[1])          # test that outputs are equal for slice         self.parent.a...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `tokenizer_name`

Occurrences: 2

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `torch`

Occurrences: 45

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         BigBirdPe...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `torch_device`

Occurrences: 32

Context: ...uire_torch,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...import copy import tempfile import unittest  from transformers import BigBirdPegasusConfig, is_torch_available f...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `transformers.models.bigbird_pegasus.modeling_bigbird_pegasus`

Occurrences: 1

Context: ...usModel,         PegasusTokenizer,     )     from transformers.models.bigbird_pegasus.modeling_bigbird_pegasus import (         BigBirdPegasusDecoder,         B...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ort BigBirdPegasusConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...sus model."""  import copy import tempfile import unittest  from transformers import BigBirdPegasusConfig, i...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `use_attention_mask`

Occurrences: 4

Context: ...s_training=True,         is_decoder=True,         use_attention_mask=True,         use_cache=False,         use_labels...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `use_bias`

Occurrences: 10

Context: ...2,         attention_type="block_sparse",         use_bias=False,         block_size=16,         num_random_...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `use_labels`

Occurrences: 7

Context: ...seq_length=256,         is_training=True,         use_labels=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

### `vocab_size`

Occurrences: 20

Context: ..._training=True,         use_labels=False,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_bigbird_pegasus.py_docs.md)

