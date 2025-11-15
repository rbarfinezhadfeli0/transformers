# Keywords: test_modeling_xmod.py

**File**: `tests/models/xmod/test_modeling_xmod.py`
**Keywords extracted**: 205

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_xmod.py_docs.md)

### `DataCollatorWithFlattening`

Occurrences: 2

Context: ...ort torch      from transformers import (         DataCollatorWithFlattening,         XmodConfig,         XmodForCausalLM,    ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_xmod.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_xmod.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...    ])         # fmt: on         lang_ids = torch.LongTensor([0, 8, 8, 0])         expected_output_shape = tor...

[View in documentation](test_modeling_xmod.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_xmod.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... position ids as input              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_xmod.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...language, "en_XX")         with self.assertRaises(ValueError):             model.set_default_language("xx_XX")...

[View in documentation](test_modeling_xmod.py_docs.md)

### `XLMRobertaTokenizer`

Occurrences: 2

Context: ...empfile import unittest  from transformers import XLMRobertaTokenizer, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_xmod.py_docs.md)

### `XmodConfig`

Occurrences: 3

Context: ...ort (         DataCollatorWithFlattening,         XmodConfig,         XmodForCausalLM,         XmodForMaskedLM...

[View in documentation](test_modeling_xmod.py_docs.md)

### `XmodEmbeddings`

Occurrences: 6

Context: ...rom transformers.models.xmod.modeling_xmod import XmodEmbeddings   class XmodModelTester:     def __init__(       ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `XmodForMultipleChoice`

Occurrences: 3

Context: ...XmodForCausalLM,         XmodForMaskedLM,         XmodForMultipleChoice,         XmodForQuestionAnswering,         XmodFo...

[View in documentation](test_modeling_xmod.py_docs.md)

### `XmodForQuestionAnswering`

Occurrences: 4

Context: ...rMaskedLM,         XmodForMultipleChoice,         XmodForQuestionAnswering,         XmodForSequenceClassification,         X...

[View in documentation](test_modeling_xmod.py_docs.md)

### `XmodForSequenceClassification`

Occurrences: 4

Context: ...Choice,         XmodForQuestionAnswering,         XmodForSequenceClassification,         XmodForTokenClassification,         Xmod...

[View in documentation](test_modeling_xmod.py_docs.md)

### `XmodForTokenClassification`

Occurrences: 4

Context: ...g,         XmodForSequenceClassification,         XmodForTokenClassification,         XmodModel,     )     from transformers.m...

[View in documentation](test_modeling_xmod.py_docs.md)

### `XmodModel`

Occurrences: 8

Context: ...tion,         XmodForTokenClassification,         XmodModel,     )     from transformers.models.xmod.modeling...

[View in documentation](test_modeling_xmod.py_docs.md)

### `XmodModelIntegrationTest`

Occurrences: 1

Context: ...ncepiece @require_tokenizers @require_torch class XmodModelIntegrationTest(unittest.TestCase):     @slow     def test_xmod_b...

[View in documentation](test_modeling_xmod.py_docs.md)

### `XmodModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class XmodModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_xmod.py_docs.md)

### `XmodModelTester`

Occurrences: 2

Context: ....xmod.modeling_xmod import XmodEmbeddings   class XmodModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...t XmodEmbeddings   class XmodModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_xmod.py_docs.md)

### `add_cross_attention`

Occurrences: 2

Context: ...    encoder_attention_mask,     ):         config.add_cross_attention = True         model = XmodModel(config)         ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...attn",         }          for model_class in self.all_generative_model_classes:             if attn_implementation != "eager" an...

