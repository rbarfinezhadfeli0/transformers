# Keywords: modular_informer.py

**File**: `src/transformers/models/informer/modular_informer.py`
**Keywords extracted**: 213

---

## Keyword Index

### `BartAttention`

Occurrences: 2

Context: ...t auto_docstring from ..bart.modeling_bart import BartAttention from ..time_series_transformer.modeling_time_seri...

[View in documentation](modular_informer.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modular_informer.py_docs.md)

### `BoolTensor`

Occurrences: 3

Context: ...eal_features`.         past_observed_mask (`torch.BoolTensor` of shape `(batch_size, sequence_length)` or `(ba...

[View in documentation](modular_informer.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...initialization as init from ...cache_utils import Cache, EncoderDecoderCache from ...modeling_attn_mask_u...

[View in documentation](modular_informer.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 3

Context: ...ization as init from ...cache_utils import Cache, EncoderDecoderCache from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modular_informer.py_docs.md)

### `FloatTensor`

Occurrences: 14

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modular_informer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_informer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 Amazon and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_informer.py_docs.md)

### `InformerAttention`

Occurrences: 3

Context: ...y_(module.weight, module.create_weight())   class InformerAttention(BartAttention):     pass   class InformerProbSpar...

[View in documentation](modular_informer.py_docs.md)

### `InformerConfig`

Occurrences: 8

Context: ...eEmbedding, ) from .configuration_informer import InformerConfig   def nll(input: torch.distributions.Distribution...

[View in documentation](modular_informer.py_docs.md)

### `InformerConvLayer`

Occurrences: 2

Context: ...yi/Informer2020/blob/main/models/encoder.py class InformerConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_informer.py_docs.md)

### `InformerDecoder`

Occurrences: 2

Context: ...ates, attentions=all_attentions         )   class InformerDecoder(TimeSeriesTransformerDecoder):     def __init__(s...

[View in documentation](modular_informer.py_docs.md)

### `InformerDecoderLayer`

Occurrences: 2

Context: ...             config=config,             )   class InformerDecoderLayer(TimeSeriesTransformerDecoderLayer):     def __ini...

[View in documentation](modular_informer.py_docs.md)

### `InformerEncoder`

Occurrences: 2

Context: ...       layer_idx=layer_idx,             )   class InformerEncoder(TimeSeriesTransformerEncoder):     def __init__(s...

[View in documentation](modular_informer.py_docs.md)

### `InformerEncoderLayer`

Occurrences: 2

Context: ...   x = x.transpose(1, 2)         return x   class InformerEncoderLayer(TimeSeriesTransformerEncoderLayer):     def __ini...

[View in documentation](modular_informer.py_docs.md)

### `InformerFeatureEmbedder`

Occurrences: 2

Context: ...   """     return -input.log_prob(target)   class InformerFeatureEmbedder(TimeSeriesFeatureEmbedder):     pass   class Info...

[View in documentation](modular_informer.py_docs.md)

### `InformerForPrediction`

Occurrences: 4

Context: ..."         super().forward(**super_kwargs)   class InformerForPrediction(TimeSeriesTransformerForPrediction):     def __in...

[View in documentation](modular_informer.py_docs.md)

### `InformerMeanScaler`

Occurrences: 2

Context: ...rStdScaler(TimeSeriesStdScaler):     pass   class InformerMeanScaler(TimeSeriesMeanScaler):     pass   class InformerN...

[View in documentation](modular_informer.py_docs.md)

### `InformerModel`

Occurrences: 5

Context: ...final processing         self.post_init()   class InformerModel(TimeSeriesTransformerModel):     def __init__(sel...

[View in documentation](modular_informer.py_docs.md)

### `InformerNOPScaler`

Occurrences: 2

Context: ...eanScaler(TimeSeriesMeanScaler):     pass   class InformerNOPScaler(TimeSeriesNOPScaler):     pass   class InformerSi...

[View in documentation](modular_informer.py_docs.md)

### `InformerPreTrainedModel`

Occurrences: 2

Context: ...ValueEmbedding):     pass   @auto_docstring class InformerPreTrainedModel(PreTrainedModel):     config: InformerConfig     ...

[View in documentation](modular_informer.py_docs.md)

### `InformerProbSparseAttention`

Occurrences: 3

Context: ...nformerAttention(BartAttention):     pass   class InformerProbSparseAttention(nn.Module):     """Probabilistic Attention mechan...

[View in documentation](modular_informer.py_docs.md)

### `InformerSinusoidalPositionalEmbedding`

Occurrences: 4

Context: ...rNOPScaler(TimeSeriesNOPScaler):     pass   class InformerSinusoidalPositionalEmbedding(TimeSeriesSinusoidalPositionalEmbedding):     pas...

[View in documentation](modular_informer.py_docs.md)

### `InformerStdScaler`

Occurrences: 2

Context: ...dder(TimeSeriesFeatureEmbedder):     pass   class InformerStdScaler(TimeSeriesStdScaler):     pass   class InformerMe...

[View in documentation](modular_informer.py_docs.md)

### `InformerValueEmbedding`

Occurrences: 3

Context: ...sSinusoidalPositionalEmbedding):     pass   class InformerValueEmbedding(TimeSeriesValueEmbedding):     pass   @auto_docst...

