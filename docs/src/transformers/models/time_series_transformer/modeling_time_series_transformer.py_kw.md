# Keywords: modeling_time_series_transformer.py

**File**: `src/transformers/models/time_series_transformer/modeling_time_series_transformer.py`
**Keywords extracted**: 309

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...PredictionOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `BartAttention`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartAttention with Bart->TimeSeriesTransformer class TimeSeries...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `BartDecoderLayer`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartDecoderLayer with Bart->TimeSeriesTransformer, with BART->TIME...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `BartEncoderLayer`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartEncoderLayer with Bart->TimeSeriesTransformer, BART->TIME_SERI...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `BaseModelOutput`

Occurrences: 6

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     SampleTSPredictionOutput,     Seq2SeqTSModel...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `BoolTensor`

Occurrences: 6

Context: ...alculation             observed_indicator (`torch.BoolTensor` of shape `(batch_size, sequence_length, num_inpu...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `Cache`

Occurrences: 9

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...maskin...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ransformer model."""  from collections.abc import Callable from typing import Optional, Union  import numpy ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import create_bidirectional...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `FloatTensor`

Occurrences: 42

Context: ...* 0 = 0`.      Args:         input_tensor (`torch.FloatTensor`):             Input tensor, of which the average...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # Copyright 2018 ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...coder_states + (hidden_states,)             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ...r more detail.             cache_position (`torch.LongTensor` of shape `(sequence_length)`, *optional*):      ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `MarianSinusoidalPositionalEmbedding`

Occurrences: 1

Context: ...d from transformers.models.marian.modeling_marian.MarianSinusoidalPositionalEmbedding with Marian->TimeSeries class TimeSeriesSinusoida...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.         """         o...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ... = len(cardinalities)         self.embedders = nn.ModuleList([nn.Embedding(c, d) for c, d in zip(cardinalities...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `NaNs`

Occurrences: 4

Context: ...        - 0 for values that are **missing** (i.e. NaNs that were replaced by zeros).         static_cate...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `NegativeBinomialOutput`

Occurrences: 2

Context: ...ls import Unpack from ...time_series_utils import NegativeBinomialOutput, NormalOutput, StudentTOutput from ...utils impor...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `NormalOutput`

Occurrences: 2

Context: ....time_series_utils import NegativeBinomialOutput, NormalOutput, StudentTOutput from ...utils import Transformers...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `Optional`

Occurrences: 83

Context: ...ollections.abc import Callable from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ti...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Time Series Transformer model."""  from collectio...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeries`

Occurrences: 1

Context: ....MarianSinusoidalPositionalEmbedding with Marian->TimeSeries class TimeSeriesSinusoidalPositionalEmbedding(nn....

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesFeatureEmbedder`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class TimeSeriesFeatureEmbedder(nn.Module):     """     Embed a sequence of categ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesMeanScaler`

Occurrences: 2

Context: ...  return (data - loc) / scale, loc, scale   class TimeSeriesMeanScaler(nn.Module):     """     Computes a scaling factor...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesNOPScaler`

Occurrences: 2

Context: ...aled_data, torch.zeros_like(scale), scale   class TimeSeriesNOPScaler(nn.Module):     """     Assigns a scaling factor ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesSinusoidalPositionalEmbedding`

Occurrences: 4

Context: ...PositionalEmbedding with Marian->TimeSeries class TimeSeriesSinusoidalPositionalEmbedding(nn.Embedding):     """This module produces sinuso...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesStdScaler`

Occurrences: 2

Context: ...         ],             dim=-1,         )   class TimeSeriesStdScaler(nn.Module):     """     Standardize features by c...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesTransformer`

Occurrences: 3

Context: ...odels.bart.modeling_bart.BartAttention with Bart->TimeSeriesTransformer class TimeSeriesTransformerAttention(nn.Module): ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesTransformerAttention`

Occurrences: 4

Context: ...tAttention with Bart->TimeSeriesTransformer class TimeSeriesTransformerAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesTransformerConfig`

Occurrences: 14

Context: ...rom .configuration_time_series_transformer import TimeSeriesTransformerConfig   logger = logging.get_logger(__name__)   class T...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesTransformerDecoder`

Occurrences: 2

Context: ...ates, attentions=all_attentions         )   class TimeSeriesTransformerDecoder(TimeSeriesTransformerPreTrainedModel):     """   ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesTransformerDecoderLayer`

Occurrences: 3

Context: ...sformer, with BART->TIME_SERIES_TRANSFORMER class TimeSeriesTransformerDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesTransformerEncoder`

Occurrences: 2

Context: ...y_(module.weight, module.create_weight())   class TimeSeriesTransformerEncoder(TimeSeriesTransformerPreTrainedModel):     """   ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesTransformerEncoderLayer`

Occurrences: 3

Context: ...sTransformer, BART->TIME_SERIES_TRANSFORMER class TimeSeriesTransformerEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesTransformerForPrediction`

