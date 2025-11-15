# Keywords: test_modeling_roc_bert.py

**File**: `tests/models/roc_bert/test_modeling_roc_bert.py`
**Keywords extracted**: 193

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `DataCollatorWithFlattening`

Occurrences: 2

Context: ... (         MODEL_FOR_PRETRAINING_MAPPING,         DataCollatorWithFlattening,         RoCBertForCausalLM,         RoCBertForMa...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `FeatureExtractionPipelineTests`

Occurrences: 1

Context: ...            "FillMaskPipelineTests",             "FeatureExtractionPipelineTests",             "TextClassificationPipelineTests", ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `FillMaskPipelineTests`

Occurrences: 1

Context: ...     if pipeline_test_case_name in [             "FillMaskPipelineTests",             "FeatureExtractionPipelineTests",  ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `ForPreTraining`

Occurrences: 1

Context: ...    return config, inputs      # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dic...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `IndexError`

Occurrences: 2

Context: ...pelineTests",         ]:             # Get error: IndexError: index out of range in self.             # `word_...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch RoCBert model."""  import inspect import tempfile...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `RoCBertConfig`

Occurrences: 3

Context: ...empfile import unittest  from transformers import RoCBertConfig, is_torch_available from transformers.models.auto...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `RoCBertModelIntegrationTest`

Occurrences: 1

Context: ...      rtol=4e-2,         )   @require_torch class RoCBertModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `RoCBertModelTest`

Occurrences: 1

Context: ..._length, self.vocab_size))   @require_torch class RoCBertModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `RoCBertModelTester`

Occurrences: 2

Context: ...assification,         RoCBertModel,     )   class RoCBertModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... position ids as input              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `TextClassificationPipelineTests`

Occurrences: 1

Context: ...   "FeatureExtractionPipelineTests",             "TextClassificationPipelineTests",             "TokenClassificationPipelineTests",...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `TokenClassificationPipelineTests`

Occurrences: 1

Context: ...  "TextClassificationPipelineTests",             "TokenClassificationPipelineTests",         ]:             # Get error: IndexError:...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...tModel,     )   class RoCBertModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...  # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `add_cross_attention`

Occurrences: 2

Context: ...    encoder_attention_mask,     ):         config.add_cross_attention = True         model = RoCBertModel(config)      ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `all_generative_model_classes`

Occurrences: 2

