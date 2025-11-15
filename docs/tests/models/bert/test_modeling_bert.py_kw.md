# Keywords: test_modeling_bert.py

**File**: `tests/models/bert/test_modeling_bert.py`
**Keywords extracted**: 187

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...ackaging import version  from transformers import AutoTokenizer, BertConfig, is_torch_available from transformers...

[View in documentation](test_modeling_bert.py_docs.md)

### `BertConfig`

Occurrences: 3

Context: ... version  from transformers import AutoTokenizer, BertConfig, is_torch_available from transformers.models.auto...

[View in documentation](test_modeling_bert.py_docs.md)

### `BertForMultipleChoice`

Occurrences: 3

Context: ...RAINING_MAPPING,         BertForMaskedLM,         BertForMultipleChoice,         BertForNextSentencePrediction,         B...

[View in documentation](test_modeling_bert.py_docs.md)

### `BertForNextSentencePrediction`

Occurrences: 3

Context: ...rMaskedLM,         BertForMultipleChoice,         BertForNextSentencePrediction,         BertForPreTraining,         BertForQuest...

[View in documentation](test_modeling_bert.py_docs.md)

### `BertForPreTraining`

Occurrences: 3

Context: ...e,         BertForNextSentencePrediction,         BertForPreTraining,         BertForQuestionAnswering,         BertFo...

[View in documentation](test_modeling_bert.py_docs.md)

### `BertForQuestionAnswering`

Occurrences: 4

Context: ...cePrediction,         BertForPreTraining,         BertForQuestionAnswering,         BertForSequenceClassification,         B...

[View in documentation](test_modeling_bert.py_docs.md)

### `BertForSequenceClassification`

Occurrences: 5

Context: ...aining,         BertForQuestionAnswering,         BertForSequenceClassification,         BertForTokenClassification,         Bert...

[View in documentation](test_modeling_bert.py_docs.md)

### `BertForTokenClassification`

Occurrences: 4

Context: ...g,         BertForSequenceClassification,         BertForTokenClassification,         BertLMHeadModel,         BertModel,     ...

[View in documentation](test_modeling_bert.py_docs.md)

### `BertModel`

Occurrences: 7

Context: ...nClassification,         BertLMHeadModel,         BertModel,         DataCollatorWithFlattening,     )   clas...

[View in documentation](test_modeling_bert.py_docs.md)

### `BertModelIntegrationTest`

Occurrences: 1

Context: ...dfree, rtol=tol, atol=tol)   @require_torch class BertModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_bert.py_docs.md)

### `BertModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BertModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_bert.py_docs.md)

### `BertModelTester`

Occurrences: 2

Context: ...        DataCollatorWithFlattening,     )   class BertModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bert.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_bert.py_docs.md)

### `DataCollatorWithFlattening`

Occurrences: 2

Context: ...      BertLMHeadModel,         BertModel,         DataCollatorWithFlattening,     )   class BertModelTester:     def __init__(...

[View in documentation](test_modeling_bert.py_docs.md)

### `ForPreTraining`

Occurrences: 1

Context: ...ercents = [0.5, 0.8, 0.9]      # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dic...

[View in documentation](test_modeling_bert.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_bert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_bert.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_bert.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_bert.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... position ids as input              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_bert.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_bert.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...lattening,     )   class BertModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_bert.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...  # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_bert.py_docs.md)

### `add_cross_attention`

Occurrences: 3

Context: ...    encoder_attention_mask,     ):         config.add_cross_attention = True         model = BertModel(config)         ...

