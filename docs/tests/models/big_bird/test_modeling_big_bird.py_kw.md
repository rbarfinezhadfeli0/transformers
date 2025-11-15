# Keywords: test_modeling_big_bird.py

**File**: `tests/models/big_bird/test_modeling_big_bird.py`
**Keywords extracted**: 208

---

## Keyword Index

### `BigBird`

Occurrences: 8

Context: ...der the License. """Testing suite for the PyTorch BigBird model."""  import unittest  from transformers imp...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `BigBirdConfig`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import BigBirdConfig, is_torch_available from transformers.models.auto...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `BigBirdForMultipleChoice`

Occurrences: 3

Context: ...dForCausalLM,         BigBirdForMaskedLM,         BigBirdForMultipleChoice,         BigBirdForPreTraining,         BigBirdFo...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `BigBirdForPreTraining`

Occurrences: 6

Context: ...skedLM,         BigBirdForMultipleChoice,         BigBirdForPreTraining,         BigBirdForQuestionAnswering,         Big...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `BigBirdForQuestionAnswering`

Occurrences: 5

Context: ...pleChoice,         BigBirdForPreTraining,         BigBirdForQuestionAnswering,         BigBirdForSequenceClassification,       ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `BigBirdForSequenceClassification`

Occurrences: 5

Context: ...ing,         BigBirdForQuestionAnswering,         BigBirdForSequenceClassification,         BigBirdForTokenClassification,         B...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `BigBirdForTokenClassification`

Occurrences: 4

Context: ...        BigBirdForSequenceClassification,         BigBirdForTokenClassification,         BigBirdModel,     )   class BigBirdModel...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `BigBirdModel`

Occurrences: 12

Context: ...n,         BigBirdForTokenClassification,         BigBirdModel,     )   class BigBirdModelTester:     def __init...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `BigBirdModelIntegrationTest`

Occurrences: 1

Context: ...(self):         pass   @require_torch @slow class BigBirdModelIntegrationTest(unittest.TestCase):     # we can have this true o...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `BigBirdModelTest`

Occurrences: 1

Context: ...on_type == "block_sparse")   @require_torch class BigBirdModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `BigBirdModelTester`

Occurrences: 2

Context: ...assification,         BigBirdModel,     )   class BigBirdModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `BigBirdTokenizer`

Occurrences: 4

Context: ...mers.models.big_bird.tokenization_big_bird import BigBirdTokenizer from transformers.testing_utils import require_to...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `ForPreTraining`

Occurrences: 1

Context: ...e()         else {}     )      # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dic...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch BigBird model."""  import unittest  from transfor...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `WikiHop`

Occurrences: 1

Context: ...ts new"             " state-of-the-art results on WikiHop and TriviaQA."         ]         inputs = tokeniz...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...dModel,     )   class BigBirdModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `_get_dummy_input_ids`

Occurrences: 3

Context: ...urately     test_attention_probs = False      def _get_dummy_input_ids(self):         # fmt: off         ids = torch.ten...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...  # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `add_cross_attention`

Occurrences: 2

