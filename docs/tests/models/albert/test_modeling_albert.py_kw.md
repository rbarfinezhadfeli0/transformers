# Keywords: test_modeling_albert.py

**File**: `tests/models/albert/test_modeling_albert.py`
**Keywords extracted**: 128

---

## Keyword Index

### `AlbertConfig`

Occurrences: 3

Context: ...ackaging import version  from transformers import AlbertConfig, AutoTokenizer, is_torch_available from transform...

[View in documentation](test_modeling_albert.py_docs.md)

### `AlbertForMultipleChoice`

Occurrences: 3

Context: ...INING_MAPPING,         AlbertForMaskedLM,         AlbertForMultipleChoice,         AlbertForPreTraining,         AlbertForQ...

[View in documentation](test_modeling_albert.py_docs.md)

### `AlbertForPreTraining`

Occurrences: 3

Context: ...askedLM,         AlbertForMultipleChoice,         AlbertForPreTraining,         AlbertForQuestionAnswering,         Albe...

[View in documentation](test_modeling_albert.py_docs.md)

### `AlbertForQuestionAnswering`

Occurrences: 4

Context: ...ipleChoice,         AlbertForPreTraining,         AlbertForQuestionAnswering,         AlbertForSequenceClassification,        ...

[View in documentation](test_modeling_albert.py_docs.md)

### `AlbertForSequenceClassification`

Occurrences: 5

Context: ...ning,         AlbertForQuestionAnswering,         AlbertForSequenceClassification,         AlbertForTokenClassification,         Al...

[View in documentation](test_modeling_albert.py_docs.md)

### `AlbertForTokenClassification`

Occurrences: 3

Context: ...         AlbertForSequenceClassification,         AlbertForTokenClassification,         AlbertModel,     )   class AlbertModelTe...

[View in documentation](test_modeling_albert.py_docs.md)

### `AlbertModel`

Occurrences: 6

Context: ...on,         AlbertForTokenClassification,         AlbertModel,     )   class AlbertModelTester:     def __init_...

[View in documentation](test_modeling_albert.py_docs.md)

### `AlbertModelIntegrationTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class AlbertModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_albert.py_docs.md)

### `AlbertModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class AlbertModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_albert.py_docs.md)

### `AlbertModelTester`

Occurrences: 2

Context: ...lassification,         AlbertModel,     )   class AlbertModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_albert.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...t version  from transformers import AlbertConfig, AutoTokenizer, is_torch_available from transformers.models.auto...

[View in documentation](test_modeling_albert.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_albert.py_docs.md)

### `ForPreTraining`

Occurrences: 1

Context: ...e()         else {}     )      # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dic...

[View in documentation](test_modeling_albert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_albert.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_albert.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_albert.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_albert.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...rtModel,     )   class AlbertModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_albert.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...  # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_albert.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             AlbertModel,           ...

