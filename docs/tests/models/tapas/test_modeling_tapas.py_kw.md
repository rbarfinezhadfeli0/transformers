# Keywords: test_modeling_tapas.py

**File**: `tests/models/tapas/test_modeling_tapas.py`
**Keywords extracted**: 211

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_tapas.py_docs.md)

### `DataFrame`

Occurrences: 3

Context: ...Which footballer is 33 years old?"     table = pd.DataFrame.from_dict(data)      return table, queries   def ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...prepared by the user         float_answer = torch.FloatTensor(float_answer).to(torch_device)          # forward...

[View in documentation](test_modeling_tapas.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_modeling_tapas.py_docs.md)

### `IndexMap`

Occurrences: 7

Context: ...mers.models.tapas.modeling_tapas import (         IndexMap,         ProductIndexMap,         flatten,       ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ... = IndexMap(indices=torch.zeros(shape).type(torch.LongTensor), num_segments=1, batch_dims=3)         batched_i...

[View in documentation](test_modeling_tapas.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_tapas.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `ProductIndexMap`

Occurrences: 5

Context: ...modeling_tapas import (         IndexMap,         ProductIndexMap,         flatten,         gather,         range_i...

[View in documentation](test_modeling_tapas.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ... -0.970244825]], device=torch_device         )  # PyTorch model outputs [[16.5679, -3.0668, -2.3442, -0.967...

[View in documentation](test_modeling_tapas.py_docs.md)

### `SegmentedTensors`

Occurrences: 1

Context: ...         1.0 | 3.0 | 4.0         Returns:         SegmentedTensors with the tables.         """         values = tor...

[View in documentation](test_modeling_tapas.py_docs.md)

### `TapasConfig`

Occurrences: 3

Context: ...,     MODEL_FOR_TOKEN_CLASSIFICATION_MAPPING,     TapasConfig,     is_torch_available, ) from transformers.mode...

[View in documentation](test_modeling_tapas.py_docs.md)

### `TapasForQuestionAnswering`

Occurrences: 14

Context: ...ormers import (         TapasForMaskedLM,         TapasForQuestionAnswering,         TapasForSequenceClassification,         ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `TapasForSequenceClassification`

Occurrences: 6

Context: ...kedLM,         TapasForQuestionAnswering,         TapasForSequenceClassification,         TapasModel,         TapasTokenizer,     ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `TapasModel`

Occurrences: 5

Context: ...,         TapasForSequenceClassification,         TapasModel,         TapasTokenizer,     )     from transform...

[View in documentation](test_modeling_tapas.py_docs.md)

### `TapasModelIntegrationTest`

Occurrences: 1

Context: ... answer_text, float_answer   @require_torch class TapasModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `TapasModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class TapasModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_tapas.py_docs.md)

### `TapasModelTester`

Occurrences: 3

Context: ...   reduce_mean,         reduce_sum,     )   class TapasModelTester:     """You can also import this e.g from .test_m...

[View in documentation](test_modeling_tapas.py_docs.md)

### `TapasTokenizer`

Occurrences: 2

Context: ...quenceClassification,         TapasModel,         TapasTokenizer,     )     from transformers.models.tapas.modelin...

[View in documentation](test_modeling_tapas.py_docs.md)

### `TapasUtilitiesTest`

Occurrences: 1

Context: ...sor, rtol=0.05, atol=0.05)   @require_torch class TapasUtilitiesTest(unittest.TestCase):     def _prepare_tables(self)...

[View in documentation](test_modeling_tapas.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...odeling_tapas import TapasModelTester"""      def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_tapas.py_docs.md)

### `_prepare_for_class`

Occurrences: 1

Context: ...    )      test_resize_embeddings = True      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_tapas.py_docs.md)

### `_prepare_tables`

Occurrences: 6

Context: ...ss TapasUtilitiesTest(unittest.TestCase):     def _prepare_tables(self):         """Prepares two tables, both with ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `agg_temperature`

Occurrences: 5

Context: ...loss_delta=25.0,         temperature=1.0,         agg_temperature=1.0,         use_gumbel_for_cells=False,         ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `aggregation_labels`

Occurrences: 11

Context: ..._scale = None         float_answer = None         aggregation_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_tapas.py_docs.md)

