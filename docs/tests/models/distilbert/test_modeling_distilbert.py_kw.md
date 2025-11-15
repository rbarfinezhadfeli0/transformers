# Keywords: test_modeling_distilbert.py

**File**: `tests/models/distilbert/test_modeling_distilbert.py`
**Keywords extracted**: 142

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...ort torch      from transformers import (         AutoTokenizer,         DistilBertForMaskedLM,         DistilBer...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `DistilBertConfig`

Occurrences: 4

Context: ...unittest  import pytest  from transformers import DistilBertConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `DistilBertForMultipleChoice`

Occurrences: 5

Context: ...Tokenizer,         DistilBertForMaskedLM,         DistilBertForMultipleChoice,         DistilBertForQuestionAnswering,         ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `DistilBertForQuestionAnswering`

Occurrences: 4

Context: ...dLM,         DistilBertForMultipleChoice,         DistilBertForQuestionAnswering,         DistilBertForSequenceClassification,    ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `DistilBertForSequenceClassification`

Occurrences: 5

Context: ...,         DistilBertForQuestionAnswering,         DistilBertForSequenceClassification,         DistilBertForTokenClassification,       ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `DistilBertForTokenClassification`

Occurrences: 4

Context: ...     DistilBertForSequenceClassification,         DistilBertForTokenClassification,         DistilBertModel,     )     from transfor...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `DistilBertModel`

Occurrences: 7

Context: ...        DistilBertForTokenClassification,         DistilBertModel,     )     from transformers.models.distilbert.mo...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `DistilBertModelIntegrationTest`

Occurrences: 1