Occurrences: 4

Context: ...es=static_feat,         )   @auto_docstring class TimeSeriesTransformerForPrediction(TimeSeriesTransformerPreTrainedModel):     def __...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesTransformerModel`

Occurrences: 5

Context: ...oss_attentions,         )   @auto_docstring class TimeSeriesTransformerModel(TimeSeriesTransformerPreTrainedModel):     def __...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesTransformerPreTrainedModel`

Occurrences: 6

Context: ...)          return outputs   @auto_docstring class TimeSeriesTransformerPreTrainedModel(PreTrainedModel):     config: TimeSeriesTransform...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TimeSeriesValueEmbedding`

Occurrences: 3

Context: ...     return super().forward(position_ids)   class TimeSeriesValueEmbedding(nn.Module):     def __init__(self, feature_size, ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...NormalOutput, StudentTOutput from ...utils import TransformersKwargs, auto_docstring, logging from .configuration_time...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...time_series_utils import NegativeBinomial...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `__init__`

Occurrences: 26

Context: ...ons of the categorical features.     """      def __init__(self, cardinalities: list[int], embedding_dims: l...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...s_flex_attn = False      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `_past_length`

Occurrences: 6

Context: ...g         self.post_init()      @property     def _past_length(self) -> int:         return self.config.context_...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...e_cache = False          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             config=config,             layer_idx...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...values.is_updated[self.layer_idx] = True          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `attention_mask`

Occurrences: 30

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...tTOutput from ...utils import TransformersKwargs, auto_docstring, logging from .configuration_time_series_transfor...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del):     config: TimeSeriesTransformerConfig     base_model_prefix = "model"     main_input_name = "past_values"    ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `batch_observations`

Occurrences: 2

Context: ...        batch_sum = ts_sum.sum(dim=0)             batch_observations = torch.clamp(num_observed.sum(0), min=1)        ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `batch_size`

Occurrences: 56

Context: ...ters:             data (`torch.Tensor` of shape `(batch_size, sequence_length, num_input_channels)`):         ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `batch_sum`

Occurrences: 2

Context: ...       if self.default_scale is None:             batch_sum = ts_sum.sum(dim=0)             batch_observation...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `begin_index`

Occurrences: 2

Context: ... []         for lag_index in indices:             begin_index = -lag_index - subsequences_length             en...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `cache`

Occurrences: 5

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `cache_position`

Occurrences: 25

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,         # TODO: w...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `cat_feature_slice`

Occurrences: 2

Context: ...rn torch.cat(             [                 embed(cat_feature_slice.squeeze(-1))                 for embed, cat_featu...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `cat_feature_slices`

Occurrences: 3

Context: ....num_features with shape (N,T) or (N)             cat_feature_slices = torch.chunk(features, self.num_features, dim=-1...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `clamp_min`

Occurrences: 1

Context: ...m=self.keepdim)         denominator = denominator.clamp_min(1.0)         loc = (data * observed_indicator).su...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...isnan(hidden_states).any()         ):             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...""PyTorch Time Series Transformer model."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `concat_future_samples`

Occurrences: 2

Context: ...      future_samples.append(next_sample)          concat_future_samples = torch.cat(future_samples, dim=1)          retur...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `configuration_time_series_transformer`

Occurrences: 1

Context: ...TransformersKwargs, auto_docstring, logging from .configuration_time_series_transformer import TimeSeriesTransformerConfig   logger = log...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `context_length`

Occurrences: 22

Context: ...SinusoidalPositionalEmbedding(             config.context_length + config.prediction_length, config.d_model       ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ... EncoderDecoderCache from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attent...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `create_network_inputs`

Occurrences: 2

Context: ...eturn torch.stack(lagged_values, dim=-1)      def create_network_inputs(         self,         past_values: torch.Tensor,...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `create_sinusoidal_embeddings`

Occurrences: 1

Context: ...t(self):         """         Identical to the XLM create_sinusoidal_embeddings except features are not interleaved. The cos feat...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `create_weight`

Occurrences: 2

Context: ..._positions, embedding_dim, _freeze=True)      def create_weight(self):         """         Identical to the XLM c...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ..._states)          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `d_model`

Occurrences: 13

Context: ...(nn.Module):     def __init__(self, feature_size, d_model):         super().__init__()         self.value_p...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `dec_input`

Occurrences: 3

Context: ...sz, _, dim = transformer_inputs.shape             dec_input = torch.zeros(                 size=(bsz, 1, dim)...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `dec_last_hidden`

Occurrences: 2

Context: ...dden_states=repeated_enc_last_hidden)             dec_last_hidden = dec_output.last_hidden_state              param...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `dec_output`

Occurrences: 4

Context: ...    self.post_init()      def output_params(self, dec_output):         return self.parameter_projection(dec_ou...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ..._features: Optional[torch.Tensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `decoder_input`

Occurrences: 2

Context: ...pe(lags_shape[0], lags_shape[1], -1)              decoder_input = torch.cat((reshaped_lagged_sequence, repeated_f...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `decoder_input_ids`

Occurrences: 2

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those                 that don't have their pas...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         if config.prediction_length is None:     ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a     [`TimeSeriesTransfor...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...ts[:, self.config.context_length :, ...]          decoder_outputs = self.decoder(             inputs_embeds=dec_inp...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `default_scale`

Occurrences: 9

Context: ...(config, "minimum_scale") else 1e-10         self.default_scale = config.default_scale if hasattr(config, "defaul...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `distribution_output`

Occurrences: 11

Context: ...eSeriesTransformerModel(config)         if config.distribution_output == "student_t":             self.distribution_out...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...lse             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `embed_dim`

Occurrences: 35

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `embed_pos`

Occurrences: 4

Context: ...tes = self.value_embedding(inputs_embeds)         embed_pos = self.embed_positions(inputs_embeds.size())     ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `embed_positions`

Occurrences: 4

Context: ...eature_size, d_model=config.d_model)         self.embed_positions = TimeSeriesSinusoidalPositionalEmbedding(       ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `embedded_cat`

Occurrences: 2

Context: ...tic_categorical_features is not None:             embedded_cat = self.embedder(static_categorical_features)     ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ...h."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None) -> None:...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `embedding_dimension`

Occurrences: 1

Context: ...ardinality,                 embedding_dims=config.embedding_dimension,             )          # transformer encoder-dec...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `embedding_dims`

Occurrences: 4

Context: ...ardinalities of the categorical features.         embedding_dims (`list[int]`):             List of embedding dime...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `enc_input`

Occurrences: 2

Context: ...          if encoder_outputs is None:             enc_input = transformer_inputs[:, : self.config.context_len...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `enc_last_hidden`

Occurrences: 2

Context: ...       decoder = self.model.get_decoder()         enc_last_hidden = outputs.encoder_last_hidden_state         loc =...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ..._dim=self.embed_dim,             num_heads=config.encoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `encoder_attention_mask`

Occurrences: 9

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,             loc=loc, ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = TimeSeriesTransformerAttention(             sel...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 16

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 4

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop         if config.prediction_length is None:     ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`Tim...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `encoder_outputs`

Occurrences: 21

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[list[torch.FloatTensor]] = None,       ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...attention_mask=attention_mask,         )          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `end_index`

Occurrences: 2

Context: ...ex = -lag_index - subsequences_length             end_index = -lag_index if lag_index > 0 else None          ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `event_shape`

Occurrences: 1

Context: ...     self.target_shape = self.distribution_output.event_shape          if config.loss == "nll":             sel...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `expanded_static_feat`

Occurrences: 4

Context: ...h.cat((embedded_cat, static_feat), dim=1)         expanded_static_feat = static_feat.unsqueeze(1).expand(-1, time_feat.s...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `feature_size`

Occurrences: 6

Context: ...ValueEmbedding(nn.Module):     def __init__(self, feature_size, d_model):         super().__init__()         sel...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `forward`

Occurrences: 15

Context: ... in zip(cardinalities, embedding_dims)])      def forward(self, features: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...)          >>> model = TimeSeriesTransformerModel.from_pretrained("huggingface/time-series-transformer-tourism-mont...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `future_observed_mask`

Occurrences: 8

Context: ...ced with zeros and indicated via the             `future_observed_mask`.              For multivariate time series, the ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `future_samples`

Occurrences: 3

Context: ...ave(repeats=num_parallel_samples, dim=0)          future_samples = []          # greedy decoding         for k in ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `future_time_features`

Occurrences: 22

Context: ...re_values: Optional[torch.Tensor] = None,         future_time_features: Optional[torch.Tensor] = None,     ):         # ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `future_values`

Occurrences: 27

Context: ...rved_mask: Optional[torch.Tensor] = None,         future_values: Optional[torch.Tensor] = None,         future_ti...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `generate`

Occurrences: 3

Context: ...nerates future values         >>> outputs = model.generate(         ...     past_values=batch["past_values"]...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ...nsformer_inputs, loc, scale, static_feat      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `get_lagged_subsequences`

Occurrences: 3

Context: ..._length + max(self.config.lags_sequence)      def get_lagged_subsequences(         self, sequence: torch.Tensor, subsequenc...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt TimeSeriesTransformerConfig   logger = logging.get_logger(__name__)   class TimeSeriesFeatureEmbedder(nn.Mo...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `get_parameter_projection`

Occurrences: 1

Context: ...f.parameter_projection = self.distribution_output.get_parameter_projection(self.model.config.d_model)         self.target_sh...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...ding = nn.LayerNorm(config.d_model)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...```python         >>> from huggingface_hub import hf_hub_download         >>> import torch         >>> from transfo...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`, *optional*):                 Optionally, inste...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `hidden_states`

Occurrences: 103

Context: ...ias=bias)      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...    Examples:          ```python         >>> from huggingface_hub import hf_hub_download         >>> import torch  ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...nit__()         self.value_projection = nn.Linear(in_features=feature_size, out_features=d_model, bias=False)  ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `input`

Occurrences: 19

Context: ...ce_length, num_input_channels)`):                 input for Batch norm calculation             observed_i...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...:                 Optionally, instead of passing `input_ids` you can choose to directly pass an embedded repr...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `input_ids_shape`

Occurrences: 3

Context: ...  @torch.no_grad()     def forward(         self, input_ids_shape: torch.Size, past_key_values_length: int = 0, pos...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...= "model"     main_input_name = "past_values"     input_modalities = "time"     supports_gradient_checkpointing = Tr...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...ot None else self.config.use_return_dict          input_shape = inputs_embeds.size()[:-1]         # initialize ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `input_size`

Occurrences: 18

Context: ...quence_length)` or `(batch_size, sequence_length, input_size)`):             Past values of the time series, t...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `input_tensor`

Occurrences: 7

Context: ...rn -input.log_prob(target)   def weighted_average(input_tensor: torch.Tensor, weights: Optional[torch.Tensor] = ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `inputs_embeds`

Occurrences: 16

Context: ...tion_mask: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `is_causal`

Occurrences: 4

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[TimeSerie...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `is_cross_attention`

Occurrences: 7

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          # determi...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `is_decoder`

Occurrences: 6

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...creating this class."             )          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `key_value_states`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).                  Contains pre-computed hidden-s...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...shape = (bsz, tgt_len, -1, self.head_dim)         kv_input_shape = (bsz, src_len, -1, self.head_dim)          # ge...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `lag_index`

Occurrences: 4

Context: ...        )          lagged_values = []         for lag_index in indices:             begin_index = -lag_index ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `lagged_sequence`

Occurrences: 6

Context: ...else self.config.context_length         )         lagged_sequence = self.get_lagged_subsequences(sequence=inputs, s...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `lagged_values`

Occurrences: 3

Context: ...is only {sequence_length}"             )          lagged_values = []         for lag_index in indices:           ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `lags_sequence`

Occurrences: 11

Context: ...turn self.config.context_length + max(self.config.lags_sequence)      def get_lagged_subsequences(         self, ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `lags_shape`

Occurrences: 6

Context: ... subsequences_length=subsequences_length)         lags_shape = lagged_sequence.shape         reshaped_lagged_s...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `last_hidden_state`

Occurrences: 14

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `layer_idx`

Occurrences: 20

Context: ...onal[TimeSeriesTransformerConfig] = None,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...p = True              if to_drop:                 layer_outputs = (None, None)             else:                 ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `layernorm_embedding`

Occurrences: 4

Context: ... _ in range(config.encoder_layers)])         self.layernorm_embedding = nn.LayerNorm(config.d_model)          self.grad...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `log_abs_loc`