### `aggregation_loss_importance`

Occurrences: 5

Context: ...gregation_labels=4,         num_labels=2,         aggregation_loss_importance=0.8,         use_answer_as_supervision=True,     ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             TapasModel,            ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `allow_empty_column_selection`

Occurrences: 5

Context: ...ell=True,         select_one_column=True,         allow_empty_column_selection=False,         init_cell_selection_weights_to_zer...

[View in documentation](test_modeling_tapas.py_docs.md)

### `answer_coordinates`

Occurrences: 5

Context: ...?"]     table = pd.DataFrame.from_dict(data)      answer_coordinates = [[(0, 0)], [(0, 2), (1, 2)]]     answer_text = ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `answer_loss_cutoff`

Occurrences: 5

Context: ...",         cell_selection_preference=0.5,         answer_loss_cutoff=100,         max_num_rows=64,         max_num_col...

[View in documentation](test_modeling_tapas.py_docs.md)

### `answer_loss_importance`

Occurrences: 5

Context: ...,         use_answer_as_supervision=True,         answer_loss_importance=0.001,         use_normalized_answer_loss=False, ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `answer_text`

Occurrences: 5

Context: ...er_coordinates = [[(0, 0)], [(0, 2), (1, 2)]]     answer_text = [["Lionel Messi"], ["1462"]]     float_answer =...

[View in documentation](test_modeling_tapas.py_docs.md)

### `as_tensor`

Occurrences: 6

