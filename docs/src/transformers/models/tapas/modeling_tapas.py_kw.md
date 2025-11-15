# Keywords: modeling_tapas.py

**File**: `src/transformers/models/tapas/modeling_tapas.py`
**Keywords extracted**: 397

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_tapas.py_docs.md)

### `AutoTokenizer`

Occurrences: 15

Context: ...abular structure. Indices can be obtained using [`AutoTokenizer`]. See this             class for more info.     ...

[View in documentation](modeling_tapas.py_docs.md)

### `AverageApproximationFunction`

Occurrences: 4

Context: ...ions,         )   """ TAPAS utilities."""   class AverageApproximationFunction(str, enum.Enum):     RATIO = "ratio"     FIRST_OR...

[View in documentation](modeling_tapas.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_tapas.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, MaskedLMOutput, Sequ...

[View in documentation](modeling_tapas.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, MaskedLMOutput, SequenceClassifierOutput from .....

[View in documentation](modeling_tapas.py_docs.md)

### `BertEmbeddings`

Occurrences: 1

Context: ...word, position and token_type embeddings. Same as BertEmbeddings but with a number of     additional token type em...

[View in documentation](modeling_tapas.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate class TapasIntermediate(nn.Module):     def __ini...

[View in documentation](modeling_tapas.py_docs.md)

### `BertLayer`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertLayer.feed_forward_chunk     def feed_forward_chunk(sel...

[View in documentation](modeling_tapas.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ...""     This class is a small change compared to [`BertModel`], taking into account the additional token type ...

[View in documentation](modeling_tapas.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput class TapasOutput(nn.Module):     def __init__(se...

[View in documentation](modeling_tapas.py_docs.md)

### `BertPooler`

Occurrences: 2

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler class TapasPooler(nn.Module):     def __init__(se...

[View in documentation](modeling_tapas.py_docs.md)

### `BertPredictionHeadTransform`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->Tapas class TapasPredictionHeadTransfo...

[View in documentation](modeling_tapas.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput class TapasSelfOutput(nn.Module):     def __init_...

[View in documentation](modeling_tapas.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...modeli...

[View in documentation](modeling_tapas.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 3

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_tapas.py_docs.md)

### `DataFrame`

Occurrences: 4

Context: ..."53", "69"],         ... }         >>> table = pd.DataFrame.from_dict(data)         >>> queries = ["How many ...

[View in documentation](modeling_tapas.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...modeling_layers impo...

[View in documentation](modeling_tapas.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_tapas.py_docs.md)

### `FloatTensor`

Occurrences: 75

Context: ...ingOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_tapas.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ncoderDecoderCache from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_tapas.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ng=utf-8 # Copyright 2020 Google Research and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_tapas.py_docs.md)

### `IndexMap`

Occurrences: 39

Context: ...(batch_size, seq_len)                 col_index = IndexMap(token_type_ids[:, :, 1], self.config.type_vocab_s...

[View in documentation](modeling_tapas.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...ings = len(config.type_vocab_sizes)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_tapas.py_docs.md)

### `LongTensor`

Occurrences: 37

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_tapas.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...rt apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_tapa...

[View in documentation](modeling_tapas.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([TapasLayer(config, layer_idx=i) for i in range(c...

[View in documentation](modeling_tapas.py_docs.md)

### `Optional`

Occurrences: 61

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_tapas.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...nceClassifierOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_tapas.py_docs.md)

### `ProductIndexMap`

Occurrences: 5

Context: ...batch_size, seq_len)                 full_index = ProductIndexMap(col_index, row_index)                 # shape (ma...

[View in documentation](modeling_tapas.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch TAPAS model."""  import enum import math from dat...

[View in documentation](modeling_tapas.py_docs.md)

### `RelaxedBernoulli`

Occurrences: 1

Context: ..._cells:         gumbel_dist = torch.distributions.RelaxedBernoulli(             # The token logits where already div...

[View in documentation](modeling_tapas.py_docs.md)

### `RelaxedOneHotCategorical`

Occurrences: 1

Context: ...gation:         gumbel_dist = torch.distributions.RelaxedOneHotCategorical(             config.aggregation_temperature, logi...

[View in documentation](modeling_tapas.py_docs.md)

### `RemBertAttention`

Occurrences: 1

Context: ...from transformers.models.rembert.modeling_rembert.RemBertAttention.forward     def forward(         self,         hi...

[View in documentation](modeling_tapas.py_docs.md)

### `RemBertLayer`

Occurrences: 1

Context: ...from transformers.models.rembert.modeling_rembert.RemBertLayer.forward     def forward(         self,         hi...

[View in documentation](modeling_tapas.py_docs.md)

### `SegmentedTensor`

Occurrences: 1

Context: ...imensions. The first *batch_dims* dimensions of a SegmentedTensor are treated as                 batch dimensions. ...

[View in documentation](modeling_tapas.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...tput, BaseModelOutputWithPooling, MaskedLMOutput, SequenceClassifierOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_tapas.py_docs.md)

### `TabFact`

Occurrences: 1

Context: ...ut), e.g. for table     entailment tasks, such as TabFact (Chen et al., 2020).     """ ) class TapasForSequ...

[View in documentation](modeling_tapas.py_docs.md)

### `TableQuestionAnsweringOutput`

Occurrences: 3

Context: ...of [`TapasForQuestionAnswering`].     """ ) class TableQuestionAnsweringOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasAttention`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class TapasAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasConfig`

Occurrences: 10

Context: ...cstring, logging from .configuration_tapas import TapasConfig   logger = logging.get_logger(__name__)   EPSILON...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasEmbeddings`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class TapasEmbeddings(nn.Module):     """     Construct the embeddings ...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class TapasEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasForMaskedLM`

Occurrences: 4

Context: ...uts.attentions,         )   @auto_docstring class TapasForMaskedLM(TapasPreTrainedModel):     _tied_weights_keys = {...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasForQuestionAnswering`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`TapasForQuestionAnswering`].     """ ) class TableQuestionAnsweringOutput(M...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasForSequenceClassification`

Occurrences: 4

Context: ...h as TabFact (Chen et al., 2020).     """ ) class TapasForSequenceClassification(TapasPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasIntermediate`

Occurrences: 2

Context: ....models.bert.modeling_bert.BertIntermediate class TapasIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasLMPredictionHead`

Occurrences: 3

Context: ..._bert.BertLMPredictionHead with Bert->Tapas class TapasLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class TapasLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasModel`

Occurrences: 8

Context: ... attention mask is (precomputed for all layers in TapasModel forward() function)             attention_scores ...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasOnlyMLMHead`

Occurrences: 2

Context: ...eling_bert.BertOnlyMLMHead with Bert->Tapas class TapasOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasOutput`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertOutput class TapasOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasPooler`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertPooler class TapasPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasPreTrainedModel`

Occurrences: 6

Context: ... return prediction_scores   @auto_docstring class TapasPreTrainedModel(PreTrainedModel):     config: TapasConfig     bas...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasPredictionHeadTransform`

Occurrences: 2

Context: ...ertPredictionHeadTransform with Bert->Tapas class TapasPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasSelfAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class TapasSelfAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_tapas.py_docs.md)

### `TapasSelfOutput`

Occurrences: 2

Context: ...rs.models.bert.modeling_bert.BertSelfOutput class TapasSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tapas.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size {config.hidden...

[View in documentation](modeling_tapas.py_docs.md)

### `__init__`

Occurrences: 35

Context: ...ngs to encode tabular structure.     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_tapas.py_docs.md)

### `_calculate_aggregate_mask`

Occurrences: 3

Context: ...are             # some ambiguous cases, see utils._calculate_aggregate_mask for more info.             # `aggregate_mask` is ...

[View in documentation](modeling_tapas.py_docs.md)

### `_calculate_aggregation_loss`

Occurrences: 3

Context: ...                    per_example_additional_loss = _calculate_aggregation_loss(                             logits_aggregation, ...

[View in documentation](modeling_tapas.py_docs.md)

### `_calculate_aggregation_loss_known`

Occurrences: 2

Context: ...te_mask.detach()      return aggregate_mask   def _calculate_aggregation_loss_known(     logits_aggregation, aggregate_mask, aggregat...

[View in documentation](modeling_tapas.py_docs.md)

### `_calculate_aggregation_loss_unknown`

Occurrences: 2

Context: ...return per_example_aggregation_intermediate   def _calculate_aggregation_loss_unknown(logits_aggregation, aggregate_mask):     """     ...

[View in documentation](modeling_tapas.py_docs.md)

### `_calculate_expected_result`

Occurrences: 2

Context: ..._loss_weight * per_example_aggregation_loss   def _calculate_expected_result(     dist_per_cell, numeric_values, numeric_value...

[View in documentation](modeling_tapas.py_docs.md)

### `_calculate_regression_loss`

Occurrences: 2

Context: ...            answer_loss, large_answer_loss_mask = _calculate_regression_loss(                             float_answer,       ...

[View in documentation](modeling_tapas.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ..._assignment = False      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_tapas.py_docs.md)

### `_segment_reduce`

Occurrences: 5

Context: ...ts, batch_dims=list(batch_shape.size())[0])   def _segment_reduce(values, index, segment_reduce_fn, name):     """ ...

[View in documentation](modeling_tapas.py_docs.md)

### `_single_column_cell_selection_loss`

Occurrences: 3

Context: ...             selection_loss_per_example, logits = _single_column_cell_selection_loss(                     logits, column_logits, label...

[View in documentation](modeling_tapas.py_docs.md)

### `add_cross_attention`

Occurrences: 4

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_tapas.py_docs.md)

### `add_pooling_layer`

Occurrences: 4

Context: ...osukhin.      """      def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_tapas.py_docs.md)

### `aggregate_mask`

Occurrences: 31

Context: ...late_aggregate_mask for more info.             # `aggregate_mask` is 1 for examples where we chose to aggregate an...

[View in documentation](modeling_tapas.py_docs.md)

### `aggregate_mask_init`

Occurrences: 4

Context: ...     """     # torch.FloatTensor(batch_size,)     aggregate_mask_init = torch.logical_not(torch.isnan(answer)).type(tor...

[View in documentation](modeling_tapas.py_docs.md)

### `aggregation_classifier`

Occurrences: 6

Context: ...nfig.num_aggregation_labels > 0:             self.aggregation_classifier = nn.Linear(config.hidden_size, config.num_aggreg...

[View in documentation](modeling_tapas.py_docs.md)

### `aggregation_labels`

Occurrences: 14

Context: ..., returned when `labels` (and possibly `answer`, `aggregation_labels`, `numeric_values` and `numeric_values_scale` are...

[View in documentation](modeling_tapas.py_docs.md)

### `aggregation_loss`

Occurrences: 1

Context: ...t for the aggregation loss.      Returns:         aggregation_loss (`torch.FloatTensor` of shape `(batch_size,)`): A...

[View in documentation](modeling_tapas.py_docs.md)

### `aggregation_loss_known`

Occurrences: 1

Context: ...ation operators to predict.      Returns:         aggregation_loss_known (`torch.FloatTensor` of shape `(batch_size,)`): A...

[View in documentation](modeling_tapas.py_docs.md)

### `aggregation_loss_unknown`

Occurrences: 1

Context: ...d use aggregation functions      Returns:         aggregation_loss_unknown (`torch.FloatTensor` of shape `(batch_size,)`): A...

[View in documentation](modeling_tapas.py_docs.md)

### `aggregation_loss_weight`

Occurrences: 5

Context: ...n_labels,                             self.config.aggregation_loss_weight,                         )                     el...

[View in documentation](modeling_tapas.py_docs.md)

### `aggregation_op_only_probs`

Occurrences: 3

Context: ...>[batch_size, num_aggregation_labels - 1]         aggregation_op_only_probs = gumbel_dist.sample()     else:         # <float...

[View in documentation](modeling_tapas.py_docs.md)

### `aggregation_ops_total_mass`

Occurrences: 4

Context: ...   # Index 0 corresponds to "no aggregation".     aggregation_ops_total_mass = torch.sum(dist_aggregation.probs[:, 1:], dim=1)...

[View in documentation](modeling_tapas.py_docs.md)

### `aggregation_temperature`

Occurrences: 2

Context: ...ions.RelaxedOneHotCategorical(             config.aggregation_temperature, logits=logits_aggregation[:, 1:]         )      ...

[View in documentation](modeling_tapas.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         for i...

[View in documentation](modeling_tapas.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_tapas.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...nfig), DynamicCache(config=self.config))          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_tapas.py_docs.md)

### `all_results`

Occurrences: 2

Context: ...ig.aggregation_temperature, dim=-1         )      all_results = torch.cat(         [             torch.unsqueez...

[View in documentation](modeling_tapas.py_docs.md)

### `allow_empty_column_selection`

Occurrences: 4

Context: ...           cell_mask,                 self.config.allow_empty_column_selection,             )          # Aggregation logits     ...

[View in documentation](modeling_tapas.py_docs.md)

### `answer_loss`

Occurrences: 3

Context: ...hich require aggregation.                         answer_loss, large_answer_loss_mask = _calculate_regression_l...

[View in documentation](modeling_tapas.py_docs.md)

### `answer_loss_cutoff`

Occurrences: 3

Context: ...es for which their answer loss is larger than the answer_loss_cutoff.     """     # float32 (batch_size,)     expected...

[View in documentation](modeling_tapas.py_docs.md)

### `answer_loss_importance`

Occurrences: 1

Context: ...    )     per_example_answer_loss_scaled = config.answer_loss_importance * (per_example_answer_loss * aggregate_mask)     ...

[View in documentation](modeling_tapas.py_docs.md)

### `answer_masked`

Occurrences: 4

Context: ...on, config     )      # float32 (batch_size,)     answer_masked = torch.where(torch.isnan(answer), torch.zeros_li...

[View in documentation](modeling_tapas.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_tapas.py_docs.md)

### `as_tensor`

Occurrences: 21

Context: ...sition_ids = torch.min(                     torch.as_tensor(self.config.max_position_embeddings - 1, device=d...

[View in documentation](modeling_tapas.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_tapas.py_docs.md)

### `attention_mask`

Occurrences: 30

Context: ...ard(         self,         hidden_states,         attention_mask=None,         encoder_hidden_states=None,        ...

[View in documentation](modeling_tapas.py_docs.md)

### `attention_output`

Occurrences: 9

Context: ... cache_position=cache_position,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_tapas.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_tapas.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.is_decoder = config.is_decoder     ...

[View in documentation](modeling_tapas.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_tapas.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...king_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_tapas import TapasCo...

[View in documentation](modeling_tapas.py_docs.md)

### `average_approximation_function`

Occurrences: 3

Context: ...ues_masked, dim=1)     avg_approximation = config.average_approximation_function     if avg_approximation == AverageApproximationF...

[View in documentation](modeling_tapas.py_docs.md)

### `average_logits_per_cell`

Occurrences: 1

Context: ...lection log-likelihood             if self.config.average_logits_per_cell:                 logits_per_cell, _ = reduce_mean...

[View in documentation](modeling_tapas.py_docs.md)

### `average_result`

Occurrences: 4

Context: ...on == AverageApproximationFunction.RATIO:         average_result = sum_result / (count_result + EPSILON_ZERO_DIVIS...

[View in documentation](modeling_tapas.py_docs.md)

### `avg_approximation`

Occurrences: 4

Context: ...lity_per_cell * numeric_values_masked, dim=1)     avg_approximation = config.average_approximation_function     if av...

[View in documentation](modeling_tapas.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...del(PreTrainedModel):     config: TapasConfig     base_model_prefix = "tapas"     supports_gradient_checkpointing = T...

[View in documentation](modeling_tapas.py_docs.md)

### `batch_dims`

Occurrences: 26

Context: ...pe_ids[:, :, 1], self.config.type_vocab_sizes[1], batch_dims=1)                 # shape (batch_size, seq_len) ...

[View in documentation](modeling_tapas.py_docs.md)

### `batch_shape`

Occurrences: 16

Context: ...ce)         self.batch_dims = batch_dims      def batch_shape(self):         return self.indices.size()[: self....

[View in documentation](modeling_tapas.py_docs.md)

### `batch_size`

Occurrences: 101

Context: ...tions.     logits (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):         Prediction scores of...

[View in documentation](modeling_tapas.py_docs.md)

### `cache`

Occurrences: 2

Context: ... can subsequently re-use all key/value_layer from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_tapas.py_docs.md)

### `cache_position`

Occurrences: 16

Context: ...es=None,         output_attentions=False,         cache_position=None,     ):         batch_size, seq_length, _ = ...

[View in documentation](modeling_tapas.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_tapas.py_docs.md)

### `calculate_loss`

Occurrences: 4

Context: ...loss calculation         total_loss = 0.0         calculate_loss = False         if labels is not None:           ...

[View in documentation](modeling_tapas.py_docs.md)

### `cell_count`

Occurrences: 3

Context: ...e_sum(cell_logits * cell_mask, column_index)      cell_count, _ = reduce_sum(cell_mask, column_index)     colu...

[View in documentation](modeling_tapas.py_docs.md)

### `cell_dist`

Occurrences: 2

Context: ... for cells, but only for the selected column.     cell_dist = torch.distributions.Bernoulli(logits=logits_per...

[View in documentation](modeling_tapas.py_docs.md)

### `cell_index`

Occurrences: 17

Context: ...umns,             batch_dims=1,         )         cell_index = ProductIndexMap(row_index, col_index)          ...

[View in documentation](modeling_tapas.py_docs.md)

### `cell_log_prob`

Occurrences: 2

Context: ...logits_per_cell)  # shape (batch_size, 64*32)     cell_log_prob = cell_dist.log_prob(labels_per_cell.type(torch.f...

[View in documentation](modeling_tapas.py_docs.md)

### `cell_logits`

Occurrences: 2

Context: ... cell (batch_size, max_num_cols*max_num_rows)     cell_logits, cell_logits_index = reduce_mean(token_logits, ce...

[View in documentation](modeling_tapas.py_docs.md)

### `cell_logits_index`

Occurrences: 2

Context: ...size, max_num_cols*max_num_rows)     cell_logits, cell_logits_index = reduce_mean(token_logits, cell_index)      # Fi...

[View in documentation](modeling_tapas.py_docs.md)

### `cell_loss`

Occurrences: 3

Context: ...(torch.float32))  # shape(batch_size, 64*32)      cell_loss = -torch.sum(cell_log_prob * column_mask * cell_m...

[View in documentation](modeling_tapas.py_docs.md)

### `cell_mask`

Occurrences: 14

Context: ...in the table (i.e. that are not padding).         cell_mask, _ = reduce_mean(input_mask_float, cell_index)   ...

[View in documentation](modeling_tapas.py_docs.md)

### `cell_selection_preference`

Occurrences: 5

Context: ...ooled_output,                         self.config.cell_selection_preference,                         labels,                 ...

[View in documentation](modeling_tapas.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...dx=None):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_tapas.py_docs.md)

### `classification_class_index`

Occurrences: 1

Context: ...Cross-Entropy). Note: this is called             "classification_class_index" in the original implementation.          Example...

[View in documentation](modeling_tapas.py_docs.md)

### `col_index`

Occurrences: 9

Context: ...    # shape (batch_size, seq_len)                 col_index = IndexMap(token_type_ids[:, :, 1], self.config.t...

[View in documentation](modeling_tapas.py_docs.md)

### `column_dist`

Occurrences: 2

Context: ...zeros_like(column_label), column_label     )      column_dist = torch.distributions.Categorical(logits=column_l...

[View in documentation](modeling_tapas.py_docs.md)

### `column_id_for_cells`

Occurrences: 5

Context: ...     )      # Mask for the selected column.     # column_id_for_cells: shape (batch_size, 64*32), indicating to which c...

[View in documentation](modeling_tapas.py_docs.md)

### `column_ids`

Occurrences: 5

Context: ...types = [             "segment_ids",             "column_ids",             "row_ids",             "prev_labels...

[View in documentation](modeling_tapas.py_docs.md)

### `column_index`

Occurrences: 3

Context: ... logits per column (batch_size, max_num_cols)     column_index = cell_index.project_inner(cell_logits_index)    ...

[View in documentation](modeling_tapas.py_docs.md)

### `column_label`

Occurrences: 7

Context: ...label ids for every column, for every example     column_label = torch.argmax(labels_per_column, dim=-1)  # shap...

[View in documentation](modeling_tapas.py_docs.md)

### `column_logits`

Occurrences: 16

Context: ...olumn. These are used to select a column.         column_logits = None         if self.config.select_one_column: ...

[View in documentation](modeling_tapas.py_docs.md)

### `column_loss_per_example`

Occurrences: 2

Context: ...n_logits)  # shape (batch_size, max_num_cols)     column_loss_per_example = -column_dist.log_prob(column_label)      # Part...

[View in documentation](modeling_tapas.py_docs.md)

### `column_mask`

Occurrences: 4

Context: ...l_index.project_inner(labels_index).indices     # column_mask: shape (batch_size, 64*32), equal to 1 if cell be...

[View in documentation](modeling_tapas.py_docs.md)

### `column_output_bias`

Occurrences: 5

Context: ...bias = nn.Parameter(torch.zeros([]))         self.column_output_bias = nn.Parameter(torch.zeros([]))          # aggreg...

[View in documentation](modeling_tapas.py_docs.md)

### `column_output_weights`

Occurrences: 7

Context: ...torch.zeros(config.hidden_size))             self.column_output_weights = nn.Parameter(torch.zeros(config.hidden_size))  ...

[View in documentation](modeling_tapas.py_docs.md)

### `column_ranks`

Occurrences: 1

Context: ...row_ids",             "prev_labels",             "column_ranks",             "inv_column_ranks",             "nu...

[View in documentation](modeling_tapas.py_docs.md)

### `compute_column_logits`

Occurrences: 2

Context: ...ig.select_one_column:             column_logits = compute_column_logits(                 sequence_output,                ...

[View in documentation](modeling_tapas.py_docs.md)

### `compute_token_logits`

Occurrences: 2

Context: ...used to select individual cells.         logits = compute_token_logits(sequence_output, self.config.temperature, self.ou...

[View in documentation](modeling_tapas.py_docs.md)

### `configuration_tapas`

Occurrences: 1

Context: ...import ModelOutput, auto_docstring, logging from .configuration_tapas import TapasConfig   logger = logging.get_logger(...

[View in documentation](modeling_tapas.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_tapas.py_docs.md)

### `count_result`

Occurrences: 3

Context: ...ll / numeric_values_scale) * input_mask_float     count_result = torch.sum(scaled_probability_per_cell, dim=1)  ...

[View in documentation](modeling_tapas.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_tapas.py_docs.md)

### `cross_attention_outputs`

Occurrences: 3

Context: ...s_attention=True`"                 )              cross_attention_outputs = self.crossattention(                 attention_...

[View in documentation](modeling_tapas.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_layer = curr_past_key_values.laye...

[View in documentation](modeling_tapas.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...ll key/value_layer from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_tapas.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_tapas.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...ZERO = -10000.0   @dataclass @auto_docstring(     custom_intro="""     Output type of [`TapasForQuestionAnswerin...

[View in documentation](modeling_tapas.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...  import enum import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_tapas.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rch TAPAS model."""  import enum import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_tapas.py_docs.md)

### `disable_per_token_loss`

Occurrences: 1

Context: ...ervised cell selection             if self.config.disable_per_token_loss:                 pass             elif is_supervi...

[View in documentation](modeling_tapas.py_docs.md)

### `disable_position_embeddings`

Occurrences: 1

Context: ...o not include config.disabled_features and config.disable_position_embeddings from the original implementation         # word e...

[View in documentation](modeling_tapas.py_docs.md)

### `disabled_features`

Occurrences: 1

Context: ...r().__init__()         # we do not include config.disabled_features and config.disable_position_embeddings from the o...

[View in documentation](modeling_tapas.py_docs.md)

### `dist_aggregation`

Occurrences: 4

Context: ...ation = aggregation_classifier(pooled_output)     dist_aggregation = torch.distributions.categorical.Categorical(log...

[View in documentation](modeling_tapas.py_docs.md)

### `dist_per_cell`

Occurrences: 7

Context: ...gation_loss   def _calculate_expected_result(     dist_per_cell, numeric_values, numeric_values_scale, input_mask...

[View in documentation](modeling_tapas.py_docs.md)

### `dist_per_token`

Occurrences: 4

Context: ...= gather(logits_per_cell, cell_index)             dist_per_token = torch.distributions.Bernoulli(logits=logits)   ...

[View in documentation](modeling_tapas.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...  encoder_extended_attention_mask = None          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_tapas.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_tapas.py_docs.md)

### `encoder_attention_mask`

Occurrences: 13

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_tapas.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_tapas.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...(encoder_hidden_shape, device=device)             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_tapas.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_tapas.py_docs.md)

### `encoder_hidden_states`

Occurrences: 21

Context: ...dden_states,         attention_mask=None,         encoder_hidden_states=None,         past_key_values=None,         outpu...

[View in documentation](modeling_tapas.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...ds, inputs_embeds=inputs_embeds         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_tapas.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_tapas.py_docs.md)

### `enum`

Occurrences: 2

Context: ...r the License. """PyTorch TAPAS model."""  import enum import math from dataclasses import dataclass fro...

[View in documentation](modeling_tapas.py_docs.md)

### `expected_result`

Occurrences: 7

Context: ...yperparameters of the model      Returns:         expected_result (`torch.FloatTensor` of shape `(batch_size,)`): T...

[View in documentation](modeling_tapas.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_tapas.py_docs.md)

### `feed_forward_chunk`

Occurrences: 3

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_tapas.py_docs.md)

### `first_order`

Occurrences: 1

Context: ...num.Enum):     RATIO = "ratio"     FIRST_ORDER = "first_order"     SECOND_ORDER = "second_order"   # Beginning ...

[View in documentation](modeling_tapas.py_docs.md)

### `first_position`

Occurrences: 2

Context: ...ition of the cell for every token                 first_position = gather(first_position_per_segment, full_index) ...

[View in documentation](modeling_tapas.py_docs.md)

### `first_position_per_segment`

Occurrences: 2

Context: ... absolute position for every cell                 first_position_per_segment = reduce_min(position_ids, full_index)[0]        ...

[View in documentation](modeling_tapas.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_tapas.py_docs.md)

### `flat_index`

Occurrences: 3

Context: ...gmented ops support vector-valued operations.     flat_index = flatten(index)     vector_shape = values.size()...

[View in documentation](modeling_tapas.py_docs.md)

### `flat_values`

Occurrences: 3

Context: ...ged "view" by "reshape" in the following line     flat_values = values.reshape(flattened_shape.tolist())      o...

[View in documentation](modeling_tapas.py_docs.md)

### `flatten`

Occurrences: 3

Context: ...h.gather(values, index.batch_dims, indices)   def flatten(index, name="segmented_flatten"):     """     Fla...

[View in documentation](modeling_tapas.py_docs.md)

### `flattened_shape`

Occurrences: 2

Context: ...index.indices.size()) :]  # torch.Size object     flattened_shape = torch.cat(         [torch.as_tensor([-1], dtype...

[View in documentation](modeling_tapas.py_docs.md)

### `float_answer`

Occurrences: 6

Context: ...abels: Optional[torch.LongTensor] = None,         float_answer: Optional[torch.FloatTensor] = None,         nume...

[View in documentation](modeling_tapas.py_docs.md)

### `forward`

Occurrences: 19

Context: ...pout_prob)          self.config = config      def forward(self, input_ids=None, token_type_ids=None, positi...

[View in documentation](modeling_tapas.py_docs.md)

### `from`

Occurrences: 36

Context: ..."PyTorch TAPAS model."""  import enum import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_tapas.py_docs.md)

### `from_dict`

Occurrences: 4

Context: ...],         ... }         >>> table = pd.DataFrame.from_dict(data)         >>> queries = ["How many movies has...

[View in documentation](modeling_tapas.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...ndas as pd          >>> tokenizer = AutoTokenizer.from_pretrained("google/tapas-base")         >>> model = TapasMod...

[View in documentation](modeling_tapas.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_tapas.py_docs.md)

### `full_index`

Occurrences: 3

Context: ...    # shape (batch_size, seq_len)                 full_index = ProductIndexMap(col_index, row_index)          ...

[View in documentation](modeling_tapas.py_docs.md)

### `gather`

Occurrences: 7

Context: ... for every token                 first_position = gather(first_position_per_segment, full_index)          ...

[View in documentation](modeling_tapas.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          # If a 2D o...

[View in documentation](modeling_tapas.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_tapas.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_tapas import TapasConfig   logger = logging.get_logger(__name__)   EPSILON_ZERO_DIVISION = 1e-10 CLOSE_E...

[View in documentation](modeling_tapas.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_tapas.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_tapas.py_docs.md)

### `gumbel_dist`

Occurrences: 4

Context: ...  """     if config.use_gumbel_for_cells:         gumbel_dist = torch.distributions.RelaxedBernoulli(          ...

[View in documentation](modeling_tapas.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_tapas.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          self.config = config      def forward(s...

[View in documentation](modeling_tapas.py_docs.md)

### `hidden_size`

Occurrences: 33

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         # posit...

[View in documentation](modeling_tapas.py_docs.md)

### `hidden_states`

Occurrences: 64

Context: ...gregation: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_tapas.py_docs.md)

### `huber_loss`

Occurrences: 3

Context: ...oss with custom delta so we define it ourself def huber_loss(input, target, delta: float = 1.0):     errors = ...

[View in documentation](modeling_tapas.py_docs.md)

### `huber_loss_delta`

Occurrences: 1

Context: ...ask, answer_masked * aggregate_mask, delta=config.huber_loss_delta         )      if config.answer_loss_cutoff is No...

[View in documentation](modeling_tapas.py_docs.md)

### `include_self`

Occurrences: 1

Context: ...rc=flat_values.float(), reduce=segment_reduce_fn, include_self=False     )      device = index.num_segments.devi...

[View in documentation](modeling_tapas.py_docs.md)

### `init_cell_selection_weights_to_zero`

Occurrences: 2

Context: ...         # cell selection heads         if config.init_cell_selection_weights_to_zero:             # init_cell_selection_weights_to_zer...

[View in documentation](modeling_tapas.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_tapas.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...(                 self.output_weights, std=config.initializer_range             )  # here, a truncated normal is used...

[View in documentation](modeling_tapas.py_docs.md)

### `inner_index`

Occurrences: 14

Context: ... indices."""      def __init__(self, outer_index, inner_index):         """         Combines indices i and j in...

[View in documentation](modeling_tapas.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ...      self.config = config      def forward(self, input_ids=None, token_type_ids=None, position_ids=None, inp...

[View in documentation](modeling_tapas.py_docs.md)

### `input_mask_float`

Occurrences: 10

Context: ...torch.FloatTensor[batch_size, seq_length]         input_mask_float = attention_mask.to(device=device, dtype=torch.fl...

[View in documentation](modeling_tapas.py_docs.md)

### `input_shape`

Occurrences: 15

Context: ...e):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_tapas.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_tapas.py_docs.md)

### `inputs_embeds`

Occurrences: 28

Context: ...ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None):         if input_ids is not None:         ...

[View in documentation](modeling_tapas.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_tapas.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_tapas.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_tapas.py_docs.md)

### `inv_column_ranks`

Occurrences: 1

Context: ...labels",             "column_ranks",             "inv_column_ranks",             "numeric_relations",         ]     ...

[View in documentation](modeling_tapas.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_tapas.py_docs.md)

### `is_cell_supervision_available`

Occurrences: 2

Context: ...es with non-empty cell selection supervision.     is_cell_supervision_available = torch.sum(labels, dim=1) > 0      aggregate_mas...

[View in documentation](modeling_tapas.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ... 2)         )          is_updated = False         is_cross_attention = encoder_hidden_states is not None         if pa...

[View in documentation](modeling_tapas.py_docs.md)

### `is_decoder`

Occurrences: 8

Context: ...config.attention_probs_dropout_prob)         self.is_decoder = config.is_decoder         self.layer_idx = laye...

[View in documentation](modeling_tapas.py_docs.md)

### `is_padding`

Occurrences: 3

Context: ...sk columns that do not appear in the example.     is_padding = torch.logical_and(cell_count < 0.5, ~torch.eq(o...

[View in documentation](modeling_tapas.py_docs.md)

### `is_pred_cell_selection`

Occurrences: 2

Context: ...election examples according to current model.     is_pred_cell_selection = aggregation_ops_total_mass <= cell_selection_pr...

[View in documentation](modeling_tapas.py_docs.md)

### `is_supervised`

Occurrences: 4

Context: ...ne:             calculate_loss = True             is_supervised = not self.config.num_aggregation_labels > 0 or n...

[View in documentation](modeling_tapas.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...    """     device = num_segments.device if torch.is_tensor(num_segments) else "cpu"     batch_shape = torch....

[View in documentation](modeling_tapas.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...)             .transpose(1, 2)         )          is_updated = False         is_cross_attention = encoder_hidd...

[View in documentation](modeling_tapas.py_docs.md)

### `key_layer`

Occurrences: 5

Context: ...        # reuse k,v, cross_attentions             key_layer = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_tapas.py_docs.md)

### `labels_index`

Occurrences: 2

Context: ...d be selected (1) or not (0)     labels_per_cell, labels_index = reduce_max(         torch.as_tensor(labels, dty...

[View in documentation](modeling_tapas.py_docs.md)

### `labels_per_cell`

Occurrences: 3

Context: ..., _ = reduce_mean(token_logits, cell_index)     # labels_per_cell: shape (batch_size, 64*32), indicating whether ea...

[View in documentation](modeling_tapas.py_docs.md)

### `labels_per_column`

Occurrences: 4

Context: ...column with maximum number of selected cells.     labels_per_column, _ = reduce_sum(torch.as_tensor(labels, dtype=tor...

[View in documentation](modeling_tapas.py_docs.md)

### `large_answer_loss_mask`

Occurrences: 6

Context: ...aggregation.                         answer_loss, large_answer_loss_mask = _calculate_regression_loss(                    ...

[View in documentation](modeling_tapas.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=all_hidden_states, a...

[View in documentation](modeling_tapas.py_docs.md)

### `last_hidden_states`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> last_hidden_states = outputs.last_hidden_state         ```"""       ...

[View in documentation](modeling_tapas.py_docs.md)

### `layer_idx`

Occurrences: 17

Context: ...ention(nn.Module):     def __init__(self, config, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_tapas.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... () if output_attentions else None         for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_tapas.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_tapas.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_tapas.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_tapas.py_docs.md)

### `log_prob`

Occurrences: 3

Context: ...       selection_loss_per_token = -dist_per_token.log_prob(labels) * weight                 selection_loss_p...

[View in documentation](modeling_tapas.py_docs.md)

### `log_probs`

Occurrences: 2

Context: ...s=num_aggregation_labels).type(torch.float32)     log_probs = nn.functional.log_softmax(logits_aggregation, d...

[View in documentation](modeling_tapas.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...type(torch.float32)     log_probs = nn.functional.log_softmax(logits_aggregation, dim=-1)      # torch.FloatTen...

[View in documentation](modeling_tapas.py_docs.md)

### `logical_and`

Occurrences: 2

Context: ...not appear in the example.     is_padding = torch.logical_and(cell_count < 0.5, ~torch.eq(out_index.indices, 0)...

[View in documentation](modeling_tapas.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...nsor(batch_size,)     aggregate_mask_init = torch.logical_not(torch.isnan(answer)).type(torch.FloatTensor).to(a...

[View in documentation](modeling_tapas.py_docs.md)

### `logits_aggregation`

Occurrences: 32

Context: ... of the cell selection head, for every token.     logits_aggregation (`torch.FloatTensor`, *optional*, of shape `(batc...

[View in documentation](modeling_tapas.py_docs.md)

### `logits_per_cell`

Occurrences: 6

Context: ...f.config.average_logits_per_cell:                 logits_per_cell, _ = reduce_mean(logits, cell_index)             ...

[View in documentation](modeling_tapas.py_docs.md)

### `loss_fct`

Occurrences: 9

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()  # -100 index = padding toke...

[View in documentation](modeling_tapas.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...ction_scores = self.cls(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_tapas.py_docs.md)

### `math`

Occurrences: 2

Context: ...e. """PyTorch TAPAS model."""  import enum import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_tapas.py_docs.md)

### `max_columns`

Occurrences: 1

Context: ...x, row_index)                 # shape (max_rows * max_columns,). First absolute position for every cell        ...

[View in documentation](modeling_tapas.py_docs.md)

### `max_length`

Occurrences: 3

Context: ... tokenizer(table=table, queries=queries, padding="max_length", return_tensors="pt")         >>> outputs = mode...

[View in documentation](modeling_tapas.py_docs.md)

### `max_num_cols`

Occurrences: 9

Context: ...loatTensor` of shape `(batch_size, max_num_rows * max_num_cols)`):             Mask for cells that exist in the ...

[View in documentation](modeling_tapas.py_docs.md)

### `max_num_columns`

Occurrences: 2

Context: ...torch.min(column_ids, torch.as_tensor(self.config.max_num_columns - 1, device=column_ids.device)),             num_...

[View in documentation](modeling_tapas.py_docs.md)

### `max_num_rows`

Occurrences: 6

Context: ...es=torch.min(row_ids, torch.as_tensor(self.config.max_num_rows - 1, device=row_ids.device)),             num_seg...

[View in documentation](modeling_tapas.py_docs.md)

### `max_position_embeddings`

Occurrences: 6

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         # token type embeddi...

[View in documentation](modeling_tapas.py_docs.md)

### `max_rows`

Occurrences: 1

Context: ...ap(col_index, row_index)                 # shape (max_rows * max_columns,). First absolute position for ever...

[View in documentation](modeling_tapas.py_docs.md)

### `modeling_bert`

Occurrences: 8

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class TapasSelfOutput(nn.Module): ...

[View in documentation](modeling_tapas.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ... Cache, DynamicCache, EncoderDecoderCache from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_tapas.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_tapas.py_docs.md)

### `modeling_rembert`

Occurrences: 2

Context: ...g)      # Copied from transformers.models.rembert.modeling_rembert.RemBertAttention.forward     def forward(        ...

[View in documentation](modeling_tapas.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... MaskedLMOutput, SequenceClassifierOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_tapas.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_tapas.py_docs.md)

### `multiple`

Occurrences: 2

Context: ...  f"The hidden size {config.hidden_size} is not a multiple of the number of attention "                 f"he...

[View in documentation](modeling_tapas.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_tapas.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_tapas.py_docs.md)

### `new_logits_per_cell`

Occurrences: 2

Context: ...mn_mask),         selected_column_mask,     )     new_logits_per_cell = logits_per_cell + CLOSE_ENOUGH_TO_LOG_ZERO * (1...

[View in documentation](modeling_tapas.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ...for example (assuming only 1 batch dimension)     new_shape = [int(x) for x in new_tensor.tolist()]     indic...

[View in documentation](modeling_tapas.py_docs.md)

### `new_tensor`

Occurrences: 3

Context: ...te a rank 1 vector with num_segments elements     new_tensor = torch.cat(         [torch.ones_like(batch_shape...

[View in documentation](modeling_tapas.py_docs.md)

### `no_cell_selected`

Occurrences: 4

Context: ...al column id 0, which means "select nothing".     no_cell_selected = torch.eq(         torch.max(labels_per_column, ...

[View in documentation](modeling_tapas.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ports_param_buffer_assignment = False      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_tapas.py_docs.md)

### `normalized_answer_masked`

Occurrences: 2

Context: ...sked)) + EPSILON_ZERO_DIVISION).detach()          normalized_answer_masked = answer_masked / normalizer         normalized_e...

[View in documentation](modeling_tapas.py_docs.md)

### `normalized_expected_result`

Occurrences: 2

Context: ...nswer_masked = answer_masked / normalizer         normalized_expected_result = expected_result / normalizer         per_exampl...

[View in documentation](modeling_tapas.py_docs.md)

### `num_aggregation_labels`

Occurrences: 22

Context: ....FloatTensor`, *optional*, of shape `(batch_size, num_aggregation_labels)`):         Prediction scores of the aggregation ...

[View in documentation](modeling_tapas.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_tapas.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...abels = nn.functional.one_hot(target_aggregation, num_classes=num_aggregation_labels).type(torch.float32)     l...

[View in documentation](modeling_tapas.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...   # we need to make broadcastabe to [batch_size, num_heads, seq_length, seq_length]         if self.config.i...

[View in documentation](modeling_tapas.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...sLayer(config, layer_idx=i) for i in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_tapas.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels          self.tapas = TapasMo...

[View in documentation](modeling_tapas.py_docs.md)

### `num_segments`

Occurrences: 56

Context: ...um_rows - 1, device=row_ids.device)),             num_segments=self.config.max_num_rows,             batch_dims=...

[View in documentation](modeling_tapas.py_docs.md)

### `number_of_token_type_embeddings`

Occurrences: 3

Context: ...e_vocab_sizes, config.hidden_size))          self.number_of_token_type_embeddings = len(config.type_vocab_sizes)          self.Laye...

[View in documentation](modeling_tapas.py_docs.md)

### `numeric_relations`

Occurrences: 1

Context: ...ks",             "inv_column_ranks",             "numeric_relations",         ]          row_ids = token_type_ids[:, ...

[View in documentation](modeling_tapas.py_docs.md)

### `numeric_values`

Occurrences: 14

Context: ...s` (and possibly `answer`, `aggregation_labels`, `numeric_values` and `numeric_values_scale` are provided)):      ...

[View in documentation](modeling_tapas.py_docs.md)

### `numeric_values_masked`

Occurrences: 4

Context: ...torch.sum(scaled_probability_per_cell, dim=1)     numeric_values_masked = torch.where(         torch.isnan(numeric_values...

[View in documentation](modeling_tapas.py_docs.md)

### `numeric_values_scale`

Occurrences: 12

Context: ...wer`, `aggregation_labels`, `numeric_values` and `numeric_values_scale` are provided)):         Total loss as the sum of...

[View in documentation](modeling_tapas.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...gation_labels      one_hot_labels = nn.functional.one_hot(target_aggregation, num_classes=num_aggregation_l...

[View in documentation](modeling_tapas.py_docs.md)

### `one_hot_labels`

Occurrences: 2

Context: ...     target_aggregation = aggregation_labels      one_hot_labels = nn.functional.one_hot(target_aggregation, num_c...

[View in documentation](modeling_tapas.py_docs.md)

### `ones_like`

Occurrences: 6

Context: ...      table_mask = torch.where(row_ids > 0, torch.ones_like(row_ids), torch.zeros_like(row_ids))         # to...

[View in documentation](modeling_tapas.py_docs.md)

### `out_index`

Occurrences: 4

Context: ...oject_inner(cell_logits_index)     column_logits, out_index = reduce_sum(cell_logits * cell_mask, column_inde...

[View in documentation](modeling_tapas.py_docs.md)

### `outer_index`

Occurrences: 11

Context: ...roduct of two indices."""      def __init__(self, outer_index, inner_index):         """         Combines indic...

[View in documentation](modeling_tapas.py_docs.md)

### `output_attentions`

Occurrences: 31

Context: ...tates=None,         past_key_values=None,         output_attentions=False,         cache_position=None,     ):       ...

[View in documentation](modeling_tapas.py_docs.md)

### `output_bias`

Occurrences: 5

Context: ... used in the original implementation         self.output_bias = nn.Parameter(torch.zeros([]))         self.colu...

[View in documentation](modeling_tapas.py_docs.md)

### `output_hidden_states`

Occurrences: 20

Context: ...he=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,         cache_po...

[View in documentation](modeling_tapas.py_docs.md)

### `output_index`

Occurrences: 6

Context: ...e().view(new_shape.tolist()).to(values.dtype)     output_index = range_index_map(index.batch_shape(), index.num_...

[View in documentation](modeling_tapas.py_docs.md)

### `output_values`

Occurrences: 6

Context: ...ice=device),         ],         dim=0,     )      output_values = segment_means.clone().view(new_shape.tolist())....

[View in documentation](modeling_tapas.py_docs.md)

### `output_weights`

Occurrences: 7

Context: ...have the same prior probability.             self.output_weights = nn.Parameter(torch.zeros(config.hidden_size))  ...

[View in documentation](modeling_tapas.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         # position embeddings         self.posit...

[View in documentation](modeling_tapas.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         # position embedding...

[View in documentation](modeling_tapas.py_docs.md)

### `pandas`

Occurrences: 4

Context: ...port AutoTokenizer, TapasModel         >>> import pandas as pd          >>> tokenizer = AutoTokenizer.from...

[View in documentation](modeling_tapas.py_docs.md)

### `past_key_values`

Occurrences: 25

Context: ...None,         encoder_hidden_states=None,         past_key_values=None,         output_attentions=False,         ca...

[View in documentation](modeling_tapas.py_docs.md)

### `per_example_additional_loss`

Occurrences: 5

Context: ...                        )                         per_example_additional_loss = _calculate_aggregation_loss(                   ...

[View in documentation](modeling_tapas.py_docs.md)

### `per_example_aggregation_intermediate`

Occurrences: 3

Context: ... dim=-1)      # torch.FloatTensor[batch_size]     per_example_aggregation_intermediate = -torch.sum(one_hot_labels * log_probs, dim=-1) ...

[View in documentation](modeling_tapas.py_docs.md)

### `per_example_aggregation_loss`

Occurrences: 3

Context: ...ze,)`): Aggregation loss per example.     """     per_example_aggregation_loss = _calculate_aggregation_loss_known(         logi...

[View in documentation](modeling_tapas.py_docs.md)

### `per_example_answer_loss`

Occurrences: 7

Context: ...ted_result = expected_result / normalizer         per_example_answer_loss = huber_loss(             normalized_expected_res...

[View in documentation](modeling_tapas.py_docs.md)

### `per_example_answer_loss_scaled`

Occurrences: 3

Context: ...the parameters of the model      Returns:         per_example_answer_loss_scaled (`torch.FloatTensor` of shape `(batch_size,)`): S...

[View in documentation](modeling_tapas.py_docs.md)

### `pointwise_var`

Occurrences: 3

Context: ...m=True) - scaled_probability_per_cell + 1         pointwise_var = scaled_probability_per_cell * (1 - scaled_proba...

[View in documentation](modeling_tapas.py_docs.md)

### `pooled_output`

Occurrences: 17

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_tapas.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_tapas.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...en_id)         # position embeddings         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_tapas.py_docs.md)

### `position_ids`

Occurrences: 24

Context: ...orward(self, input_ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None):         if input_ids i...

[View in documentation](modeling_tapas.py_docs.md)

### `positive_label_weight`

Occurrences: 1

Context: ...e=torch.float32),                     self.config.positive_label_weight * torch.ones_like(labels, dtype=torch.float32),  ...

[View in documentation](modeling_tapas.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_tapas.py_docs.md)

### `prediction_scores`

Occurrences: 6

Context: ...ce_output: torch.Tensor) -> torch.Tensor:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_tapas.py_docs.md)

### `prev_labels`

Occurrences: 1

Context: ..."column_ids",             "row_ids",             "prev_labels",             "column_ranks",             "inv_co...

[View in documentation](modeling_tapas.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_tapas.py_docs.md)

### `project_inner`

Occurrences: 3

Context: ...m_segments, batch_dims=index.batch_dims)      def project_inner(self, index):         """Projects an index with t...

[View in documentation](modeling_tapas.py_docs.md)

### `project_outer`

Occurrences: 1

Context: ...x         self.inner_index = inner_index      def project_outer(self, index):         """Projects an index with t...

[View in documentation](modeling_tapas.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_tapas.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_tapas.py_docs.md)

### `range_index_map`

Occurrences: 4

Context: ...ex.num_segments * batch_size, batch_dims=0)   def range_index_map(batch_shape, num_segments, name="range_index_map"...

[View in documentation](modeling_tapas.py_docs.md)

### `reduce_max`

Occurrences: 2

Context: ...segment_reduce(values, index, "mean", name)   def reduce_max(values, index, name="segmented_reduce_max"):     ...

[View in documentation](modeling_tapas.py_docs.md)

### `reduce_mean`

Occurrences: 5

Context: ....e. that are not padding).         cell_mask, _ = reduce_mean(input_mask_float, cell_index)          # Compute ...

[View in documentation](modeling_tapas.py_docs.md)

### `reduce_min`

Occurrences: 2

Context: ...cell                 first_position_per_segment = reduce_min(position_ids, full_index)[0]                 # ? ...

[View in documentation](modeling_tapas.py_docs.md)

### `reduce_sum`

Occurrences: 4

Context: ...nts)     return output_values, output_index   def reduce_sum(values, index, name="segmented_reduce_sum"):     ...

[View in documentation](modeling_tapas.py_docs.md)

### `reset_position_index_per_cell`

Occurrences: 6

Context: ...xpand(input_shape)             # when self.config.reset_position_index_per_cell is set to True, create relative position embeddin...

[View in documentation](modeling_tapas.py_docs.md)

### `return_dict`

Occurrences: 30

Context: ...alse,         output_hidden_states=False,         return_dict=True,         cache_position=None,     ):        ...

[View in documentation](modeling_tapas.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...ble=table, queries=queries, padding="max_length", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_tapas.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...div(index.indices, self.inner_index.num_segments, rounding_mode="floor").type(torch.long)         return IndexMap...

[View in documentation](modeling_tapas.py_docs.md)

### `row_ids`

Occurrences: 8

Context: ...ment_ids",             "column_ids",             "row_ids",             "prev_labels",             "column_...

[View in documentation](modeling_tapas.py_docs.md)

### `row_index`

Occurrences: 4

Context: ...    # shape (batch_size, seq_len)                 row_index = IndexMap(token_type_ids[:, :, 2], self.config.t...

[View in documentation](modeling_tapas.py_docs.md)

### `scaled_probability_per_cell`

Occurrences: 14

Context: ...ll.logits * config.temperature,         )         scaled_probability_per_cell = gumbel_dist.sample()     else:         scaled_p...

[View in documentation](modeling_tapas.py_docs.md)

### `scatter_reduce`

Occurrences: 1

Context: ...evice=flat_values.device)     segment_means = out.scatter_reduce(         dim=0, index=flat_index.indices.long(), ...

[View in documentation](modeling_tapas.py_docs.md)

### `second_order`

Occurrences: 1

Context: ...  FIRST_ORDER = "first_order"     SECOND_ORDER = "second_order"   # Beginning of everything related to segmented...

[View in documentation](modeling_tapas.py_docs.md)

### `segment_ids`

Occurrences: 1

Context: ...          )          token_types = [             "segment_ids",             "column_ids",             "row_ids"...

[View in documentation](modeling_tapas.py_docs.md)

### `segment_means`

Occurrences: 2

Context: ...dtype=torch.float, device=flat_values.device)     segment_means = out.scatter_reduce(         dim=0, index=flat_i...

[View in documentation](modeling_tapas.py_docs.md)

### `segment_reduce_fn`

Occurrences: 3

Context: ....size())[0])   def _segment_reduce(values, index, segment_reduce_fn, name):     """     Applies a segment reduction s...

[View in documentation](modeling_tapas.py_docs.md)

### `segmented_flatten`

Occurrences: 2

Context: ...x.batch_dims, indices)   def flatten(index, name="segmented_flatten"):     """     Flattens a batched index map (whic...

[View in documentation](modeling_tapas.py_docs.md)

### `segmented_gather`

Occurrences: 2

Context: ...dims,         )   def gather(values, index, name="segmented_gather"):     """     Gathers from *values* using the in...

[View in documentation](modeling_tapas.py_docs.md)

### `segmented_reduce_max`

Occurrences: 1

Context: ...ean", name)   def reduce_max(values, index, name="segmented_reduce_max"):     """     Computes the maximum over segments...

[View in documentation](modeling_tapas.py_docs.md)

### `segmented_reduce_mean`

Occurrences: 1

Context: ...um", name)   def reduce_mean(values, index, name="segmented_reduce_mean"):     """     Averages a tensor over its segment...

[View in documentation](modeling_tapas.py_docs.md)

### `segmented_reduce_min`

Occurrences: 1

Context: ...max", name)   def reduce_min(values, index, name="segmented_reduce_min"):     """     Computes the minimum over segments...

[View in documentation](modeling_tapas.py_docs.md)

### `segmented_reduce_sum`

Occurrences: 5

Context: ...utput_index   def reduce_sum(values, index, name="segmented_reduce_sum"):     """     Sums a tensor over its segments.  ...

[View in documentation](modeling_tapas.py_docs.md)

### `select_one_column`

Occurrences: 2

Context: ...      column_logits = None         if self.config.select_one_column:             column_logits = compute_column_logit...

[View in documentation](modeling_tapas.py_docs.md)

### `selected_column_id`

Occurrences: 3

Context: ...hat select     # cells from multiple columns.     selected_column_id = torch.as_tensor(         torch.argmax(column_lo...

[View in documentation](modeling_tapas.py_docs.md)

### `selected_column_mask`

Occurrences: 7

Context: ...logits.device     )  # shape (batch_size,)      # selected_column_mask: shape (batch_size, 64*32), equal to 1 if cell be...

[View in documentation](modeling_tapas.py_docs.md)

### `selection_loss_per_example`

Occurrences: 11

Context: ...pute cell selection loss per example.             selection_loss_per_example = None             if not self.config.select_one_...

[View in documentation](modeling_tapas.py_docs.md)

### `selection_loss_per_token`

Occurrences: 2

Context: ...torch.float32),                 )                 selection_loss_per_token = -dist_per_token.log_prob(labels) * weight      ...

[View in documentation](modeling_tapas.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_tapas.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...or] = None,     ) -> tuple[torch.Tensor]:         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_tapas.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...or] = None,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_tapas.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ...ex_per_cell:                 # shape (batch_size, seq_len)                 col_index = IndexMap(token_type_...

[View in documentation](modeling_tapas.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = TapasAttention(confi...

[View in documentation](modeling_tapas.py_docs.md)

### `seq_length`

Occurrences: 19

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]         device = input_ids.devic...

[View in documentation](modeling_tapas.py_docs.md)

### `sequence_length`

Occurrences: 17

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):         Prediction scores of the cell selecti...

[View in documentation](modeling_tapas.py_docs.md)

### `sequence_output`

Occurrences: 19

Context: ...asLMPredictionHead(config)      def forward(self, sequence_output: torch.Tensor) -> torch.Tensor:         predictio...

[View in documentation](modeling_tapas.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_tapas.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_tapas.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_tapas.py_docs.md)

### `sum_result`

Occurrences: 3

Context: ...  )  # Mask non-numeric table values to zero.     sum_result = torch.sum(scaled_probability_per_cell * numeric...

[View in documentation](modeling_tapas.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...: TapasConfig     base_model_prefix = "tapas"     supports_gradient_checkpointing = True     _supports_param_buffer_assignment = Fa...

[View in documentation](modeling_tapas.py_docs.md)

### `table_mask`

Occurrences: 5

Context: ...beds: Optional[torch.FloatTensor] = None,         table_mask: Optional[torch.LongTensor] = None,         label...

[View in documentation](modeling_tapas.py_docs.md)

### `table_mask_float`

Occurrences: 2

Context: ...mask.to(device=device, dtype=torch.float)         table_mask_float = table_mask.to(device=device, dtype=torch.float)...

[View in documentation](modeling_tapas.py_docs.md)

### `target_aggregation`

Occurrences: 3

Context: ...ion" targets for cell selection examples.         target_aggregation = torch.zeros_like(aggregate_mask, dtype=torch.lo...

[View in documentation](modeling_tapas.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_tapas.py_docs.md)

### `token_logits`

Occurrences: 5

Context: ...s (batch_size, seq_len) - without temperature     token_logits = torch.einsum("bsj,j->bs", sequence_output, colu...

[View in documentation](modeling_tapas.py_docs.md)

### `token_type`

Occurrences: 1

Context: ... Construct the embeddings from word, position and token_type embeddings. Same as BertEmbeddings but with a num...

[View in documentation](modeling_tapas.py_docs.md)

### `token_type_embeddings_`

Occurrences: 2

Context: ...te(config.type_vocab_sizes):             name = f"token_type_embeddings_{i}"             setattr(self, name, nn.Embedding(...

[View in documentation](modeling_tapas.py_docs.md)

### `token_type_ids`

Occurrences: 28

Context: ...g = config      def forward(self, input_ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None):    ...

[View in documentation](modeling_tapas.py_docs.md)

### `token_types`

Occurrences: 3

Context: ...=torch.long, device=device             )          token_types = [             "segment_ids",             "colum...

[View in documentation](modeling_tapas.py_docs.md)

### `torch`

Occurrences: 331

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_tapas.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_tapas.py_docs.md)

### `total_loss`

Occurrences: 6

Context: ...output)          # Total loss calculation         total_loss = 0.0         calculate_loss = False         if l...

[View in documentation](modeling_tapas.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_tapas.py_docs.md)

### `transformers`

Occurrences: 14

Context: ...y_values,)         return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class Ta...

[View in documentation](modeling_tapas.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate class TapasIntermediate(nn.Module):     def __ini...

[View in documentation](modeling_tapas.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLMPredictionHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertLMPredictionHead with Bert->Tapas class TapasLMPredictionHead(nn.M...

[View in documentation](modeling_tapas.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLayer.feed_forward_chunk`

Occurrences: 1

Context: ...utputs          return outputs      # Copied from transformers.models.bert.modeling_bert.BertLayer.feed_forward_chunk     def feed_forward_chunk(self, attention_output...

[View in documentation](modeling_tapas.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyMLMHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOnlyMLMHead with Bert->Tapas class TapasOnlyMLMHead(nn.Module...

[View in documentation](modeling_tapas.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput class TapasOutput(nn.Module):     def __init__(se...

[View in documentation](modeling_tapas.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...tentions=all_attentions         )   # Copied from transformers.models.bert.modeling_bert.BertPooler class TapasPooler(nn.Module):     def __init__(se...

[View in documentation](modeling_tapas.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPredictionHeadTransform`

Occurrences: 1

Context: ...put)         return pooled_output   # Copied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->Tapas class TapasPredictionHeadTransfo...

[View in documentation](modeling_tapas.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...y_values,)         return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class TapasSelfOutput(nn.Module):     def __init_...

[View in documentation](modeling_tapas.py_docs.md)

### `transformers.models.rembert.modeling_rembert.RemBertAttention.forward`

Occurrences: 1

Context: ...tput = TapasSelfOutput(config)      # Copied from transformers.models.rembert.modeling_rembert.RemBertAttention.forward     def forward(         self,         hidden_sta...

[View in documentation](modeling_tapas.py_docs.md)

### `transformers.models.rembert.modeling_rembert.RemBertLayer.forward`

Occurrences: 1

Context: ...f.output = TapasOutput(config)      # Copied from transformers.models.rembert.modeling_rembert.RemBertLayer.forward     def forward(         self,         hidden_sta...

[View in documentation](modeling_tapas.py_docs.md)

### `type_vocab_sizes`

Occurrences: 8

Context: ...e)         # token type embeddings         for i, type_vocab_sizes in enumerate(config.type_vocab_sizes):           ...

[View in documentation](modeling_tapas.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_tapas.py_docs.md)

### `use_answer_as_supervision`

Occurrences: 12

Context: ...fig.num_aggregation_labels > 0 or not self.config.use_answer_as_supervision              # Semi-supervised cell selection in ...

[View in documentation](modeling_tapas.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ..._mask=None,         past_key_values=None,         use_cache=None,         output_attentions=False,         ou...

[View in documentation](modeling_tapas.py_docs.md)

### `use_gumbel_for_aggregation`

Occurrences: 1

Context: ....average_approximation_function}")      if config.use_gumbel_for_aggregation:         gumbel_dist = torch.distributions.Relaxe...

[View in documentation](modeling_tapas.py_docs.md)

### `use_gumbel_for_cells`

Occurrences: 1

Context: ...xpected result per example.     """     if config.use_gumbel_for_cells:         gumbel_dist = torch.distributions.Relaxe...

[View in documentation](modeling_tapas.py_docs.md)

### `use_normalized_answer_loss`

Occurrences: 1

Context: ... torch.zeros_like(answer), answer)      if config.use_normalized_answer_loss:         normalizer = (torch.max(torch.abs(expect...

[View in documentation](modeling_tapas.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_tapas.py_docs.md)

### `value_layer`

Occurrences: 7

Context: ... generated id, we can subsequently re-use all key/value_layer from cache                     curr_past_key_valu...

[View in documentation](modeling_tapas.py_docs.md)

### `vector_shape`

Occurrences: 3

Context: ...d operations.     flat_index = flatten(index)     vector_shape = values.size()[len(index.indices.size()) :]  # t...

[View in documentation](modeling_tapas.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_tapas.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_tapas.py_docs.md)

### `with`

Occurrences: 37

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_tapas.py_docs.md)

### `word`

Occurrences: 2

Context: ...odule):     """     Construct the embeddings from word, position and token_type embeddings. Same as Bert...

[View in documentation](modeling_tapas.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ...ementation         # word embeddings         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_tapas.py_docs.md)

### `zeros_like`

Occurrences: 10

Context: ...here(row_ids > 0, torch.ones_like(row_ids), torch.zeros_like(row_ids))         # torch.FloatTensor[batch_size,...

[View in documentation](modeling_tapas.py_docs.md)