Occurrences: 2

Context: ... = loc             squeezed_scale = scale         log_abs_loc = squeezed_loc.abs().log1p()         log_scale = ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `log_prob`

Occurrences: 1

Context: ...with respect to target.     """     return -input.log_prob(target)   def weighted_average(input_tensor: torc...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `log_scale`

Occurrences: 2

Context: ... log_abs_loc = squeezed_loc.abs().log1p()         log_scale = squeezed_scale.log()         static_feat = torc...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `loss_weights`

Occurrences: 3

Context: ...  if len(self.target_shape) == 0:                 loss_weights = future_observed_mask             else:         ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...sformerConfig     base_model_prefix = "model"     main_input_name = "past_values"     input_modalities = "time"    ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ... Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `mean_prediction`

Occurrences: 1

Context: ...uture_time_features"],         ... )          >>> mean_prediction = outputs.sequences.mean(dim=1)         ```"""   ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `minimum_scale`

Occurrences: 9

Context: ...hasattr(config, "keepdim") else True         self.minimum_scale = config.minimum_scale if hasattr(config, "minimu...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `modeling_bart`

Occurrences: 3

Context: ..._weights   # Copied from transformers.models.bart.modeling_bart.BartAttention with Bart->TimeSeriesTransformer cl...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...ction(x)   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `modeling_marian`

Occurrences: 1

Context: ...m=dim)   # Copied from transformers.models.marian.modeling_marian.MarianSinusoidalPositionalEmbedding with Marian->...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...lOutput,     Seq2SeqTSPredictionOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `n_pos`

