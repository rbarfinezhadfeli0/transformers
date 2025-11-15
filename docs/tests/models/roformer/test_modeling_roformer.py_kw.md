# Keywords: test_modeling_roformer.py

**File**: `tests/models/roformer/test_modeling_roformer.py`
**Keywords extracted**: 160

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_roformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_roformer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_roformer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch RoFormer model."""  import copy import unittest  ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `RoFormer`

Occurrences: 1

Context: ...der the License. """Testing suite for the PyTorch RoFormer model."""  import copy import unittest  from tran...

[View in documentation](test_modeling_roformer.py_docs.md)

### `RoFormerConfig`

Occurrences: 3

Context: ...rt copy import unittest  from transformers import RoFormerConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_roformer.py_docs.md)

### `RoFormerForMultipleChoice`

Occurrences: 3

Context: ...ForCausalLM,         RoFormerForMaskedLM,         RoFormerForMultipleChoice,         RoFormerForQuestionAnswering,         Ro...

[View in documentation](test_modeling_roformer.py_docs.md)

### `RoFormerForQuestionAnswering`

Occurrences: 4

Context: ...kedLM,         RoFormerForMultipleChoice,         RoFormerForQuestionAnswering,         RoFormerForSequenceClassification,      ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `RoFormerForSequenceClassification`

Occurrences: 5

Context: ...ce,         RoFormerForQuestionAnswering,         RoFormerForSequenceClassification,         RoFormerForTokenClassification,         ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `RoFormerForTokenClassification`

Occurrences: 4

Context: ...       RoFormerForSequenceClassification,         RoFormerForTokenClassification,         RoFormerModel,     )     from transforme...

[View in documentation](test_modeling_roformer.py_docs.md)

### `RoFormerModel`

Occurrences: 6

Context: ...,         RoFormerForTokenClassification,         RoFormerModel,     )     from transformers.models.roformer.mode...

[View in documentation](test_modeling_roformer.py_docs.md)

### `RoFormerModelIntegrationTest`

Occurrences: 1

Context: ..._false(self):         pass   @require_torch class RoFormerModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_roformer.py_docs.md)

### `RoFormerModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class RoFormerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_roformer.py_docs.md)

### `RoFormerModelTester`

Occurrences: 2

Context: ...ormerSinusoidalPositionalEmbedding,     )   class RoFormerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `RoFormerSelfAttention`

Occurrences: 2

Context: ...odels.roformer.modeling_roformer import (         RoFormerSelfAttention,         RoFormerSinusoidalPositionalEmbedding,  ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `RoFormerSelfAttentionRotaryPositionEmbeddingTest`

Occurrences: 1

Context: ...:\n{weights}\n",         )   @require_torch class RoFormerSelfAttentionRotaryPositionEmbeddingTest(unittest.TestCase):     tolerance = 1e-4      def...

[View in documentation](test_modeling_roformer.py_docs.md)

### `RoFormerSinusoidalPositionalEmbedding`

Occurrences: 4

Context: ...r import (         RoFormerSelfAttention,         RoFormerSinusoidalPositionalEmbedding,     )   class RoFormerModelTester:     def __ini...

[View in documentation](test_modeling_roformer.py_docs.md)

### `RoFormerSinusoidalPositionalEmbeddingTest`

Occurrences: 1

Context: ...ice, rtol=1e-4, atol=1e-4)   @require_torch class RoFormerSinusoidalPositionalEmbeddingTest(unittest.TestCase):     tolerance = 1e-4      def...

[View in documentation](test_modeling_roformer.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...dding,     )   class RoFormerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_roformer.py_docs.md)

### `add_cross_attention`

Occurrences: 2

Context: ...    encoder_attention_mask,     ):         config.add_cross_attention = True         model = RoFormerModel(config)     ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...smatches when using `generate` -- TODO @gante     all_generative_model_classes = ()     pipeline_model_mapping = (         {    ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             RoFormerModel,         ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `apply_rotary_position_embeddings`

Occurrences: 1

Context: ...   query_layer, key_layer = RoFormerSelfAttention.apply_rotary_position_embeddings(             sinusoidal_pos, query_layer, key_lay...

[View in documentation](test_modeling_roformer.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...9003, -0.8404]]]         )          torch.testing.assert_close(output[:, :3, :3], expected_slice, rtol=1e-4, ato...

[View in documentation](test_modeling_roformer.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_roformer.py_docs.md)

### `choice_labels`

Occurrences: 18

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_roformer.py_docs.md)

### `config_and_inputs`

Occurrences: 20

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=RoFormerConfig, hidden_size=37)      def test_con...

[View in documentation](test_modeling_roformer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = RoFormerModelTester(self)         self.config_tester = ConfigTester(self, config_class=RoFormerConfig,...

[View in documentation](test_modeling_roformer.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_roformer.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_roformer.py_docs.md)

### `create_and_check_for_generate_causal_lm`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_generate_causal_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_roformer.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...ast_cache == output_without_past_cache))      def create_and_check_for_masked_lm(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roformer.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roformer.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_for_question_answering(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roformer.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_for_sequence_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roformer.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roformer.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...       encoder_attention_mask,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roformer.py_docs.md)

### `create_and_check_model_as_decoder`

Occurrences: 3

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_model_as_decoder(         self,         config,         input_ids,...

[View in documentation](test_modeling_roformer.py_docs.md)

### `create_weight`

Occurrences: 3

Context: ..., embedding_dim=6)         emb1.weight.copy_(emb1.create_weight())         emb1 = emb1.to(torch_device)         e...

[View in documentation](test_modeling_roformer.py_docs.md)

### `desired_key_layer`

Occurrences: 3

Context: ...             ]         ).to(torch_device)         desired_key_layer = torch.tensor(             [                 [0....

[View in documentation](test_modeling_roformer.py_docs.md)

### `desired_query_layer`

Occurrences: 3

Context: ...al_pos, query_layer, key_layer         )          desired_query_layer = torch.tensor(             [                 [0....

[View in documentation](test_modeling_roformer.py_docs.md)

### `desired_weights`

Occurrences: 6

Context: ...vice)         emb = emb1(input_ids.shape)         desired_weights = torch.tensor(             [[0.0000, 0.0000, 0.0...

[View in documentation](test_modeling_roformer.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...       input_ids[:1], num_beams=2, max_length=15, do_sample=True, use_cache=False         )         torch.man...

[View in documentation](test_modeling_roformer.py_docs.md)

### `embed_positions`

Occurrences: 6

Context: ... 16, 64) / 100         ).to(torch_device)         embed_positions = RoFormerSinusoidalPositionalEmbedding(num_posit...

[View in documentation](test_modeling_roformer.py_docs.md)

### `embedding_dim`

Occurrences: 3

Context: ...merSinusoidalPositionalEmbedding(num_positions=6, embedding_dim=6)         emb1.weight.copy_(emb1.create_weight()...

[View in documentation](test_modeling_roformer.py_docs.md)

### `encoder_attention_mask`

Occurrences: 14

Context: ...size, self.seq_length, self.hidden_size])         encoder_attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 16

Context: ...nputs()          config.is_decoder = True         encoder_hidden_states = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_roformer.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_roformer.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_roformer.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...ce vocab size         vocab_size = 50000          expected_shape = torch.Size((1, 6, vocab_size))         self.ass...

[View in documentation](test_modeling_roformer.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...values below with what was printed above.         expected_slice = torch.tensor(             [[[-0.1205, -1.0265, ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_roformer.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...rmer_chinese_small"         model = RoFormerModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_roformer.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_roformer.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...            output_hidden_states=True,         )["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `ids_tensor`

Occurrences: 10

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_roformer.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_roformer.py_docs.md)

### `input_ids`

Occurrences: 38

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `input_mask`

Occurrences: 30

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_roformer.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_roformer.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_roformer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...nittest  from transformers import RoFormerConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_roformer.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_roformer.py_docs.md)

### `key_layer`

Occurrences: 5

Context: ... 16, 64) / 100         ).to(torch_device)         key_layer = (             -torch.arange(2 * 12 * 16 * 64, d...

[View in documentation](test_modeling_roformer.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_roformer.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...fig=config).to(torch_device).eval()         torch.manual_seed(0)         output_without_past_cache = model.gene...

[View in documentation](test_modeling_roformer.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...generate(             input_ids[:1], num_beams=2, max_length=15, do_sample=True, use_cache=False         )    ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_roformer.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "junnyu/roformer_chinese_small"         model =...

[View in documentation](test_modeling_roformer.py_docs.md)

### `model_tester`

Occurrences: 21

Context: ... else {}     )      def setUp(self):         self.model_tester = RoFormerModelTester(self)         self.config_t...

[View in documentation](test_modeling_roformer.py_docs.md)

### `modeling_roformer`

Occurrences: 1

Context: ...odel,     )     from transformers.models.roformer.modeling_roformer import (         RoFormerSelfAttention,         R...

[View in documentation](test_modeling_roformer.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_roformer.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_roformer.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_roformer.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_roformer.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `next_tokens`

Occurrences: 4

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_roformer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...h.tensor([[0, 1, 2, 3, 4, 5]])         with torch.no_grad():             output = model(input_ids)[0]      ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_roformer.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...ache = model.generate(             input_ids[:1], num_beams=2, max_length=15, do_sample=True, use_cache=False...

[View in documentation](test_modeling_roformer.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_roformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_roformer.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...     emb1 = RoFormerSinusoidalPositionalEmbedding(num_positions=6, embedding_dim=6)         emb1.weight.copy_(emb...

[View in documentation](test_modeling_roformer.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(             next_input_ids,             ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_roformer.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...tates=True,         )["hidden_states"][0]         output_from_past = model(             next_tokens,             att...

[View in documentation](test_modeling_roformer.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_roformer.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...ttention_mask=encoder_attention_mask,             output_hidden_states=True,         )["hidden_states"][0]         outpu...

[View in documentation](test_modeling_roformer.py_docs.md)

### `output_with_past_cache`

Occurrences: 2

Context: ...se         )         torch.manual_seed(0)         output_with_past_cache = model.generate(input_ids[:1], num_beams=2, max_...

[View in documentation](test_modeling_roformer.py_docs.md)

### `output_without_past_cache`

Occurrences: 2

Context: ...vice).eval()         torch.manual_seed(0)         output_without_past_cache = model.generate(             input_ids[:1], num_...

[View in documentation](test_modeling_roformer.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...sk,             use_cache=True,         )         past_key_values = outputs.past_key_values          # create hypot...

[View in documentation](test_modeling_roformer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... @gante     all_generative_model_classes = ()     pipeline_model_mapping = (         {             "feature-extraction": R...

[View in documentation](test_modeling_roformer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_roformer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_roformer.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 4

Context: ..._range=self.initializer_range,         )      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `query_layer`

Occurrences: 5

Context: ...on_embeddings(self):         # 2,12,16,64         query_layer = (             torch.arange(2 * 12 * 16 * 64, dt...

[View in documentation](test_modeling_roformer.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_roformer.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_roformer.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_roformer.py_docs.md)

### `roformer_chinese_base`

Occurrences: 1

Context: ...del = RoFormerForMaskedLM.from_pretrained("junnyu/roformer_chinese_base")         input_ids = torch.tensor([[0, 1, 2, 3, ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `roformer_chinese_small`

Occurrences: 1

Context: ...om_pretrained(self):         model_name = "junnyu/roformer_chinese_small"         model = RoFormerModel.from_pretrained(mo...

[View in documentation](test_modeling_roformer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_roformer.py_docs.md)

### `seq_length`

Occurrences: 15

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_roformer.py_docs.md)

### `sequence_labels`

Occurrences: 20

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_roformer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = RoFormerModelT...

[View in documentation](test_modeling_roformer.py_docs.md)

### `sinusoidal_pos`

Occurrences: 2

Context: ...itions = embed_positions.to(torch_device)         sinusoidal_pos = embed_positions([2, 16, 768])[None, None, :, :]...

[View in documentation](test_modeling_roformer.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_apply_rotary_position_embeddings`

Occurrences: 1

Context: ...unittest.TestCase):     tolerance = 1e-4      def test_apply_rotary_position_embeddings(self):         # 2,12,16,64         query_layer =...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_basic`

Occurrences: 1

Context: ...unittest.TestCase):     tolerance = 1e-4      def test_basic(self):         input_ids = torch.tensor([[4, 10]]...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ig_class=RoFormerConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_for_generate_causal_lm`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_generate_causal_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ...r_generate_causal_lm(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_inference_masked_lm`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_masked_lm(self):         model = RoFormerForMaskedLM.from_p...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_model_as_decoder`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_model_as_decoder(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_model_as_decoder_with_default_input_mask`

Occurrences: 1

Context: ...eck_model_as_decoder(*config_and_inputs)      def test_model_as_decoder_with_default_input_mask(self):         (             config,             ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...oder_attention_mask,         )      @slow     def test_model_from_pretrained(self):         model_name = "junnyu/roformer_chin...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_positional_emb_weights_against_roformer`

Occurrences: 1

Context: ...d_weights}\ngot:\n{emb[0]}\n",         )      def test_positional_emb_weights_against_roformer(self):         desired_weights = torch.tensor(   ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass   @require_torch class RoForm...

[View in documentation](test_modeling_roformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ormerConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_roformer.py_docs.md)

### `token_labels`

Occurrences: 19

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_roformer.py_docs.md)

### `token_type_ids`

Occurrences: 39

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `torch`

Occurrences: 26

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         RoFormerF...

[View in documentation](test_modeling_roformer.py_docs.md)

### `torch_device`

Occurrences: 23

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_roformer.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...rmer model."""  import copy import unittest  from transformers import RoFormerConfig, is_torch_available from tr...

[View in documentation](test_modeling_roformer.py_docs.md)

### `transformers.models.roformer.modeling_roformer`

Occurrences: 1

Context: ...sification,         RoFormerModel,     )     from transformers.models.roformer.modeling_roformer import (         RoFormerSelfAttention,         R...

[View in documentation](test_modeling_roformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rs import RoFormerConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_roformer.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_roformer.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_roformer.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...he PyTorch RoFormer model."""  import copy import unittest  from transformers import RoFormerConfig, is_torc...

[View in documentation](test_modeling_roformer.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...[:1], num_beams=2, max_length=15, do_sample=True, use_cache=False         )         torch.manual_seed(0)     ...

[View in documentation](test_modeling_roformer.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_roformer.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_roformer.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_roformer.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_roformer.py_docs.md)

