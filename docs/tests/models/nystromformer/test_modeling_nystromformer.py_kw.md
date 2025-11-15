# Keywords: test_modeling_nystromformer.py

**File**: `tests/models/nystromformer/test_modeling_nystromformer.py`
**Keywords extracted**: 105

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...el."""  import unittest  from transformers import AutoTokenizer, NystromformerConfig, is_torch_available from tra...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `NystromformerConfig`

Occurrences: 3

Context: ...unittest  from transformers import AutoTokenizer, NystromformerConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `NystromformerForMultipleChoice`

Occurrences: 3

Context: ...mport (         NystromformerForMaskedLM,         NystromformerForMultipleChoice,         NystromformerForQuestionAnswering,      ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `NystromformerForQuestionAnswering`

Occurrences: 4

Context: ...,         NystromformerForMultipleChoice,         NystromformerForQuestionAnswering,         NystromformerForSequenceClassification, ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `NystromformerForSequenceClassification`

Occurrences: 5

Context: ...       NystromformerForQuestionAnswering,         NystromformerForSequenceClassification,         NystromformerForTokenClassification,    ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `NystromformerForTokenClassification`

Occurrences: 4

Context: ...  NystromformerForSequenceClassification,         NystromformerForTokenClassification,         NystromformerModel,     )   class Nystro...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `NystromformerModel`

Occurrences: 6

Context: ...     NystromformerForTokenClassification,         NystromformerModel,     )   class NystromformerModelTester:     def ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `NystromformerModelIntegrationTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class NystromformerModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `NystromformerModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class NystromformerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `NystromformerModelTester`

Occurrences: 2

Context: ...cation,         NystromformerModel,     )   class NystromformerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Nystromformer model."""  import unittest  from tr...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...,     )   class NystromformerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             NystromformerModel,    ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ....1726, 0.4716]]]         )          torch.testing.assert_close(output[:, :3, :3], expected_slice, rtol=1e-4, ato...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `choice_labels`

Occurrences: 11

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=NystromformerConfig, hidden_size=37)      def tes...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ter = NystromformerModelTester(self)         self.config_tester = ConfigTester(self, config_class=NystromformerCo...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_masked_lm(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_question_answering(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_for_sequence_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...            output = model(input_ids)[0]          expected_shape = torch.Size((1, 6, 768))         self.assertEqua...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...ssertEqual(output.shape, expected_shape)          expected_slice = torch.tensor(             [[[-0.4532, -0.0936, ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...romformer-512"         model = NystromformerModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `input_ids`

Occurrences: 22

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `input_mask`

Occurrences: 17

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ormers import AutoTokenizer, NystromformerConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "uw-madison/nystromformer-512"         model = ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `model_tester`

Occurrences: 13

Context: ... else {}     )      def setUp(self):         self.model_tester = NystromformerModelTester(self)         self.con...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ....tensor([[0, 1, 2, 3, 4, 5]])          with torch.no_grad():             output = model(input_ids)[0]      ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": N...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 8

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...mer-512")          encoding = tokenizer(sentence, return_tensors="pt")          with torch.no_grad():             ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `sequence_labels`

Occurrences: 13

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = NystromformerM...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ass=NystromformerConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_no_head(self):         model = NystromformerModel.from_pr...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `test_masked_lm_end_to_end`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_masked_lm_end_to_end(self):         sentence = "the [MASK] of Belgium ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "uw-madison/nystromfo...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ormerConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `token_labels`

Occurrences: 12

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `token_logits`

Occurrences: 2

Context: ...="pt")          with torch.no_grad():             token_logits = model(encoding.input_ids).logits          predi...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `token_type_ids`

Occurrences: 26

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `torch`

Occurrences: 7

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         Nystromfo...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ch Nystromformer model."""  import unittest  from transformers import AutoTokenizer, NystromformerConfig, is_tor...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...zer, NystromformerConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...e for the PyTorch Nystromformer model."""  import unittest  from transformers import AutoTokenizer, Nystromf...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_nystromformer.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_nystromformer.py_docs.md)