Context: ...-1], rtol=4e-2, atol=4e-2)   @require_torch class DistilBertModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `DistilBertModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class DistilBertModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `DistilBertModelTester`

Occurrences: 2

Context: ...import is_torch_greater_or_equal_than_2_4   class DistilBertModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...ll_model_classes:             dummy_input = torch.LongTensor(                 [                     [1, 2, 3, ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...l_than_2_4   class DistilBertModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `_create_sinusoidal_embeddings`

Occurrences: 2

Context: ...mers.models.distilbert.modeling_distilbert import _create_sinusoidal_embeddings     from transformers.pytorch_utils import is_tor...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             DistilBertModel,       ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `assert_close`

Occurrences: 5

Context: ....hidden_states[-1]                  torch.testing.assert_close(logits_fa, logits, rtol=4e-2, atol=4e-2)         ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `attention_mask`

Occurrences: 16

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, labels=token_labels)         self.par...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `attn_implementation`

Occurrences: 5

Context: ...                tmpdirname, dtype=torch.bfloat16, attn_implementation="flash_attention_2"                 )            ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `choice_labels`

Occurrences: 11

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (confi...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=DistilBertConfig, dim=37)      def test_config(se...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...tester = DistilBertModelTester(self)         self.config_tester = ConfigTester(self, config_class=DistilBertConfi...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `create_and_check_distilbert_for_masked_lm`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_distilbert_for_masked_lm(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `create_and_check_distilbert_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_distilbert_for_multiple_choice(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `create_and_check_distilbert_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_distilbert_for_question_answering(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `create_and_check_distilbert_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_distilbert_for_sequence_classification(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `create_and_check_distilbert_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_distilbert_for_token_classification(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `create_and_check_distilbert_model`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_distilbert_model(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...rained(             distilbert_model,             device_map=device,             attn_implementation=attn_impl...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `distilbert_model`

Occurrences: 3

Context: ...his test requires torch >= 2.4 to run.")          distilbert_model = "distilbert-base-uncased"         device = "cpu...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `dummy_attention_mask`

Occurrences: 6

Context: ...     ]             ).to(torch_device)             dummy_attention_mask = torch.LongTensor(                 [            ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `dummy_input`

Occurrences: 10

Context: ...odel_class in self.all_model_classes:             dummy_input = torch.LongTensor(                 [            ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `eager_predicted_mask`

Occurrences: 3

Context: ...          logits = model(**inputs).logits         eager_predicted_mask = tokenizer.decode(logits[0, 4].topk(5).indices) ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...mask=input_mask, start_positions=sequence_labels, end_positions=sequence_labels         )         self.parent.ass...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...ut_ids, attention_mask=attention_mask)[0]         expected_shape = torch.Size((1, 11, 768))         self.assertEqu...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...assertEqual(output.shape, expected_shape)         expected_slice = torch.tensor(             [[[-0.1639, 0.3299, 0...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `exported_predicted_mask`

Occurrences: 2

Context: ...s["input_ids"], inputs["attention_mask"])         exported_predicted_mask = tokenizer.decode(result.logits[0, 4].topk(5).in...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `exported_program`

Occurrences: 2

Context: ...t", "centre", "southernmost"],         )          exported_program = torch.export.export(             model,        ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `flash_attn_test`

Occurrences: 2

Context: ...n     @require_torch_accelerator     @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...ert-base-uncased"         model = DistilBertModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, input_mask, ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...    n_heads=self.num_attention_heads,             hidden_dim=self.intermediate_size,             hidden_act=se...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...s = model(dummy_input, output_hidden_states=True).hidden_states[-1]                 logits_fa = model_fa(dummy_in...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `ids_tensor`

Occurrences: 5

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `input_ids`

Occurrences: 22

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `input_mask`

Occurrences: 17

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `inputs_dict`

Occurrences: 4

Context: ...abels, choice_labels) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ytest  from transformers import DistilBertConfig, is_torch_available from transformers.testing_utils import require_fl...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `is_torch_greater_or_equal_than_2_4`

Occurrences: 2

Context: ...ddings     from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4   class DistilBertModelTester:     def __init__( ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `logits_fa`

Occurrences: 8

Context: ...en_states=True).hidden_states[-1]                 logits_fa = model_fa(dummy_input, output_hidden_states=True...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `mask_token`

Occurrences: 1

Context: ... tokenizer(             f"Paris is the {tokenizer.mask_token} of France.",             return_tensors="pt",   ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...cpu"         attn_implementation = "sdpa"         max_length = 64          tokenizer = AutoTokenizer.from_pret...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `model_class`

Occurrences: 8

Context: ...ivalence(self):         import torch          for model_class in self.all_model_classes:             dummy_inpu...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `model_fa`

Occurrences: 8

Context: ...model.save_pretrained(tmpdirname)                 model_fa = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "distilbert-base-uncased"         model = Disti...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `model_tester`

Occurrences: 16

Context: ...eddings = True      def setUp(self):         self.model_tester = DistilBertModelTester(self)         self.config...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `modeling_distilbert`

Occurrences: 1

Context: ...el,     )     from transformers.models.distilbert.modeling_distilbert import _create_sinusoidal_embeddings     from tra...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `n_heads`

Occurrences: 1

Context: ...     n_layers=self.num_hidden_layers,             n_heads=self.num_attention_heads,             hidden_dim=...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `n_layers`

Occurrences: 1

Context: ...ze,             dim=self.hidden_size,             n_layers=self.num_hidden_layers,             n_heads=self....

[View in documentation](test_modeling_distilbert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..., 1, 1, 1, 1, 1, 1, 1, 1, 1]])         with torch.no_grad():             output = model(input_ids, attentio...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `num_choices`

Occurrences: 9

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `output_fa`

Occurrences: 4

Context: ...a, logits, rtol=4e-2, atol=4e-2)                  output_fa = model_fa(dummy_input, attention_mask=dummy_atte...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...ice)                  logits = model(dummy_input, output_hidden_states=True).hidden_states[-1]                 logits_fa...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... is_torch_available()         else None     )     pipeline_model_mapping = (         {             "feature-extraction": D...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...ertTrue(             torch.equal(model.embeddings.position_embeddings.weight, sinusoidal_pos_embds)         )      def ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 8

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `pytest`

Occurrences: 4

Context: ... License. import tempfile import unittest  import pytest  from transformers import DistilBertConfig, is_to...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...reate_sinusoidal_embeddings     from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4   class...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `require_flash_attn`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_flash_attn, require_torch, require_torch_accelerator, slow, ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...sformers.testing_utils import require_flash_attn, require_torch, require_torch_accelerator, slow, torch_device  f...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...g_utils import require_flash_attn, require_torch, require_torch_accelerator, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...e {tokenizer.mask_token} of France.",             return_tensors="pt",             padding="max_length",          ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_distilbert_model(self):         c...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_fa = model_clas...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `sequence_labels`

Occurrences: 13

Context: ...mask([self.batch_size, self.seq_length])          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...  test_resize_position_embeddings = True      def setUp(self):         self.model_tester = DistilBertMode...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `sinusoidal_pos_embds`

Occurrences: 4

Context: ...ncodings(self):         config = DistilBertConfig(sinusoidal_pos_embds=True)         model = DistilBertModel(config=conf...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...            input_ids, attention_mask=input_mask, start_positions=sequence_labels, end_positions=sequence_labels   ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...sions and # limitations under the License. import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_config`

Occurrences: 1

Context: ..., config_class=DistilBertConfig, dim=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...re_torch_accelerator, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_distilbert_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_distilbert_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_distilbert_model_with_sinusoidal_encodings`

Occurrences: 1

Context: ...eck_distilbert_model(*config_and_inputs)      def test_distilbert_model_with_sinusoidal_encodings(self):         config = DistilBertConfig(sinusoid...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_export`

Occurrences: 1

Context: ... @pytest.mark.torch_export_test     @slow     def test_export(self):         if not is_torch_greater_or_equal_t...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_flash_attn_2_inference_equivalence`

Occurrences: 1

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equivalence(self):         import torch          for model_cl...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equivalence_right_padding(self):         import torch          for model_cl...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ....weight, sinusoidal_pos_embds)         )      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ...ilbert_for_masked_lm(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_inference_no_head_absolute_embedding`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_no_head_absolute_embedding(self):         model = DistilBertModel.from_pretr...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ple_choice(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "distilbert-base-unca...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     test_resize_embeddings = True     test_resize_position_embeddings = True...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `test_resize_position_embeddings`

Occurrences: 1

Context: ...se {}     )     test_resize_embeddings = True     test_resize_position_embeddings = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...lBertConfig, is_torch_available from transformers.testing_utils import require_flash_attn, require_torch, require...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `token_labels`

Occurrences: 12

Context: ..._length])          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `torch`

Occurrences: 26

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `torch_device`

Occurrences: 15

Context: ..., require_torch, require_torch_accelerator, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...ed_slice, rtol=1e-4, atol=1e-4)      @pytest.mark.torch_export_test     @slow     def test_export(self):         if n...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ort tempfile import unittest  import pytest  from transformers import DistilBertConfig, is_torch_available from ...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `transformers.models.distilbert.modeling_distilbert`

Occurrences: 1

Context: ...fication,         DistilBertModel,     )     from transformers.models.distilbert.modeling_distilbert import _create_sinusoidal_embeddings     from tra...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `transformers.pytorch_utils`

Occurrences: 1

Context: ...ert import _create_sinusoidal_embeddings     from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4   class...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... import DistilBertConfig, is_torch_available from transformers.testing_utils import require_flash_attn, require_torch, require...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `type_vocab_size`

Occurrences: 3

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...tations under the License. import tempfile import unittest  import pytest  from transformers import DistilBe...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         vocab_siz...

[View in documentation](test_modeling_distilbert.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ..._type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_distilbert.py_docs.md)

