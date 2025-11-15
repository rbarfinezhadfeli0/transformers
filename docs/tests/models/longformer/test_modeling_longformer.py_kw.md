# Keywords: test_modeling_longformer.py

**File**: `tests/models/longformer/test_modeling_longformer.py`
**Keywords extracted**: 165

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_longformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_longformer.py_docs.md)

### `LongFormer`

Occurrences: 1

Context: ...self):         return      @unittest.skip(reason="LongFormer calculates global attn only when attn_mask has no...

[View in documentation](test_modeling_longformer.py_docs.md)

### `LongformerConfig`

Occurrences: 3

Context: ...ense.   import unittest  from transformers import LongformerConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_longformer.py_docs.md)

### `LongformerForMultipleChoice`

Occurrences: 3

Context: ...s import (         LongformerForMaskedLM,         LongformerForMultipleChoice,         LongformerForQuestionAnswering,         ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `LongformerForQuestionAnswering`

Occurrences: 4

Context: ...dLM,         LongformerForMultipleChoice,         LongformerForQuestionAnswering,         LongformerForSequenceClassification,    ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `LongformerForSequenceClassification`

Occurrences: 5

Context: ...,         LongformerForQuestionAnswering,         LongformerForSequenceClassification,         LongformerForTokenClassification,       ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `LongformerForTokenClassification`

Occurrences: 4

Context: ...     LongformerForSequenceClassification,         LongformerForTokenClassification,         LongformerModel,     )     from transfor...

[View in documentation](test_modeling_longformer.py_docs.md)

### `LongformerModel`

Occurrences: 11

Context: ...        LongformerForTokenClassification,         LongformerModel,     )     from transformers.models.longformer.mo...

[View in documentation](test_modeling_longformer.py_docs.md)

### `LongformerModelIntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class LongformerModelIntegrationTest(unittest.TestCase):     def _get_hidden_states(se...

[View in documentation](test_modeling_longformer.py_docs.md)

### `LongformerModelTest`

Occurrences: 1

Context: ...oken_labels, choice_labels   @require_torch class LongformerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_longformer.py_docs.md)

### `LongformerModelTester`

Occurrences: 2

Context: ...longformer import LongformerSelfAttention   class LongformerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `LongformerSelfAttention`

Occurrences: 11

Context: ...mers.models.longformer.modeling_longformer import LongformerSelfAttention   class LongformerModelTester:     def __init__( ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_longformer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...fAttention   class LongformerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_longformer.py_docs.md)

### `_get_hidden_states`

Occurrences: 10

Context: ...rModelIntegrationTest(unittest.TestCase):     def _get_hidden_states(self):         return torch.tensor(             [...

[View in documentation](test_modeling_longformer.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             LongformerModel,       ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `assert_close`

Occurrences: 13

Context: ..., 0.0000,  0.0000,  0.0000]         torch.testing.assert_close(             padded_hidden_states[0, 0, 0, :4], c...

[View in documentation](test_modeling_longformer.py_docs.md)

### `attention_mask`

Occurrences: 40

Context: ...el.to(torch_device)         model.eval()          attention_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_longformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `attention_window`

Occurrences: 9

Context: ...       num_choices=4,         scope=None,         attention_window=4,     ):         self.parent = parent         se...

[View in documentation](test_modeling_longformer.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ...ason="LongFormer calculates global attn only when attn_mask has non-zero elements")     def test_batching_equ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `batch_size`

Occurrences: 29

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_longformer.py_docs.md)

### `choice_labels`

Occurrences: 15

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_longformer.py_docs.md)

### `chunked_hidden_states`

Occurrences: 15

Context: ...4))  # set seq length = 8, hidden dim = 4         chunked_hidden_states = LongformerSelfAttention._chunk(hidden_states, w...

[View in documentation](test_modeling_longformer.py_docs.md)

### `config_and_inputs`