Occurrences: 3

Context: ...lf of the vector. [dim // 2:]         """         n_pos, dim = self.weight.shape         position_enc = n...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `negative_binomial`

Occurrences: 1

Context: ...size)         elif config.distribution_output == "negative_binomial":             self.distribution_output = Negative...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `next_sample`

Occurrences: 3

Context: ...c=repeated_loc, scale=repeated_scale)             next_sample = distr.sample()              repeated_past_value...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...ion_enc[:, 1::2]))         return out      @torch.no_grad()     def forward(         self, input_ids_shape:...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `num_dynamic_real_features`

Occurrences: 6

Context: ...is equal to `config.`num_time_features` + `config.num_dynamic_real_features`.         past_observed_mask (`torch.BoolTensor` ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `num_features`

Occurrences: 16

Context: ...-> None:         super().__init__()          self.num_features = len(cardinalities)         self.embedders = nn....

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `num_input_channels`

Occurrences: 14

Context: ...h.Tensor` of shape `(batch_size, sequence_length, num_input_channels)`):                 input for Batch norm calculat...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `num_observed`

Occurrences: 4

Context: ...icator).abs().sum(self.dim, keepdim=True)         num_observed = observed_indicator.sum(self.dim, keepdim=True) ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `num_parallel_samples`

Occurrences: 8