[View in documentation](modular_informer.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...coder_states + (hidden_states,)             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modular_informer.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...r_layers)])         self.layernorm_embedding = nn.LayerNorm(config.d_model)          if config.distil:       ...

[View in documentation](modular_informer.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...ros).         static_categorical_features (`torch.LongTensor` of shape `(batch_size, number of static categori...

[View in documentation](modular_informer.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.         """         o...

[View in documentation](modular_informer.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...config.d_model         )         self.layers = nn.ModuleList([InformerEncoderLayer(config) for _ in range(conf...

[View in documentation](modular_informer.py_docs.md)

### `NaNs`

Occurrences: 3

Context: ...        - 0 for values that are **missing** (i.e. NaNs that were replaced by zeros).         static_cate...

[View in documentation](modular_informer.py_docs.md)

### `NegativeBinomialOutput`

Occurrences: 2

Context: ... PreTrainedModel from ...time_series_utils import NegativeBinomialOutput, NormalOutput, StudentTOutput from ...utils impor...

[View in documentation](modular_informer.py_docs.md)

### `NormalOutput`

Occurrences: 2

Context: ....time_series_utils import NegativeBinomialOutput, NormalOutput, StudentTOutput from ...utils import auto_docstri...

[View in documentation](modular_informer.py_docs.md)

### `Optional`

Occurrences: 18

Context: ..."""PyTorch Informer model."""  from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modular_informer.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ... BaseModelOutput, ) from ...modeling_utils import PreTrainedModel from ...time_series_utils import NegativeBinomial...

[View in documentation](modular_informer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Informer model."""  from typing import Optional, ...

[View in documentation](modular_informer.py_docs.md)

### `TimeSeriesFeatureEmbedder`

Occurrences: 2

Context: ...mer.modeling_time_series_transformer import (     TimeSeriesFeatureEmbedder,     TimeSeriesMeanScaler,     TimeSeriesNOPScale...

[View in documentation](modular_informer.py_docs.md)

### `TimeSeriesMeanScaler`

Occurrences: 2

Context: ...ormer import (     TimeSeriesFeatureEmbedder,     TimeSeriesMeanScaler,     TimeSeriesNOPScaler,     TimeSeriesSinusoida...

[View in documentation](modular_informer.py_docs.md)

### `TimeSeriesSinusoidalPositionalEmbedding`

Occurrences: 2

Context: ...imeSeriesMeanScaler,     TimeSeriesNOPScaler,     TimeSeriesSinusoidalPositionalEmbedding,     TimeSeriesStdScaler,     TimeSeriesTransform...

[View in documentation](modular_informer.py_docs.md)

### `TimeSeriesStdScaler`

Occurrences: 2

Context: ...     TimeSeriesSinusoidalPositionalEmbedding,     TimeSeriesStdScaler,     TimeSeriesTransformerDecoder,     TimeSeries...

[View in documentation](modular_informer.py_docs.md)

### `TimeSeriesTransformerDecoder`

Occurrences: 2

Context: ...PositionalEmbedding,     TimeSeriesStdScaler,     TimeSeriesTransformerDecoder,     TimeSeriesTransformerDecoderLayer,     TimeS...

[View in documentation](modular_informer.py_docs.md)

### `TimeSeriesTransformerDecoderLayer`

Occurrences: 2

Context: ...sStdScaler,     TimeSeriesTransformerDecoder,     TimeSeriesTransformerDecoderLayer,     TimeSeriesTransformerEncoder,     TimeSeries...

[View in documentation](modular_informer.py_docs.md)

### `TimeSeriesTransformerEncoder`

Occurrences: 2

Context: ...coder,     TimeSeriesTransformerDecoderLayer,     TimeSeriesTransformerEncoder,     TimeSeriesTransformerEncoderLayer,     TimeS...

[View in documentation](modular_informer.py_docs.md)

### `TimeSeriesTransformerEncoderLayer`

Occurrences: 2

Context: ...coderLayer,     TimeSeriesTransformerEncoder,     TimeSeriesTransformerEncoderLayer,     TimeSeriesTransformerForPrediction,     Time...

[View in documentation](modular_informer.py_docs.md)

### `TimeSeriesTransformerForPrediction`

Occurrences: 2

Context: ...coder,     TimeSeriesTransformerEncoderLayer,     TimeSeriesTransformerForPrediction,     TimeSeriesTransformerModel,     TimeSeriesVa...

[View in documentation](modular_informer.py_docs.md)

### `TimeSeriesTransformerModel`

Occurrences: 2

Context: ...ayer,     TimeSeriesTransformerForPrediction,     TimeSeriesTransformerModel,     TimeSeriesValueEmbedding, ) from .configurat...

[View in documentation](modular_informer.py_docs.md)

### `TimeSeriesValueEmbedding`

Occurrences: 2

Context: ...orPrediction,     TimeSeriesTransformerModel,     TimeSeriesValueEmbedding, ) from .configuration_informer import InformerCo...

[View in documentation](modular_informer.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modular_informer.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...ory requirements of vanilla attention"""      def __init__(         self,         embed_dim: int,         nu...

[View in documentation](modular_informer.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):         super()._init_w...

[View in documentation](modular_informer.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...oderCache from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_informer.py_docs.md)

### `_shape`

Occurrences: 2

Context: ....Linear(embed_dim, embed_dim, bias=bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: in...

[View in documentation](modular_informer.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modular_informer.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...r_attention_heads,                 dropout=config.attention_dropout,                 sampling_factor=config.sampling_...

[View in documentation](modular_informer.py_docs.md)

### `attention_mask`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modular_informer.py_docs.md)

### `attention_type`

Occurrences: 2

Context: ...g)          del self.self_attn          if config.attention_type == "prob":             self.self_attn = InformerP...

[View in documentation](modular_informer.py_docs.md)

### `attn_output`

Occurrences: 17

Context: ..., p=self.dropout, training=self.training)         attn_output = torch.bmm(attn_probs, value_states)          # ...

[View in documentation](modular_informer.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modular_informer.py_docs.md)

### `attn_weights`

Occurrences: 14

Context: ...e q_reduce to calculate attention weights         attn_weights = torch.bmm(q_reduce, key_states.transpose(1, 2))...

[View in documentation](modular_informer.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(bsz, self.num_heads, u, src_l...

[View in documentation](modular_informer.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...NormalOutput, StudentTOutput from ...utils import auto_docstring from ..bart.modeling_bart import BartAttention fr...

[View in documentation](modular_informer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: InformerConfig     base_model_prefix = "model"     main_input_name = "past_values"    ...

[View in documentation](modular_informer.py_docs.md)

### `batch_size`

Occurrences: 26

Context: ...        attention_mask (`torch.Tensor` of shape `(batch_size, sequence_length)`, *optional*):                 ...

[View in documentation](modular_informer.py_docs.md)

### `c_in`

Occurrences: 4

Context: ...adientCheckpointingLayer):     def __init__(self, c_in):         super().__init__()         self.downCon...

[View in documentation](modular_informer.py_docs.md)

### `cache`

Occurrences: 2

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = past_k...

[View in documentation](modular_informer.py_docs.md)

### `cache_position`

Occurrences: 5

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modular_informer.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...cache_utils import Cache, EncoderDecoderCache from ...modelin...

[View in documentation](modular_informer.py_docs.md)

### `configuration_informer`

Occurrences: 1

Context: ...ormerModel,     TimeSeriesValueEmbedding, ) from .configuration_informer import InformerConfig   def nll(input: torch.dist...

[View in documentation](modular_informer.py_docs.md)

### `context_length`

Occurrences: 8

Context: ...SinusoidalPositionalEmbedding(             config.context_length + config.prediction_length, config.d_model       ...

[View in documentation](modular_informer.py_docs.md)

### `conv_layer`

Occurrences: 3

Context: ...tions else None          for idx, (encoder_layer, conv_layer) in enumerate(zip(self.layers, self.conv_layers))...

[View in documentation](modular_informer.py_docs.md)

### `conv_layers`

Occurrences: 4

Context: ...odel)          if config.distil:             self.conv_layers = nn.ModuleList(                 [InformerConvLay...

[View in documentation](modular_informer.py_docs.md)

### `create_weight`

Occurrences: 1

Context: ...ng):             init.copy_(module.weight, module.create_weight())   class InformerAttention(BartAttention):     ...

[View in documentation](modular_informer.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modular_informer.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modular_informer.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modular_informer.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modular_informer.py_docs.md)

### `d_model`

Occurrences: 10

Context: ...rValueEmbedding(feature_size=config.feature_size, d_model=config.d_model)         self.embed_positions = In...

[View in documentation](modular_informer.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ...=self.embed_dim,                 num_heads=config.decoder_attention_heads,                 dropout=config.attention_dropout...

[View in documentation](modular_informer.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         if config.prediction_length is None:     ...

[View in documentation](modular_informer.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...rLayer(config, layer_idx=i) for i in range(config.decoder_layers)])         self.layernorm_embedding = nn.LayerNor...

[View in documentation](modular_informer.py_docs.md)

### `dim_for_slice`

Occurrences: 6

Context: ...states[:, top_u_sparsity_measurement]             dim_for_slice = torch.arange(query_states.size(0)).unsqueeze(-1...

[View in documentation](modular_informer.py_docs.md)

### `distribution_output`

Occurrences: 10

Context: ...f.model = InformerModel(config)         if config.distribution_output == "student_t":             self.distribution_out...

[View in documentation](modular_informer.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...lse             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modular_informer.py_docs.md)

### `embed_dim`

Occurrences: 26

Context: ...ntion"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modular_informer.py_docs.md)

### `embed_pos`

Occurrences: 2

Context: ...tes = self.value_embedding(inputs_embeds)         embed_pos = self.embed_positions(inputs_embeds.size())     ...

[View in documentation](modular_informer.py_docs.md)

### `embed_positions`

Occurrences: 3

Context: ...eature_size, d_model=config.d_model)         self.embed_positions = InformerSinusoidalPositionalEmbedding(         ...

[View in documentation](modular_informer.py_docs.md)

### `embedding_dimension`

Occurrences: 1

Context: ...ardinality,                 embedding_dims=config.embedding_dimension,             )          # transformer encoder-dec...

[View in documentation](modular_informer.py_docs.md)

### `embedding_dims`

Occurrences: 1

Context: ...cardinalities=config.cardinality,                 embedding_dims=config.embedding_dimension,             )        ...

[View in documentation](modular_informer.py_docs.md)

### `encoder_attention_heads`

Occurrences: 2

Context: ...=self.embed_dim,                 num_heads=config.encoder_attention_heads,                 dropout=config.attention_dropout...

[View in documentation](modular_informer.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...if output_attentions else None          for idx, (encoder_layer, conv_layer) in enumerate(zip(self.layers, self.c...

[View in documentation](modular_informer.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop         self.gradient_checkpointing = False      ...

[View in documentation](modular_informer.py_docs.md)

### `encoder_layers`

Occurrences: 3

Context: ...nformerEncoderLayer(config) for _ in range(config.encoder_layers)])         self.layernorm_embedding = nn.LayerNor...

[View in documentation](modular_informer.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...es` + `config.num_dynamic_real_features`.         encoder_outputs (`tuple(tuple(torch.FloatTensor)`, *optional*):  ...

[View in documentation](modular_informer.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...ask(attention_mask, inputs_embeds.dtype)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modular_informer.py_docs.md)

### `event_shape`

Occurrences: 1

Context: ...     self.target_shape = self.distribution_output.event_shape          if config.loss == "nll":             sel...

[View in documentation](modular_informer.py_docs.md)

### `feature_size`

Occurrences: 4

Context: ...    self.value_embedding = InformerValueEmbedding(feature_size=config.feature_size, d_model=config.d_model)     ...

[View in documentation](modular_informer.py_docs.md)

### `forward`

Occurrences: 7

Context: ...f.head_dim).transpose(1, 2).contiguous()      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_informer.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...rch.load(file)          >>> model = InformerModel.from_pretrained("huggingface/informer-tourism-monthly")          ...