[View in documentation](test_modeling_bert.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...attn",         }          for model_class in self.all_generative_model_classes:             if attn_implementation != "eager" an...

[View in documentation](test_modeling_bert.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             BertModel,             ...

[View in documentation](test_modeling_bert.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...torch.bfloat16).eps                 torch.testing.assert_close(logits_padded, logits_padfree, rtol=tol, atol=tol...

[View in documentation](test_modeling_bert.py_docs.md)

### `attention_mask`

Occurrences: 33

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_bert.py_docs.md)

### `attention_mask_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def attention_mask_padding_matches_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwarg...

[View in documentation](test_modeling_bert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_bert.py_docs.md)

### `attn_implementation`

Occurrences: 9

Context: ...hes_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         """ ...

[View in documentation](test_modeling_bert.py_docs.md)

### `batch_size`

Occurrences: 32

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_bert.py_docs.md)

### `bert_model`

Occurrences: 3

Context: ...his test requires torch >= 2.4 to run.")          bert_model = "google-bert/bert-base-uncased"         device ...

[View in documentation](test_modeling_bert.py_docs.md)

### `choice_labels`

Occurrences: 21

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_bert.py_docs.md)

### `config_and_inputs`

Occurrences: 26

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_bert.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=BertConfig, hidden_size=37)      def test_config(...

[View in documentation](test_modeling_bert.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = BertModelTester(self)         self.config_tester = ConfigTester(self, config_class=BertConfig, hid...

[View in documentation](test_modeling_bert.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_bert.py_docs.md)

### `create_and_check_for_causal_lm`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_for_causal_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_bert.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_masked_lm(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_bert.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_bert.py_docs.md)

### `create_and_check_for_next_sequence_prediction`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_for_next_sequence_prediction(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_bert.py_docs.md)

### `create_and_check_for_pretraining`

Occurrences: 2

Context: ...sult.logits.shape, (self.batch_size, 2))      def create_and_check_for_pretraining(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_bert.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...ship_logits.shape, (self.batch_size, 2))      def create_and_check_for_question_answering(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_bert.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_for_sequence_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_bert.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_bert.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...       encoder_attention_mask,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_bert.py_docs.md)

### `create_and_check_model_as_decoder`

Occurrences: 3

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_model_as_decoder(         self,         config,         input_ids,...

[View in documentation](test_modeling_bert.py_docs.md)

### `create_and_check_model_for_causal_lm_as_decoder`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_model_for_causal_lm_as_decoder(         self,         config,         input_ids,...

[View in documentation](test_modeling_bert.py_docs.md)

### `data_collator`

Occurrences: 2

Context: ... add position_ids + fa_kwargs                     data_collator = DataCollatorWithFlattening(return_tensors="pt",...

[View in documentation](test_modeling_bert.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...m_pretrained(             bert_model,             device_map=device,             attn_implementation=attn_impl...

[View in documentation](test_modeling_bert.py_docs.md)

### `dummy_attention_mask`

Occurrences: 6

Context: ...ts_dict["attention_mask"].flip(1)                 dummy_attention_mask = inputs_dict["attention_mask"]                 d...

[View in documentation](test_modeling_bert.py_docs.md)

### `dummy_input_ids`

Occurrences: 5

Context: ... have enough positions for generation             dummy_input_ids = inputs_dict["input_ids"]             if hasattr...

[View in documentation](test_modeling_bert.py_docs.md)

### `eg_predicted_mask`

Occurrences: 3

Context: ...          logits = model(**inputs).logits         eg_predicted_mask = tokenizer.decode(logits[0, 6].topk(5).indices) ...

[View in documentation](test_modeling_bert.py_docs.md)

### `encoder_attention_mask`

Occurrences: 18

Context: ...size, self.seq_length, self.hidden_size])         encoder_attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_bert.py_docs.md)

### `encoder_hidden_states`

Occurrences: 22

Context: ...nputs()          config.is_decoder = True         encoder_hidden_states = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_bert.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_bert.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_bert.py_docs.md)

### `ep_predicted_mask`

Occurrences: 2

Context: ...s["input_ids"], inputs["attention_mask"])         ep_predicted_mask = tokenizer.decode(result.logits[0, 6].topk(5).in...

[View in documentation](test_modeling_bert.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...ut_ids, attention_mask=attention_mask)[0]         expected_shape = torch.Size((1, 11, 768))         self.assertEqu...

[View in documentation](test_modeling_bert.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...assertEqual(output.shape, expected_shape)         expected_slice = torch.tensor([[[0.4249, 0.1008, 0.7531], [0.377...

[View in documentation](test_modeling_bert.py_docs.md)

### `exported_program`

Occurrences: 2

Context: ...ter", "barber", "mechanic", "salesman"])          exported_program = torch.export.export(             model,        ...

[View in documentation](test_modeling_bert.py_docs.md)

### `fa_kwargs`

Occurrences: 4

Context: ...tion_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         """         Overwrit...

[View in documentation](test_modeling_bert.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_bert.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...bert/bert-base-uncased"         model = BertModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_bert.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_bert.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ..._input_ids[~dummy_attention_mask.bool()] = config.get_text_config().pad_token_id                  # Main difference...

[View in documentation](test_modeling_bert.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...ch_available from transformers.models.auto import get_values from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_bert.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... on position ids.         """         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_bert.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_bert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_bert.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_bert.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...            output_hidden_states=True,         )["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_bert.py_docs.md)

### `ids_tensor`

Occurrences: 10

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_bert.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_bert.py_docs.md)

### `input_ids`

Occurrences: 50

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_bert.py_docs.md)

### `input_mask`

Occurrences: 38

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_bert.py_docs.md)

### `inputs_dict`

Occurrences: 24

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_bert.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...sions and # limitations under the License. import inspect import tempfile import unittest  import pytest fr...

[View in documentation](test_modeling_bert.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_bert.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_bert.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...fig_and_inputs_for_common()             if config.is_encoder_decoder:                 self.skipTest("Model is an encod...

[View in documentation](test_modeling_bert.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...                   k: t.to(torch_device) if torch.is_tensor(t) else t for k, t in batch.items()              ...

[View in documentation](test_modeling_bert.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...om transformers import AutoTokenizer, BertConfig, is_torch_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_bert.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_bert.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_bert.py_docs.md)

### `logits_padded`

Occurrences: 2

Context: ...ee_inputs_dict, use_cache=False)                  logits_padded = res_padded.logits[dummy_attention_mask.bool()] ...

[View in documentation](test_modeling_bert.py_docs.md)

### `logits_padfree`

Occurrences: 2

Context: ...gits[dummy_attention_mask.bool()]                 logits_padfree = res_padfree.logits[0]                  # accept...

[View in documentation](test_modeling_bert.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...cpu"         attn_implementation = "sdpa"         max_length = 512          tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_modeling_bert.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...chitecture does not support attentions")          max_new_tokens = 30         support_flag = {             "sdpa":...

[View in documentation](test_modeling_bert.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_bert.py_docs.md)

### `model_class`

Occurrences: 12

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_bert.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "google-bert/bert-base-uncased"         model =...

[View in documentation](test_modeling_bert.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     model_split_percents = [0.5, 0.8, 0.9]      # special case for ForPreT...

[View in documentation](test_modeling_bert.py_docs.md)

### `model_tester`

Occurrences: 31

Context: ...labels"] = torch.zeros(                     (self.model_tester.batch_size, self.model_tester.seq_length), dtype=...

[View in documentation](test_modeling_bert.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_bert.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_bert.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_bert.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_bert.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_bert.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_bert.py_docs.md)

### `next_sentence_label`

Occurrences: 2

Context: ...ids,             labels=token_labels,             next_sentence_label=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_bert.py_docs.md)

### `next_tokens`

Occurrences: 4

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_bert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..., 1, 1, 1, 1, 1, 1, 1, 1, 1]])         with torch.no_grad():             output = model(input_ids, attentio...

[View in documentation](test_modeling_bert.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_bert.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_bert.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_bert.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_bert.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(             next_input_ids,             ...

[View in documentation](test_modeling_bert.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_bert.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...tates=True,         )["hidden_states"][0]         output_from_past = model(             next_tokens,             att...

[View in documentation](test_modeling_bert.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_bert.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...ttention_mask=encoder_attention_mask,             output_hidden_states=True,         )["hidden_states"][0]         outpu...

[View in documentation](test_modeling_bert.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...port tempfile import unittest  import pytest from packaging import version  from transformers import AutoToke...

[View in documentation](test_modeling_bert.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...attention_mask.bool()] = config.get_text_config().pad_token_id                  # Main difference to other model...

[View in documentation](test_modeling_bert.py_docs.md)

### `padfree_inputs_dict`

Occurrences: 3

Context: ...tch = data_collator(features)                     padfree_inputs_dict = {                         k: t.to(torch_device)...

[View in documentation](test_modeling_bert.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...sk,             use_cache=True,         )         past_key_values = outputs.past_key_values          # create hypot...

[View in documentation](test_modeling_bert.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": B...

[View in documentation](test_modeling_bert.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_bert.py_docs.md)

### `position_ids`

Occurrences: 9

Context: ...      model = model_class(config)             if "position_ids" not in inspect.signature(model.forward).paramete...

[View in documentation](test_modeling_bert.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.prediction_logits.shape, (self.batch_size, self.seq_length, self.vo...

[View in documentation](test_modeling_bert.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 11

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_bert.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_bert.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 6

Context: ..._range=self.initializer_range,         )      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_bert.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 2

Context: ...   # Overwriting to add `is_decoder` flag     def prepare_config_and_inputs_for_generate(self, batch_size=2):         config, inputs = sup...

[View in documentation](test_modeling_bert.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...t inspect import tempfile import unittest  import pytest from packaging import version  from transformers ...

[View in documentation](test_modeling_bert.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_bert.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_bert.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...lues from transformers.testing_utils import (     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_bert.py_docs.md)

### `res_padded`

Occurrences: 2

Context: ...ed SDPA/flex/eager attention path                 res_padded = model(**inputs_dict, use_cache=False)          ...

[View in documentation](test_modeling_bert.py_docs.md)

### `res_padfree`

Occurrences: 2

Context: ...l(**inputs_dict, use_cache=False)                 res_padfree = model(**padfree_inputs_dict, use_cache=False)  ...

[View in documentation](test_modeling_bert.py_docs.md)

### `return_flash_attn_kwargs`

Occurrences: 1

Context: ...= DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)                     batch = data_collator(f...

[View in documentation](test_modeling_bert.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_bert.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...       data_collator = DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)             ...

[View in documentation](test_modeling_bert.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_bert.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # Drop all keys exce...

[View in documentation](test_modeling_bert.py_docs.md)

### `seq_length`

Occurrences: 19

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_bert.py_docs.md)

### `seq_relationship_logits`

Occurrences: 1

Context: ...cab_size))         self.parent.assertEqual(result.seq_relationship_logits.shape, (self.batch_size, 2))      def create_and_...

[View in documentation](test_modeling_bert.py_docs.md)

### `sequence_labels`

Occurrences: 25

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_bert.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...der = True         return config, inputs      def setUp(self):         self.model_tester = BertModelTeste...

[View in documentation](test_modeling_bert.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_bert.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_bert.py_docs.md)

### `support_flag`

Occurrences: 2

Context: ...attentions")          max_new_tokens = 30         support_flag = {             "sdpa": "_supports_sdpa",        ...

[View in documentation](test_modeling_bert.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License. import inspect import tempfile import unittest  import pytest from packaging imp...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...config_class=BertConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...causal_lm_as_decoder(*config_and_inputs)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_export`

Occurrences: 1

Context: ... @slow     @pytest.mark.torch_export_test     def test_export(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_for_causal_lm`

Occurrences: 1

Context: ...       encoder_attention_mask,         )      def test_for_causal_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_for_causal_lm_decoder`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_causal_lm_decoder(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ..._check_for_causal_lm(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_for_next_sequence_prediction`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_for_next_sequence_prediction(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_for_pretraining`

Occurrences: 1

Context: ..._sequence_prediction(*config_and_inputs)      def test_for_pretraining(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ...heck_for_pretraining(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_inference_no_head_absolute_embedding`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_no_head_absolute_embedding(self):         model = BertModel.from_pretrained(...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_model_as_decoder`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_as_decoder(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_model_as_decoder_with_default_input_mask`

Occurrences: 1

Context: ...eck_model_as_decoder(*config_and_inputs)      def test_model_as_decoder_with_default_input_mask(self):         (             config,             ...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "google-bert/bert-bas...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_bert.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_bert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import (     require_torch,     slow,     torch_d...

[View in documentation](test_modeling_bert.py_docs.md)

### `token_labels`

Occurrences: 26

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_bert.py_docs.md)

### `token_type_ids`

Occurrences: 52

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_bert.py_docs.md)

### `torch`

Occurrences: 24

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MODEL_FOR...

[View in documentation](test_modeling_bert.py_docs.md)

### `torch_device`

Occurrences: 18

Context: ...g_utils import (     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_bert.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...rtol=1e-4, atol=1e-4)      @slow     @pytest.mark.torch_export_test     def test_export(self):         if version.par...

[View in documentation](test_modeling_bert.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...import pytest from packaging import version  from transformers import AutoTokenizer, BertConfig, is_torch_availa...

[View in documentation](test_modeling_bert.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...utoTokenizer, BertConfig, is_torch_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_bert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import (     require_torch,     slow,     torch_d...

[View in documentation](test_modeling_bert.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_bert.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_bert.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...he License. import inspect import tempfile import unittest  import pytest from packaging import version  fro...

[View in documentation](test_modeling_bert.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ttention_mask=encoder_attention_mask,             use_cache=True,         )         past_key_values = outputs...

[View in documentation](test_modeling_bert.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_bert.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_bert.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_bert.py_docs.md)

### `version`

Occurrences: 3

Context: ...ort unittest  import pytest from packaging import version  from transformers import AutoTokenizer, BertConf...

[View in documentation](test_modeling_bert.py_docs.md)

### `vocab_size`

Occurrences: 13

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_bert.py_docs.md)

