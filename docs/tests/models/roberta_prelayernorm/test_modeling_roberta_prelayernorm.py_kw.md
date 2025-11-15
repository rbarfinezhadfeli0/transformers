# Keywords: test_modeling_roberta_prelayernorm.py

**File**: `tests/models/roberta_prelayernorm/test_modeling_roberta_prelayernorm.py`
**Keywords extracted**: 190

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `DataCollatorWithFlattening`

Occurrences: 2

Context: ...ort torch      from transformers import (         DataCollatorWithFlattening,         RobertaPreLayerNormForCausalLM,         ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `RobertaModelTest`

Occurrences: 13

Context: ...d from tests.models.roberta.test_modeling_roberta.RobertaModelTest.setUp with Roberta->RobertaPreLayerNorm     def s...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `RobertaModelTester`

Occurrences: 1

Context: ...d from tests.models.roberta.test_modeling_roberta.RobertaModelTester with Roberta->RobertaPreLayerNorm class RobertaPr...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `RobertaPreLayerNorm`

Occurrences: 4

Context: ...modeling_roberta.RobertaModelTester with Roberta->RobertaPreLayerNorm class RobertaPreLayerNormModelTester:     def __i...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `RobertaPreLayerNormConfig`

Occurrences: 3

Context: ...empfile import unittest  from transformers import RobertaPreLayerNormConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `RobertaPreLayerNormEmbeddings`

Occurrences: 6

Context: ...prelayernorm.modeling_roberta_prelayernorm import RobertaPreLayerNormEmbeddings   # Copied from tests.models.roberta.test_modelin...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `RobertaPreLayerNormForMultipleChoice`

Occurrences: 3

Context: ...,         RobertaPreLayerNormForMaskedLM,         RobertaPreLayerNormForMultipleChoice,         RobertaPreLayerNormForQuestionAnswering,...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `RobertaPreLayerNormForQuestionAnswering`

Occurrences: 4

Context: ...    RobertaPreLayerNormForMultipleChoice,         RobertaPreLayerNormForQuestionAnswering,         RobertaPreLayerNormForSequenceClassifica...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `RobertaPreLayerNormForSequenceClassification`

Occurrences: 4

Context: ... RobertaPreLayerNormForQuestionAnswering,         RobertaPreLayerNormForSequenceClassification,         RobertaPreLayerNormForTokenClassificatio...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `RobertaPreLayerNormForTokenClassification`

Occurrences: 4

Context: ...rtaPreLayerNormForSequenceClassification,         RobertaPreLayerNormForTokenClassification,         RobertaPreLayerNormModel,     )     from...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `RobertaPreLayerNormModel`

Occurrences: 7

Context: ...obertaPreLayerNormForTokenClassification,         RobertaPreLayerNormModel,     )     from transformers.models.roberta_prela...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `RobertaPreLayerNormModelIntegrationTest`

Occurrences: 1

Context: ...dfree, rtol=tol, atol=tol)   @require_torch class RobertaPreLayerNormModelIntegrationTest(TestCasePlus):     @slow     def test_inference_m...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `RobertaPreLayerNormModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class RobertaPreLayerNormModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `RobertaPreLayerNormModelTester`

Occurrences: 2

Context: ...delTester with Roberta->RobertaPreLayerNorm class RobertaPreLayerNormModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... position ids as input              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ..._available from transformers.testing_utils import TestCasePlus, require_torch, slow, torch_device  from ...gener...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...orm class RobertaPreLayerNormModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `add_cross_attention`

Occurrences: 2

Context: ...    encoder_attention_mask,     ):         config.add_cross_attention = True         model = RobertaPreLayerNormModel(c...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...attn",         }          for model_class in self.all_generative_model_classes:             if attn_implementation != "eager" an...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             RobertaPreLayerNormForC...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `as_tensor`

Occurrences: 3

Context: ...eddings(config=config)          input_ids = torch.as_tensor([[12, 31, 13, model.padding_idx]])         expect...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...torch.bfloat16).eps                 torch.testing.assert_close(logits_padded, logits_padfree, rtol=tol, atol=tol...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `attention_mask`

Occurrences: 22

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `attention_mask_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...h.eq(position_ids, expected_positions)))      def attention_mask_padding_matches_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwarg...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `attn_implementation`

Occurrences: 6