[View in documentation](modular_informer.py_docs.md)

### `future_observed_mask`

Occurrences: 3

Context: ...ced with zeros and indicated via the             `future_observed_mask`.              For multivariate time series, the ...

[View in documentation](modular_informer.py_docs.md)

### `future_time_features`

Occurrences: 8

Context: ...ariates in the time series per time step.         future_time_features (`torch.FloatTensor` of shape `(batch_size, predi...

[View in documentation](modular_informer.py_docs.md)

### `future_values`

Occurrences: 11

Context: ...ic real feature is promotion information.         future_values (`torch.FloatTensor` of shape `(batch_size, predi...

[View in documentation](modular_informer.py_docs.md)

### `get_parameter_projection`

Occurrences: 1

Context: ...f.parameter_projection = self.distribution_output.get_parameter_projection(self.model.config.d_model)         self.target_sh...

[View in documentation](modular_informer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...layerdrop = config.encoder_layerdrop         self.gradient_checkpointing = False         if config.prediction_length is No...

[View in documentation](modular_informer.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads          if (self.head_d...

[View in documentation](modular_informer.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...```python         >>> from huggingface_hub import hf_hub_download         >>> import torch         >>> from transfo...

[View in documentation](modular_informer.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`, *optional*):                 Optionally, inste...

[View in documentation](modular_informer.py_docs.md)

### `hidden_state`

Occurrences: 1

Context: ...rom the config (stored in the class) rather than `hidden_state` because `attn_output` can be         # partition...

[View in documentation](modular_informer.py_docs.md)

### `hidden_states`

Occurrences: 19

Context: ...tiguous()      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modular_informer.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...    Examples:          ```python         >>> from huggingface_hub import hf_hub_download         >>> import torch  ...

[View in documentation](modular_informer.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...()         self.downConv = nn.Conv1d(             in_channels=c_in,             out_channels=c_in,             ...

[View in documentation](modular_informer.py_docs.md)

### `index_sample`

Occurrences: 2

Context: ...       if key_states_time_length > 0:             index_sample = torch.randint(0, key_states_time_length, (u_par...

[View in documentation](modular_informer.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...cache_utils import Cache, Encoder...

[View in documentation](modular_informer.py_docs.md)

### `input`

Occurrences: 5

Context: ...guration_informer import InformerConfig   def nll(input: torch.distributions.Distribution, target: torch....

[View in documentation](modular_informer.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...:                 Optionally, instead of passing `input_ids` you can choose to directly pass an embedded repr...

[View in documentation](modular_informer.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...= "model"     main_input_name = "past_values"     input_modalities = "time"     supports_gradient_checkpointing = Tr...

[View in documentation](modular_informer.py_docs.md)

### `input_size`

Occurrences: 14

Context: ...quence_length)` or `(batch_size, sequence_length, input_size)`):             Past values of the time series, t...

[View in documentation](modular_informer.py_docs.md)

### `inputs_embeds`

Occurrences: 5

Context: ...tion_mask: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modular_informer.py_docs.md)

### `is_cross_attention`

Occurrences: 7

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          bsz, tgt_...

[View in documentation](modular_informer.py_docs.md)

### `is_decoder`

Occurrences: 6

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         sampling_factor: int = 5, ...

[View in documentation](modular_informer.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...elf.q_proj(hidden_states) * self.scaling          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modular_informer.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modular_informer.py_docs.md)

### `k_sample`

Occurrences: 3

Context: ...0, key_states_time_length, (u_part,))             k_sample = key_states[:, index_sample, :]         else:   ...

[View in documentation](modular_informer.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...=c_in,             out_channels=c_in,             kernel_size=3,             padding=1,             padding_mod...

[View in documentation](modular_informer.py_docs.md)

### `key_states`

Occurrences: 13

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modular_informer.py_docs.md)

### `key_states_time_length`

Occurrences: 6

Context: ...ates = value_states.reshape(*proj_shape)          key_states_time_length = key_states.size(1)  # L_K         log_key_state...

[View in documentation](modular_informer.py_docs.md)

### `key_value_states`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modular_informer.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...ape[1] if is_cross_attention else tgt_len         kv_input_shape = (bsz, src_len, -1, self.head_dim)          # ge...

[View in documentation](modular_informer.py_docs.md)

### `lags_sequence`

Occurrences: 6

Context: ...is equal to `config.context_length` + `max(config.lags_sequence)`, which if no             `lags_sequence` is con...

[View in documentation](modular_informer.py_docs.md)

### `last_hidden_state`

Occurrences: 7

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modular_informer.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ...ctor: int = 5,         bias: bool = True,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modular_informer.py_docs.md)

### `layer_outputs`

Occurrences: 7

Context: ...p = True              if to_drop:                 layer_outputs = (None, None)             else:                 ...

[View in documentation](modular_informer.py_docs.md)

### `layernorm_embedding`

Occurrences: 3

Context: ... _ in range(config.encoder_layers)])         self.layernorm_embedding = nn.LayerNorm(config.d_model)          if config...