Context: ...    encoder_attention_mask,     ):         config.add_cross_attention = True         model = BigBirdModel(config)      ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...rue,             return_tensors="pt",             add_special_tokens=True,             max_length=256,             tru...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...smatches when using `generate` -- TODO @gante     all_generative_model_classes = ()     pipeline_model_mapping = (         {    ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             BigBirdModel,          ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `assert_close`

Occurrences: 10

Context: ...ce=torch_device,         )          torch.testing.assert_close(             prediction_logits[0, 128:132, 128:13...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `attention_head_size`

Occurrences: 1

Context: ...ointer.num_random_blocks,                 pointer.attention_head_size,                 from_block_size,                ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `attention_mask`

Occurrences: 18

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `attention_probs`

Occurrences: 2

Context: ...value(hidden_states))              context_layer, attention_probs = pointer.bigbird_block_sparse_attention(        ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...lu_new",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=256,        ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `attention_type`

Occurrences: 16

Context: ...     num_labels=3,         num_choices=4,         attention_type="block_sparse",         use_bias=True,         re...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `attn_mask`

Occurrences: 4

Context: ...ch_size, seqlen, _ = hidden_states.size()         attn_mask = torch.ones(batch_size, seqlen, device=torch_dev...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `attn_probs`

Occurrences: 1

Context: ...e):     # we can have this true once block_sparse attn_probs works accurately     test_attention_probs = False...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `band_mask`

Occurrences: 5

Context: ...k_size = config.block_size          blocked_mask, band_mask, from_mask, to_mask = model.create_masks_for_bloc...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...(input_ids))         ]         answer = tokenizer.batch_decode(answer)          self.assertTrue(answer == ["BigB...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `batch_size`

Occurrences: 31

Context: ...f __init__(         self,         parent,         batch_size=7,         seq_length=128,         is_training=Tr...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `big_bird`

Occurrences: 1

Context: ...s.auto import get_values from transformers.models.big_bird.tokenization_big_bird import BigBirdTokenizer fro...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `bigbird_block_sparse_attention`

Occurrences: 1

Context: ...         context_layer, attention_probs = pointer.bigbird_block_sparse_attention(                 query_layer,                 key...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `block_size`

Occurrences: 13

Context: ...s=True,         rescale_embeddings=False,         block_size=8,         num_rand_blocks=3,         scope=None,...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `block_sparse`

Occurrences: 11

Context: ...3,         num_choices=4,         attention_type="block_sparse",         use_bias=True,         rescale_embeddin...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `blocked_mask`

Occurrences: 5

Context: ...size = to_block_size = config.block_size          blocked_mask, band_mask, from_mask, to_mask = model.create_mas...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `choice_labels`

Occurrences: 20

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `config_and_inputs`

Occurrences: 27

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=BigBirdConfig, hidden_size=37)      def test_conf...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...el_tester = BigBirdModelTester(self)         self.config_tester = ConfigTester(self, config_class=BigBirdConfig, ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `context_layer`

Occurrences: 10

Context: ...scores(pointer.value(hidden_states))              context_layer, attention_probs = pointer.bigbird_block_sparse_a...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `create_and_check_for_auto_padding`

Occurrences: 2

Context: ...mask}         return config, inputs_dict      def create_and_check_for_auto_padding(         self,         config,         input_ids,...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `create_and_check_for_change_to_full_attn`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_change_to_full_attn(         self,         config,         input_ids,...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_masked_lm(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `create_and_check_for_pretraining`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_pretraining(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_for_question_answering(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_for_sequence_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `create_and_check_model`

Occurrences: 3

Context: ...       encoder_attention_mask,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `create_and_check_model_as_decoder`

Occurrences: 3

Context: ...e, (self.batch_size, config.num_labels))      def create_and_check_model_as_decoder(         self,         config,         input_ids,...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `create_masks_for_block_sparse_attn`

Occurrences: 2

Context: ...ocked_mask, band_mask, from_mask, to_mask = model.create_masks_for_block_sparse_attn(             attn_mask, config.block_size        ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `dummy_hidden_states`

Occurrences: 2

Context: ...  input_ids = self._get_dummy_input_ids()         dummy_hidden_states = model.embeddings(input_ids)          attn_mask ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `encoder_attention_mask`

Occurrences: 14

Context: ...size, self.seq_length, self.hidden_size])         encoder_attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `encoder_hidden_states`

Occurrences: 16

Context: ...nputs()          config.is_decoder = True         encoder_hidden_states = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `end_logits`

Occurrences: 4

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `expected_prediction`

Occurrences: 2

Context: ...iction.shape, torch.Size((1, 199, 768)))          expected_prediction = torch.tensor(             [                 [0....

[View in documentation](test_modeling_big_bird.py_docs.md)

### `expected_prediction_logits_slice`

Occurrences: 4

Context: ...onship_logits.shape, torch.Size((1, 2)))          expected_prediction_logits_slice = torch.tensor(             [                 [-0...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `expected_seq_relationship_logits`

Occurrences: 4

Context: ...ts_slice, rtol=1e-4, atol=1e-4         )          expected_seq_relationship_logits = torch.tensor([[46.9465, 47.9517]], device=torch...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `from_block_size`

Occurrences: 2

Context: ... to_seq_length = from_seq_length = seqlen         from_block_size = to_block_size = config.block_size          bloc...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `from_blocked_mask`

Occurrences: 3

Context: ...   attn_mask, config.block_size         )         from_blocked_mask = to_blocked_mask = blocked_mask          for i i...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `from_mask`

Occurrences: 5

Context: ...nfig.block_size          blocked_mask, band_mask, from_mask, to_mask = model.create_masks_for_block_sparse_at...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...berta-base"         model = BigBirdForPreTraining.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `from_seq_length`

Occurrences: 3

Context: ...evice, dtype=torch.float)         to_seq_length = from_seq_length = seqlen         from_block_size = to_block_size ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...        intermediate_size=37,         hidden_act="gelu_new",         hidden_dropout_prob=0.1,         attent...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...ch_available from transformers.models.auto import get_values from transformers.models.big_bird.tokenization_bi...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu_new",         hidden_dropout_prob=0.1,     ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...e_size=37,         hidden_act="gelu_new",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `hidden_states`

Occurrences: 9

Context: ...            output_hidden_states=True,         )["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `ids_tensor`

Occurrences: 10

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `input_ids`

Occurrences: 62

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `input_mask`

Occurrences: 33

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `inputs_dict`

Occurrences: 8

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu_new",         hidden...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ... self.prepare_config_and_inputs()          config.is_decoder = True         encoder_hidden_states = floats_ten...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_encoder_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...unittest  from transformers import BigBirdConfig, is_torch_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    batch_size=7,         seq_length=128,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ..._scores(pointer.query(hidden_states))             key_layer = pointer.transpose_for_scores(pointer.key(hidden...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ..._tester.prepare_config_and_inputs()         torch.manual_seed(0)         model = BigBirdModel(config).eval().to...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...             add_special_tokens=True,             max_length=256,             truncation=True,         )      ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=256,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `model_class`

Occurrences: 3

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "google/bigbird-roberta-base"         model = B...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `model_tester`

Occurrences: 35

Context: ...labels"] = torch.zeros(                     (self.model_tester.batch_size, self.model_tester.seq_length), dtype=...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `next_sentence_label`

Occurrences: 2

Context: ...ids,             labels=token_labels,             next_sentence_label=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `next_tokens`

Occurrences: 4

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...nfig).eval().to(torch_device)          with torch.no_grad():             hidden_states = model(input_ids, a...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         attention_type="block_sparse",        ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `num_labels`

Occurrences: 11

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         attention_type=...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `num_rand_blocks`

Occurrences: 4

Context: ...e_embeddings=False,         block_size=8,         num_rand_blocks=3,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `num_random_blocks`

Occurrences: 7

Context: ...          block_size=self.block_size,             num_random_blocks=self.num_rand_blocks,         )      def prepare_...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ....embeddings(input_ids)          attn_mask = torch.ones_like(input_ids, device=torch_device)         blocked_m...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `original_full`

Occurrences: 3

Context: ...          if self.model_tester.attention_type == "original_full":             super().test_retain_grad_hidden_sta...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...       plan_num_rand_blocks=None,                 output_attentions=True,             )              context_layer = ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(             next_input_ids,             ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...tates=True,         )["hidden_states"][0]         output_from_past = model(             next_tokens,             att...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...on_mask,             use_cache=False,             output_hidden_states=True,         )["hidden_states"][0]         outpu...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...sk,             use_cache=True,         )         past_key_values = outputs.past_key_values          # create hypot...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... @gante     all_generative_model_classes = ()     pipeline_model_mapping = (         {             "feature-extraction": B...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `plan_from_length`

Occurrences: 1

Context: ...               seed=pointer.seed,                 plan_from_length=None,                 plan_num_rand_blocks=None, ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `plan_num_rand_blocks`

Occurrences: 1

Context: ...           plan_from_length=None,                 plan_num_rand_blocks=None,                 output_attentions=True,    ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `pred_token`

Occurrences: 2

Context: ...        # [MASK] is token at 6th position         pred_token = tokenizer.decode(torch.argmax(logits[0, 6:7], a...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `prediction_logits`

Occurrences: 9

Context: ...         )         self.parent.assertEqual(result.prediction_logits.shape, (self.batch_size, self.seq_length, self.vo...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 14

Context: ...  self.num_rand_blocks = num_rand_blocks      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 4

Context: ...m_blocks=self.num_rand_blocks,         )      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...odel.encoder.layer[i].attention.self              query_layer = pointer.transpose_for_scores(pointer.query(hidd...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...dTokenizer from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `rescale_embeddings`

Occurrences: 5

Context: ...pe="block_sparse",         use_bias=True,         rescale_embeddings=False,         block_size=8,         num_rand_blo...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ..., context],             padding=True,             return_tensors="pt",             add_special_tokens=True,       ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `seq_length`

Occurrences: 21

Context: ...lf,         parent,         batch_size=7,         seq_length=128,         is_training=True,         use_input_...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `seq_relationship_logits`

Occurrences: 9

Context: ...cab_size))         self.parent.assertEqual(result.seq_relationship_logits.shape, (self.batch_size, config.num_labels))     ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `sequence_labels`

Occurrences: 23

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...            )         return inputs_dict      def setUp(self):         self.model_tester = BigBirdModelTe...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `start_logits`

Occurrences: 4

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `target_end_logits`

Occurrences: 2

Context: ...          device=torch_device,         )          target_end_logits = torch.tensor(             [[-12.1736, -8.8487, ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `target_start_logits`

Occurrences: 2

Context: ...(**inputs).to_tuple()          # fmt: off         target_start_logits = torch.tensor(             [[-8.5622, -9.6209, -...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `targeted_cl`

Occurrences: 2

Context: ...  attn_mask, config.block_size         )          targeted_cl = torch.tensor(             [                 [0....

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_attention_probs`

Occurrences: 3

Context: ...once block_sparse attn_probs works accurately     test_attention_probs = False      def _get_dummy_input_ids(self):     ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_auto_padding`

Occurrences: 2

Context: ...ol=1e-3,                 )             )      def test_auto_padding(self):         self.model_tester.seq_length = 241...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_block_sparse_attention_probs`

Occurrences: 1

Context: ...lationship_logits, rtol=1e-4, atol=1e-4)      def test_block_sparse_attention_probs(self):         """         Asserting if outputted...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_block_sparse_context_layer`

Occurrences: 1

Context: ...ntext_layer, cl, rtol=0.001, atol=0.001)      def test_block_sparse_context_layer(self):         model = BigBirdModel.from_pretrain...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...fig_class=BigBirdConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_fast_integration`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_fast_integration(self):         # fmt: off         input_ids = tor...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_fill_mask`

Occurrences: 1

Context: ...swer == ["BigBird", "global attention"])      def test_fill_mask(self):         tokenizer = BigBirdTokenizer.from_...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_for_change_to_full_attn`

Occurrences: 1

Context: ...eck_for_auto_padding(*config_and_inputs)      def test_for_change_to_full_attn(self):         self.model_tester.seq_length = 9  ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...heck_for_pretraining(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_for_pretraining`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_pretraining(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_inference_block_sparse_pretraining`

Occurrences: 1

Context: ...  )         # fmt: on         return ids      def test_inference_block_sparse_pretraining(self):         model = BigBirdForPreTraining.from...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_inference_full_pretraining`

Occurrences: 1

Context: ...lationship_logits, rtol=1e-4, atol=1e-4)      def test_inference_full_pretraining(self):         model = BigBirdForPreTraining.from...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_inference_question_answering`

Occurrences: 1

Context: ...pected_prediction, rtol=1e-4, atol=1e-4)      def test_inference_question_answering(self):         tokenizer = BigBirdTokenizer.from_...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_model_as_decoder`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_model_as_decoder(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_model_as_decoder_with_default_input_mask`

Occurrences: 1

Context: ...eck_model_as_decoder(*config_and_inputs)      def test_model_as_decoder_with_default_input_mask(self):         (             config,             ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...rad_hidden_states_attentions()      @slow     def test_model_from_pretrained(self):         model_name = "google/bigbird-rober...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_model_various_attn_type`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_model_various_attn_type(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...       encoder_attention_mask,         )      def test_retain_grad_hidden_states_attentions(self):         # bigbird cannot keep gradients in...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_tokenizer_inference`

Occurrences: 1

Context: ..., targeted_cl, rtol=0.0001, atol=0.0001)      def test_tokenizer_inference(self):         tokenizer = BigBirdTokenizer.from_...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass   @require_torch @slow class ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ig_bird import BigBirdTokenizer from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_big_bird.py_docs.md)

### `to_block_size`

Occurrences: 2

Context: ...rom_seq_length = seqlen         from_block_size = to_block_size = config.block_size          blocked_mask, band_m...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `to_blocked_mask`

Occurrences: 3

Context: ....block_size         )         from_blocked_mask = to_blocked_mask = blocked_mask          for i in range(config.num...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `to_mask`

Occurrences: 5

Context: ...size          blocked_mask, band_mask, from_mask, to_mask = model.create_masks_for_block_sparse_attn(      ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `to_seq_length`

Occurrences: 2

Context: ..., device=torch_device, dtype=torch.float)         to_seq_length = from_seq_length = seqlen         from_block_siz...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...       start_logits, end_logits = model(**inputs).to_tuple()          # fmt: off         target_start_logits...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `token_labels`

Occurrences: 22

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `token_type_ids`

Occurrences: 43

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `tokenization_big_bird`

Occurrences: 1

Context: ...port get_values from transformers.models.big_bird.tokenization_big_bird import BigBirdTokenizer from transformers.testing...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `torch`

Occurrences: 61

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MODEL_FOR...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `torch_device`

Occurrences: 44

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `transformers`

Occurrences: 9

Context: ... PyTorch BigBird model."""  import unittest  from transformers import BigBirdConfig, is_torch_available from tra...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...ers import BigBirdConfig, is_torch_available from transformers.models.auto import get_values from transformers.models.big_bi...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `transformers.models.big_bird.tokenization_big_bird`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.models.big_bird.tokenization_big_bird import BigBirdTokenizer from transformers.testing...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...okenization_big_bird import BigBirdTokenizer from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_big_bird.py_docs.md)

### `transpose_for_scores`

Occurrences: 3

Context: ...attention.self              query_layer = pointer.transpose_for_scores(pointer.query(hidden_states))             key_lay...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=256,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=256,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...g suite for the PyTorch BigBird model."""  import unittest  from transformers import BigBirdConfig, is_torch...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `use_bias`

Occurrences: 5

Context: ...4,         attention_type="block_sparse",         use_bias=True,         rescale_embeddings=False,         b...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...ttention_mask=encoder_attention_mask,             use_cache=True,         )         past_key_values = outputs...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...seq_length=128,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `value_layer`

Occurrences: 3

Context: ...or_scores(pointer.key(hidden_states))             value_layer = pointer.transpose_for_scores(pointer.value(hidd...

[View in documentation](test_modeling_big_bird.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_big_bird.py_docs.md)