Context: ...hes_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         """ ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `batch_size`

Occurrences: 25

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `choice_labels`

Occurrences: 17

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `config_and_inputs`

Occurrences: 18

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=RobertaPreLayerNormConfig, hidden_size=37)      #...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...RobertaPreLayerNormModelTester(self)         self.config_tester = ConfigTester(self, config_class=RobertaPreLayer...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `create_and_check_for_causal_lm`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_for_causal_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_for_masked_lm(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...pe, (self.batch_size, self.num_choices))      def create_and_check_for_question_answering(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_token_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...       encoder_attention_mask,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `create_and_check_model_as_decoder`

Occurrences: 3

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_model_as_decoder(         self,         config,         input_ids,...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 1

Context: ...     position_ids = RobertaPreLayerNormEmbeddings.create_position_ids_from_input_ids(input_ids, model.padding_idx)         self.assert...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 1

Context: ...gle_positions])         position_ids = embeddings.create_position_ids_from_inputs_embeds(inputs_embeds, embeddings.padding_idx)         se...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `data_collator`

Occurrences: 2

Context: ... add position_ids + fa_kwargs                     data_collator = DataCollatorWithFlattening(return_tensors="pt",...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `dummy_attention_mask`

Occurrences: 6

Context: ...ts_dict["attention_mask"].flip(1)                 dummy_attention_mask = inputs_dict["attention_mask"]                 d...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `dummy_input_ids`

Occurrences: 5

Context: ... have enough positions for generation             dummy_input_ids = inputs_dict["input_ids"]             if hasattr...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `encoder_attention_mask`

Occurrences: 15

Context: ...size, self.seq_length, self.hidden_size])         encoder_attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `encoder_hidden_states`

Occurrences: 17

Context: ...nputs()          config.is_decoder = True         encoder_hidden_states = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `expected_positions`

Occurrences: 6

Context: ...tensor([[12, 31, 13, model.padding_idx]])         expected_positions = torch.as_tensor(             [[0 + model.paddin...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...             output = model(input_ids)[0]         expected_shape = torch.Size((1, 11, 50265))         self.assertE...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `expected_single_positions`

Occurrences: 3

Context: ...    inputs_embeds = torch.empty(2, 4, 30)         expected_single_positions = [             0 + embeddings.padding_idx + 1,  ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `fa_kwargs`

Occurrences: 4

Context: ...tion_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         """         Overwrit...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...m_m0.15"         model = RobertaPreLayerNormModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ..._range=self.initializer_range,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ..._input_ids[~dummy_attention_mask.bool()] = config.get_text_config().pad_token_id                  # Main difference...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... on position ids.         """         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...            output_hidden_states=True,         )["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `ids_tensor`

Occurrences: 10

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `input_ids`

Occurrences: 46

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `input_mask`

Occurrences: 29

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `inputs_dict`

Occurrences: 18

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...rtaPreLayerNormEmbeddings(config=config)          inputs_embeds = torch.empty(2, 4, 30)         expected_single_p...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...ons and # limitations under the License.   import inspect import tempfile import unittest  from transformer...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ... self.prepare_config_and_inputs()          config.is_decoder = True         encoder_hidden_states = floats_ten...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...fig_and_inputs_for_common()             if config.is_encoder_decoder:                 self.skipTest("Model is an encod...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...                   k: t.to(torch_device) if torch.is_tensor(t) else t for k, t in batch.items()              ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...om transformers import RobertaPreLayerNormConfig, is_torch_available from transformers.testing_utils import TestCasePl...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `logits_padded`

Occurrences: 2

Context: ...ee_inputs_dict, use_cache=False)                  logits_padded = res_padded.logits[dummy_attention_mask.bool()] ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `logits_padfree`

Occurrences: 2

Context: ...gits[dummy_attention_mask.bool()]                 logits_padfree = res_padfree.logits[0]                  # accept...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...chitecture does not support attentions")          max_new_tokens = 30         support_flag = {             "sdpa":...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `model_class`

Occurrences: 9

Context: ...": "_supports_flash_attn",         }          for model_class in self.all_generative_model_classes:            ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "andreasmadsen/efficient_mlm_m0.15"         mod...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     model_split_percents = [0.5, 0.8, 0.9]      # Overwriting to add `is_d...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `model_tester`

Occurrences: 22

Context: ...rtaPreLayerNorm     def setUp(self):         self.model_tester = RobertaPreLayerNormModelTester(self)         se...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `modeling_roberta_prelayernorm`

Occurrences: 1

Context: ...    from transformers.models.roberta_prelayernorm.modeling_roberta_prelayernorm import RobertaPreLayerNormEmbeddings   # Copied f...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...         next_tokens = next_tokens * mask         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `next_tokens`