Context: ...def test_reduce_max(self):         values = torch.as_tensor([2.0, 1.0, 0.0, 3.0])         index = IndexMap(in...

[View in documentation](test_modeling_tapas.py_docs.md)

### `assert_allclose`

Occurrences: 8

Context: ...educe_sum(values, cell_index)          np.testing.assert_allclose(row_sum.numpy(), [[6.0, 3.0, 8.0], [6.0, 3.0, 8.0...

[View in documentation](test_modeling_tapas.py_docs.md)

### `assert_array_equal`

Occurrences: 12

Context: ...ive back the original indices.         np.testing.assert_array_equal(row_index.indices.numpy(), row_index_proj.indices...

[View in documentation](test_modeling_tapas.py_docs.md)

### `assert_close`

Occurrences: 12

Context: ...ce=torch_device,         )          torch.testing.assert_close(outputs.last_hidden_state[:, :3, :3], expected_sl...

[View in documentation](test_modeling_tapas.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         initializer_range=0.02,         max_...

[View in documentation](test_modeling_tapas.py_docs.md)

### `average_approximation_function`

Occurrences: 5

Context: ...=False,         use_gumbel_for_agg=False,         average_approximation_function="ratio",         cell_selection_preference=0.5,  ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `average_logits_per_cell`

Occurrences: 5

Context: ..._num_rows=64,         max_num_columns=32,         average_logits_per_cell=True,         select_one_column=True,         all...

[View in documentation](test_modeling_tapas.py_docs.md)

### `batch_dims`

Occurrences: 11

Context: ...       ),             num_segments=3,             batch_dims=1,         )         col_index = IndexMap(       ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `batch_shape`

Occurrences: 4

Context: ...e)))      def test_range_index_map(self):         batch_shape = [3, 4]         num_segments = 5         index =...

[View in documentation](test_modeling_tapas.py_docs.md)

### `batch_size`

Occurrences: 33

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_tapas.py_docs.md)

### `batched_index`

Occurrences: 2

Context: ...ten(col_index)          shape = [3, 4, 5]         batched_index = IndexMap(indices=torch.zeros(shape).type(torch....

[View in documentation](test_modeling_tapas.py_docs.md)

### `batched_index_flat`

Occurrences: 3

Context: ...ongTensor), num_segments=1, batch_dims=3)         batched_index_flat = flatten(batched_index)          np.testing.asse...

[View in documentation](test_modeling_tapas.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...import copy import unittest from functools import cached_property  import numpy as np import pandas as pd  from tra...

[View in documentation](test_modeling_tapas.py_docs.md)

### `cell_index`

Occurrences: 14

Context: ...index, col_index = self._prepare_tables()         cell_index = ProductIndexMap(row_index, col_index)         r...

[View in documentation](test_modeling_tapas.py_docs.md)

### `cell_mean`

Occurrences: 2

Context: ..._mean, _ = reduce_mean(values, col_index)         cell_mean, _ = reduce_mean(values, cell_index)          np....

[View in documentation](test_modeling_tapas.py_docs.md)

### `cell_selection_preference`

Occurrences: 5

Context: ...  average_approximation_function="ratio",         cell_selection_preference=0.5,         answer_loss_cutoff=100,         max_...

[View in documentation](test_modeling_tapas.py_docs.md)

### `cell_sum`

Occurrences: 5

Context: ...ol_sum, _ = reduce_sum(values, col_index)         cell_sum, _ = reduce_sum(values, cell_index)          np.t...

[View in documentation](test_modeling_tapas.py_docs.md)

### `col_index`

Occurrences: 16

Context: ...ts=3,             batch_dims=1,         )         col_index = IndexMap(             indices=torch.tensor(    ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `col_index_flat`

Occurrences: 2

Context: ...      row_index_flat = flatten(row_index)         col_index_flat = flatten(col_index)          shape = [3, 4, 5]  ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `col_index_proj`

Occurrences: 3

Context: ...oj = cell_index.project_outer(cell_index)         col_index_proj = cell_index.project_inner(cell_index)          i...

[View in documentation](test_modeling_tapas.py_docs.md)

### `col_mean`

Occurrences: 2

Context: ..._mean, _ = reduce_mean(values, row_index)         col_mean, _ = reduce_mean(values, col_index)         cell_...

[View in documentation](test_modeling_tapas.py_docs.md)

### `col_sum`

Occurrences: 2

Context: ...ow_sum, _ = reduce_sum(values, row_index)         col_sum, _ = reduce_sum(values, col_index)         cell_s...

[View in documentation](test_modeling_tapas.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_tapas.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...odel_tester = TapasModelTester(self)         self.config_tester = ConfigTester(self, config_class=TapasConfig, di...

[View in documentation](test_modeling_tapas.py_docs.md)

### `convert_logits_to_predictions`

Occurrences: 1

Context: ...inates, predicted_aggregation_indices = tokenizer.convert_logits_to_predictions(             inputs, outputs.logits.detach().cpu(...

[View in documentation](test_modeling_tapas.py_docs.md)

### `copy`

Occurrences: 7

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_tapas.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_for_masked_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_tapas.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_question_answering(         self,         config,         input_ids,...

[View in documentation](test_modeling_tapas.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...atch_size, self.num_aggregation_labels))      def create_and_check_for_sequence_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_tapas.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...s=self.disable_per_token_loss,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_tapas.py_docs.md)

### `default_tokenizer`

Occurrences: 8

Context: ...(unittest.TestCase):     @cached_property     def default_tokenizer(self):         return TapasTokenizer.from_pretrai...

[View in documentation](test_modeling_tapas.py_docs.md)

### `disable_per_token_loss`

Occurrences: 5

Context: ...      reset_position_index_per_cell=True,         disable_per_token_loss=False,         scope=None,     ):         self.pa...

[View in documentation](test_modeling_tapas.py_docs.md)

### `expected_loss`

Occurrences: 2

Context: ...test the loss         loss = outputs.loss         expected_loss = torch.tensor(3.3527612686157227e-08, device=tor...

[View in documentation](test_modeling_tapas.py_docs.md)

### `expected_shape`

Occurrences: 18

Context: ...he logits         logits = outputs.logits         expected_shape = torch.Size((1, 21))         self.assertEqual(lo...

[View in documentation](test_modeling_tapas.py_docs.md)

### `expected_slice`

Occurrences: 10

Context: ...nputs)         # test the sequence output         expected_slice = torch.tensor(             [                 [  ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `expected_tensor`

Occurrences: 12

Context: ...ssertEqual(logits.shape, expected_shape)          expected_tensor = torch.tensor(             [                 [  ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_tapas.py_docs.md)

### `float_answer`

Occurrences: 18

Context: ... None         numeric_values_scale = None         float_answer = None         aggregation_labels = None         ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `floats_tensor`

Occurrences: 4

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_tapas.py_docs.md)

### `from_dict`

Occurrences: 3

Context: ...baller is 33 years old?"     table = pd.DataFrame.from_dict(data)      return table, queries   def prepare_ta...

[View in documentation](test_modeling_tapas.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...lt_tokenizer(self):         return TapasTokenizer.from_pretrained("google/tapas-base-finetuned-wtq")      @slow    ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `functools`

Occurrences: 1

Context: ...er the License.  import copy import unittest from functools import cached_property  import numpy as np import...

[View in documentation](test_modeling_tapas.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...n_labels).to(torch_device)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `get_values`

Occurrences: 10

Context: ...available, ) from transformers.models.auto import get_values from transformers.testing_utils import require_to...

[View in documentation](test_modeling_tapas.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_tapas.py_docs.md)

### `huber_loss_delta`

Occurrences: 5

Context: ...        use_normalized_answer_loss=False,         huber_loss_delta=25.0,         temperature=1.0,         agg_temper...

[View in documentation](test_modeling_tapas.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_tapas.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_tapas.py_docs.md)

### `init_cell_selection_weights_to_zero`

Occurrences: 5

Context: ...      allow_empty_column_selection=False,         init_cell_selection_weights_to_zero=True,         reset_position_index_per_cell=True,...

[View in documentation](test_modeling_tapas.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         initializer_range=0.02,         max_position_embeddings=512,       ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `input_ids`

Occurrences: 26

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `input_mask`

Occurrences: 17

Context: ...ngth], self.vocab_size).to(torch_device)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `inputs_dict`

Occurrences: 16

Context: ...ion_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_tapas.py_docs.md)

### `inputs_on_device`

Occurrences: 2

Context: ..., padding="longest", return_tensors="pt")         inputs_on_device = {k: v.to(torch_device) for k, v in inputs.items...

[View in documentation](test_modeling_tapas.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_tapas.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...ts_dict      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...OKEN_CLASSIFICATION_MAPPING,     TapasConfig,     is_torch_available, ) from transformers.models.auto import get_value...

[View in documentation](test_modeling_tapas.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_tapas.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_tapas.py_docs.md)

### `logits_aggregation`

Occurrences: 16

Context: ...q_length))         self.parent.assertEqual(result.logits_aggregation.shape, (self.batch_size, self.num_aggregation_lab...

[View in documentation](test_modeling_tapas.py_docs.md)

### `max_num_columns`

Occurrences: 5

Context: ...loss_cutoff=100,         max_num_rows=64,         max_num_columns=32,         average_logits_per_cell=True,        ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `max_num_rows`

Occurrences: 5

Context: ...ence=0.5,         answer_loss_cutoff=100,         max_num_rows=64,         max_num_columns=32,         average_l...

[View in documentation](test_modeling_tapas.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...prob=0.1,         initializer_range=0.02,         max_position_embeddings=512,         type_vocab_sizes=[3, 256, 256, 2, 25...

[View in documentation](test_modeling_tapas.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_tapas.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...ue      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy...

[View in documentation](test_modeling_tapas.py_docs.md)

### `model_tester`

Occurrences: 22

Context: ...                k: v.unsqueeze(1).expand(-1, self.model_tester.num_choices, -1).contiguous()                 if ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `modeling_tapas`

Occurrences: 1

Context: ...kenizer,     )     from transformers.models.tapas.modeling_tapas import (         IndexMap,         ProductIndexMa...

[View in documentation](test_modeling_tapas.py_docs.md)

### `new_index`

Occurrences: 4

Context: ...1]]), num_segments=2, batch_dims=0)         sums, new_index = reduce_sum(values, index)          np.testing.a...

[View in documentation](test_modeling_tapas.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ...e) for k, v in inputs.items()}         with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `no_reset`

Occurrences: 1

Context: ...ned("google/tapas-small-finetuned-sqa", revision="no_reset").to(             torch_device         )         ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `num_aggregation_labels`

Occurrences: 10

Context: ...bel_size=2,         positive_weight=10.0,         num_aggregation_labels=4,         num_labels=2,         aggregation_loss...

[View in documentation](test_modeling_tapas.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_tapas.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...   k: v.unsqueeze(1).expand(-1, self.model_tester.num_choices, -1).contiguous()                 if isinstance(v...

[View in documentation](test_modeling_tapas.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_tapas.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...t=10.0,         num_aggregation_labels=4,         num_labels=2,         aggregation_loss_importance=0.8,      ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `num_segments`

Occurrences: 16

Context: ...2]],                 ]             ),             num_segments=3,             batch_dims=1,         )         co...

[View in documentation](test_modeling_tapas.py_docs.md)

### `numeric_values`

Occurrences: 15

Context: ...token_labels = None         labels = None         numeric_values = None         numeric_values_scale = None       ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `numeric_values_scale`

Occurrences: 15

Context: ...bels = None         numeric_values = None         numeric_values_scale = None         float_answer = None         aggreg...

[View in documentation](test_modeling_tapas.py_docs.md)

### `numpy`

Occurrences: 22

Context: ...est from functools import cached_property  import numpy as np import pandas as pd  from transformers impo...

[View in documentation](test_modeling_tapas.py_docs.md)

### `pandas`

Occurrences: 1

Context: ...import cached_property  import numpy as np import pandas as pd  from transformers import (     MODEL_FOR_C...

[View in documentation](test_modeling_tapas.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... is_torch_available()         else None     )     pipeline_model_mapping = (         {             "feature-extraction": T...

[View in documentation](test_modeling_tapas.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_tapas.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `positive_weight`

Occurrences: 5

Context: ... 10],         type_sequence_label_size=2,         positive_weight=10.0,         num_aggregation_labels=4,         n...

[View in documentation](test_modeling_tapas.py_docs.md)

### `predicted_aggregation_indices`

Occurrences: 2

Context: ...S = [0, 1]          predicted_answer_coordinates, predicted_aggregation_indices = tokenizer.convert_logits_to_predictions(       ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `predicted_answer_coordinates`

Occurrences: 2

Context: ...D_PREDICTED_AGGREGATION_INDICES = [0, 1]          predicted_answer_coordinates, predicted_aggregation_indices = tokenizer.conver...

[View in documentation](test_modeling_tapas.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ...er_token_loss         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_tapas.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ape, (self.batch_size, self.num_labels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_tapas.py_docs.md)

### `prepare_tapas_batch_inputs_for_inference`

Occurrences: 2

Context: ....from_dict(data)      return table, queries   def prepare_tapas_batch_inputs_for_inference():     # Here we prepare a batch of 2 table-quest...

[View in documentation](test_modeling_tapas.py_docs.md)

### `prepare_tapas_batch_inputs_for_training`

Occurrences: 2

Context: ....from_dict(data)      return table, queries   def prepare_tapas_batch_inputs_for_training():     # Here we prepare a DIFFERENT batch of 2 t...

[View in documentation](test_modeling_tapas.py_docs.md)

### `prepare_tapas_single_inputs_for_inference`

Occurrences: 6

Context: ...sequence_classification(*config_and_inputs)   def prepare_tapas_single_inputs_for_inference():     # Here we prepare a single table-question ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True      def setUp(self):...

[View in documentation](test_modeling_tapas.py_docs.md)

### `project_inner`

Occurrences: 1

Context: ...r(cell_index)         col_index_proj = cell_index.project_inner(cell_index)          ind = cell_index.indices    ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `project_outer`

Occurrences: 1

Context: ...x, col_index)         row_index_proj = cell_index.project_outer(cell_index)         col_index_proj = cell_index.p...

[View in documentation](test_modeling_tapas.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_tapas.py_docs.md)

### `range_index_map`

Occurrences: 2

Context: ...ndexMap,         flatten,         gather,         range_index_map,         reduce_max,         reduce_mean,        ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `reduce_max`

Occurrences: 2

Context: ...         gather,         range_index_map,         reduce_max,         reduce_mean,         reduce_sum,     )  ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `reduce_mean`

Occurrences: 4

Context: ...     range_index_map,         reduce_max,         reduce_mean,         reduce_sum,     )   class TapasModelTest...

[View in documentation](test_modeling_tapas.py_docs.md)

### `reduce_sum`

Occurrences: 6

Context: ...         reduce_max,         reduce_mean,         reduce_sum,     )   class TapasModelTester:     """You can a...

[View in documentation](test_modeling_tapas.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...get_values from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_tapas.py_docs.md)

### `reset_position_index_per_cell`

Occurrences: 5

Context: ...init_cell_selection_weights_to_zero=True,         reset_position_index_per_cell=True,         disable_per_token_loss=False,      ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_tapas.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ... inputs = tokenizer(table=table, queries=queries, return_tensors="pt")         inputs = {k: v.to(torch_device) for...

[View in documentation](test_modeling_tapas.py_docs.md)

### `row_index`

Occurrences: 17

Context: ...[1.0, 3.0, 4.0]],             ]         )         row_index = IndexMap(             indices=torch.tensor(    ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `row_index_flat`

Occurrences: 2

Context: ...index, col_index = self._prepare_tables()         row_index_flat = flatten(row_index)         col_index_flat = fla...

[View in documentation](test_modeling_tapas.py_docs.md)

### `row_index_proj`

Occurrences: 4

Context: ...x = ProductIndexMap(row_index, col_index)         row_index_proj = cell_index.project_outer(cell_index)         co...

[View in documentation](test_modeling_tapas.py_docs.md)

### `row_mean`

Occurrences: 2

Context: ...x = ProductIndexMap(row_index, col_index)         row_mean, _ = reduce_mean(values, row_index)         col_m...

[View in documentation](test_modeling_tapas.py_docs.md)

### `row_sum`

Occurrences: 2

Context: ...x = ProductIndexMap(row_index, col_index)         row_sum, _ = reduce_sum(values, row_index)         col_su...

[View in documentation](test_modeling_tapas.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_tapas.py_docs.md)

### `select_one_column`

Occurrences: 5

Context: ...32,         average_logits_per_cell=True,         select_one_column=True,         allow_empty_column_selection=False,...

[View in documentation](test_modeling_tapas.py_docs.md)

### `seq_length`

Occurrences: 21

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_tapas.py_docs.md)

### `sequence_labels`

Occurrences: 9

Context: ...(token_type_ids, dim=2).to(torch_device)          sequence_labels = None         token_labels = None         labels...

[View in documentation](test_modeling_tapas.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ocessor_name,     ):         return True      def setUp(self):         self.model_tester = TapasModelTest...

[View in documentation](test_modeling_tapas.py_docs.md)

### `sqa_config`

Occurrences: 5

Context: ...ion head (SQA). Model only returns logits         sqa_config = copy.copy(config)         sqa_config.num_aggreg...

[View in documentation](test_modeling_tapas.py_docs.md)

### `tapas_sqa_inter_masklm_base_reset`

Occurrences: 1

Context: ...gle/tapas-base-finetuned-sqa should correspond to tapas_sqa_inter_masklm_base_reset         model = TapasForQuestionAnswering.from_pr...

[View in documentation](test_modeling_tapas.py_docs.md)

### `tapas_sqa_inter_masklm_small_reset`

Occurrences: 1

Context: ...le/tapas-small-finetuned-sqa should correspond to tapas_sqa_inter_masklm_small_reset         # however here we test the version with a...

[View in documentation](test_modeling_tapas.py_docs.md)

### `tapas_tabfact_inter_masklm_base_reset`

Occurrences: 1

Context: ...tapas-base-finetuned-tabfact should correspond to tapas_tabfact_inter_masklm_base_reset         model = TapasForSequenceClassification.fr...

[View in documentation](test_modeling_tapas.py_docs.md)

### `tapas_wikisql_sqa_inter_masklm_base_reset`

Occurrences: 1

Context: ...finetuned-wikisql-supervised should correspond to tapas_wikisql_sqa_inter_masklm_base_reset         model = TapasForQuestionAnswering.from_pr...

[View in documentation](test_modeling_tapas.py_docs.md)

### `tapas_wtq_wikisql_sqa_inter_masklm_base_reset`

Occurrences: 2

Context: ...gle/tapas-base-finetuned-wtq should correspond to tapas_wtq_wikisql_sqa_inter_masklm_base_reset         model = TapasForQuestionAnswering.from_pr...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...(self, config_class=TapasConfig, dim=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_flatten`

Occurrences: 1

Context: ...NotEqual(ind[1, i, j], ind[1, i_2, j_2])      def test_flatten(self):         _, row_index, col_index = self._pr...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_gather`

Occurrences: 1

Context: ...ert_array_equal(new_index.batch_dims, 0)      def test_gather(self):         values, row_index, col_index = sel...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_gather_vectorized`

Occurrences: 1

Context: ... 0.0, 1.0], [1.0, 3.0, 4.0]]],         )      def test_gather_vectorized(self):         values = torch.as_tensor([[[1, 2],...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_inference_classification_head`

Occurrences: 1

Context: ...ensor, rtol=0.003, atol=0.003)      @slow     def test_inference_classification_head(self):         # note that google/tapas-base-fine...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_inference_masked_lm`

Occurrences: 1

Context: ...st.skip(reason="Model not available yet")     def test_inference_masked_lm(self):         pass      # TapasForQuestionAnswer...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...gle/tapas-base-finetuned-wtq")      @slow     def test_inference_no_head(self):         model = TapasModel.from_pretrained...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_inference_question_answering_head_conversational`

Occurrences: 1

Context: ...sed)     # We test all of them:     @slow     def test_inference_question_answering_head_conversational(self):         # note that google/tapas-base-fine...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_inference_question_answering_head_conversational_absolute_embeddings`

Occurrences: 1

Context: ...ensor, rtol=0.015, atol=0.015)      @slow     def test_inference_question_answering_head_conversational_absolute_embeddings(self):         # note that google/tapas-small-fin...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_inference_question_answering_head_strong_supervision`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_question_answering_head_strong_supervision(self):         # note that google/tapas-base-fine...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_inference_question_answering_head_weak_supervision`

Occurrences: 1

Context: ..._tensor, rtol=0.01, atol=0.01)      @slow     def test_inference_question_answering_head_weak_supervision(self):         # note that google/tapas-base-fine...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_modeling_tapas`

Occurrences: 1

Context: ...Tester:     """You can also import this e.g from .test_modeling_tapas import TapasModelTester"""      def __init__(    ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_product_index`

Occurrences: 1

Context: ...     return values, row_index, col_index      def test_product_index(self):         _, row_index, col_index = self._pr...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_range_index_map`

Occurrences: 1

Context: ....indices.numpy(), range(np.prod(shape)))      def test_range_index_map(self):         batch_shape = [3, 4]         num_s...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_reduce_max`

Occurrences: 1

Context: ...1.0, 3.0, 4.0],             ],         )      def test_reduce_max(self):         values = torch.as_tensor([2.0, 1.0...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_reduce_mean`

Occurrences: 1

Context: ....0, 0.0, 1.0, 1.0, 3.0, 4.0]],         )      def test_reduce_mean(self):         values, row_index, col_index = sel...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_reduce_sum`

Occurrences: 1

Context: ...s[i, j, :].numpy(), range(num_segments))      def test_reduce_sum(self):         values, row_index, col_index = sel...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_reduce_sum_vectorized`

Occurrences: 1

Context: ...ert_array_equal(maximum.numpy(), [2, 3])      def test_reduce_sum_vectorized(self):         values = torch.as_tensor([[1.0, 2....

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = True      def _prepare_for_class(self, inputs_d...

[View in documentation](test_modeling_tapas.py_docs.md)

### `test_training_question_answering_head_weak_supervision`

Occurrences: 1

Context: ...predicted_aggregation_indices)      @slow     def test_training_question_answering_head_weak_supervision(self):         # note that google/tapas-base-fine...

[View in documentation](test_modeling_tapas.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_tapas.py_docs.md)

### `this`

Occurrences: 2

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](test_modeling_tapas.py_docs.md)

### `token_labels`

Occurrences: 9

Context: ...h_device)          sequence_labels = None         token_labels = None         labels = None         numeric_valu...

[View in documentation](test_modeling_tapas.py_docs.md)

### `token_type_ids`

Occurrences: 32

Context: ...size, self.seq_length]).to(torch_device)          token_type_ids = []         for type_vocab_size in self.type_voc...

[View in documentation](test_modeling_tapas.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_tapas.py_docs.md)

### `torch`

Occurrences: 71

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         TapasForM...

[View in documentation](test_modeling_tapas.py_docs.md)

### `torch_device`

Occurrences: 61

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_tapas.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...rty  import numpy as np import pandas as pd  from transformers import (     MODEL_FOR_CAUSAL_LM_MAPPING,     MOD...

[View in documentation](test_modeling_tapas.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...,     TapasConfig,     is_torch_available, ) from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_tapas.py_docs.md)

### `transformers.models.tapas.modeling_tapas`

Occurrences: 1

Context: ...apasModel,         TapasTokenizer,     )     from transformers.models.tapas.modeling_tapas import (         IndexMap,         ProductIndexMa...

[View in documentation](test_modeling_tapas.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_tapas.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...cab_sizes=[3, 256, 256, 2, 256, 256, 10],         type_sequence_label_size=2,         positive_weight=10.0,         num_aggr...

[View in documentation](test_modeling_tapas.py_docs.md)

### `type_vocab_size`

Occurrences: 2

Context: ..._device)          token_type_ids = []         for type_vocab_size in self.type_vocab_sizes:             token_type_...

[View in documentation](test_modeling_tapas.py_docs.md)

### `type_vocab_sizes`

Occurrences: 6

Context: ....02,         max_position_embeddings=512,         type_vocab_sizes=[3, 256, 256, 2, 256, 256, 10],         type_sequ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...imitations under the License.  import copy import unittest from functools import cached_property  import num...

[View in documentation](test_modeling_tapas.py_docs.md)

### `use_answer_as_supervision`

Occurrences: 7

Context: ...         aggregation_loss_importance=0.8,         use_answer_as_supervision=True,         answer_loss_importance=0.001,      ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `use_gumbel_for_agg`

Occurrences: 5

Context: ...=1.0,         use_gumbel_for_cells=False,         use_gumbel_for_agg=False,         average_approximation_function="ra...

[View in documentation](test_modeling_tapas.py_docs.md)

### `use_gumbel_for_cells`

Occurrences: 5

Context: ...erature=1.0,         agg_temperature=1.0,         use_gumbel_for_cells=False,         use_gumbel_for_agg=False,         ...

[View in documentation](test_modeling_tapas.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_tapas.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_tapas.py_docs.md)

### `use_normalized_answer_loss`

Occurrences: 5

Context: ...ue,         answer_loss_importance=0.001,         use_normalized_answer_loss=False,         huber_loss_delta=25.0,         tem...

[View in documentation](test_modeling_tapas.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_tapas.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_tapas.py_docs.md)

### `wikisql_config`

Occurrences: 3

Context: ...sion for aggregation (WikiSQL-supervised)         wikisql_config = copy.copy(config)         wikisql_config.use_an...

[View in documentation](test_modeling_tapas.py_docs.md)