[View in documentation](modular_informer.py_docs.md)

### `log_key_states_time_length`

Occurrences: 2

Context: ...s_time_length = key_states.size(1)  # L_K         log_key_states_time_length = np.ceil(np.log1p(key_states_time_length)).astyp...

[View in documentation](modular_informer.py_docs.md)

### `log_prob`

Occurrences: 1

Context: ...with respect to target.     """     return -input.log_prob(target)   class InformerFeatureEmbedder(TimeSerie...

[View in documentation](modular_informer.py_docs.md)

### `log_query_states_time_length`

Occurrences: 2

Context: ...time_length = query_states.size(1)  # L_Q         log_query_states_time_length = np.ceil(np.log1p(query_states_time_length)).ast...

[View in documentation](modular_informer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nformerConfig     base_model_prefix = "model"     main_input_name = "past_values"     input_modalities = "time"    ...

[View in documentation](modular_informer.py_docs.md)

### `mean_prediction`

Occurrences: 1

Context: ...uture_time_features"],         ... )          >>> mean_prediction = outputs.sequences.mean(dim=1)         ```"""   ...

[View in documentation](modular_informer.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...e_utils import Cache, EncoderDecoderCache from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modular_informer.py_docs.md)

### `modeling_bart`

Occurrences: 1

Context: ...t from ...utils import auto_docstring from ..bart.modeling_bart import BartAttention from ..time_series_transform...