[View in documentation](test_modeling_albert.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...5049, -0.2784]]]         )          torch.testing.assert_close(output[:, 1:4, 1:4], expected_slice, rtol=1e-4, a...

[View in documentation](test_modeling_albert.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_albert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=8,         t...

[View in documentation](test_modeling_albert.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...rt/albert-base-v2"         device = "cpu"         attn_implementation = "sdpa"         max_length = 64          tokeniz...

[View in documentation](test_modeling_albert.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_albert.py_docs.md)

### `choice_labels`

Occurrences: 11

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_albert.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_albert.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=AlbertConfig, hidden_size=37)      def test_confi...

[View in documentation](test_modeling_albert.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = AlbertModelTester(self)         self.config_tester = ConfigTester(self, config_class=AlbertConfig, h...

[View in documentation](test_modeling_albert.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...e, (self.batch_size, config.num_labels))      def create_and_check_for_masked_lm(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_albert.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_multiple_choice(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_albert.py_docs.md)

### `create_and_check_for_pretraining`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_for_pretraining(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_albert.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_question_answering(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_albert.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_for_sequence_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_albert.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...            inner_group_num=1,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_albert.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...rained(             distilbert_model,             device_map=device,             attn_implementation=attn_impl...

[View in documentation](test_modeling_albert.py_docs.md)

### `distilbert_model`

Occurrences: 3

Context: ...his test requires torch >= 2.4 to run.")          distilbert_model = "albert/albert-base-v2"         device = "cpu" ...

[View in documentation](test_modeling_albert.py_docs.md)

### `eg_predicted_mask`

Occurrences: 3

Context: ...          logits = model(**inputs).logits         eg_predicted_mask = tokenizer.decode(logits[0, 4].topk(5).indices) ...

[View in documentation](test_modeling_albert.py_docs.md)

### `embedding_size`

Occurrences: 5

Context: ...  use_labels=True,         vocab_size=32,         embedding_size=8,         hidden_size=16,         num_hidden_lay...

[View in documentation](test_modeling_albert.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_albert.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_albert.py_docs.md)

### `ep_predicted_mask`

Occurrences: 2

Context: ...s["input_ids"], inputs["attention_mask"])         ep_predicted_mask = tokenizer.decode(result.logits[0, 4].topk(5).in...

[View in documentation](test_modeling_albert.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...ut_ids, attention_mask=attention_mask)[0]         expected_shape = torch.Size((1, 11, 768))         self.assertEqu...

[View in documentation](test_modeling_albert.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...assertEqual(output.shape, expected_shape)         expected_slice = torch.tensor(             [[[-0.6513, 1.5035, -...

[View in documentation](test_modeling_albert.py_docs.md)

### `exported_program`

Occurrences: 2

Context: ..."arrondissement", "bastille"],         )          exported_program = torch.export.export(             model,        ...

[View in documentation](test_modeling_albert.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...lbert/albert-base-v1"         model = AlbertModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_albert.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_albert.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...ch_available from transformers.models.auto import get_values from transformers.testing_utils import require_to...

[View in documentation](test_modeling_albert.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=20,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_albert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=20,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_albert.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ... vocab_size=32,         embedding_size=8,         hidden_size=16,         num_hidden_layers=2,         # this n...

[View in documentation](test_modeling_albert.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_albert.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...ze=2,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_albert.py_docs.md)

### `inner_group_num`

Occurrences: 1

Context: ...hidden_groups=self.num_hidden_groups,             inner_group_num=1,         )      def create_and_check_model(    ...

[View in documentation](test_modeling_albert.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_albert.py_docs.md)

### `input_mask`

Occurrences: 17

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_albert.py_docs.md)

### `inputs_dict`

Occurrences: 8

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_albert.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._groups=2,         num_attention_heads=4,         intermediate_size=20,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_albert.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ... transformers import AlbertConfig, AutoTokenizer, is_torch_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_albert.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_albert.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_albert.py_docs.md)

### `mask_token`

Occurrences: 1

Context: ... tokenizer(             f"Paris is the {tokenizer.mask_token} of France.",             return_tensors="pt",   ...

[View in documentation](test_modeling_albert.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...cpu"         attn_implementation = "sdpa"         max_length = 64          tokenizer = AutoTokenizer.from_pret...

[View in documentation](test_modeling_albert.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=8,         type_vocab_size=2,         type_sequen...

[View in documentation](test_modeling_albert.py_docs.md)

### `model_class`

Occurrences: 3

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_albert.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "albert/albert-base-v1"         model = AlbertM...

[View in documentation](test_modeling_albert.py_docs.md)

### `model_tester`

Occurrences: 16

Context: ...labels"] = torch.zeros(                     (self.model_tester.batch_size, self.model_tester.seq_length), dtype=...

[View in documentation](test_modeling_albert.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_albert.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_albert.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_albert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..., 1, 1, 1, 1, 1, 1, 1, 1, 1]])         with torch.no_grad():             output = model(input_ids, attentio...

[View in documentation](test_modeling_albert.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_layers`!         num_hidden_groups=2,         num_attention_heads=4,         intermediate_size=20,         hidden_a...

[View in documentation](test_modeling_albert.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_albert.py_docs.md)

### `num_hidden_groups`

Occurrences: 5

Context: ...ds to be the same as `num_hidden_layers`!         num_hidden_groups=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_albert.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...embedding_size=8,         hidden_size=16,         num_hidden_layers=2,         # this needs to be the same as `num_hi...

[View in documentation](test_modeling_albert.py_docs.md)

### `num_labels`

Occurrences: 8

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_albert.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...he License.   import unittest  import pytest from packaging import version  from transformers import AlbertCo...

[View in documentation](test_modeling_albert.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": A...

[View in documentation](test_modeling_albert.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_albert.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.prediction_logits.shape, (self.batch_size, self.seq_length, self.vo...

[View in documentation](test_modeling_albert.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 8

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_albert.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_albert.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...ions under the License.   import unittest  import pytest from packaging import version  from transformers ...

[View in documentation](test_modeling_albert.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_albert.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...get_values from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_albert.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_albert.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...e {tokenizer.mask_token} of France.",             return_tensors="pt",             padding="max_length",          ...

[View in documentation](test_modeling_albert.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_albert.py_docs.md)

### `sentence_order_label`

Occurrences: 2

Context: ...ids,             labels=token_labels,             sentence_order_label=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_albert.py_docs.md)

### `seq_length`

Occurrences: 13

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_albert.py_docs.md)

### `sequence_labels`

Occurrences: 14

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_albert.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...            )         return inputs_dict      def setUp(self):         self.model_tester = AlbertModelTes...

[View in documentation](test_modeling_albert.py_docs.md)

### `sop_logits`

Occurrences: 1

Context: ...cab_size))         self.parent.assertEqual(result.sop_logits.shape, (self.batch_size, config.num_labels))     ...

[View in documentation](test_modeling_albert.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_albert.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_albert.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...nfig_class=AlbertConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_albert.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_albert.py_docs.md)

### `test_export`

Occurrences: 1

Context: ... @slow     @pytest.mark.torch_export_test     def test_export(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_albert.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...heck_for_pretraining(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_albert.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_albert.py_docs.md)

### `test_for_pretraining`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_pretraining(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_albert.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_albert.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_albert.py_docs.md)

### `test_inference_no_head_absolute_embedding`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_no_head_absolute_embedding(self):         model = AlbertModel.from_pretraine...

[View in documentation](test_modeling_albert.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_albert.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "albert/albert-base-v...

[View in documentation](test_modeling_albert.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_albert.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_albert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_albert.py_docs.md)

### `token_labels`

Occurrences: 12

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_albert.py_docs.md)

### `token_type_ids`

Occurrences: 26

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_albert.py_docs.md)

### `torch`

Occurrences: 14

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MODEL_FOR...

[View in documentation](test_modeling_albert.py_docs.md)

### `torch_device`

Occurrences: 9

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_albert.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...rtol=1e-4, atol=1e-4)      @slow     @pytest.mark.torch_export_test     def test_export(self):         if version.par...

[View in documentation](test_modeling_albert.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...import pytest from packaging import version  from transformers import AlbertConfig, AutoTokenizer, is_torch_avai...

[View in documentation](test_modeling_albert.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...ertConfig, AutoTokenizer, is_torch_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_albert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_albert.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ..._embeddings=8,         type_vocab_size=2,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_albert.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...b=0.1,         max_position_embeddings=8,         type_vocab_size=2,         type_sequence_label_size=2,         in...

[View in documentation](test_modeling_albert.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest  import pytest from packaging import version  fro...

[View in documentation](test_modeling_albert.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_albert.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=32,         embedding_si...

[View in documentation](test_modeling_albert.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_albert.py_docs.md)

### `version`

Occurrences: 3

Context: ...ort unittest  import pytest from packaging import version  from transformers import AlbertConfig, AutoToken...

[View in documentation](test_modeling_albert.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=32,         embedding_size=8,         hidden_size...

[View in documentation](test_modeling_albert.py_docs.md)