Occurrences: 20

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_longformer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...tester = LongformerModelTester(self)         self.config_tester = ConfigTester(self, config_class=LongformerConfi...

[View in documentation](test_modeling_longformer.py_docs.md)

### `create_and_check_attention_mask_determinism`

Occurrences: 2

Context: ...g.vocab_size = 300         return config      def create_and_check_attention_mask_determinism(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_longformer.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_for_masked_lm(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_longformer.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_longformer.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_question_answering(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_longformer.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_for_sequence_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_longformer.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_longformer.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...tput_without_mask[0, 0, :5], atol=1e-4))      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_longformer.py_docs.md)

### `create_and_check_model_with_global_attention_mask`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_model_with_global_attention_mask(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_longformer.py_docs.md)

### `encoder_key_length`

Occurrences: 1

Context: ...      # [num_attention_heads, encoder_seq_length, encoder_key_length], but LongformerSelfAttention         # returns a...

[View in documentation](test_modeling_longformer.py_docs.md)

### `encoder_seq_length`

Occurrences: 2

Context: ...ors to be of size         # [num_attention_heads, encoder_seq_length, encoder_key_length], but LongformerSelfAttention...

[View in documentation](test_modeling_longformer.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_longformer.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_longformer.py_docs.md)

### `expected_added_dim`

Occurrences: 2

Context: ...l(padded_hidden_states.shape, (1, 8, 5))          expected_added_dim = torch.zeros((5,), device=torch_device, dtype=to...

[View in documentation](test_modeling_longformer.py_docs.md)

### `expected_loss`

Occurrences: 2

Context: ...(input_ids, labels=input_ids).to_tuple()          expected_loss = torch.tensor(0.0074, device=torch_device)      ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `expected_output_mean`

Occurrences: 2

Context: ...h.tensor(74585.8594, device=torch_device)         expected_output_mean = torch.tensor(0.0243, device=torch_device)      ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `expected_output_slice`

Occurrences: 3

Context: ...utput_without_mask = model(input_ids)[0]          expected_output_slice = torch.tensor([0.0549, 0.1087, -0.1119, -0.0368,...

[View in documentation](test_modeling_longformer.py_docs.md)

### `expected_output_sum`

Occurrences: 2

Context: ...attention_mask=global_attention_mask)[0]          expected_output_sum = torch.tensor(74585.8594, device=torch_device)  ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `expected_prediction_scores_mean`

Occurrences: 2

Context: ...h.tensor(-6.1048e08, device=torch_device)         expected_prediction_scores_mean = torch.tensor(-3.0348, device=torch_device)     ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `expected_prediction_scores_sum`

Occurrences: 2

Context: ...torch.tensor(0.0074, device=torch_device)         expected_prediction_scores_sum = torch.tensor(-6.1048e08, device=torch_device)  ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `expected_slice_along_chunk`

Occurrences: 2

Context: ...rch_device, dtype=torch.float32         )         expected_slice_along_chunk = torch.tensor(             [0.4983, -1.8348, -0....

[View in documentation](test_modeling_longformer.py_docs.md)

### `expected_slice_along_seq_length`

Occurrences: 2

Context: ...ed slices across chunk and seq length dim         expected_slice_along_seq_length = torch.tensor(             [0.4983, -0.7584, -1....

[View in documentation](test_modeling_longformer.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if (     ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...local_attn(self):         model = LongformerModel.from_pretrained("patrickvonplaten/longformer-random-tiny")       ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_longformer.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ..._window=self.attention_window,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `global_attention_mask`

Occurrences: 20

Context: ...del.to(torch_device)         model.eval()         global_attention_mask = input_mask.clone()         global_attention_mas...

[View in documentation](test_modeling_longformer.py_docs.md)

### `global_attentions`

Occurrences: 7

Context: ...          output_hidden_states, local_attentions, global_attentions = layer(             hidden_states,             a...

[View in documentation](test_modeling_longformer.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_longformer.py_docs.md)

### `hidden_states`

Occurrences: 25

Context: ...       )      def test_diagonalize(self):         hidden_states = self._get_hidden_states()         hidden_states...

[View in documentation](test_modeling_longformer.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_longformer.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_longformer.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_longformer.py_docs.md)

### `input_ids`

Occurrences: 49

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `input_mask`

Occurrences: 27

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `inputs_dict`

Occurrences: 3

Context: ...        global_attention_mask[:, -1] = 1          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_longformer.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     is_flaky,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_modeling_longformer.py_docs.md)

### `is_global_attn`

Occurrences: 9

Context: ...is_index_global_attn = attention_mask > 0         is_global_attn = is_index_global_attn.flatten().any().item()    ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `is_index_global_attn`

Occurrences: 12

Context: ...     is_index_masked = attention_mask < 0         is_index_global_attn = attention_mask > 0         is_global_attn = is_...

[View in documentation](test_modeling_longformer.py_docs.md)

### `is_index_masked`

Occurrences: 9

Context: ...         attention_mask[:, -2:] = -10000          is_index_masked = attention_mask < 0         is_index_global_attn...

[View in documentation](test_modeling_longformer.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...7, 0.9]      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ttest  from transformers import LongformerConfig, is_torch_available from transformers.testing_utils import (     is_f...

[View in documentation](test_modeling_longformer.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_longformer.py_docs.md)

### `key_length`

Occurrences: 1

Context: ...ber of tokens with global attention)         self.key_length = self.attention_window + 2      def prepare_conf...

[View in documentation](test_modeling_longformer.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ... model(input_ids, attention_mask=attention_mask)["last_hidden_state"]         output_without_mask = model(input_ids)[...

[View in documentation](test_modeling_longformer.py_docs.md)

### `local_attentions`

Occurrences: 6

Context: ...ten().any().item()          output_hidden_states, local_attentions, global_attentions = layer(             hidden_st...

[View in documentation](test_modeling_longformer.py_docs.md)

### `max_attempts`

Occurrences: 1

Context: ... this, 0.01% failure rate.     @is_flaky(         max_attempts=2,         description="When `inputs_dict['attent...

[View in documentation](test_modeling_longformer.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_longformer.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_longformer.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...0.6` instead of `0.5` for `test_disk_offload`     model_split_percents = [0.6, 0.7, 0.9]      # TODO: Fix the failed tes...

[View in documentation](test_modeling_longformer.py_docs.md)

### `model_tester`

Occurrences: 17

Context: ...  return False      def setUp(self):         self.model_tester = LongformerModelTester(self)         self.config...

[View in documentation](test_modeling_longformer.py_docs.md)

### `modeling_longformer`

Occurrences: 1

Context: ...el,     )     from transformers.models.longformer.modeling_longformer import LongformerSelfAttention   class Longformer...

[View in documentation](test_modeling_longformer.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 4

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_longformer.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_longformer.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_longformer.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_longformer.py_docs.md)

### `num_choices`

Occurrences: 11

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,         attention_window=4...

[View in documentation](test_modeling_longformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_longformer.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ... = config.sep_token_id         input_mask = torch.ones_like(input_ids)          return config, input_ids, tok...

[View in documentation](test_modeling_longformer.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...       is_global_attn=is_global_attn,             output_attentions=True,         )          self.assertEqual(local_a...

[View in documentation](test_modeling_longformer.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...index_global_attn.flatten().any().item()          output_hidden_states = layer(             hidden_states,             a...

[View in documentation](test_modeling_longformer.py_docs.md)

### `output_with_mask`

Occurrences: 2

Context: ...e, dtype=torch.long, device=torch_device)         output_with_mask = model(input_ids, attention_mask=attention_mask)...

[View in documentation](test_modeling_longformer.py_docs.md)

### `output_without_mask`

Occurrences: 4

Context: ...mask=attention_mask)["last_hidden_state"]         output_without_mask = model(input_ids)["last_hidden_state"]         s...

[View in documentation](test_modeling_longformer.py_docs.md)

### `padded_hidden_states`

Occurrences: 10

Context: ...elf.assertTrue(window_overlap_size == 4)          padded_hidden_states = LongformerSelfAttention._pad_and_diagonalize(ch...

[View in documentation](test_modeling_longformer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": L...

[View in documentation](test_modeling_longformer.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_longformer.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `prediction_scores`

Occurrences: 3

Context: ...t_ids = input_ids.to(torch_device)          loss, prediction_scores = model(input_ids, labels=input_ids).to_tuple()  ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ...f.key_length = self.attention_window + 2      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_longformer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_longformer.py_docs.md)

### `prepare_config_and_inputs_for_question_answering`

Occurrences: 2

Context: ...    }         return config, inputs_dict      def prepare_config_and_inputs_for_question_answering(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_longformer.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if (             pipeline_test_ca...

[View in documentation](test_modeling_longformer.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_longformer.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...sformers.testing_utils import (     is_flaky,     require_sentencepiece,     require_tokenizers,     require_torch,     s...

[View in documentation](test_modeling_longformer.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...rt (     is_flaky,     require_sentencepiece,     require_tokenizers,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_longformer.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_longformer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_longformer.py_docs.md)

### `sep_token_id`

Occurrences: 4

Context: ...         ) = config_and_inputs          # Replace sep_token_id by some random id         input_ids[input_ids == ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `seq_length`

Occurrences: 23

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_longformer.py_docs.md)

### `sequence_labels`

Occurrences: 17

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_longformer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...       return True          return False      def setUp(self):         self.model_tester = LongformerMode...

[View in documentation](test_modeling_longformer.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_attention_outputs`

Occurrences: 3

Context: ...w = attention_window          # `ModelTesterMixin.test_attention_outputs` is expecting attention tensors to be of size    ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ...ly when attn_mask has non-zero elements")     def test_batching_equivalence(self):         return   @require_torch @require_s...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_chunk`

Occurrences: 1

Context: ..., 24:32], rtol=1e-6, atol=1e-6         )      def test_chunk(self):         hidden_states = self._get_hidden_s...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...        super().test_attention_outputs()      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_diagonalize`

Occurrences: 1

Context: ...          device=torch_device,         )      def test_diagonalize(self):         hidden_states = self._get_hidden_s...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_disk_offload`

Occurrences: 1

Context: ... )      # Need to use `0.6` instead of `0.5` for `test_disk_offload`     model_split_percents = [0.6, 0.7, 0.9]      ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...lobal_attention_mask(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_inference_masked_lm_long`

Occurrences: 1

Context: ...ut_mean, rtol=1e-4, atol=1e-4)      @slow     def test_inference_masked_lm_long(self):         model = LongformerForMaskedLM.from...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...=1e-3,             )         )      @slow     def test_inference_no_head(self):         model = LongformerModel.from_pretr...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_inference_no_head_long`

Occurrences: 1

Context: ...t_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_no_head_long(self):         model = LongformerModel.from_pretr...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_layer_attn_probs`

Occurrences: 1

Context: ...      atol=1e-3,             )         )      def test_layer_attn_probs(self):         model = LongformerModel.from_pretr...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_layer_global_attn`

Occurrences: 1

Context: ...      atol=1e-3,             )         )      def test_layer_global_attn(self):         model = LongformerModel.from_pretr...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_layer_local_attn`

Occurrences: 1

Context: ....isinf(hid_states_4).sum().item() == 12)      def test_layer_local_attn(self):         model = LongformerModel.from_pretr...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_mask_invalid_locations`

Occurrences: 1

Context: ...unked_hidden_states.shape, (1, 3, 4, 4))      def test_mask_invalid_locations(self):         hidden_states = self._get_hidden_s...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_model_attention_mask_determinism`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_attention_mask_determinism(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_model_global_attention_mask`

Occurrences: 1

Context: ...ion_mask_determinism(*config_and_inputs)      def test_model_global_attention_mask(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_pad_and_transpose_last_two_dims`

Occurrences: 1

Context: ...      atol=1e-3,             )         )      def test_pad_and_transpose_last_two_dims(self):         hidden_states = self._get_hidden_s...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_longformer.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...gradients in attention or hidden states")     def test_retain_grad_hidden_states_attentions(self):         return      @unittest.skip(reason=...

[View in documentation](test_modeling_longformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ormerConfig, is_torch_available from transformers.testing_utils import (     is_flaky,     require_sentencepiece,...

[View in documentation](test_modeling_longformer.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ction_scores = model(input_ids, labels=input_ids).to_tuple()          expected_loss = torch.tensor(0.0074, d...

[View in documentation](test_modeling_longformer.py_docs.md)

### `token_labels`

Occurrences: 16

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_longformer.py_docs.md)

### `token_type_ids`

Occurrences: 34

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_longformer.py_docs.md)

### `torch`

Occurrences: 93

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         Longforme...

[View in documentation](test_modeling_longformer.py_docs.md)

### `torch_device`

Occurrences: 44

Context: ...uire_tokenizers,     require_torch,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_longformer.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ations under the License.   import unittest  from transformers import LongformerConfig, is_torch_available from ...

[View in documentation](test_modeling_longformer.py_docs.md)

### `transformers.models.longformer.modeling_longformer`

Occurrences: 1

Context: ...fication,         LongformerModel,     )     from transformers.models.longformer.modeling_longformer import LongformerSelfAttention   class Longformer...

[View in documentation](test_modeling_longformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... import LongformerConfig, is_torch_available from transformers.testing_utils import (     is_flaky,     require_sentencepiece,...

[View in documentation](test_modeling_longformer.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_longformer.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_longformer.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...ons and # limitations under the License.   import unittest  from transformers import LongformerConfig, is_to...

[View in documentation](test_modeling_longformer.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_longformer.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_longformer.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_longformer.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_longformer.py_docs.md)

### `window_overlap`

Occurrences: 3

Context: ...s = LongformerSelfAttention._chunk(hidden_states, window_overlap=2)         window_overlap_size = chunked_hidden_s...

[View in documentation](test_modeling_longformer.py_docs.md)

### `window_overlap_size`

Occurrences: 3

Context: ...n._chunk(hidden_states, window_overlap=2)         window_overlap_size = chunked_hidden_states.shape[2]         self.ass...

[View in documentation](test_modeling_longformer.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ..._and_inputs         global_attention_mask = torch.zeros_like(input_ids)         global_attention_mask[:, -1] =...

[View in documentation](test_modeling_longformer.py_docs.md)