[View in documentation](modular_informer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_informer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput, ) from ...modeling_...

[View in documentation](modular_informer.py_docs.md)

### `modeling_time_series_transformer`

Occurrences: 1

Context: ...port BartAttention from ..time_series_transformer.modeling_time_series_transformer import (     TimeSeriesFeatureEmbedder,     TimeS...

[View in documentation](modular_informer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...g_outputs import (     BaseModelOutput, ) from ...modeling_utils import PreTrainedModel from ...time_series_utils ...

[View in documentation](modular_informer.py_docs.md)

### `negative_binomial`

Occurrences: 1

Context: ...size)         elif config.distribution_output == "negative_binomial":             self.distribution_output = Negative...

[View in documentation](modular_informer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modular_informer.py_docs.md)

### `num_dynamic_real_features`

Occurrences: 4

Context: ...is equal to `config.`num_time_features` + `config.num_dynamic_real_features`.         past_observed_mask (`torch.BoolTensor` ...

[View in documentation](modular_informer.py_docs.md)

### `num_features`

Occurrences: 8

Context: ...atTensor` of shape `(batch_size, sequence_length, num_features)`):             Required time features, which the...

[View in documentation](modular_informer.py_docs.md)

### `num_heads`

Occurrences: 27

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modular_informer.py_docs.md)

