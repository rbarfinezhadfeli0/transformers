# Keywords: test_modeling_roberta.py

**File**: `tests/models/roberta/test_modeling_roberta.py`
**Keywords extracted**: 189

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...unittest  import pytest  from transformers import AutoTokenizer, RobertaConfig, is_torch_available from transform...

[View in documentation](test_modeling_roberta.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_roberta.py_docs.md)

### `DataCollatorWithFlattening`

Occurrences: 2

Context: ...ort torch      from transformers import (         DataCollatorWithFlattening,         RobertaForCausalLM,         RobertaForMa...

[View in documentation](test_modeling_roberta.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_roberta.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_roberta.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_roberta.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `RobertaConfig`

Occurrences: 3

Context: ...t pytest  from transformers import AutoTokenizer, RobertaConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_roberta.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 6

Context: ...ansformers.models.roberta.modeling_roberta import RobertaEmbeddings     from transformers.pytorch_utils import is_tor...

[View in documentation](test_modeling_roberta.py_docs.md)

### `RobertaForMultipleChoice`

Occurrences: 3

Context: ...aForCausalLM,         RobertaForMaskedLM,         RobertaForMultipleChoice,         RobertaForQuestionAnswering,         Rob...

[View in documentation](test_modeling_roberta.py_docs.md)

### `RobertaForQuestionAnswering`

Occurrences: 4

Context: ...skedLM,         RobertaForMultipleChoice,         RobertaForQuestionAnswering,         RobertaForSequenceClassification,       ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `RobertaForSequenceClassification`

Occurrences: 5

Context: ...ice,         RobertaForQuestionAnswering,         RobertaForSequenceClassification,         RobertaForTokenClassification,         R...

[View in documentation](test_modeling_roberta.py_docs.md)

### `RobertaForTokenClassification`

Occurrences: 4

Context: ...        RobertaForSequenceClassification,         RobertaForTokenClassification,         RobertaModel,     )     from transformer...

[View in documentation](test_modeling_roberta.py_docs.md)

### `RobertaModel`

Occurrences: 7

Context: ...n,         RobertaForTokenClassification,         RobertaModel,     )     from transformers.models.roberta.model...

[View in documentation](test_modeling_roberta.py_docs.md)

### `RobertaModelIntegrationTest`

Occurrences: 1

Context: ...dfree, rtol=tol, atol=tol)   @require_torch class RobertaModelIntegrationTest(TestCasePlus):     @slow     def test_inference_m...

[View in documentation](test_modeling_roberta.py_docs.md)

### `RobertaModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class RobertaModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_roberta.py_docs.md)

### `RobertaModelTester`

Occurrences: 2

Context: ...INY = "sshleifer/tiny-distilroberta-base"   class RobertaModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... position ids as input              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_roberta.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ..._available from transformers.testing_utils import TestCasePlus, require_torch, slow, torch_device  from ...gener...

[View in documentation](test_modeling_roberta.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...roberta-base"   class RobertaModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_roberta.py_docs.md)

### `add_cross_attention`

Occurrences: 2

Context: ...    encoder_attention_mask,     ):         config.add_cross_attention = True         model = RobertaModel(config)      ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...attn",         }          for model_class in self.all_generative_model_classes:             if attn_implementation != "eager" an...

