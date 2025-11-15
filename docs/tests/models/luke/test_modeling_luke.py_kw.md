# Keywords: test_modeling_luke.py

**File**: `tests/models/luke/test_modeling_luke.py`
**Keywords extracted**: 180

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_luke.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_luke.py_docs.md)

### `LukeConfig`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import LukeConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_luke.py_docs.md)

### `LukeForEntityClassification`

Occurrences: 5

Context: ...ort torch      from transformers import (         LukeForEntityClassification,         LukeForEntityPairClassification,        ...

[View in documentation](test_modeling_luke.py_docs.md)

### `LukeForEntityPairClassification`

Occurrences: 3

Context: ...rt (         LukeForEntityClassification,         LukeForEntityPairClassification,         LukeForEntitySpanClassification,        ...

[View in documentation](test_modeling_luke.py_docs.md)

### `LukeForEntitySpanClassification`

Occurrences: 5

Context: ...         LukeForEntityPairClassification,         LukeForEntitySpanClassification,         LukeForMaskedLM,         LukeForMultiple...

[View in documentation](test_modeling_luke.py_docs.md)

### `LukeForMultipleChoice`

Occurrences: 5

Context: ...nClassification,         LukeForMaskedLM,         LukeForMultipleChoice,         LukeForQuestionAnswering,         LukeFo...

[View in documentation](test_modeling_luke.py_docs.md)

### `LukeForQuestionAnswering`

Occurrences: 4

Context: ...rMaskedLM,         LukeForMultipleChoice,         LukeForQuestionAnswering,         LukeForSequenceClassification,         L...

[View in documentation](test_modeling_luke.py_docs.md)

### `LukeForSequenceClassification`

Occurrences: 6

Context: ...Choice,         LukeForQuestionAnswering,         LukeForSequenceClassification,         LukeForTokenClassification,         Luke...

[View in documentation](test_modeling_luke.py_docs.md)

### `LukeForTokenClassification`

Occurrences: 5

Context: ...g,         LukeForSequenceClassification,         LukeForTokenClassification,         LukeModel,         LukeTokenizer,     ) ...

[View in documentation](test_modeling_luke.py_docs.md)

### `LukeModel`

Occurrences: 7

Context: ...tion,         LukeForTokenClassification,         LukeModel,         LukeTokenizer,     )   class LukeModelTe...

[View in documentation](test_modeling_luke.py_docs.md)

### `LukeModelIntegrationTests`

Occurrences: 1

Context: ..._false(self):         pass   @require_torch class LukeModelIntegrationTests(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_luke.py_docs.md)

### `LukeModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class LukeModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_luke.py_docs.md)

### `LukeModelTester`

Occurrences: 2

Context: ...  LukeModel,         LukeTokenizer,     )   class LukeModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_luke.py_docs.md)

### `LukeTokenizer`

Occurrences: 3