### `num_static_categorical_features`

Occurrences: 1

Context: ...er = InformerNOPScaler(config)          if config.num_static_categorical_features > 0:             self.embedder = InformerFeatureE...

[View in documentation](modular_informer.py_docs.md)

### `num_time_features`

Occurrences: 4

Context: ...     The `num_features` here is equal to `config.`num_time_features` + `config.num_dynamic_real_features`.         pa...

[View in documentation](modular_informer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...l."""  from typing import Optional, Union  import numpy as np import torch from torch import nn  from ......

[View in documentation](modular_informer.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...Conv1d(             in_channels=c_in,             out_channels=c_in,             kernel_size=3,             padd...

[View in documentation](modular_informer.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modular_informer.py_docs.md)

### `output_attentions`

Occurrences: 12

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modular_informer.py_docs.md)

### `output_hidden_states`

Occurrences: 9

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_informer.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...kernel_size=3,             padding=1,             padding_mode="circular",         )         self.norm = nn.Batc...

[View in documentation](modular_informer.py_docs.md)

### `parameter_projection`

Occurrences: 1

Context: ...tput {config.distribution_output}")          self.parameter_projection = self.distribution_output.get_parameter_projecti...

[View in documentation](modular_informer.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modular_informer.py_docs.md)

### `past_observed_mask`

Occurrences: 10

Context: ... to be replaced with zeros and indicated via the `past_observed_mask`.              For multivariate time series, the ...

[View in documentation](modular_informer.py_docs.md)

### `past_time_features`

Occurrences: 10

Context: ...c_categorical_features`, `static_real_features`, `past_time_features` and lags).              Optionally, missing valu...