Occurrences: 7

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ..., 12695, 69, 46078, 1588, 2]])         with torch.no_grad():             output = model(input_ids)[0]      ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(             next_input_ids,             ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...tates=True,         )["hidden_states"][0]         output_from_past = model(             next_tokens,             att...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...ttention_mask=encoder_attention_mask,             output_hidden_states=True,         )["hidden_states"][0]         outpu...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...with pad token         mask = input_ids.ne(config.pad_token_id).long()         input_ids = input_ids * mask     ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `padding_idx`

Occurrences: 13

Context: ...g position index is RobertaPreLayerNormEmbeddings.padding_idx + 1         """         config = self.model_teste...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `padfree_inputs_dict`

Occurrences: 3

Context: ...tch = data_collator(features)                     padfree_inputs_dict = {                         k: t.to(torch_device)...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...sk,             use_cache=True,         )         past_key_values = outputs.past_key_values          # create hypot...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": R...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `position_ids`

Occurrences: 15

Context: ...g_idx + 1, model.padding_idx]]         )          position_ids = RobertaPreLayerNormEmbeddings.create_position_i...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 5

Context: ...g.vocab_size = 300         return config      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 2

Context: ...   # Overwriting to add `is_decoder` flag     def prepare_config_and_inputs_for_generate(self, batch_size=2):         config, inputs = sup...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...m transformers.testing_utils import TestCasePlus, require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `res_padded`

Occurrences: 2

Context: ...ed SDPA/flex/eager attention path                 res_padded = model(**inputs_dict, use_cache=False)          ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `res_padfree`

Occurrences: 2

Context: ...l(**inputs_dict, use_cache=False)                 res_padfree = model(**padfree_inputs_dict, use_cache=False)  ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `return_flash_attn_kwargs`

Occurrences: 1

Context: ...= DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)                     batch = data_collator(f...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       data_collator = DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)             ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `roberta_prelayernorm`

Occurrences: 1

Context: ...ayerNormModel,     )     from transformers.models.roberta_prelayernorm.modeling_roberta_prelayernorm import RobertaPreLa...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      # Copied from tests.models.roberta.test_mo...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # Drop all keys exce...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `seq_length`

Occurrences: 16

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `sequence_labels`

Occurrences: 18

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...ls.roberta.test_modeling_roberta.RobertaModelTest.setUp with Roberta->RobertaPreLayerNorm     def setUp(s...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `support_flag`

Occurrences: 2

Context: ...attentions")          max_new_tokens = 30         support_flag = {             "sdpa": "_supports_sdpa",        ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ations under the License.   import inspect import tempfile import unittest  from transformers import Roberta...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...ls.roberta.test_modeling_roberta.RobertaModelTest.test_config     def test_config(self):         self.config_te...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...ls.roberta.test_modeling_roberta.RobertaModelTest.test_create_position_ids_from_inputs_embeds with Roberta->RobertaPreLayerNorm     def test_cr...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_create_position_ids_respects_padding_index`

Occurrences: 2

Context: ...ls.roberta.test_modeling_roberta.RobertaModelTest.test_create_position_ids_respects_padding_index with Roberta->RobertaPreLayerNorm     def test_cr...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 2

Context: ...ls.roberta.test_modeling_roberta.RobertaModelTest.test_decoder_model_past_with_large_inputs     def test_decoder_model_past_with_large_inputs...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_for_causal_lm`

Occurrences: 2

Context: ...ls.roberta.test_modeling_roberta.RobertaModelTest.test_for_causal_lm     def test_for_causal_lm(self):         config_...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_for_masked_lm`

Occurrences: 2

Context: ...ls.roberta.test_modeling_roberta.RobertaModelTest.test_for_masked_lm     def test_for_masked_lm(self):         config_...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 2

Context: ...ls.roberta.test_modeling_roberta.RobertaModelTest.test_for_multiple_choice     def test_for_multiple_choice(self):         c...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_for_question_answering`

Occurrences: 2

Context: ...ls.roberta.test_modeling_roberta.RobertaModelTest.test_for_question_answering     def test_for_question_answering(self):       ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_for_token_classification`

Occurrences: 2

Context: ...ls.roberta.test_modeling_roberta.RobertaModelTest.test_for_token_classification     def test_for_token_classification(self):     ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_inference_masked_lm`

Occurrences: 1

Context: ...lIntegrationTest(TestCasePlus):     @slow     def test_inference_masked_lm(self):         model = RobertaPreLayerNormForMask...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-4, atol=1e-4)      @slow     def test_inference_no_head(self):         model = RobertaPreLayerNormModel.f...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...ls.roberta.test_modeling_roberta.RobertaModelTest.test_model     def test_model(self):         config_and_inpu...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_model_as_decoder`

Occurrences: 2

Context: ...ls.roberta.test_modeling_roberta.RobertaModelTest.test_model_as_decoder     def test_model_as_decoder(self):         conf...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_model_as_decoder_with_default_input_mask`

Occurrences: 2

Context: ...ls.roberta.test_modeling_roberta.RobertaModelTest.test_model_as_decoder_with_default_input_mask     def test_model_as_decoder_with_default_input_...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ..._answering(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "andreasmadsen/effici...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_modeling_roberta`

Occurrences: 14

Context: ...rmEmbeddings   # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTester with Roberta->RobertaPreLayerN...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rNormConfig, is_torch_available from transformers.testing_utils import TestCasePlus, require_torch, slow, torch_d...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tests.models.roberta.test_modeling_roberta.RobertaModelTest.setUp`

Occurrences: 1

Context: ...         return config, inputs      # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTest.setUp with Roberta->RobertaPreLayerNorm     def setUp(s...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_config`

Occurrences: 1

Context: ...yerNormConfig, hidden_size=37)      # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_config     def test_config(self):         self.config_te...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_create_position_ids_from_inputs_embeds`

Occurrences: 1

Context: ...ion_ids, expected_positions)))      # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_create_position_ids_from_inputs_embeds with Roberta->RobertaPreLayerNorm     def test_cr...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_create_position_ids_respects_padding_index`

Occurrences: 1

Context: ...   self.assertIsNotNone(model)      # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_create_position_ids_respects_padding_index with Roberta->RobertaPreLayerNorm     def test_cr...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ..._causal_lm(*config_and_inputs)      # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_decoder_model_past_with_large_inputs     def test_decoder_model_past_with_large_inputs...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_for_causal_lm`

Occurrences: 1

Context: ...oder_attention_mask,         )      # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_for_causal_lm     def test_for_causal_lm(self):         config_...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_for_masked_lm`

Occurrences: 1

Context: ...rge_inputs(*config_and_inputs)      # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_for_masked_lm     def test_for_masked_lm(self):         config_...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_for_multiple_choice`

Occurrences: 1

Context: ...sification(*config_and_inputs)      # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_for_multiple_choice     def test_for_multiple_choice(self):         c...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_for_question_answering`

Occurrences: 1

Context: ...ple_choice(*config_and_inputs)      # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_for_question_answering     def test_for_question_answering(self):       ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_for_token_classification`

Occurrences: 1

Context: ..._masked_lm(*config_and_inputs)      # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_for_token_classification     def test_for_token_classification(self):     ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_model`

Occurrences: 1

Context: ...nfig_tester.run_common_tests()      # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_model     def test_model(self):         config_and_inpu...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_model_as_decoder`

Occurrences: 1

Context: ...heck_model(*config_and_inputs)      # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_model_as_decoder     def test_model_as_decoder(self):         conf...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_model_as_decoder_with_default_input_mask`

Occurrences: 1

Context: ...as_decoder(*config_and_inputs)      # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTest.test_model_as_decoder_with_default_input_mask     def test_model_as_decoder_with_default_input_...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `tests.models.roberta.test_modeling_roberta.RobertaModelTester`

Occurrences: 1

Context: ...ort RobertaPreLayerNormEmbeddings   # Copied from tests.models.roberta.test_modeling_roberta.RobertaModelTester with Roberta->RobertaPreLayerNorm class RobertaPr...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `token_labels`

Occurrences: 19

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `token_type_ids`

Occurrences: 38

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `torch`

Occurrences: 28

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         DataColla...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...g_utils import TestCasePlus, require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ort inspect import tempfile import unittest  from transformers import RobertaPreLayerNormConfig, is_torch_availa...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `transformers.models.roberta_prelayernorm.modeling_roberta_prelayernorm`

Occurrences: 1

Context: ...         RobertaPreLayerNormModel,     )     from transformers.models.roberta_prelayernorm.modeling_roberta_prelayernorm import RobertaPreLayerNormEmbeddings   # Copied f...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...obertaPreLayerNormConfig, is_torch_available from transformers.testing_utils import TestCasePlus, require_torch, slow, torch_d...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... License.   import inspect import tempfile import unittest  from transformers import RobertaPreLayerNormConf...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...ttention_mask=encoder_attention_mask,             use_cache=True,         )         past_key_values = outputs...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_roberta_prelayernorm.py_docs.md)