Context: ...   static_feat = outputs.static_features          num_parallel_samples = self.config.num_parallel_samples         repeat...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...eddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `num_static_categorical_features`

Occurrences: 1

Context: ... = TimeSeriesNOPScaler(config)          if config.num_static_categorical_features > 0:             self.embedder = TimeSeriesFeatur...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `num_time_features`

Occurrences: 6

Context: ...     The `num_features` here is equal to `config.`num_time_features` + `config.num_dynamic_real_features`.         pa...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...llable from typing import Optional, Union  import numpy as np import torch from torch import nn  from ......

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `observed_context`

Occurrences: 2

Context: ..._values[:, -self.config.context_length :]         observed_context = past_observed_mask[:, -self.config.context_leng...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `observed_indicator`

Occurrences: 10

Context: ...   def forward(         self, data: torch.Tensor, observed_indicator: torch.Tensor     ) -> tuple[torch.Tensor, torch....

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `ones_like`

Occurrences: 4

Context: ...       default_scale = self.default_scale * torch.ones_like(scale)          # apply default scale where there...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `out_features`

Occurrences: 1

Context: ..._projection = nn.Linear(in_features=feature_size, out_features=d_model, bias=False)      def forward(self, x):  ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `output_attentions`

Occurrences: 52

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `output_distribution`

Occurrences: 3

Context: ...odel.get_decoder()      @torch.jit.ignore     def output_distribution(self, params, loc=None, scale=None, trailing_n=No...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `output_hidden_states`

Occurrences: 34

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `output_params`

Occurrences: 2

Context: ...inal processing         self.post_init()      def output_params(self, dec_output):         return self.parameter_...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...t__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None) -> None:         super()._...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `parameter_projection`

Occurrences: 3

Context: ...tput {config.distribution_output}")          self.parameter_projection = self.distribution_output.get_parameter_projecti...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `past_key_values`

Occurrences: 43

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `past_key_values_length`

Occurrences: 7

Context: ...rward(         self, input_ids_shape: torch.Size, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `past_observed_mask`

Occurrences: 25

Context: ..._features: Optional[torch.Tensor] = None,         past_observed_mask: Optional[torch.Tensor] = None,         future_va...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `past_time_features`

Occurrences: 24

Context: ... self,         past_values: torch.Tensor,         past_time_features: torch.Tensor,         static_categorical_feature...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `past_values`

Occurrences: 36

Context: ...ase_model_prefix = "model"     main_input_name = "past_values"     input_modalities = "time"     supports_gradi...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `position_enc`

Occurrences: 3

Context: ...""         n_pos, dim = self.weight.shape         position_enc = np.array(             [[pos / np.power(10000, 2...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `position_ids`

Occurrences: 4

Context: ...ape: torch.Size, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = None     ) -> torch.Ten...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         attenti...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `prediction_length`

Occurrences: 20

Context: ...drop = config.encoder_layerdrop         if config.prediction_length is None:             raise ValueError("The `predi...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `prediction_loss`