[View in documentation](test_modeling_xmod.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             XmodForCausalLM,       ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `as_tensor`

Occurrences: 3

Context: ...eddings(config=config)          input_ids = torch.as_tensor([[12, 31, 13, model.padding_idx]])         expect...

[View in documentation](test_modeling_xmod.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ...torch.bfloat16).eps                 torch.testing.assert_close(logits_padded, logits_padfree, rtol=tol, atol=tol...

[View in documentation](test_modeling_xmod.py_docs.md)

### `attention_mask`

Occurrences: 24

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `attention_mask_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...rams_after, num_trainable_params_before)      def attention_mask_padding_matches_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwarg...

[View in documentation](test_modeling_xmod.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `attn_implementation`

Occurrences: 6

Context: ...hes_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         """ ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ueeze(-1)          batch_out_sentence = tokenizer.batch_decode(predictions, skip_special_tokens=True)         no...

[View in documentation](test_modeling_xmod.py_docs.md)

### `batch_out_sentence`

Occurrences: 3

Context: ..._padded = predictions_padded.squeeze(-1)          batch_out_sentence = tokenizer.batch_decode(predictions, skip_specia...

[View in documentation](test_modeling_xmod.py_docs.md)

### `batch_size`

Occurrences: 30

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_xmod.py_docs.md)

### `choice_labels`

Occurrences: 17

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_xmod.py_docs.md)

### `config_and_inputs`

Occurrences: 18

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_xmod.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = XmodModelTester(self)         self.config_tester = ConfigTester(self, config_class=XmodConfig, hid...

[View in documentation](test_modeling_xmod.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_xmod.py_docs.md)

### `create_and_check_for_causal_lm`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_for_causal_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_xmod.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_for_masked_lm(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_xmod.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_xmod.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...pe, (self.batch_size, self.num_choices))      def create_and_check_for_question_answering(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_xmod.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_token_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_xmod.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...       encoder_attention_mask,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_xmod.py_docs.md)

### `create_and_check_model_as_decoder`

Occurrences: 3

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_model_as_decoder(         self,         config,         input_ids,...

[View in documentation](test_modeling_xmod.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 1

Context: ...         )          position_ids = XmodEmbeddings.create_position_ids_from_input_ids(input_ids, model.padding_idx)         self.assert...

[View in documentation](test_modeling_xmod.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 1

Context: ...gle_positions])         position_ids = embeddings.create_position_ids_from_inputs_embeds(inputs_embeds, embeddings.padding_idx)         se...

[View in documentation](test_modeling_xmod.py_docs.md)

### `data_collator`

Occurrences: 2

Context: ... add position_ids + fa_kwargs                     data_collator = DataCollatorWithFlattening(return_tensors="pt",...

[View in documentation](test_modeling_xmod.py_docs.md)

### `default_language`

Occurrences: 3

Context: ...ializer_range=self.initializer_range,             default_language="en_XX",         )      def prepare_config_and_in...

[View in documentation](test_modeling_xmod.py_docs.md)

### `dummy_attention_mask`

Occurrences: 6

Context: ...ts_dict["attention_mask"].flip(1)                 dummy_attention_mask = inputs_dict["attention_mask"]                 d...

[View in documentation](test_modeling_xmod.py_docs.md)

### `dummy_input_ids`

Occurrences: 5

Context: ... have enough positions for generation             dummy_input_ids = inputs_dict["input_ids"]             if hasattr...

[View in documentation](test_modeling_xmod.py_docs.md)

### `embedding_vector_dim`

Occurrences: 5

Context: ...ize((1, 12, 768))  # batch_size, sequence_length, embedding_vector_dim         expected_output_values_last_dim = torch.t...

[View in documentation](test_modeling_xmod.py_docs.md)

### `encoder_attention_mask`

Occurrences: 15

Context: ...size, self.seq_length, self.hidden_size])         encoder_attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `encoder_hidden_states`

Occurrences: 17

Context: ...nputs()          config.is_decoder = True         encoder_hidden_states = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_xmod.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_xmod.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_xmod.py_docs.md)

### `expected_output_sentence`

Occurrences: 2

Context: ...ons_padded[0], skip_special_tokens=True)          expected_output_sentence = [             "Hello, my dog is a little girl ....

[View in documentation](test_modeling_xmod.py_docs.md)

### `expected_output_shape`

Occurrences: 10

Context: ...dog is cute and lives in the garden house         expected_output_shape = torch.Size((1, 12, 768))  # batch_size, sequenc...

[View in documentation](test_modeling_xmod.py_docs.md)

### `expected_output_values_last_dim`

Occurrences: 10

Context: ...ze, sequence_length, embedding_vector_dim         expected_output_values_last_dim = torch.tensor(             [[-0.2394, -0.0036, 0...

[View in documentation](test_modeling_xmod.py_docs.md)

### `expected_positions`

Occurrences: 6

Context: ...tensor([[12, 31, 13, model.padding_idx]])         expected_positions = torch.as_tensor(             [[0 + model.paddin...

[View in documentation](test_modeling_xmod.py_docs.md)

### `expected_single_positions`

Occurrences: 3

Context: ...    inputs_embeds = torch.empty(2, 4, 30)         expected_single_positions = [             0 + embeddings.padding_idx + 1,  ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `fa_kwargs`

Occurrences: 4

Context: ...tion_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         """         Overwrit...

[View in documentation](test_modeling_xmod.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_xmod.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_xmod.py_docs.md)

### `freeze_embeddings_and_language_adapters`

Occurrences: 1

Context: ...el.parameters() if p.requires_grad)         model.freeze_embeddings_and_language_adapters()         num_trainable_params_after = sum(p.nume...

[View in documentation](test_modeling_xmod.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...        model = (                     model_class.from_pretrained(                         tmpdirname,             ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_xmod.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ..._input_ids[~dummy_attention_mask.bool()] = config.get_text_config().pad_token_id                  # Main difference...

[View in documentation](test_modeling_xmod.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... on position ids.         """         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_xmod.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_xmod.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...            output_hidden_states=True,         )["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `ids_tensor`

Occurrences: 10

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_xmod.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_xmod.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_xmod.py_docs.md)

### `input_ids`

Occurrences: 60

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `input_mask`

Occurrences: 29

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `inputs_dict`

Occurrences: 18

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_xmod.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...beddings = XmodEmbeddings(config=config)          inputs_embeds = torch.empty(2, 4, 30)         expected_single_p...

[View in documentation](test_modeling_xmod.py_docs.md)

### `inputs_non_padded`

Occurrences: 2

Context: ...   predictions = predictions.squeeze(-1)          inputs_non_padded = tokenizer(sentences[0], return_tensors="pt").in...

[View in documentation](test_modeling_xmod.py_docs.md)

### `inputs_padded`

Occurrences: 2

Context: ...ded = predictions_non_padded.squeeze(-1)          inputs_padded = tokenizer(sentences[1], return_tensors="pt").in...

[View in documentation](test_modeling_xmod.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...sions and # limitations under the License. import inspect import tempfile import unittest  from transformer...

[View in documentation](test_modeling_xmod.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_xmod.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ... self.prepare_config_and_inputs()          config.is_decoder = True         encoder_hidden_states = floats_ten...

[View in documentation](test_modeling_xmod.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...fig_and_inputs_for_common()             if config.is_encoder_decoder:                 self.skipTest("Model is an encod...

[View in documentation](test_modeling_xmod.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...}     )      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...                   k: t.to(torch_device) if torch.is_tensor(t) else t for k, t in batch.items()              ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...st  from transformers import XLMRobertaTokenizer, is_torch_available from transformers.testing_utils import require_se...

[View in documentation](test_modeling_xmod.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_xmod.py_docs.md)

### `lang_ids`

Occurrences: 3

Context: ..., 18276, 2],         ])         # fmt: on         lang_ids = torch.LongTensor([0, 8, 8, 0])         expected...

[View in documentation](test_modeling_xmod.py_docs.md)

### `last_hidden_state`

Occurrences: 7

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_xmod.py_docs.md)

### `logits_padded`

Occurrences: 2

Context: ...ee_inputs_dict, use_cache=False)                  logits_padded = res_padded.logits[dummy_attention_mask.bool()] ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `logits_padfree`

Occurrences: 2

Context: ...gits[dummy_attention_mask.bool()]                 logits_padfree = res_padfree.logits[0]                  # accept...

[View in documentation](test_modeling_xmod.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...chitecture does not support attentions")          max_new_tokens = 30         support_flag = {             "sdpa":...

[View in documentation](test_modeling_xmod.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_xmod.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_xmod.py_docs.md)

### `model_class`

Occurrences: 9

Context: ...": "_supports_flash_attn",         }          for model_class in self.all_generative_model_classes:            ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `model_tester`

Occurrences: 24

Context: ...config, inputs      def setUp(self):         self.model_tester = XmodModelTester(self)         self.config_teste...

[View in documentation](test_modeling_xmod.py_docs.md)

### `modeling_xmod`

Occurrences: 1

Context: ...modModel,     )     from transformers.models.xmod.modeling_xmod import XmodEmbeddings   class XmodModelTester:   ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_xmod.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_xmod.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_xmod.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_xmod.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...         next_tokens = next_tokens * mask         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `next_tokens`

Occurrences: 7

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_xmod.py_docs.md)

### `non_padded_sentence`

Occurrences: 2

Context: ...de(predictions, skip_special_tokens=True)         non_padded_sentence = tokenizer.decode(predictions_non_padded[0], ski...

[View in documentation](test_modeling_xmod.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_xmod.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_xmod.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_xmod.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `num_trainable_params_after`

Occurrences: 2

Context: ...freeze_embeddings_and_language_adapters()         num_trainable_params_after = sum(p.numel() for p in model.parameters() if p....

[View in documentation](test_modeling_xmod.py_docs.md)

### `num_trainable_params_before`

Occurrences: 2

Context: ...   model = XmodForMaskedLM(config=config)         num_trainable_params_before = sum(p.numel() for p in model.parameters() if p....

[View in documentation](test_modeling_xmod.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(             next_input_ids,             ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_xmod.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...tates=True,         )["hidden_states"][0]         output_from_past = model(             next_tokens,             att...

[View in documentation](test_modeling_xmod.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_xmod.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...ttention_mask=encoder_attention_mask,             output_hidden_states=True,         )["hidden_states"][0]         outpu...

[View in documentation](test_modeling_xmod.py_docs.md)

### `output_non_padded`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         output_non_padded = model(input_ids=inputs_non_padded)         prob...

[View in documentation](test_modeling_xmod.py_docs.md)

### `output_padded`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         output_padded = model(input_ids=inputs_padded)         probs_pa...

[View in documentation](test_modeling_xmod.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...with pad token         mask = input_ids.ne(config.pad_token_id).long()         input_ids = input_ids * mask     ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `padded_sentence`

Occurrences: 2

Context: ..._non_padded[0], skip_special_tokens=True)         padded_sentence = tokenizer.decode(predictions_padded[0], skip_sp...

[View in documentation](test_modeling_xmod.py_docs.md)

### `padding_idx`

Occurrences: 13

Context: ...able non-padding position index is XmodEmbeddings.padding_idx + 1         """         config = self.model_teste...

[View in documentation](test_modeling_xmod.py_docs.md)

### `padfree_inputs_dict`

Occurrences: 3

Context: ...tch = data_collator(features)                     padfree_inputs_dict = {                         k: t.to(torch_device)...

[View in documentation](test_modeling_xmod.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...sk,             use_cache=True,         )         past_key_values = outputs.past_key_values          # create hypot...

[View in documentation](test_modeling_xmod.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": X...

[View in documentation](test_modeling_xmod.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_xmod.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `position_ids`

Occurrences: 15

Context: ...g_idx + 1, model.padding_idx]]         )          position_ids = XmodEmbeddings.create_position_ids_from_input_i...

[View in documentation](test_modeling_xmod.py_docs.md)

### `predictions_non_padded`

Occurrences: 4

Context: ...tput_non_padded.logits.softmax(dim=-1)         _, predictions_non_padded = probs_non_padded.topk(1)         predictions_no...

[View in documentation](test_modeling_xmod.py_docs.md)

### `predictions_padded`

Occurrences: 4

Context: ...= output_padded.logits.softmax(dim=-1)         _, predictions_padded = probs_padded.topk(1)         predictions_padded...

[View in documentation](test_modeling_xmod.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 12

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_xmod.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_xmod.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 5

Context: ...     default_language="en_XX",         )      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 2

Context: ...   # Overwriting to add `is_decoder` flag     def prepare_config_and_inputs_for_generate(self, batch_size=2):         config, inputs = sup...

[View in documentation](test_modeling_xmod.py_docs.md)

### `probs_non_padded`

Occurrences: 2

Context: ...dded = model(input_ids=inputs_non_padded)         probs_non_padded = output_non_padded.logits.softmax(dim=-1)       ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `probs_padded`

Occurrences: 2

Context: ...t_padded = model(input_ids=inputs_padded)         probs_padded = output_padded.logits.softmax(dim=-1)         _,...

[View in documentation](test_modeling_xmod.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "QA...

[View in documentation](test_modeling_xmod.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_xmod.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_xmod.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_sentencepiece, require_tokenizers, require_torch, slow, torch_d...

[View in documentation](test_modeling_xmod.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...rmers.testing_utils import require_sentencepiece, require_tokenizers, require_torch, slow, torch_device  from ...gener...

[View in documentation](test_modeling_xmod.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...import require_sentencepiece, require_tokenizers, require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_xmod.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ... = sum(p.numel() for p in model.parameters() if p.requires_grad)         model.freeze_embeddings_and_language_ada...

[View in documentation](test_modeling_xmod.py_docs.md)

### `res_padded`

Occurrences: 2

Context: ...ed SDPA/flex/eager attention path                 res_padded = model(**inputs_dict, use_cache=False)          ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `res_padfree`

Occurrences: 2

Context: ...l(**inputs_dict, use_cache=False)                 res_padfree = model(**padfree_inputs_dict, use_cache=False)  ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `return_flash_attn_kwargs`

Occurrences: 1

Context: ...= DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)                     batch = data_collator(f...

[View in documentation](test_modeling_xmod.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...       data_collator = DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)             ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_xmod.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # Drop all keys exce...

[View in documentation](test_modeling_xmod.py_docs.md)

### `seq_length`

Occurrences: 16

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_xmod.py_docs.md)

### `sequence_labels`

Occurrences: 18

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_xmod.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...t_shape = torch.Size((1, 12, 768))  # batch_size, sequence_length, embedding_vector_dim         expected_output_val...

[View in documentation](test_modeling_xmod.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...der = True         return config, inputs      def setUp(self):         self.model_tester = XmodModelTeste...

[View in documentation](test_modeling_xmod.py_docs.md)

### `set_default_language`

Occurrences: 6

Context: ...el = XmodForMaskedLM(config=config)         model.set_default_language("en_XX")         self.assertEqual(model.config.de...

[View in documentation](test_modeling_xmod.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...ut_sentence = tokenizer.batch_decode(predictions, skip_special_tokens=True)         non_padded_sentence = tokenizer.dec...

[View in documentation](test_modeling_xmod.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_xmod.py_docs.md)

### `support_flag`

Occurrences: 2

Context: ...attentions")          max_new_tokens = 30         support_flag = {             "sdpa": "_supports_sdpa",        ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License. import inspect import tempfile import unittest  from transformers import XLMRobe...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...config_class=XmodConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_create_position_ids_from_inputs_embeds`

Occurrences: 1

Context: ...h.eq(position_ids, expected_positions)))      def test_create_position_ids_from_inputs_embeds(self):         """This is a regression test for h...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_create_position_ids_respects_padding_index`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_create_position_ids_respects_padding_index(self):         """This is a regression test for h...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ..._check_for_causal_lm(*config_and_inputs)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_end_to_end_mask_fill`

Occurrences: 1

Context: ...ast_dim, rtol=1e-3, atol=1e-3)      @slow     def test_end_to_end_mask_fill(self):         tokenizer = XLMRobertaTokenizer.fr...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_for_causal_lm`