[View in documentation](modular_informer.py_docs.md)

### `past_values`

Occurrences: 17

Context: ...ase_model_prefix = "model"     main_input_name = "past_values"     input_modalities = "time"     supports_gradi...

[View in documentation](modular_informer.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         attenti...

[View in documentation](modular_informer.py_docs.md)

### `prediction_length`

Occurrences: 14

Context: ....gradient_checkpointing = False         if config.prediction_length is None:             raise ValueError("The `predi...

[View in documentation](modular_informer.py_docs.md)

### `prob_mask`

Occurrences: 5

Context: ...ntion_mask.size()}"                 )             prob_mask = attention_mask.expand(bsz, self.num_heads, tgt_...

[View in documentation](modular_informer.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...values.is_updated[self.layer_idx] = True          proj_shape = (bsz * self.num_heads, -1, self.head_dim)      ...

[View in documentation](modular_informer.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modular_informer.py_docs.md)

### `q_reduce`

Occurrences: 5

Context: ...orted=False)[1]  # M_top              # calculate q_reduce: query_states[:, top_u_sparsity_measurement]     ...

[View in documentation](modular_informer.py_docs.md)

### `queries_keys_sample`

Occurrences: 3

Context: ... else:             k_sample = key_states          queries_keys_sample = torch.bmm(query_states, k_sample.transpose(1, 2...

[View in documentation](modular_informer.py_docs.md)

### `query_states`

Occurrences: 9

Context: ... self.head_dim)          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modular_informer.py_docs.md)

### `query_states_time_length`

Occurrences: 5

Context: ...length)).astype("int").item()  # log_L_K          query_states_time_length = query_states.size(1)  # L_Q         log_query_s...