[View in documentation](test_modeling_roberta.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             RobertaForCausalLM,    ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `as_tensor`

Occurrences: 3

Context: ...eddings(config=config)          input_ids = torch.as_tensor([[12, 31, 13, model.padding_idx]])         expect...

[View in documentation](test_modeling_roberta.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...torch.bfloat16).eps                 torch.testing.assert_close(logits_padded, logits_padfree, rtol=tol, atol=tol...

[View in documentation](test_modeling_roberta.py_docs.md)

### `attention_mask`

Occurrences: 25

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `attention_mask_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...h.eq(position_ids, expected_positions)))      def attention_mask_padding_matches_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwarg...

[View in documentation](test_modeling_roberta.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `attn_implementation`

Occurrences: 9

Context: ...hes_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         """ ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `batch_size`

Occurrences: 25

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_roberta.py_docs.md)

### `choice_labels`

Occurrences: 17

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_roberta.py_docs.md)

### `config_and_inputs`

Occurrences: 18

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=RobertaConfig, hidden_size=37)      def test_conf...

[View in documentation](test_modeling_roberta.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...el_tester = RobertaModelTester(self)         self.config_tester = ConfigTester(self, config_class=RobertaConfig, ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_roberta.py_docs.md)

### `create_and_check_for_causal_lm`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_for_causal_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_roberta.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_for_masked_lm(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roberta.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roberta.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...pe, (self.batch_size, self.num_choices))      def create_and_check_for_question_answering(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roberta.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_token_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roberta.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...       encoder_attention_mask,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_roberta.py_docs.md)

### `create_and_check_model_as_decoder`

Occurrences: 3

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_model_as_decoder(         self,         config,         input_ids,...

[View in documentation](test_modeling_roberta.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 1

Context: ...      )          position_ids = RobertaEmbeddings.create_position_ids_from_input_ids(input_ids, model.padding_idx)         self.assert...

[View in documentation](test_modeling_roberta.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 1

Context: ...gle_positions])         position_ids = embeddings.create_position_ids_from_inputs_embeds(inputs_embeds, embeddings.padding_idx)         se...

[View in documentation](test_modeling_roberta.py_docs.md)

### `data_collator`

Occurrences: 2

Context: ... add position_ids + fa_kwargs                     data_collator = DataCollatorWithFlattening(return_tensors="pt",...

[View in documentation](test_modeling_roberta.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...retrained(             roberta_model,             device_map=device,             attn_implementation=attn_impl...

[View in documentation](test_modeling_roberta.py_docs.md)

### `dummy_attention_mask`

Occurrences: 6

Context: ...ts_dict["attention_mask"].flip(1)                 dummy_attention_mask = inputs_dict["attention_mask"]                 d...

[View in documentation](test_modeling_roberta.py_docs.md)

### `dummy_input_ids`

Occurrences: 5

Context: ... have enough positions for generation             dummy_input_ids = inputs_dict["input_ids"]             if hasattr...

[View in documentation](test_modeling_roberta.py_docs.md)

### `eager_predicted_mask`

Occurrences: 3

Context: ...          logits = model(**inputs).logits         eager_predicted_mask = tokenizer.decode(logits[0, 6].topk(5).indices) ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `encoder_attention_mask`

Occurrences: 15

Context: ...size, self.seq_length, self.hidden_size])         encoder_attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `encoder_hidden_states`

Occurrences: 17

Context: ...nputs()          config.is_decoder = True         encoder_hidden_states = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_roberta.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_roberta.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_roberta.py_docs.md)

### `expected_positions`

Occurrences: 6

Context: ...tensor([[12, 31, 13, model.padding_idx]])         expected_positions = torch.as_tensor(             [[0 + model.paddin...

[View in documentation](test_modeling_roberta.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...             output = model(input_ids)[0]         expected_shape = torch.Size((1, 11, 50265))         self.assertE...

[View in documentation](test_modeling_roberta.py_docs.md)

### `expected_single_positions`

Occurrences: 3

Context: ...    inputs_embeds = torch.empty(2, 4, 30)         expected_single_positions = [             0 + embeddings.padding_idx + 1,  ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `expected_slice`

Occurrences: 6

Context: ... # compare the actual values for a slice.         expected_slice = torch.tensor(             [[[33.8802, -4.3103, ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `expected_tensor`

Occurrences: 3

Context: ...assertEqual(output.shape, expected_shape)         expected_tensor = torch.tensor([[-0.9469, 0.3913, 0.5118]])      ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `exported_predicted_mask`

Occurrences: 2

Context: ...s["input_ids"], inputs["attention_mask"])         exported_predicted_mask = tokenizer.decode(result.logits[0, 6].topk(5).in...

[View in documentation](test_modeling_roberta.py_docs.md)

### `exported_program`

Occurrences: 2

Context: ...ove", "peace", "freedom", "simplicity"])          exported_program = torch.export.export(             model,        ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `extract_features`

Occurrences: 1

Context: ...roberta.eval()         # expected_slice = roberta.extract_features(input_ids)[:, :3, :3].detach()          torch.tes...

[View in documentation](test_modeling_roberta.py_docs.md)

### `fa_kwargs`

Occurrences: 4

Context: ...tion_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         """         Overwrit...

[View in documentation](test_modeling_roberta.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_roberta.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...bookAI/roberta-base"         model = RobertaModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_roberta.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ..._range=self.initializer_range,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ..._input_ids[~dummy_attention_mask.bool()] = config.get_text_config().pad_token_id                  # Main difference...

[View in documentation](test_modeling_roberta.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... on position ids.         """         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_roberta.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_roberta.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...            output_hidden_states=True,         )["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `ids_tensor`

Occurrences: 10

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_roberta.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_roberta.py_docs.md)

### `input_ids`

Occurrences: 53

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `input_mask`

Occurrences: 29

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `inputs_dict`

Occurrences: 18

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_roberta.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...dings = RobertaEmbeddings(config=config)          inputs_embeds = torch.empty(2, 4, 30)         expected_single_p...

[View in documentation](test_modeling_roberta.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...ions and # limitations under the License.  import inspect import tempfile import unittest  import pytest  f...

[View in documentation](test_modeling_roberta.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_roberta.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ... self.prepare_config_and_inputs()          config.is_decoder = True         encoder_hidden_states = floats_ten...

[View in documentation](test_modeling_roberta.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...fig_and_inputs_for_common()             if config.is_encoder_decoder:                 self.skipTest("Model is an encod...

[View in documentation](test_modeling_roberta.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...                   k: t.to(torch_device) if torch.is_tensor(t) else t for k, t in batch.items()              ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...transformers import AutoTokenizer, RobertaConfig, is_torch_available from transformers.testing_utils import TestCasePl...

[View in documentation](test_modeling_roberta.py_docs.md)

### `is_torch_greater_or_equal_than_2_4`

Occurrences: 2

Context: ...ddings     from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4  ROBERTA_TINY = "sshleifer/tiny-distilroberta-bas...

[View in documentation](test_modeling_roberta.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_roberta.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_roberta.py_docs.md)

### `logits_padded`

Occurrences: 2

Context: ...ee_inputs_dict, use_cache=False)                  logits_padded = res_padded.logits[dummy_attention_mask.bool()] ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `logits_padfree`

Occurrences: 2

Context: ...gits[dummy_attention_mask.bool()]                 logits_padfree = res_padfree.logits[0]                  # accept...

[View in documentation](test_modeling_roberta.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...cpu"         attn_implementation = "sdpa"         max_length = 512          tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_modeling_roberta.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...chitecture does not support attentions")          max_new_tokens = 30         support_flag = {             "sdpa":...

[View in documentation](test_modeling_roberta.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_roberta.py_docs.md)

### `model_class`

Occurrences: 9

Context: ...": "_supports_flash_attn",         }          for model_class in self.all_generative_model_classes:            ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "FacebookAI/roberta-base"         model = Rober...

[View in documentation](test_modeling_roberta.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     model_split_percents = [0.5, 0.8, 0.9]      # Overwriting to add `is_d...

[View in documentation](test_modeling_roberta.py_docs.md)

### `model_tester`

Occurrences: 22

Context: ...config, inputs      def setUp(self):         self.model_tester = RobertaModelTester(self)         self.config_te...

[View in documentation](test_modeling_roberta.py_docs.md)

### `modeling_roberta`

Occurrences: 1

Context: ...Model,     )     from transformers.models.roberta.modeling_roberta import RobertaEmbeddings     from transformers.py...

[View in documentation](test_modeling_roberta.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_roberta.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_roberta.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_roberta.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_roberta.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...         next_tokens = next_tokens * mask         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `next_tokens`

Occurrences: 7

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_roberta.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ..., 12695, 69, 46078, 1588, 2]])         with torch.no_grad():             output = model(input_ids)[0]      ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_roberta.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_roberta.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_roberta.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(             next_input_ids,             ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_roberta.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...tates=True,         )["hidden_states"][0]         output_from_past = model(             next_tokens,             att...

[View in documentation](test_modeling_roberta.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_roberta.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...ttention_mask=encoder_attention_mask,             output_hidden_states=True,         )["hidden_states"][0]         outpu...

[View in documentation](test_modeling_roberta.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...with pad token         mask = input_ids.ne(config.pad_token_id).long()         input_ids = input_ids * mask     ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `padding_idx`

Occurrences: 13

Context: ...e non-padding position index is RobertaEmbeddings.padding_idx + 1         """         config = self.model_teste...

[View in documentation](test_modeling_roberta.py_docs.md)

### `padfree_inputs_dict`

Occurrences: 3

Context: ...tch = data_collator(features)                     padfree_inputs_dict = {                         k: t.to(torch_device)...

[View in documentation](test_modeling_roberta.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...sk,             use_cache=True,         )         past_key_values = outputs.past_key_values          # create hypot...

[View in documentation](test_modeling_roberta.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": R...

[View in documentation](test_modeling_roberta.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `position_ids`

Occurrences: 15

Context: ...g_idx + 1, model.padding_idx]]         )          position_ids = RobertaEmbeddings.create_position_ids_from_inpu...

[View in documentation](test_modeling_roberta.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_roberta.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_roberta.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 5

Context: ...g.vocab_size = 300         return config      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 2

Context: ...   # Overwriting to add `is_decoder` flag     def prepare_config_and_inputs_for_generate(self, batch_size=2):         config, inputs = sup...

[View in documentation](test_modeling_roberta.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...t inspect import tempfile import unittest  import pytest  from transformers import AutoTokenizer, RobertaC...

[View in documentation](test_modeling_roberta.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...ta import RobertaEmbeddings     from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4  ROBERT...

[View in documentation](test_modeling_roberta.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_roberta.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_roberta.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...m transformers.testing_utils import TestCasePlus, require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_roberta.py_docs.md)

### `res_padded`

Occurrences: 2

Context: ...ed SDPA/flex/eager attention path                 res_padded = model(**inputs_dict, use_cache=False)          ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `res_padfree`

Occurrences: 2

Context: ...l(**inputs_dict, use_cache=False)                 res_padfree = model(**padfree_inputs_dict, use_cache=False)  ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `return_flash_attn_kwargs`

Occurrences: 1

Context: ...= DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)                     batch = data_collator(f...

[View in documentation](test_modeling_roberta.py_docs.md)

### `return_logits`

Occurrences: 1

Context: ...ected_tensor = roberta.predict("mnli", input_ids, return_logits=True).detach()          torch.testing.assert_clos...

[View in documentation](test_modeling_roberta.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...       data_collator = DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)             ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `roberta_model`

Occurrences: 3

Context: ...his test requires torch >= 2.4 to run.")          roberta_model = "FacebookAI/roberta-base"         device = "cpu...

[View in documentation](test_modeling_roberta.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_roberta.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # Drop all keys exce...

[View in documentation](test_modeling_roberta.py_docs.md)

### `seq_length`

Occurrences: 16

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_roberta.py_docs.md)

### `sequence_labels`

Occurrences: 18

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_roberta.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...der = True         return config, inputs      def setUp(self):         self.model_tester = RobertaModelTe...

[View in documentation](test_modeling_roberta.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_roberta.py_docs.md)

### `support_flag`

Occurrences: 2

Context: ...attentions")          max_new_tokens = 30         support_flag = {             "sdpa": "_supports_sdpa",        ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...tations under the License.  import inspect import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...fig_class=RobertaConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_create_position_ids_from_inputs_embeds`

Occurrences: 1

Context: ...h.eq(position_ids, expected_positions)))      def test_create_position_ids_from_inputs_embeds(self):         """This is a regression test for h...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_create_position_ids_respects_padding_index`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_create_position_ids_respects_padding_index(self):         """This is a regression test for h...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ..._check_for_causal_lm(*config_and_inputs)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_export`

Occurrences: 1

Context: ... @pytest.mark.torch_export_test     @slow     def test_export(self):         if not is_torch_greater_or_equal_t...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_for_causal_lm`

Occurrences: 1

Context: ...       encoder_attention_mask,         )      def test_for_causal_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_inference_classification_head`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_classification_head(self):         model = RobertaForSequenceClassifi...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_inference_masked_lm`

Occurrences: 1

Context: ...lIntegrationTest(TestCasePlus):     @slow     def test_inference_masked_lm(self):         model = RobertaForMaskedLM.from_pr...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_no_head(self):         model = RobertaModel.from_pretrain...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_model_as_decoder`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_as_decoder(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_model_as_decoder_with_default_input_mask`

Occurrences: 1

Context: ...eck_model_as_decoder(*config_and_inputs)      def test_model_as_decoder_with_default_input_mask(self):         (             config,             ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ..._answering(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "FacebookAI/roberta-b...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_roberta.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_roberta.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...bertaConfig, is_torch_available from transformers.testing_utils import TestCasePlus, require_torch, slow, torch_d...

[View in documentation](test_modeling_roberta.py_docs.md)

### `token_labels`

Occurrences: 19

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_roberta.py_docs.md)

### `token_type_ids`

Occurrences: 38

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_roberta.py_docs.md)

### `torch`

Occurrences: 38

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         DataColla...

[View in documentation](test_modeling_roberta.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...g_utils import TestCasePlus, require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_roberta.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...d_tensor, rtol=1e-4, atol=1e-4)      @pytest.mark.torch_export_test     @slow     def test_export(self):         if n...

[View in documentation](test_modeling_roberta.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...ort tempfile import unittest  import pytest  from transformers import AutoTokenizer, RobertaConfig, is_torch_ava...

[View in documentation](test_modeling_roberta.py_docs.md)

### `transformers.models.roberta.modeling_roberta`

Occurrences: 1

Context: ...ssification,         RobertaModel,     )     from transformers.models.roberta.modeling_roberta import RobertaEmbeddings     from transformers.py...

[View in documentation](test_modeling_roberta.py_docs.md)

### `transformers.pytorch_utils`

Occurrences: 1

Context: ...odeling_roberta import RobertaEmbeddings     from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4  ROBERT...

[View in documentation](test_modeling_roberta.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...Tokenizer, RobertaConfig, is_torch_available from transformers.testing_utils import TestCasePlus, require_torch, slow, torch_d...

[View in documentation](test_modeling_roberta.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_roberta.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_roberta.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...e License.  import inspect import tempfile import unittest  import pytest  from transformers import AutoToke...

[View in documentation](test_modeling_roberta.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ttention_mask=encoder_attention_mask,             use_cache=True,         )         past_key_values = outputs...

[View in documentation](test_modeling_roberta.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_roberta.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_roberta.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_roberta.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_roberta.py_docs.md)