Occurrences: 1

Context: ...       encoder_attention_mask,         )      def test_for_causal_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_freeze_embeddings_and_language_adapters`

Occurrences: 1

Context: ...     model.set_default_language("xx_XX")      def test_freeze_embeddings_and_language_adapters(self):         config = self.model_tester.prepare...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_model_as_decoder`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_as_decoder(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_model_as_decoder_with_default_input_mask`

Occurrences: 1

Context: ...eck_model_as_decoder(*config_and_inputs)      def test_model_as_decoder_with_default_input_mask(self):         (             config,             ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_multilingual_batch`

Occurrences: 1

Context: ...ast_dim, rtol=1e-3, atol=1e-3)      @slow     def test_multilingual_batch(self):         model = XmodModel.from_pretrained(...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_set_default_language`

Occurrences: 1

Context: ...h.eq(position_ids, expected_positions)))      def test_set_default_language(self):         config = self.model_tester.prepare...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_xmod_base`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_xmod_base(self):         model = XmodModel.from_pretrained(...

[View in documentation](test_modeling_xmod.py_docs.md)

### `test_xmod_large_prenorm`

Occurrences: 1

Context: ...ast_dim, rtol=1e-3, atol=1e-3)      @slow     def test_xmod_large_prenorm(self):         model = XmodModel.from_pretrained(...

[View in documentation](test_modeling_xmod.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...taTokenizer, is_torch_available from transformers.testing_utils import require_sentencepiece, require_tokenizers,...

[View in documentation](test_modeling_xmod.py_docs.md)

### `token_labels`

Occurrences: 19

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_xmod.py_docs.md)

### `token_type_ids`

Occurrences: 38

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `tokenizer_name`

Occurrences: 2

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_xmod.py_docs.md)

### `torch`

Occurrences: 40

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         DataColla...

[View in documentation](test_modeling_xmod.py_docs.md)

### `torch_device`

Occurrences: 17

Context: ...cepiece, require_tokenizers, require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_xmod.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ort inspect import tempfile import unittest  from transformers import XLMRobertaTokenizer, is_torch_available fr...

[View in documentation](test_modeling_xmod.py_docs.md)

### `transformers.models.xmod.modeling_xmod`

Occurrences: 1

Context: ...Classification,         XmodModel,     )     from transformers.models.xmod.modeling_xmod import XmodEmbeddings   class XmodModelTester:   ...

[View in documentation](test_modeling_xmod.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port XLMRobertaTokenizer, is_torch_available from transformers.testing_utils import require_sentencepiece, require_tokenizers,...

[View in documentation](test_modeling_xmod.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_xmod.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_xmod.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...he License. import inspect import tempfile import unittest  from transformers import XLMRobertaTokenizer, is...

[View in documentation](test_modeling_xmod.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...ttention_mask=encoder_attention_mask,             use_cache=True,         )         past_key_values = outputs...

[View in documentation](test_modeling_xmod.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_xmod.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_xmod.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_xmod.py_docs.md)

### `vocab_size`

Occurrences: 11

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_xmod.py_docs.md)