[View in documentation](modular_informer.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...      >>> file = hf_hub_download(         ...     repo_id="hf-internal-testing/tourism-monthly-batch", file...

[View in documentation](modular_informer.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...ourism-monthly-batch", filename="train-batch.pt", repo_type="dataset"         ... )         >>> batch = torch...

[View in documentation](modular_informer.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modular_informer.py_docs.md)

### `sampling_factor`

Occurrences: 6

Context: ... = 0.0,         is_decoder: bool = False,         sampling_factor: int = 5,         bias: bool = True,         laye...

[View in documentation](modular_informer.py_docs.md)

### `scratch`

Occurrences: 4

Context: ...          the position encodings are learned from scratch internally as parameters of the model, the Time S...

[View in documentation](modular_informer.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modular_informer.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ...       super().__init__(config)          del self.self_attn          if config.attention_type == "prob":     ...

[View in documentation](modular_informer.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: int):         return tensor.view(bsz, ...

[View in documentation](modular_informer.py_docs.md)

### `sequence_length`

Occurrences: 18

Context: ...ntion_mask (`torch.Tensor` of shape `(batch_size, sequence_length)`, *optional*):                 Mask to avoid per...

[View in documentation](modular_informer.py_docs.md)

### `sparsity_measurement`

Occurrences: 2

Context: ...parsity measurement         if u > 0:             sparsity_measurement = queries_keys_sample.max(dim=-1)[0] - torch.div(...

[View in documentation](modular_informer.py_docs.md)

### `src_len`

Occurrences: 14

Context: ...   bsz, tgt_len, _ = hidden_states.size()         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modular_informer.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modular_informer.py_docs.md)

### `static_categorical_features`

Occurrences: 14

Context: ...ptional additional features, such as             `static_categorical_features`, `static_real_features`, `past_time_features` an...

[View in documentation](modular_informer.py_docs.md)

### `static_real_features`

Occurrences: 10

Context: ...ch as             `static_categorical_features`, `static_real_features`, `past_time_features` and lags).              Op...

[View in documentation](modular_informer.py_docs.md)

### `student_t`

Occurrences: 1

Context: ...config)         if config.distribution_output == "student_t":             self.distribution_output = StudentT...

[View in documentation](modular_informer.py_docs.md)

### `super_kwargs`

Occurrences: 4

Context: ...        self.post_init()      def forward(self, **super_kwargs):         r"""         past_values (`torch.FloatT...

[View in documentation](modular_informer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...= "past_values"     input_modalities = "time"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modular_informer.py_docs.md)

### `target_shape`

Occurrences: 1

Context: ...rojection(self.model.config.d_model)         self.target_shape = self.distribution_output.event_shape          i...

[View in documentation](modular_informer.py_docs.md)

### `tgt_len`

Occurrences: 11

Context: ...tion = key_value_states is not None          bsz, tgt_len, _ = hidden_states.size()         src_len = key_v...

[View in documentation](modular_informer.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...ot None:             # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepa...

[View in documentation](modular_informer.py_docs.md)

### `time_series_transformer`

Occurrences: 1

Context: ... ..bart.modeling_bart import BartAttention from ..time_series_transformer.modeling_time_series_transformer import (     Tim...

[View in documentation](modular_informer.py_docs.md)

### `time_series_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...time_series_utils import NegativeBinomialOutput, NormalOutput, Stud...

[View in documentation](modular_informer.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modular_informer.py_docs.md)

### `top_u_sparsity_measurement`

Occurrences: 9

Context: ...states_time_length             )  # M             top_u_sparsity_measurement = sparsity_measurement.topk(u, sorted=False)[1]  ...

[View in documentation](modular_informer.py_docs.md)

### `torch`

Occurrences: 49

Context: ...import Optional, Union  import numpy as np import torch from torch import nn  from ... import initializat...

[View in documentation](modular_informer.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ownload         >>> import torch         >>> from transformers import InformerModel          >>> file = hf_hub_d...

[View in documentation](modular_informer.py_docs.md)

### `typing`

Occurrences: 1

Context: ... the License. """PyTorch Informer model."""  from typing import Optional, Union  import numpy as np import...

[View in documentation](modular_informer.py_docs.md)

### `u_part`

Occurrences: 2

Context: ...length)).astype("int").item()  # log_L_Q          u_part = min(self.factor * query_states_time_length * lo...

[View in documentation](modular_informer.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          hidden_states = self.value_embedding(inp...

[View in documentation](modular_informer.py_docs.md)

### `v_mean_dim_time`

Occurrences: 3

Context: ....to(value_states.dtype)         else:             v_mean_dim_time = value_states.mean(dim=-2)             context =...

[View in documentation](modular_informer.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modular_informer.py_docs.md)

### `value_embedding`

Occurrences: 3

Context: ...th` config needs to be specified.")          self.value_embedding = InformerValueEmbedding(feature_size=config.feat...

[View in documentation](modular_informer.py_docs.md)

### `value_states`

Occurrences: 14

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modular_informer.py_docs.md)