Context: ...orTokenClassification,         LukeModel,         LukeTokenizer,     )   class LukeModelTester:     def __init__(...

[View in documentation](test_modeling_luke.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_luke.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_luke.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch LUKE model."""  import unittest  from transformer...

[View in documentation](test_modeling_luke.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_luke.py_docs.md)

### `ZeroShotClassificationPipelineTests`

Occurrences: 1

Context: ...f pipeline_test_case_name in ["QAPipelineTests", "ZeroShotClassificationPipelineTests"]:             return True          return False ...

[View in documentation](test_modeling_luke.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...Tokenizer,     )   class LukeModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_luke.py_docs.md)

### `_prepare_for_class`

Occurrences: 7

Context: ...       return True          return False      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_luke.py_docs.md)

### `add_prefix_space`

Occurrences: 2

Context: ...  encoding = tokenizer(text, entity_spans=[span], add_prefix_space=True, return_tensors="pt")          # move all va...

[View in documentation](test_modeling_luke.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...for_class(inputs_dict, model_class))              added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_luke.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             LukeModel,             ...

[View in documentation](test_modeling_luke.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...         ).to(torch_device)         torch.testing.assert_close(outputs.last_hidden_state[0, :3, :3], expected_sl...

[View in documentation](test_modeling_luke.py_docs.md)

### `attention_mask`

Occurrences: 33

Context: ...size, self.seq_length], self.vocab_size)          attention_mask = None         if self.use_attention_mask:       ...

[View in documentation](test_modeling_luke.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_luke.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_luke.py_docs.md)

### `batch_size`

Occurrences: 39

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_luke.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ...st_entity_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_luke.py_docs.md)

### `choice_labels`

Occurrences: 14

Context: ...labels = None         token_labels = None         choice_labels = None         entity_labels = None         entit...

[View in documentation](test_modeling_luke.py_docs.md)

### `config_and_inputs`

Occurrences: 25

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_luke.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_luke.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = LukeModelTester(self)         self.config_tester = ConfigTester(self, config_class=LukeConfig, hid...

[View in documentation](test_modeling_luke.py_docs.md)

### `create_and_check_for_entity_classification`

Occurrences: 2

Context: ...arent.assertIsNone(result.entity_logits)      def create_and_check_for_entity_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_luke.py_docs.md)

### `create_and_check_for_entity_pair_classification`

Occurrences: 2

Context: ... self.num_entity_classification_labels))      def create_and_check_for_entity_pair_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_luke.py_docs.md)

### `create_and_check_for_entity_span_classification`

Occurrences: 2

Context: ....num_entity_pair_classification_labels))      def create_and_check_for_entity_span_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_luke.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 3

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_masked_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_luke.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self,         config,         input_ids,...

[View in documentation](test_modeling_luke.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...ty_span_classification_labels)         )      def create_and_check_for_question_answering(         self,         config,         input_ids,...

[View in documentation](test_modeling_luke.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_for_sequence_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_luke.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_luke.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...lf.use_entity_aware_attention,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_luke.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...ention = use_entity_aware_attention          self.encoder_seq_length = seq_length         self.key_length = seq_length...

[View in documentation](test_modeling_luke.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_luke.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_attention_mask`

Occurrences: 33

Context: ....entity_length], self.entity_vocab_size)          entity_attention_mask = None         if self.use_entity_attention_mask:...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_classification`

Occurrences: 2

Context: ...r.from_pretrained("studio-ousia/luke-base", task="entity_classification")         text = (             "Top seed Ana Ivan...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_classification_labels`

Occurrences: 14

Context: ...abels = None         entity_labels = None         entity_classification_labels = None         entity_pair_classification_labels ...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_emb_size`

Occurrences: 5

Context: ...ab_size=99,         entity_vocab_size=10,         entity_emb_size=6,         hidden_size=32,         num_hidden_lay...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_end_positions`

Occurrences: 4

Context: ...ze, self.entity_length], self.seq_length)         entity_end_positions = ids_tensor([self.batch_size, self.entity_length...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_hidden_states`

Occurrences: 9

Context: ....num_hidden_states_types = 2  # hidden_states and entity_hidden_states      def prepare_config_and_inputs(self):        ...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_ids`

Occurrences: 33

Context: ...e_vocab_size)          # prepare entities         entity_ids = ids_tensor([self.batch_size, self.entity_length...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_inputs_dict`

Occurrences: 4

Context: ..._dict, model_class, return_labels=False):         entity_inputs_dict = {k: v for k, v in inputs_dict.items() if k.star...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_labels`

Occurrences: 16

Context: ...abels = None         choice_labels = None         entity_labels = None         entity_classification_labels = Non...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_last_hidden_state`

Occurrences: 5

Context: ...      self.parent.assertEqual(             result.entity_last_hidden_state.shape, (self.batch_size, self.entity_length, self...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_length`

Occurrences: 26

Context: ...  seq_length=7,         is_training=True,         entity_length=3,         mention_length=5,         use_attentio...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_logits`

Occurrences: 2

Context: ...  self.parent.assertEqual(                 result.entity_logits.shape, (self.batch_size, self.entity_length, self...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_pair_classification_labels`

Occurrences: 14

Context: ...      entity_classification_labels = None         entity_pair_classification_labels = None         entity_span_classification_labels ...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_position_ids`

Occurrences: 33

Context: ...lf.entity_length], self.type_vocab_size)          entity_position_ids = None         if self.use_entity_position_ids:  ...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_span_classification_labels`

Occurrences: 14

Context: ... entity_pair_classification_labels = None         entity_span_classification_labels = None          if self.use_labels:             s...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_spans`

Occurrences: 2

Context: ...pan = (39, 42)         encoding = tokenizer(text, entity_spans=[span], add_prefix_space=True, return_tensors="pt...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_start_positions`

Occurrences: 4

Context: ...el.to(torch_device)         model.eval()          entity_start_positions = ids_tensor([self.batch_size, self.entity_length...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_token_type_ids`

Occurrences: 33

Context: ...k([self.batch_size, self.entity_length])          entity_token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_luke.py_docs.md)

### `entity_vocab_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         entity_vocab_size=10,         entity_emb_size=6,         hidden_siz...

[View in documentation](test_modeling_luke.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_luke.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...tates = outputs.entity_hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_luke.py_docs.md)

### `expected_shape`

Occurrences: 8

Context: ...ing)          # Verify word hidden states         expected_shape = torch.Size((1, 42, 768))         self.assertEqu...

[View in documentation](test_modeling_luke.py_docs.md)

### `expected_slice`

Occurrences: 8

Context: ...last_hidden_state.shape, expected_shape)          expected_slice = torch.tensor(             [[0.0037, 0.1368, -0....

[View in documentation](test_modeling_luke.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_luke.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...studio-ousia/luke-base"         model = LukeModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_luke.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ation_labels             )          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_luke.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_luke.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_luke.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...vocab_size=10,         entity_emb_size=6,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_luke.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...ength         self.num_hidden_states_types = 2  # hidden_states and entity_hidden_states      def prepare_config_...

[View in documentation](test_modeling_luke.py_docs.md)

### `ids_tensor`

Occurrences: 15

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_luke.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_luke.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_luke.py_docs.md)

### `input_ids`

Occurrences: 25

Context: ...and_inputs(self):         # prepare words         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_luke.py_docs.md)

### `inputs_dict`

Occurrences: 35

Context: ...ion_labels,         ) = config_and_inputs         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_luke.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_luke.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_luke.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ... = True      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_luke.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...rt unittest  from transformers import LukeConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_luke.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         entity_length=3,         mention_le...

[View in documentation](test_modeling_luke.py_docs.md)

### `key_length`

Occurrences: 4

Context: ...self.encoder_seq_length = seq_length         self.key_length = seq_length         self.num_hidden_states_types...

[View in documentation](test_modeling_luke.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...         )         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_luke.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_luke.py_docs.md)

### `mention_length`

Occurrences: 5

Context: ...s_training=True,         entity_length=3,         mention_length=5,         use_attention_mask=True,         use_t...

[View in documentation](test_modeling_luke.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_luke.py_docs.md)

### `model_class`

Occurrences: 24

Context: ...se      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         entity_inputs_dict...

[View in documentation](test_modeling_luke.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "studio-ousia/luke-base"         model = LukeMo...

[View in documentation](test_modeling_luke.py_docs.md)

### `model_tester`

Occurrences: 51

Context: ...                k: v.unsqueeze(1).expand(-1, self.model_tester.num_choices, -1).contiguous()                 if ...

[View in documentation](test_modeling_luke.py_docs.md)

### `multiple_choice_attention_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_attention_mask = attention_mask.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_luke.py_docs.md)

### `multiple_choice_entity_attention_mask`

Occurrences: 2

Context: ...f.num_choices, -1).contiguous()         )         multiple_choice_entity_attention_mask = (             entity_attention_mask.unsqueeze(1...

[View in documentation](test_modeling_luke.py_docs.md)

### `multiple_choice_entity_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_entity_ids = entity_ids.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_luke.py_docs.md)

### `multiple_choice_entity_position_ids`

Occurrences: 2

Context: ...f.num_choices, -1).contiguous()         )         multiple_choice_entity_position_ids = (             entity_position_ids.unsqueeze(1)....

[View in documentation](test_modeling_luke.py_docs.md)

### `multiple_choice_entity_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_entity_token_type_ids = (             entity_token_type_ids.unsqueeze(1...

[View in documentation](test_modeling_luke.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_luke.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_luke.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_luke.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_luke.py_docs.md)

### `num_choices`

Occurrences: 16

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         num_entity_classification_labels=9,   ...

[View in documentation](test_modeling_luke.py_docs.md)

### `num_entity_classification_labels`

Occurrences: 7

Context: ...     num_labels=3,         num_choices=4,         num_entity_classification_labels=9,         num_entity_pair_classification_labels=...

[View in documentation](test_modeling_luke.py_docs.md)

### `num_entity_pair_classification_labels`

Occurrences: 6

Context: ...      num_entity_classification_labels=9,         num_entity_pair_classification_labels=6,         num_entity_span_classification_labels=...

[View in documentation](test_modeling_luke.py_docs.md)

### `num_entity_span_classification_labels`

Occurrences: 6

Context: ... num_entity_pair_classification_labels=6,         num_entity_span_classification_labels=4,         use_entity_aware_attention=True,      ...

[View in documentation](test_modeling_luke.py_docs.md)

### `num_hidden_layers`

Occurrences: 9

Context: ...ntity_emb_size=6,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_luke.py_docs.md)

### `num_hidden_states_types`

Occurrences: 2

Context: ...        self.key_length = seq_length         self.num_hidden_states_types = 2  # hidden_states and entity_hidden_states    ...

[View in documentation](test_modeling_luke.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         num_entity_clas...

[View in documentation](test_modeling_luke.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...ty_length, key_length],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_luke.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_luke.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_luke.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": L...

[View in documentation](test_modeling_luke.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_luke.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 12

Context: ...# hidden_states and entity_hidden_states      def prepare_config_and_inputs(self):         # prepare words         input_ids ...

[View in documentation](test_modeling_luke.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_luke.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name in ["Q...

[View in documentation](test_modeling_luke.py_docs.md)

### `random_attention_mask`

Occurrences: 3

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_luke.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_luke.py_docs.md)

### `retain_grad`

Occurrences: 1

Context: ...ity_hidden_states[0]         entity_hidden_states.retain_grad()          output.flatten()[0].backward(retain_gr...

[View in documentation](test_modeling_luke.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(entity_hidden...

[View in documentation](test_modeling_luke.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_length = self.model_tester.se...

[View in documentation](test_modeling_luke.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         entity_inputs_dict = {k: v for k,...

[View in documentation](test_modeling_luke.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...text, entity_spans=[span], add_prefix_space=True, return_tensors="pt")          # move all values to device       ...

[View in documentation](test_modeling_luke.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_luke.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_luke.py_docs.md)

### `seq_length`

Occurrences: 24

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         entity_lengt...

[View in documentation](test_modeling_luke.py_docs.md)

### `sequence_labels`

Occurrences: 16

Context: ...ngth], self.mention_length             )          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_luke.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...           )          return inputs_dict      def setUp(self):         self.model_tester = LukeModelTeste...

[View in documentation](test_modeling_luke.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_luke.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...ity_position_ids=entity_position_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ..._span_classification(*config_and_inputs)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...config_class=LukeConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_entity_hidden_states_output`

Occurrences: 1

Context: ...ntity_length, key_length],             )      def test_entity_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_for_entity_classification`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_for_entity_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_for_entity_pair_classification`

Occurrences: 1

Context: ...ntity_classification(*config_and_inputs)      def test_for_entity_pair_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_for_entity_span_classification`

Occurrences: 1

Context: ..._pair_classification(*config_and_inputs)      def test_for_entity_span_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_for_masked_lm_with_word_only`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_masked_lm_with_word_only(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_inference_base_model`

Occurrences: 1

Context: ...rationTests(unittest.TestCase):     @slow     def test_inference_base_model(self):         model = LukeModel.from_pretrained(...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_inference_large_model`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_large_model(self):         model = LukeModel.from_pretrained(...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...heck_model(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "studio-ousia/luke-ba...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = True      # TODO: Fix the failed tests     def ...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_retain_grad_entity_hidden_states`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_retain_grad_entity_hidden_states(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_luke.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass   @require_torch class LukeMo...

[View in documentation](test_modeling_luke.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... LukeConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_luke.py_docs.md)

### `token_labels`

Occurrences: 15

Context: ...        )          sequence_labels = None         token_labels = None         choice_labels = None         entit...

[View in documentation](test_modeling_luke.py_docs.md)

### `token_type_ids`

Occurrences: 35

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_luke.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_luke.py_docs.md)

### `torch`

Occurrences: 31

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         LukeForEn...

[View in documentation](test_modeling_luke.py_docs.md)

### `torch_device`

Occurrences: 30

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_luke.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...the PyTorch LUKE model."""  import unittest  from transformers import LukeConfig, is_torch_available from transf...

[View in documentation](test_modeling_luke.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers import LukeConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_luke.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_luke.py_docs.md)

### `type_vocab_size`

Occurrences: 7

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_luke.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...ting suite for the PyTorch LUKE model."""  import unittest  from transformers import LukeConfig, is_torch_av...

[View in documentation](test_modeling_luke.py_docs.md)

### `use_attention_mask`

Occurrences: 4

Context: ...ntity_length=3,         mention_length=5,         use_attention_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_luke.py_docs.md)

### `use_entity_attention_mask`

Occurrences: 4

Context: ...pe_ids=True,         use_entity_ids=True,         use_entity_attention_mask=True,         use_entity_token_type_ids=True,    ...

[View in documentation](test_modeling_luke.py_docs.md)

### `use_entity_aware_attention`

Occurrences: 5

Context: ... num_entity_span_classification_labels=4,         use_entity_aware_attention=True,         scope=None,     ):         self.par...

[View in documentation](test_modeling_luke.py_docs.md)

### `use_entity_ids`

Occurrences: 3

Context: ...sk=True,         use_token_type_ids=True,         use_entity_ids=True,         use_entity_attention_mask=True,    ...

[View in documentation](test_modeling_luke.py_docs.md)

### `use_entity_position_ids`

Occurrences: 4

Context: ...,         use_entity_token_type_ids=True,         use_entity_position_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_luke.py_docs.md)

### `use_entity_token_type_ids`

Occurrences: 3

Context: ...,         use_entity_attention_mask=True,         use_entity_token_type_ids=True,         use_entity_position_ids=True,      ...

[View in documentation](test_modeling_luke.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...ue,         use_entity_position_ids=True,         use_labels=True,         vocab_size=99,         entity_vocab...

[View in documentation](test_modeling_luke.py_docs.md)

### `use_token_type_ids`

Occurrences: 5

Context: ...ength=5,         use_attention_mask=True,         use_token_type_ids=True,         use_entity_ids=True,         use_en...

[View in documentation](test_modeling_luke.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...sition_ids=True,         use_labels=True,         vocab_size=99,         entity_vocab_size=10,         entity_...

[View in documentation](test_modeling_luke.py_docs.md)

