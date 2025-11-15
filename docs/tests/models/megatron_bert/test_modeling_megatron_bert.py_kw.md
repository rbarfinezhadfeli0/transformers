# Keywords: test_modeling_megatron_bert.py

**File**: `tests/models/megatron_bert/test_modeling_megatron_bert.py`
**Keywords extracted**: 123

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `ForPreTraining`

Occurrences: 1

Context: ...resize_embeddings = False      # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dic...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # Copyright 2021 ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `MegatronBertConfig`

Occurrences: 3

Context: ...port os import unittest  from transformers import MegatronBertConfig, is_torch_available from transformers.models.auto...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `MegatronBertForMultipleChoice`

Occurrences: 3

Context: ...ausalLM,         MegatronBertForMaskedLM,         MegatronBertForMultipleChoice,         MegatronBertForNextSentencePrediction,  ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `MegatronBertForNextSentencePrediction`

Occurrences: 3

Context: ...M,         MegatronBertForMultipleChoice,         MegatronBertForNextSentencePrediction,         MegatronBertForPreTraining,         Mega...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `MegatronBertForPreTraining`

Occurrences: 3

Context: ...   MegatronBertForNextSentencePrediction,         MegatronBertForPreTraining,         MegatronBertForQuestionAnswering,       ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `MegatronBertForQuestionAnswering`

Occurrences: 4

Context: ...tion,         MegatronBertForPreTraining,         MegatronBertForQuestionAnswering,         MegatronBertForSequenceClassification,  ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `MegatronBertForSequenceClassification`

Occurrences: 5

Context: ...        MegatronBertForQuestionAnswering,         MegatronBertForSequenceClassification,         MegatronBertForTokenClassification,     ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `MegatronBertForTokenClassification`

Occurrences: 4

Context: ...   MegatronBertForSequenceClassification,         MegatronBertForTokenClassification,         MegatronBertModel,     )   class Megatro...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `MegatronBertModel`

Occurrences: 5

Context: ...      MegatronBertForTokenClassification,         MegatronBertModel,     )   class MegatronBertModelTester:     def _...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `MegatronBertModelIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class MegatronBertModelIntegrationTests(unittest.TestCase):     @slow     @unittest.skip(...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `MegatronBertModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MegatronBertModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `MegatronBertModelTester`

Occurrences: 2

Context: ...ication,         MegatronBertModel,     )   class MegatronBertModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch MegatronBERT model."""  import math import os imp...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...l,     )   class MegatronBertModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `_long_tensor`

Occurrences: 2

Context: ...or_token_classification(*config_and_inputs)   def _long_tensor(tok_lst):     return torch.tensor(         tok_ls...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...  # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `abs_tol`

Occurrences: 1

Context: ....assertTrue(math.isclose(a, b, rel_tol=TOLERANCE, abs_tol=TOLERANCE), msg=msg) ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...smatches when using `generate` -- TODO @gante     all_generative_model_classes = ()     pipeline_model_mapping = (         {    ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             MegatronBertModel,     ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `choice_labels`

Occurrences: 13

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `config_and_inputs`

Occurrences: 18

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=MegatronBertConfig, hidden_size=37)      def test...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ster = MegatronBertModelTester(self)         self.config_tester = ConfigTester(self, config_class=MegatronBertCon...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `create_and_check_megatron_bert_for_masked_lm`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_megatron_bert_for_masked_lm(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `create_and_check_megatron_bert_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_megatron_bert_for_multiple_choice(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `create_and_check_megatron_bert_for_next_sequence_prediction`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_megatron_bert_for_next_sequence_prediction(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `create_and_check_megatron_bert_for_pretraining`

Occurrences: 2

Context: ...sult.logits.shape, (self.batch_size, 2))      def create_and_check_megatron_bert_for_pretraining(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `create_and_check_megatron_bert_for_question_answering`

Occurrences: 2

Context: ...ship_logits.shape, (self.batch_size, 2))      def create_and_check_megatron_bert_for_question_answering(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `create_and_check_megatron_bert_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_megatron_bert_for_sequence_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `create_and_check_megatron_bert_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_megatron_bert_for_token_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `create_and_check_megatron_bert_model`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_megatron_bert_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `embedding_size`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=64,         embedding_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...             output = model(input_ids)[0]         expected_shape = torch.Size((1, 9, 1024))         self.assertEqu...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...R"], directory)         model = MegatronBertModel.from_pretrained(directory)         model.to(torch_device)        ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...ch_available from transformers.models.auto import get_values from transformers.testing_utils import require_se...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=64,         embedding_size=32,         num_hidden...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `input_ids`

Occurrences: 25

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `input_mask`

Occurrences: 21

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `inputs_dict`

Occurrences: 8

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...est  from transformers import MegatronBertConfig, is_torch_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `math`

Occurrences: 2

Context: ...te for the PyTorch MegatronBERT model."""  import math import os import unittest  from transformers impo...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `model_class`

