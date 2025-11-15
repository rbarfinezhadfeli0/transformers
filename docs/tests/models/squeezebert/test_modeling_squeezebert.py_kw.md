# Keywords: test_modeling_squeezebert.py

**File**: `tests/models/squeezebert/test_modeling_squeezebert.py`
**Keywords extracted**: 108

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The SqueezeBert authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `SqueezeBert`

Occurrences: 1

Context: ...# Copyright 2020 The SqueezeBert authors and The HuggingFace Inc. team. # # Licens...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `SqueezeBertConfig`

Occurrences: 3

Context: ...ense.   import unittest  from transformers import SqueezeBertConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `SqueezeBertForMultipleChoice`

Occurrences: 3

Context: ... import (         SqueezeBertForMaskedLM,         SqueezeBertForMultipleChoice,         SqueezeBertForQuestionAnswering,        ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `SqueezeBertForQuestionAnswering`

Occurrences: 4

Context: ...LM,         SqueezeBertForMultipleChoice,         SqueezeBertForQuestionAnswering,         SqueezeBertForSequenceClassification,   ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `SqueezeBertForSequenceClassification`

Occurrences: 6

Context: ...         SqueezeBertForQuestionAnswering,         SqueezeBertForSequenceClassification,         SqueezeBertForTokenClassification,      ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `SqueezeBertForTokenClassification`

Occurrences: 4

Context: ...    SqueezeBertForSequenceClassification,         SqueezeBertForTokenClassification,         SqueezeBertModel,     )   class SqueezeB...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `SqueezeBertModel`

Occurrences: 5

Context: ...       SqueezeBertForTokenClassification,         SqueezeBertModel,     )   class SqueezeBertModelTester:     def __...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `SqueezeBertModelIntegrationTest`

Occurrences: 1

Context: ...ncepiece @require_tokenizers @require_torch class SqueezeBertModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `SqueezeBertModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SqueezeBertModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `SqueezeBertModelTester`

Occurrences: 2

Context: ...fication,         SqueezeBertModel,     )   class SqueezeBertModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...el,     )   class SqueezeBertModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             SqueezeBertModel,      ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...0.6401, -0.0349, -0.6041]])         torch.testing.assert_close(output, expected_tensor, rtol=1e-4, atol=1e-4) ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...ropout_prob=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, labels=token_labels)         self.par...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `choice_labels`

Occurrences: 11

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (confi...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=SqueezeBertConfig, dim=37)      def test_config(s...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ester = SqueezeBertModelTester(self)         self.config_tester = ConfigTester(self, config_class=SqueezeBertConf...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `create_and_check_squeezebert_for_masked_lm`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_squeezebert_for_masked_lm(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `create_and_check_squeezebert_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_squeezebert_for_multiple_choice(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `create_and_check_squeezebert_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_squeezebert_for_question_answering(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `create_and_check_squeezebert_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_squeezebert_for_sequence_classification(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `create_and_check_squeezebert_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_squeezebert_for_token_classification(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `create_and_check_squeezebert_model`

Occurrences: 2

Context: ...put_groups=self.output_groups,         )      def create_and_check_squeezebert_model(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...f):         return SqueezeBertConfig(             embedding_size=self.hidden_size,             vocab_size=self.voc...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...mask=input_mask, start_positions=sequence_labels, end_positions=sequence_labels         )         self.parent.ass...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...2]])         output = model(input_ids)[0]         expected_shape = torch.Size((1, 3))         self.assertEqual(out...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `expected_tensor`

Occurrences: 2

Context: ...assertEqual(output.shape, expected_shape)         expected_tensor = torch.tensor([[0.6401, -0.0349, -0.6041]])     ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ezebert-uncased"         model = SqueezeBertModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, input_mask, ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=64,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...diate_size=64,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `ids_tensor`

Occurrences: 5

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `input_ids`

Occurrences: 20

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `input_mask`

Occurrences: 17

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...abels, choice_labels) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `intermediate_groups`

Occurrences: 5

Context: ...roups=2,         post_attention_groups=2,         intermediate_groups=4,         output_groups=1,     ):         self.p...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=64,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...test  from transformers import SqueezeBertConfig, is_torch_available from transformers.testing_utils import require_se...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `k_groups`

Occurrences: 5

Context: ...,         scope=None,         q_groups=2,         k_groups=2,         v_groups=2,         post_attention_gro...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "squeezebert/squeezebert-uncased"         model...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `model_tester`

Occurrences: 13

Context: ...eddings = True      def setUp(self):         self.model_tester = SqueezeBertModelTester(self)         self.confi...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=64,         hidden_a...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `num_choices`

Occurrences: 9

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,         q_groups=2,       ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `output_groups`

Occurrences: 5

Context: ..._groups=2,         intermediate_groups=4,         output_groups=1,     ):         self.parent = parent         se...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... is_torch_available()         else None     )     pipeline_model_mapping = (         {             "feature-extraction": S...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `post_attention_groups`

Occurrences: 5

Context: ...,         k_groups=2,         v_groups=2,         post_attention_groups=2,         intermediate_groups=4,         output_...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 8

Context: ...      self.output_groups = output_groups      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `q_groups`

Occurrences: 5

Context: ...       num_choices=4,         scope=None,         q_groups=2,         k_groups=2,         v_groups=2,       ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_sentencepiece, require_tokenizers, require_torch, slow, torch_d...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...rmers.testing_utils import require_sentencepiece, require_tokenizers, require_torch, slow, torch_device  from ...test_...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...import require_sentencepiece, require_tokenizers, require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_squeezebert_model(self):         ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `sequence_labels`

Occurrences: 13

Context: ...mask([self.batch_size, self.seq_length])          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...    )      test_resize_embeddings = True      def setUp(self):         self.model_tester = SqueezeBertMod...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...            input_ids, attention_mask=input_mask, start_positions=sequence_labels, end_positions=sequence_labels   ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `test_config`

Occurrences: 1

Context: ... config_class=SqueezeBertConfig, dim=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...izers, require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...ck_squeezebert_model(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ...zebert_for_masked_lm(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `test_inference_classification_head`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_classification_head(self):         model = SqueezeBertForSequenceClas...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ple_choice(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "squeezebert/squeezeb...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `test_squeezebert_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_squeezebert_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...eBertConfig, is_torch_available from transformers.testing_utils import require_sentencepiece, require_tokenizers,...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `token_labels`

Occurrences: 12

Context: ..._length])          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `torch`

Occurrences: 5

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         SqueezeBe...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...cepiece, require_tokenizers, require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ations under the License.   import unittest  from transformers import SqueezeBertConfig, is_torch_available from...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...import SqueezeBertConfig, is_torch_available from transformers.testing_utils import require_sentencepiece, require_tokenizers,...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `type_vocab_size`

Occurrences: 3

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest  from transformers import SqueezeBertConfig, is_t...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         vocab_siz...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `v_groups`

Occurrences: 5

Context: ...,         q_groups=2,         k_groups=2,         v_groups=2,         post_attention_groups=2,         inter...

[View in documentation](test_modeling_squeezebert.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ..._type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_squeezebert.py_docs.md)