Occurrences: 5

Context: ...cache_position=cache_position,         )          prediction_loss = None         params = None         if future_va...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...time_series_utils import Ne...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...pe[1] if is_cross_attention else tgt_len          q_input_shape = (bsz, tgt_len, -1, self.head_dim)         kv_in...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `query_states`

Occurrences: 2

Context: ... self.head_dim)          # get query proj         query_states = self.q_proj(hidden_states).view(*q_input_shape)...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `repeat_interleave`

Occurrences: 5

Context: ...g.num_parallel_samples         repeated_loc = loc.repeat_interleave(repeats=num_parallel_samples, dim=0)         repe...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `repeated_enc_last_hidden`

Occurrences: 2

Context: ...ave(repeats=num_parallel_samples, dim=0)          repeated_enc_last_hidden = enc_last_hidden.repeat_interleave(repeats=num_p...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `repeated_features`

Occurrences: 2

Context: ...atic_feat, future_time_features), dim=-1)         repeated_features = features.repeat_interleave(repeats=num_parallel...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `repeated_loc`

Occurrences: 4

Context: ...amples = self.config.num_parallel_samples         repeated_loc = loc.repeat_interleave(repeats=num_parallel_samp...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `repeated_past_values`

Occurrences: 4

Context: ...ave(repeats=num_parallel_samples, dim=0)          repeated_past_values = (             past_values.repeat_interleave(rep...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `repeated_scale`

Occurrences: 4

Context: ...eave(repeats=num_parallel_samples, dim=0)         repeated_scale = scale.repeat_interleave(repeats=num_parallel_sa...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...      >>> file = hf_hub_download(         ...     repo_id="hf-internal-testing/tourism-monthly-batch", file...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...ourism-monthly-batch", filename="train-batch.pt", repo_type="dataset"         ... )         >>> batch = torch...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `requires_grad`

Occurrences: 3

Context: ...        """         scale = torch.ones_like(data, requires_grad=False).mean(dim=self.dim, keepdim=self.keepdim)  ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `reshaped_lagged_sequence`

Occurrences: 6

Context: ...       lags_shape = lagged_sequence.shape         reshaped_lagged_sequence = lagged_sequence.reshape(lags_shape[0], lags_sha...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `return_dict`

Occurrences: 31

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `scaled_data`

Occurrences: 2

Context: ...orch.clamp(scale, min=self.minimum_scale)         scaled_data = data / scale          if not self.keepdim:     ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `scaling_dim`

Occurrences: 6

Context: ...     super().__init__()         self.dim = config.scaling_dim if hasattr(config, "scaling_dim") else 1         ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `scratch`

Occurrences: 6

Context: ...          the position encodings are learned from scratch internally as parameters of the model, the Time S...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...    self.embed_dim = config.d_model          self.self_attn = TimeSeriesTransformerAttention(             emb...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...      layer_idx=layer_idx,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...        if position_ids is None:             bsz, seq_len = input_ids_shape[:2]             position_ids = ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `sequence_length`

Occurrences: 40

Context: ...      data (`torch.Tensor` of shape `(batch_size, sequence_length, num_input_channels)`):                 input for...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `sliced_params`

Occurrences: 3

Context: ...one) -> torch.distributions.Distribution:         sliced_params = params         if trailing_n is not None:      ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `squeezed_loc`

Occurrences: 3

Context: ...ic features         if loc.ndim == 3:             squeezed_loc = loc.squeeze(1)             squeezed_scale = sca...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `squeezed_scale`

Occurrences: 3

Context: ...        squeezed_loc = loc.squeeze(1)             squeezed_scale = scale.squeeze(1)         else:             sque...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `src_len`

Occurrences: 5

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `static_categorical_features`

Occurrences: 30

Context: ...        past_time_features: torch.Tensor,         static_categorical_features: Optional[torch.Tensor] = None,         static_re...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `static_feat`

Occurrences: 12

Context: ...         log_scale = squeezed_scale.log()         static_feat = torch.cat((log_abs_loc, log_scale), dim=1)     ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `static_features`

Occurrences: 4

Context: ...    loc=loc,             scale=scale,             static_features=static_feat,         )   @auto_docstring class Ti...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `static_real_features`

Occurrences: 24

Context: ..._features: Optional[torch.Tensor] = None,         static_real_features: Optional[torch.Tensor] = None,         past_obse...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `student_t`

Occurrences: 1

Context: ...config)         if config.distribution_output == "student_t":             self.distribution_output = StudentT...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `subsequences_length`

Occurrences: 9

Context: ...bsequences(         self, sequence: torch.Tensor, subsequences_length: int, shift: int = 0     ) -> torch.Tensor:      ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `sum_weights`

Occurrences: 2

Context: ... weights, torch.zeros_like(input_tensor))         sum_weights = torch.clamp(weights.sum(dim=dim) if dim else we...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...= "past_values"     input_modalities = "time"     supports_gradient_checkpointing = True     # TODO: tests would need a rewrite to ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `target_shape`

Occurrences: 3

Context: ...rojection(self.model.config.d_model)         self.target_shape = self.distribution_output.event_shape          i...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `tgt_len`

Occurrences: 7

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `time_feat`

Occurrences: 5

Context: ...or] = None,     ):         # time feature         time_feat = (             torch.cat(                 (     ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `time_series_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...time_series_utils import NegativeBinomialOutput, NormalOutput, Stud...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `torch`

Occurrences: 197

Context: ...import Optional, Union  import numpy as np import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `trailing_n`

Occurrences: 3

Context: ..._distribution(self, params, loc=None, scale=None, trailing_n=None) -> torch.distributions.Distribution:       ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `transformer_inputs`

Occurrences: 9

Context: ...          )          # transformer inputs         transformer_inputs = torch.cat((reshaped_lagged_sequence, features),...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...return input_tensor.mean(dim=dim)   # Copied from transformers.models.marian.modeling_marian.MarianSinusoidalPos...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `transformers.models.bart.modeling_bart.BartAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bart.modeling_bart.BartAttention with Bart->TimeSeriesTransformer class TimeSeries...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `transformers.models.bart.modeling_bart.BartDecoderLayer`

Occurrences: 1

Context: ...weights,)          return outputs   # Copied from transformers.models.bart.modeling_bart.BartDecoderLayer with Bart->TimeSeriesTransformer, with BART->TIME...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `transformers.models.bart.modeling_bart.BartEncoderLayer`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bart.modeling_bart.BartEncoderLayer with Bart->TimeSeriesTransformer, BART->TIME_SERI...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...  return self.value_projection(x)   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `transformers.models.marian.modeling_marian.MarianSinusoidalPositionalEmbedding`

Occurrences: 1

Context: ...return input_tensor.mean(dim=dim)   # Copied from transformers.models.marian.modeling_marian.MarianSinusoidalPositionalEmbedding with Marian->TimeSeries class TimeSeriesSinusoida...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `ts_sum`

Occurrences: 3

Context: ...ize, 1, num_input_channels)`)         """         ts_sum = (data * observed_indicator).abs().sum(self.dim,...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `use_cache`

Occurrences: 27

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          hidden_states = self.value_embedding(inp...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `value_embedding`

Occurrences: 4

Context: ...th` config needs to be specified.")          self.value_embedding = TimeSeriesValueEmbedding(feature_size=config.fe...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `value_projection`

Occurrences: 2

Context: ...d_model):         super().__init__()         self.value_projection = nn.Linear(in_features=feature_size, out_feature...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `value_states`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...x is None and self.is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `weighted_average`

Occurrences: 2

Context: ...     """     return -input.log_prob(target)   def weighted_average(input_tensor: torch.Tensor, weights: Optional[tor...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `weighted_tensor`

Occurrences: 3

Context: ...dim`.     """     if weights is not None:         weighted_tensor = torch.where(weights != 0, input_tensor * weight...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `which`

Occurrences: 51

Context: ...torch.FloatTensor`):             Input tensor, of which the average must be computed.         weights (`t...

[View in documentation](modeling_time_series_transformer.py_docs.md)

### `zeros_like`

Occurrences: 3

Context: ...(dim=self.dim)          return scaled_data, torch.zeros_like(scale), scale   class TimeSeriesNOPScaler(nn.Modu...

[View in documentation](modeling_time_series_transformer.py_docs.md)