Occurrences: 3

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `model_tester`

Occurrences: 20

Context: ...labels"] = torch.zeros(                     (self.model_tester.batch_size, self.model_tester.seq_length), dtype=...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `next_sentence_label`

Occurrences: 2

Context: ...ids,             labels=token_labels,             next_sentence_label=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...23, 11333, 17413, 1029, 102]])         with torch.no_grad():             output = model(input_ids)[0]      ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...ing_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...idden_size=64,         embedding_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... @gante     all_generative_model_classes = ()     pipeline_model_mapping = (         {             "feature-extraction": M...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.prediction_logits.shape, (self.batch_size, self.seq_length, self.vo...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `rel_tol`

Occurrences: 1

Context: ...               self.assertTrue(math.isclose(a, b, rel_tol=TOLERANCE, abs_tol=TOLERANCE), msg=msg) ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...get_values from transformers.testing_utils import require_sentencepiece, require_tokenizers, require_torch, slow, torch_d...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...rmers.testing_utils import require_sentencepiece, require_tokenizers, require_torch, slow, torch_device  from ...test_...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...import require_sentencepiece, require_tokenizers, require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_megatron_bert_model(self):       ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `seq_length`

Occurrences: 14

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `seq_relationship_logits`

Occurrences: 1

Context: ...cab_size))         self.parent.assertEqual(result.seq_relationship_logits.shape, (self.batch_size, 2))      def create_and_...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `sequence_labels`

Occurrences: 17

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...            )         return inputs_dict      def setUp(self):         self.model_tester = MegatronBertMo...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...lass=MegatronBertConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...izers, require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ..._megatron_bert_model(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ...n_bert_for_masked_lm(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `test_for_next_sequence_prediction`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_for_next_sequence_prediction(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `test_for_pretraining`

Occurrences: 1

Context: ..._sequence_prediction(*config_and_inputs)      def test_for_pretraining(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ...bert_for_pretraining(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...st.skip(reason="Model is not available.")     def test_inference_no_head(self):         directory = "nvidia/megatron-bert-...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `test_megatron_bert_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_megatron_bert_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ... is_torch_available()         else {}     )     # test_resize_embeddings = False      # special case for ForPreTraining mo...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import require_sentencepiece, require_tokenizers,...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `tok_lst`

Occurrences: 2

Context: ...sification(*config_and_inputs)   def _long_tensor(tok_lst):     return torch.tensor(         tok_lst,      ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `token_labels`

Occurrences: 15

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `token_type_ids`

Occurrences: 32

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `torch`

Occurrences: 9

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MODEL_FOR...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...cepiece, require_tokenizers, require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...."""  import math import os import unittest  from transformers import MegatronBertConfig, is_torch_available fro...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...mport MegatronBertConfig, is_torch_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import require_sentencepiece, require_tokenizers,...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...atronBERT model."""  import math import os import unittest  from transformers import MegatronBertConfig, is_...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=64,         embedding_siz...

[View in documentation](test_modeling_megatron_bert.py_docs.md)