Context: ...smatches when using `generate` -- TODO @gante     all_generative_model_classes = ()     pipeline_model_mapping = (         {    ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             RoCBertModel,          ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...torch.bfloat16).eps                 torch.testing.assert_close(logits_padded, logits_padfree, rtol=tol, atol=tol...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `attack_attention_mask`

Occurrences: 1

Context: ...nciation_ids=input_pronunciation_ids,             attack_attention_mask=input_mask,             attack_token_type_ids=tok...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `attack_input_ids`

Occurrences: 2

Context: ...       token_type_ids=token_type_ids,             attack_input_ids=input_ids,             attack_input_shape_ids=inp...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `attack_input_pronunciation_ids`

Occurrences: 2

Context: ...tack_input_shape_ids=input_shape_ids,             attack_input_pronunciation_ids=input_pronunciation_ids,             attack_atten...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `attack_input_shape_ids`

Occurrences: 2

Context: ...          attack_input_ids=input_ids,             attack_input_shape_ids=input_shape_ids,             attack_input_pronunc...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `attack_token_type_ids`

Occurrences: 1

Context: ...    attack_attention_mask=input_mask,             attack_token_type_ids=token_type_ids,             labels_input_ids=toke...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...nciation_ids=input_pronunciation_ids,             attention_mask=input_mask,             token_type_ids=token_type...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `attention_mask_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def attention_mask_padding_matches_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwarg...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `attn_implementation`

Occurrences: 8

Context: ...hes_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         """ ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `batch_size`

Occurrences: 34

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `choice_labels`

Occurrences: 18

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `config_and_inputs`

Occurrences: 20

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...el_tester = RoCBertModelTester(self)         self.config_tester = ConfigTester(self, config_class=RoCBertConfig, ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_masked_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self,         config,         input_ids,...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `create_and_check_for_pretraining`

Occurrences: 2

Context: ...    }         return config, inputs_dict      def create_and_check_for_pretraining(         self,         config,         input_ids,...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_for_question_answering(         self,         config,         input_ids,...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_for_sequence_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...       encoder_attention_mask,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `create_and_check_model_as_decoder`

Occurrences: 3

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_model_as_decoder(         self,         config,         input_ids,...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `data_collator`

Occurrences: 2

Context: ... add position_ids + fa_kwargs                     data_collator = DataCollatorWithFlattening(return_tensors="pt",...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `dummy_attention_mask`

Occurrences: 6

Context: ...ts_dict["attention_mask"].flip(1)                 dummy_attention_mask = inputs_dict["attention_mask"]                 d...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `dummy_input_ids`

Occurrences: 5

Context: ... have enough positions for generation             dummy_input_ids = inputs_dict["input_ids"]             if hasattr...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `encoder_attention_mask`

Occurrences: 14

Context: ...size, self.seq_length, self.hidden_size])         encoder_attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `encoder_hidden_states`

Occurrences: 16

Context: ...nputs()          config.is_decoder = True         encoder_hidden_states = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...', '是', '法', '国', '的', '首', '都', '[SEP]']         expected_output = torch.tensor([[101, 2349, 115, 7944, 3221, 3791...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `fa_kwargs`

Occurrences: 4

Context: ...tion_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         """         Overwrit...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `flash_attn_inference_equivalence`

Occurrences: 2

Context: ...ded, logits_padfree, rtol=tol, atol=tol)      def flash_attn_inference_equivalence(         self, attn_implementation: str, padding_...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...hi/roc-bert-base-zh"         model = RoCBertModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ..._input_ids[~dummy_attention_mask.bool()] = config.get_text_config().pad_token_id                  # Main difference...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...ch_available from transformers.models.auto import get_values from transformers.testing_utils import require_to...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... on position ids.         """         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...embed_dim=32,         shape_embed_dim=32,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...            output_hidden_states=True,         )["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `ids_tensor`

Occurrences: 14

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `input_ids`

Occurrences: 42

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `input_mask`

Occurrences: 33

Context: ..._length], self.pronunciation_vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `input_pronunciation_ids`

Occurrences: 50

Context: ... self.seq_length], self.shape_vocab_size)         input_pronunciation_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `input_shape_ids`

Occurrences: 50

Context: ..._size, self.seq_length], self.vocab_size)         input_shape_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `input_text`

Occurrences: 1

Context: ...etrained("weiweishi/roc-bert-base-zh")          # input_text: ['[CLS]', 'b', 'a', '里', '系', '[MASK]', '国', '的'...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `inputs_dict`

Occurrences: 28

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...g suite for the PyTorch RoCBert model."""  import inspect import tempfile import unittest  from transformer...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...fig_and_inputs_for_common()             if config.is_encoder_decoder:                 self.skipTest("Model is an encod...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...led tests when this model gets more usage     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...                   k: t.to(torch_device) if torch.is_tensor(t) else t for k, t in batch.items()              ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...unittest  from transformers import RoCBertConfig, is_torch_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `labels_attention_mask`

Occurrences: 1

Context: ...nciation_ids=input_pronunciation_ids,             labels_attention_mask=input_mask,             labels_token_type_ids=tok...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `labels_input_ids`

Occurrences: 2

Context: ...attack_token_type_ids=token_type_ids,             labels_input_ids=token_labels,             labels_input_shape_ids=...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `labels_input_pronunciation_ids`

Occurrences: 2

Context: ...bels_input_shape_ids=input_shape_ids,             labels_input_pronunciation_ids=input_pronunciation_ids,             labels_atten...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `labels_input_shape_ids`

Occurrences: 2

Context: ...       labels_input_ids=token_labels,             labels_input_shape_ids=input_shape_ids,             labels_input_pronunc...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `labels_token_type_ids`

Occurrences: 1

Context: ...    labels_attention_mask=input_mask,             labels_token_type_ids=token_type_ids,         )         self.parent.ass...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...ation_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `logits_padded`

Occurrences: 2

Context: ...ee_inputs_dict, use_cache=False)                  logits_padded = res_padded.logits[dummy_attention_mask.bool()] ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `logits_padfree`

Occurrences: 2

Context: ...gits[dummy_attention_mask.bool()]                 logits_padfree = res_padfree.logits[0]                  # accept...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...chitecture does not support attentions")          max_new_tokens = 30         support_flag = {             "sdpa":...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `model_class`

Occurrences: 12

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "weiweishi/roc-bert-base-zh"         model = Ro...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `model_tester`

Occurrences: 34

Context: ...ut_ids"] = torch.zeros(                     (self.model_tester.batch_size, self.model_tester.seq_length), dtype=...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `multiple_choice_inputs_pronunciation_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_inputs_pronunciation_ids = (             input_pronunciation_ids.unsqueeze...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `multiple_choice_inputs_shape_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_inputs_shape_ids = input_shape_ids.unsqueeze(1).expand(-1, self.nu...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...f.num_choices, -1).contiguous()         )         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ..._ids, next_pronunciation_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `next_input_pronunciation_ids`

Occurrences: 2

Context: ...ut_shape_ids, next_shape_tokens], dim=-1)         next_input_pronunciation_ids = torch.cat([input_pronunciation_ids, next_pronun...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `next_input_shape_ids`

Occurrences: 2

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_input_shape_ids = torch.cat([input_shape_ids, next_shape_tokens],...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...ize, 3), config.pronunciation_vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `next_pronunciation_tokens`

Occurrences: 3

Context: ....batch_size, 3), config.shape_vocab_size)         next_pronunciation_tokens = ids_tensor((self.batch_size, 3), config.pronunc...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `next_shape_tokens`

Occurrences: 3

Context: ...((self.batch_size, 3), config.vocab_size)         next_shape_tokens = ids_tensor((self.batch_size, 3), config.shape_v...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `next_tokens`

Occurrences: 4

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `num_choices`

Occurrences: 12

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...ape_embed_dim=32,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(             next_input_ids,             ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...tates=True,         )["hidden_states"][0]         output_from_past = model(             next_tokens,             inp...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...ttention_mask=encoder_attention_mask,             output_hidden_states=True,         )["hidden_states"][0]         outpu...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ...input_shape_ids, input_pronunciation_ids)         output_ids = torch.argmax(output.logits, dim=2)          # c...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...attention_mask.bool()] = config.get_text_config().pad_token_id                  # Main difference to other model...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...ivalence(         self, attn_implementation: str, padding_side: str, atol: float = 4e-2, rtol: float = 4e-2     ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `padfree_inputs_dict`

Occurrences: 3

Context: ...tch = data_collator(features)                     padfree_inputs_dict = {                         k: t.to(torch_device)...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...sk,             use_cache=True,         )         past_key_values = outputs.past_key_values          # create hypot...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... @gante     all_generative_model_classes = ()     pipeline_model_mapping = (         {             "feature-extraction": R...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `position_ids`

Occurrences: 9

Context: ...      model = model_class(config)             if "position_ids" not in inspect.signature(model.forward).paramete...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 4

Context: ..._range=self.initializer_range,         )      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 2

Context: ...   # Overwriting to add `is_decoder` flag     def prepare_config_and_inputs_for_generate(self, batch_size=2):         config, inputs = sup...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name in [  ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `pronunciation_embed_dim`

Occurrences: 5

Context: ...cab_size=99,         shape_vocab_size=99,         pronunciation_embed_dim=32,         shape_embed_dim=32,         hidden_si...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `pronunciation_vocab_size`

Occurrences: 7

Context: ...  use_labels=True,         vocab_size=99,         pronunciation_vocab_size=99,         shape_vocab_size=99,         pronunci...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...get_values from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `res_padded`

Occurrences: 2

Context: ...ed SDPA/flex/eager attention path                 res_padded = model(**inputs_dict, use_cache=False)          ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `res_padfree`

Occurrences: 2

Context: ...l(**inputs_dict, use_cache=False)                 res_padfree = model(**padfree_inputs_dict, use_cache=False)  ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `return_flash_attn_kwargs`

Occurrences: 1

Context: ...= DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)                     batch = data_collator(f...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       data_collator = DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)             ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # Drop all keys exce...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `seq_length`

Occurrences: 24

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `sequence_labels`

Occurrences: 20

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...            )         return inputs_dict      def setUp(self):         self.model_tester = RoCBertModelTe...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `shape_embed_dim`

Occurrences: 5

Context: ...e=99,         pronunciation_embed_dim=32,         shape_embed_dim=32,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `shape_vocab_size`

Occurrences: 7

Context: ...=99,         pronunciation_vocab_size=99,         shape_vocab_size=99,         pronunciation_embed_dim=32,         s...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `support_flag`

Occurrences: 2

Context: ...attentions")          max_new_tokens = 30         support_flag = {             "sdpa": "_supports_sdpa",        ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ... PyTorch RoCBert model."""  import inspect import tempfile import unittest  from transformers import RoCBert...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...fig_class=RoCBertConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_for_pretraining`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_pretraining(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_inference_masked_lm`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_masked_lm(self):         model = RoCBertForMaskedLM.from_pr...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_model_as_decoder`

Occurrences: 1

Context: ...heck_for_pretraining(*config_and_inputs)      def test_model_as_decoder(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_model_as_decoder_with_default_input_mask`

Occurrences: 1

Context: ...eck_model_as_decoder(*config_and_inputs)      def test_model_as_decoder_with_default_input_mask(self):         (             config,             ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...oder_attention_mask,         )      @slow     def test_model_from_pretrained(self):         model_name = "weiweishi/roc-bert-b...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `token_labels`

Occurrences: 20

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `token_type_ids`

Occurrences: 43

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `torch`

Occurrences: 31

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MODEL_FOR...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ort inspect import tempfile import unittest  from transformers import RoCBertConfig, is_torch_available from tra...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...ers import RoCBertConfig, is_torch_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... model."""  import inspect import tempfile import unittest  from transformers import RoCBertConfig, is_torch...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...ttention_mask=encoder_attention_mask,             use_cache=True,         )         past_key_values = outputs...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         pronunciatio...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `vocab_size`

Occurrences: 11

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         pronunciation_vocab_size=99,         ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `word_pronunciation_file`

Occurrences: 1

Context: ...nge in self.             # `word_shape_file` and `word_pronunciation_file` should be shrunk during tiny model creation,    ...

[View in documentation](test_modeling_roc_bert.py_docs.md)

### `word_shape_file`

Occurrences: 1

Context: ...Error: index out of range in self.             # `word_shape_file` and `word_pronunciation_file` should be shrunk d...

[View in documentation](test_modeling_roc_bert.py_docs.md)

