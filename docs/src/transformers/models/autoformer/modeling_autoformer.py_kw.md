# Keywords: modeling_autoformer.py

**File**: `src/transformers/models/autoformer/modeling_autoformer.py`
**Keywords extracted**: 368

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoCorrelation`

Occurrences: 1

Context: ...class AutoformerAttention(nn.Module):     """     AutoCorrelation Mechanism with the following two phases:         ...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoFormerDecoderOutput`

Occurrences: 4

Context: ...to speed up sequential decoding).     """ ) class AutoFormerDecoderOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerAttention`

Occurrences: 4

Context: ....shape[1], 1)         return x_hat - bias   class AutoformerAttention(nn.Module):     """     AutoCorrelation Mechanism...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerConfig`

Occurrences: 18

Context: ...le, logging from .configuration_autoformer import AutoformerConfig   if is_torch_flex_attn_available():     from ......

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerDecoder`

Occurrences: 2

Context: ...ates, attentions=all_attentions         )   class AutoformerDecoder(AutoformerPreTrainedModel):     """     Transform...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerDecoderLayer`

Occurrences: 3

Context: ...= (attn_weights,)          return outputs   class AutoformerDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerEncoder`

Occurrences: 2

Context: ...nsformer->Autoformer,TimeSeries->Autoformer class AutoformerEncoder(AutoformerPreTrainedModel):     """     Transform...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerEncoderLayer`

Occurrences: 3

Context: ...return attn_output, attn_weights_reshaped   class AutoformerEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerFeatureEmbedder`

Occurrences: 2

Context: ...FeatureEmbedder with TimeSeries->Autoformer class AutoformerFeatureEmbedder(nn.Module):     """     Embed a sequence of categ...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerForPrediction`

Occurrences: 7

Context: ...es=static_feat,         )   @auto_docstring class AutoformerForPrediction(AutoformerPreTrainedModel):     def __init__(self...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerLayernorm`

Occurrences: 5

Context: ...ee850fc1a8/layers/Autoformer_EncDec.py#L6 # where AutoformerLayernorm is my_Layernorm class AutoformerLayernorm(nn.Modu...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerMeanScaler`

Occurrences: 2

Context: ...nsformer->Autoformer,TimeSeries->Autoformer class AutoformerMeanScaler(nn.Module):     """     Computes a scaling factor...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerModel`

Occurrences: 5

Context: ...oss_attentions,         )   @auto_docstring class AutoformerModel(AutoformerPreTrainedModel):     def __init__(self...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerModelOutput`

Occurrences: 3

Context: ...ains the additional trend output.     """ ) class AutoformerModelOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerNOPScaler`

Occurrences: 2

Context: ...nsformer->Autoformer,TimeSeries->Autoformer class AutoformerNOPScaler(nn.Module):     """     Assigns a scaling factor ...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerPreTrainedModel`

Occurrences: 6

Context: ...)          return outputs   @auto_docstring class AutoformerPreTrainedModel(PreTrainedModel):     config: AutoformerConfig   ...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerSeriesDecompositionLayer`

Occurrences: 8

Context: ...e850fc1a8/layers/Autoformer_EncDec.py#L39 # where AutoformerSeriesDecompositionLayer is series_decomp + moving_average class Autoforme...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerSinusoidalPositionalEmbedding`

Occurrences: 4

Context: ...PositionalEmbedding with Marian->Autoformer class AutoformerSinusoidalPositionalEmbedding(nn.Embedding):     """This module produces sinuso...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerStdScaler`

Occurrences: 2

Context: ...nsformer->Autoformer,TimeSeries->Autoformer class AutoformerStdScaler(nn.Module):     """     Standardize features by c...

[View in documentation](modeling_autoformer.py_docs.md)

### `AutoformerValueEmbedding`

Occurrences: 3

Context: ...sValueEmbedding with TimeSeries->Autoformer class AutoformerValueEmbedding(nn.Module):     def __init__(self, feature_size, ...

[View in documentation](modeling_autoformer.py_docs.md)

### `AvgPool`

Occurrences: 1

Context: ...he time series. Calculated as:          x_trend = AvgPool(Padding(X)) and x_seasonal = X - x_trend     """ ...

[View in documentation](modeling_autoformer.py_docs.md)

### `BartPreTrainedModel`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartPreTrainedModel._update_full_mask     def _update_full_mask(     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `BaseModelOutput`

Occurrences: 6

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, ModelOutput, SampleTSPredictionOutput, Seq2SeqTS...

[View in documentation](modeling_autoformer.py_docs.md)

### `BoolTensor`

Occurrences: 6

Context: ...alculation             observed_indicator (`torch.BoolTensor` of shape `(batch_size, sequence_length, num_inpu...

[View in documentation](modeling_autoformer.py_docs.md)

### `Cache`

Occurrences: 15

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...modeli...

[View in documentation](modeling_autoformer.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...modeling_attn_mask_u...

[View in documentation](modeling_autoformer.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...modeling_attn_mask_utils import (     _pr...

[View in documentation](modeling_autoformer.py_docs.md)

### `FloatTensor`

Occurrences: 68

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_autoformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...n_mask_for_sdpa, ) from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_autoformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...liates. All Rights Reserved. # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_autoformer.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...coder_states + (hidden_states,)             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_autoformer.py_docs.md)

### `LayerNorm`

Occurrences: 9

Context: ... part, calculated as: AutoformerLayernorm(x) = nn.LayerNorm(x)     - torch.mean(nn.LayerNorm(x))     """     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...e,         encoder_attention_mask: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_autoformer.py_docs.md)

### `MarianSinusoidalPositionalEmbedding`

Occurrences: 1

Context: ...d from transformers.models.marian.modeling_marian.MarianSinusoidalPositionalEmbedding with Marian->Autoformer class AutoformerSinusoida...

[View in documentation](modeling_autoformer.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ... from ...modeling_outputs import BaseModelOutput, ModelOutput, SampleTSPredictionOutput, Seq2SeqTSPredictionOut...

[View in documentation](modeling_autoformer.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ... = len(cardinalities)         self.embedders = nn.ModuleList([nn.Embedding(c, d) for c, d in zip(cardinalities...

[View in documentation](modeling_autoformer.py_docs.md)

### `NaNs`

Occurrences: 4

Context: ...        - 0 for values that are **missing** (i.e. NaNs that were replaced by zeros).         static_cate...

[View in documentation](modeling_autoformer.py_docs.md)

### `NegativeBinomialOutput`

Occurrences: 2

Context: ... PreTrainedModel from ...time_series_utils import NegativeBinomialOutput, NormalOutput, StudentTOutput from ...utils impor...

[View in documentation](modeling_autoformer.py_docs.md)

### `NormalOutput`

Occurrences: 2

Context: ....time_series_utils import NegativeBinomialOutput, NormalOutput, StudentTOutput from ...utils import auto_docstri...

[View in documentation](modeling_autoformer.py_docs.md)

### `Optional`

Occurrences: 109

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_autoformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...qTSPredictionOutput from ...modeling_utils import PreTrainedModel from ...time_series_utils import NegativeBinomial...

[View in documentation](modeling_autoformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Autoformer model."""  import math from dataclasse...

[View in documentation](modeling_autoformer.py_docs.md)

### `TimeSeries`

Occurrences: 6

Context: ...series_transformer.TimeSeriesFeatureEmbedder with TimeSeries->Autoformer class AutoformerFeatureEmbedder(nn.Mo...

[View in documentation](modeling_autoformer.py_docs.md)

### `TimeSeriesFeatureEmbedder`

Occurrences: 1

Context: ...ries_transformer.modeling_time_series_transformer.TimeSeriesFeatureEmbedder with TimeSeries->Autoformer class AutoformerFeatu...

[View in documentation](modeling_autoformer.py_docs.md)

### `TimeSeriesMeanScaler`

Occurrences: 1

Context: ...ries_transformer.modeling_time_series_transformer.TimeSeriesMeanScaler with TimeSeriesTransformer->Autoformer,TimeSeries...

[View in documentation](modeling_autoformer.py_docs.md)

### `TimeSeriesStdScaler`

Occurrences: 1

Context: ...ries_transformer.modeling_time_series_transformer.TimeSeriesStdScaler with TimeSeriesTransformer->Autoformer,TimeSeries...

[View in documentation](modeling_autoformer.py_docs.md)

### `TimeSeriesTransformer`

Occurrences: 4

Context: ..._time_series_transformer.TimeSeriesStdScaler with TimeSeriesTransformer->Autoformer,TimeSeries->Autoformer class Autoform...

[View in documentation](modeling_autoformer.py_docs.md)

### `TimeSeriesTransformerEncoder`

Occurrences: 1

Context: ...ries_transformer.modeling_time_series_transformer.TimeSeriesTransformerEncoder with TimeSeriesTransformer->Autoformer,TimeSeries...

[View in documentation](modeling_autoformer.py_docs.md)

### `TimeSeriesValueEmbedding`

Occurrences: 1

Context: ...ries_transformer.modeling_time_series_transformer.TimeSeriesValueEmbedding with TimeSeries->Autoformer class AutoformerValue...

[View in documentation](modeling_autoformer.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_autoformer.py_docs.md)

### `__init__`

Occurrences: 30

Context: ...ons of the categorical features.     """      def __init__(self, cardinalities: list[int], embedding_dims: l...

[View in documentation](modeling_autoformer.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):         std = self.conf...

[View in documentation](modeling_autoformer.py_docs.md)

### `_past_length`

Occurrences: 4

Context: ...g         self.post_init()      @property     def _past_length(self) -> int:         return self.config.context_...

[View in documentation](modeling_autoformer.py_docs.md)

### `_update_full_mask`

Occurrences: 3

Context: ...ers.models.bart.modeling_bart.BartPreTrainedModel._update_full_mask     def _update_full_mask(         self,         ...

[View in documentation](modeling_autoformer.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_autoformer.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_autoformer.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_autoformer.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...eturned when `output_attentions=True` and `config.add_cross_attention=True` is passed or when `config.output_attentions...

[View in documentation](modeling_autoformer.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_autoformer.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_autoformer.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...=self.training)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_autoformer.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_autoformer.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             autocorrelation_factor=config.autoco...

[View in documentation](modeling_autoformer.py_docs.md)

### `attention_mask`

Occurrences: 36

Context: ... past_key_values: Optional[Cache] = None,         attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_autoformer.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ..._delay * top_k_autocorrelations_at_delay          attn_output = delays_agg.contiguous()          if attn_output...

[View in documentation](modeling_autoformer.py_docs.md)

### `attn_weights`

Occurrences: 16

Context: ...ch.fft.rfft(key_states, n=tgt_len, dim=1)         attn_weights = query_states_fft * torch.conj(key_states_fft)  ...

[View in documentation](modeling_autoformer.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(bsz, self.num_heads, tgt_len,...

[View in documentation](modeling_autoformer.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...NormalOutput, StudentTOutput from ...utils import auto_docstring, is_torch_flex_attn_available, logging from .conf...

[View in documentation](modeling_autoformer.py_docs.md)

### `autocorrelation_factor`

Occurrences: 10

Context: ...lse,         bias: Optional[bool] = True,         autocorrelation_factor: Optional[int] = 3,         layer_idx: Optional[i...

[View in documentation](modeling_autoformer.py_docs.md)

### `autocorrelations_mean_on_bsz`

Occurrences: 2

Context: ...z x tgt_len         if self.training:             autocorrelations_mean_on_bsz = torch.mean(autocorrelations_mean_on_head_channe...

[View in documentation](modeling_autoformer.py_docs.md)

### `autocorrelations_mean_on_head_channel`

Occurrences: 4

Context: ...rrelation_factor * math.log(time_length))         autocorrelations_mean_on_head_channel = torch.mean(autocorrelations, dim=(1, -1))  # bs...

[View in documentation](modeling_autoformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: AutoformerConfig     base_model_prefix = "model"     input_modalities = "time"     main_...

[View in documentation](modeling_autoformer.py_docs.md)

### `batch_observations`

Occurrences: 2

Context: ...        batch_sum = ts_sum.sum(dim=0)             batch_observations = torch.clamp(num_observed.sum(0), min=1)        ...

[View in documentation](modeling_autoformer.py_docs.md)

### `batch_size`

Occurrences: 76

Context: ...last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequenc...

[View in documentation](modeling_autoformer.py_docs.md)

### `batch_sum`

Occurrences: 2

Context: ...       if self.default_scale is None:             batch_sum = ts_sum.sum(dim=0)             batch_observation...

[View in documentation](modeling_autoformer.py_docs.md)

### `begin_index`

Occurrences: 2

Context: ... []         for lag_index in indices:             begin_index = -lag_index - subsequences_length             en...

[View in documentation](modeling_autoformer.py_docs.md)

### `cache`

Occurrences: 5

Context: ...s.Cache`] instance. For more details, see our [kv cache guide](https://huggingface.co/docs/transformers/e...

[View in documentation](modeling_autoformer.py_docs.md)

### `cache_position`

Occurrences: 16

Context: ...utput_attentions: Optional[bool] = False,         cache_position: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_autoformer.py_docs.md)

### `cache_utils`

Occurrences: 4

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_autoformer.py_docs.md)

### `cat_feature_slice`

Occurrences: 2

Context: ...rn torch.cat(             [                 embed(cat_feature_slice.squeeze(-1))                 for embed, cat_featu...

[View in documentation](modeling_autoformer.py_docs.md)

### `cat_feature_slices`

Occurrences: 3

Context: ....num_features with shape (N,T) or (N)             cat_feature_slices = torch.chunk(features, self.num_features, dim=-1...

[View in documentation](modeling_autoformer.py_docs.md)

### `clamp_min`

Occurrences: 1

Context: ...m=self.keepdim)         denominator = denominator.clamp_min(1.0)         loc = (data * observed_indicator).su...

[View in documentation](modeling_autoformer.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...isnan(hidden_states).any()         ):             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_autoformer.py_docs.md)

### `configuration_autoformer`

Occurrences: 1

Context: ...ring, is_torch_flex_attn_available, logging from .configuration_autoformer import AutoformerConfig   if is_torch_flex_attn_a...

[View in documentation](modeling_autoformer.py_docs.md)

### `context`

Occurrences: 11

Context: ...onal*):         Shift values of each time series' context window which is used to give the model inputs of ...

[View in documentation](modeling_autoformer.py_docs.md)

### `context_length`

Occurrences: 23

Context: ...SinusoidalPositionalEmbedding(             config.context_length + config.prediction_length, config.d_model       ...

[View in documentation](modeling_autoformer.py_docs.md)

### `create_network_inputs`

Occurrences: 2

Context: ...eturn torch.stack(lagged_values, dim=-1)      def create_network_inputs(         self,         past_values: torch.Tensor,...

[View in documentation](modeling_autoformer.py_docs.md)

### `create_sinusoidal_embeddings`

Occurrences: 1

Context: ...t(self):         """         Identical to the XLM create_sinusoidal_embeddings except features are not interleaved. The cos feat...

[View in documentation](modeling_autoformer.py_docs.md)

### `create_weight`

Occurrences: 2

Context: ..._positions, embedding_dim, _freeze=True)      def create_weight(self):         """         Identical to the XLM c...

[View in documentation](modeling_autoformer.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_autoformer.py_docs.md)

### `cross_attentions`

Occurrences: 9

Context: ...      input) to speed up sequential decoding.     cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_autoformer.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ..._states)          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_autoformer.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...ll key/value_layer from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_autoformer.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_autoformer.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for model's outputs that may a...

[View in documentation](modeling_autoformer.py_docs.md)

### `d_model`

Occurrences: 14

Context: ...(nn.Module):     def __init__(self, feature_size, d_model):         super().__init__()         self.value_p...

[View in documentation](modeling_autoformer.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...er model."""  import math from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_autoformer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ..."""PyTorch Autoformer model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_autoformer.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_autoformer.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ..._features: Optional[torch.Tensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_autoformer.py_docs.md)

### `decoder_attentions`

Occurrences: 4

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     decoder_attentions: Optional[tuple[torch.FloatTensor]] = None     cr...

[View in documentation](modeling_autoformer.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_autoformer.py_docs.md)

### `decoder_hidden_states`

Occurrences: 4

Context: ...e     past_key_values: Optional[Cache] = None     decoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     de...

[View in documentation](modeling_autoformer.py_docs.md)

### `decoder_input`

Occurrences: 4

Context: ...vice=enc_input.device,             )              decoder_input = torch.cat(                 (                   ...

[View in documentation](modeling_autoformer.py_docs.md)

### `decoder_input_ids`

Occurrences: 2

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those                 that don't have their pas...

[View in documentation](modeling_autoformer.py_docs.md)

### `decoder_last_hidden`

Occurrences: 2

Context: ...states=repeated_enc_last_hidden         )         decoder_last_hidden = decoder_outputs.last_hidden_state         trend...

[View in documentation](modeling_autoformer.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_autoformer.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         if config.prediction_length is None:     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of `config.decoder_layers` layers. Each layer is a [`AutoformerDecoderLayer...

[View in documentation](modeling_autoformer.py_docs.md)

### `decoder_output`

Occurrences: 2

Context: ...    self.post_init()      def output_params(self, decoder_output):         return self.parameter_projection(decode...

[View in documentation](modeling_autoformer.py_docs.md)

### `decoder_outputs`

Occurrences: 12

Context: ...               dim=-1,             )              decoder_outputs = self.decoder(                 trend=trend_init,...

[View in documentation](modeling_autoformer.py_docs.md)

### `decomposition_layer`

Occurrences: 3

Context: ...er seasonal and trend initialization         self.decomposition_layer = AutoformerSeriesDecompositionLayer(config)     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `default_scale`

Occurrences: 9

Context: ...(config, "minimum_scale") else 1e-10         self.default_scale = config.default_scale if hasattr(config, "defaul...

[View in documentation](modeling_autoformer.py_docs.md)

### `delays_agg`

Occurrences: 3

Context: ...  .to(value_states.device)             )          delays_agg = torch.zeros_like(value_states).float()  # bsz x...

[View in documentation](modeling_autoformer.py_docs.md)

### `distribution_output`

Occurrences: 11

Context: ...model = AutoformerModel(config)         if config.distribution_output == "student_t":             self.distribution_out...

[View in documentation](modeling_autoformer.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...lse             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_autoformer.py_docs.md)

### `embed_dim`

Occurrences: 36

Context: ...     """      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: Op...

[View in documentation](modeling_autoformer.py_docs.md)

### `embed_pos`

Occurrences: 4

Context: ...tes = self.value_embedding(inputs_embeds)         embed_pos = self.embed_positions(inputs_embeds.size())     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `embed_positions`

Occurrences: 4

Context: ...eature_size, d_model=config.d_model)         self.embed_positions = AutoformerSinusoidalPositionalEmbedding(       ...

[View in documentation](modeling_autoformer.py_docs.md)

### `embedded_cat`

Occurrences: 2

Context: ...tic_categorical_features is not None:             embedded_cat = self.embedder(static_categorical_features)     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ...h."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None) -> None:...

[View in documentation](modeling_autoformer.py_docs.md)

### `embedding_dimension`

Occurrences: 1

Context: ...alities=config.cardinality, embedding_dims=config.embedding_dimension             )          # transformer encoder-deco...

[View in documentation](modeling_autoformer.py_docs.md)

### `embedding_dims`

Occurrences: 4

Context: ...ardinalities of the categorical features.         embedding_dims (`list[int]`):             List of embedding dime...

[View in documentation](modeling_autoformer.py_docs.md)

### `enc_input`

Occurrences: 3

Context: ...          if encoder_outputs is None:             enc_input = torch.cat(                 (                   ...

[View in documentation](modeling_autoformer.py_docs.md)

### `enc_last_hidden`

Occurrences: 2

Context: ...       decoder = self.model.get_decoder()         enc_last_hidden = outputs.encoder_last_hidden_state         loc =...

[View in documentation](modeling_autoformer.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ..._dim=self.embed_dim,             num_heads=config.encoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_autoformer.py_docs.md)

### `encoder_attention_mask`

Occurrences: 10

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_autoformer.py_docs.md)

### `encoder_attentions`

Occurrences: 4

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     encoder_attentions: Optional[tuple[torch.FloatTensor]] = None     lo...

[View in documentation](modeling_autoformer.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = AutoformerAttention(             self.embed_dim...

[View in documentation](modeling_autoformer.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_autoformer.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_autoformer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 17

Context: ...den_state: Optional[torch.FloatTensor] = None     encoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     en...

[View in documentation](modeling_autoformer.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 5

Context: ...ns: Optional[tuple[torch.FloatTensor]] = None     encoder_last_hidden_state: Optional[torch.FloatTensor] = None     encoder_h...

[View in documentation](modeling_autoformer.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_autoformer.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop         if config.prediction_length is None:     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`Aut...

[View in documentation](modeling_autoformer.py_docs.md)

### `encoder_outputs`

Occurrences: 21

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[list[torch.FloatTensor]] = None,       ...

[View in documentation](modeling_autoformer.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_autoformer.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...sk,             inputs_embeds,         )          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_autoformer.py_docs.md)

### `end_index`

Occurrences: 2

Context: ...ex = -lag_index - subsequences_length             end_index = -lag_index if lag_index > 0 else None          ...

[View in documentation](modeling_autoformer.py_docs.md)

### `event_shape`

Occurrences: 1

Context: ...     self.target_shape = self.distribution_output.event_shape          if config.loss == "nll":             sel...

[View in documentation](modeling_autoformer.py_docs.md)

### `expanded_static_feat`

Occurrences: 4

Context: ...h.cat((embedded_cat, static_feat), dim=1)         expanded_static_feat = static_feat.unsqueeze(1).expand(-1, time_feat.s...

[View in documentation](modeling_autoformer.py_docs.md)

### `feature_size`

Occurrences: 14

Context: ...ValueEmbedding(nn.Module):     def __init__(self, feature_size, d_model):         super().__init__()         sel...

[View in documentation](modeling_autoformer.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = AutoformerLayernorm(config)         self.decomp...

[View in documentation](modeling_autoformer.py_docs.md)

### `flex_attention`

Occurrences: 2

Context: ...h_flex_attn_available():     from ...integrations.flex_attention import make_flex_block_causal_mask   logger = log...

[View in documentation](modeling_autoformer.py_docs.md)

### `forward`

Occurrences: 16

Context: ... in zip(cardinalities, embedding_dims)])      def forward(self, features: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](modeling_autoformer.py_docs.md)

### `from`

Occurrences: 49

Context: ...nse. """PyTorch Autoformer model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_autoformer.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...h.load(file)          >>> model = AutoformerModel.from_pretrained("huggingface/autoformer-tourism-monthly")        ...

[View in documentation](modeling_autoformer.py_docs.md)

### `future_length`

Occurrences: 1

Context: ...        An optional tensor of shape `(batch_size, future_length, input_size)` containing the future values.      ...

[View in documentation](modeling_autoformer.py_docs.md)

### `future_observed_mask`

Occurrences: 6

Context: ..._features: Optional[torch.Tensor] = None,         future_observed_mask: Optional[torch.Tensor] = None,         decoder_a...

[View in documentation](modeling_autoformer.py_docs.md)

### `future_samples`

Occurrences: 2

Context: ..., loc=repeated_loc, scale=repeated_scale)         future_samples = distr.sample()          return SampleTSPredicti...

[View in documentation](modeling_autoformer.py_docs.md)

### `future_time_features`

Occurrences: 22

Context: ...re_values: Optional[torch.Tensor] = None,         future_time_features: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_autoformer.py_docs.md)

### `future_values`

Occurrences: 31

Context: ...rved_mask: Optional[torch.Tensor] = None,         future_values: Optional[torch.Tensor] = None,         future_ti...

[View in documentation](modeling_autoformer.py_docs.md)

### `generate`

Occurrences: 3

Context: ...nerates future values         >>> outputs = model.generate(         ...     past_values=batch["past_values"]...

[View in documentation](modeling_autoformer.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modeling_autoformer.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ...uence, features, loc, scale, static_feat      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_autoformer.py_docs.md)

### `get_lagged_subsequences`

Occurrences: 3

Context: ..._length + max(self.config.lags_sequence)      def get_lagged_subsequences(         self, sequence: torch.Tensor, subsequenc...

[View in documentation](modeling_autoformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_autoformer.py_docs.md)

### `get_parameter_projection`

Occurrences: 1

Context: ...f.parameter_projection = self.distribution_output.get_parameter_projection(self.model.config.feature_size)         self.targ...

[View in documentation](modeling_autoformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 4

Context: ...ding = nn.LayerNorm(config.d_model)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_autoformer.py_docs.md)

### `head_dim`

Occurrences: 10

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads          if (self.head_d...

[View in documentation](modeling_autoformer.py_docs.md)

### `hf_hub_download`

Occurrences: 6

Context: ...```python         >>> from huggingface_hub import hf_hub_download         >>> import torch         >>> from transfo...

[View in documentation](modeling_autoformer.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_autoformer.py_docs.md)

### `hidden_state`

Occurrences: 1

Context: ...rom the config (stored in the class) rather than `hidden_state` because `attn_output` can be         # partition...

[View in documentation](modeling_autoformer.py_docs.md)

### `hidden_states`

Occurrences: 116

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_autoformer.py_docs.md)

### `huggingface_hub`

Occurrences: 3

Context: ...    Examples:          ```python         >>> from huggingface_hub import hf_hub_download         >>> import torch  ...

[View in documentation](modeling_autoformer.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...   self.trend_projection = nn.Conv1d(             in_channels=self.embed_dim,             out_channels=config.f...

[View in documentation](modeling_autoformer.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...nit__()         self.value_projection = nn.Linear(in_features=feature_size, out_features=d_model, bias=False)  ...

[View in documentation](modeling_autoformer.py_docs.md)

### `indices_length`

Occurrences: 1

Context: ..._size, subsequences_length,         feature_size, indices_length), containing lagged subsequences. Specifically, l...

[View in documentation](modeling_autoformer.py_docs.md)

### `init_index`

Occurrences: 2

Context: ...values = value_states.repeat(1, 2, 1)             init_index = (                 torch.arange(time_length)    ...

[View in documentation](modeling_autoformer.py_docs.md)

### `init_std`

Occurrences: 1

Context: ...lf, module: nn.Module):         std = self.config.init_std         if isinstance(module, (nn.Linear, nn.Conv...

[View in documentation](modeling_autoformer.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_autoformer.py_docs.md)

### `input`

Occurrences: 22

Context: ...) that can be used (see `past_key_values`         input) to speed up sequential decoding.     cross_atten...

[View in documentation](modeling_autoformer.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...:                 Optionally, instead of passing `input_ids` you can choose to directly pass an embedded repr...

[View in documentation](modeling_autoformer.py_docs.md)

### `input_ids_shape`

Occurrences: 3

Context: ...  @torch.no_grad()     def forward(         self, input_ids_shape: torch.Size, past_key_values_length: int = 0, pos...

[View in documentation](modeling_autoformer.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...oformerConfig     base_model_prefix = "model"     input_modalities = "time"     main_input_name = "past_values"     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...         )             use_cache = False          input_shape = inputs_embeds.size()[:-1]          if self.grad...

[View in documentation](modeling_autoformer.py_docs.md)

### `input_size`

Occurrences: 18

Context: ...Tensor` of shape `(batch_size,)` or `(batch_size, input_size)`, *optional*):         Shift values of each time...

[View in documentation](modeling_autoformer.py_docs.md)

### `input_tensor`

Occurrences: 7

Context: ...transformer.weighted_average def weighted_average(input_tensor: torch.Tensor, weights: Optional[torch.Tensor] = ...

[View in documentation](modeling_autoformer.py_docs.md)

### `inputs_embeds`

Occurrences: 17

Context: ...ttention_mask: Union[torch.Tensor, None],         inputs_embeds: torch.Tensor,     ):         if attention_mask i...

[View in documentation](modeling_autoformer.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...ask = make_flex_block_causal_mask(attention_mask, is_causal=False)             else:                 # [bsz, ...

[View in documentation](modeling_autoformer.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None         bsz, tgt_l...

[View in documentation](modeling_autoformer.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...,         dropout: Optional[float] = 0.0,         is_decoder: Optional[bool] = False,         bias: Optional[b...

[View in documentation](modeling_autoformer.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...ttention blocks and optionally if         `config.is_encoder_decoder=True` in the cross-attention blocks) that can be ...

[View in documentation](modeling_autoformer.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...udentTOutput from ...utils import auto_docstring, is_torch_flex_attn_available, logging from .configuration_autoformer import Au...

[View in documentation](modeling_autoformer.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...uery_states = self.q_proj(hidden_states)          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_autoformer.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ...rConfig):         super().__init__()         self.kernel_size = config.moving_average         self.avg = nn.Avg...

[View in documentation](modeling_autoformer.py_docs.md)

### `key_states`

Occurrences: 15

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_autoformer.py_docs.md)

### `key_states_fft`

Occurrences: 2

Context: ....fft.rfft(query_states, n=tgt_len, dim=1)         key_states_fft = torch.fft.rfft(key_states, n=tgt_len, dim=1)   ...

[View in documentation](modeling_autoformer.py_docs.md)

### `key_value_states`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_autoformer.py_docs.md)

### `kv_cache`

Occurrences: 3

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_autoformer.py_docs.md)

### `label_length`

Occurrences: 9

Context: ...s_length=self.config.context_length - self.config.label_length         )         hidden_states = self.layernorm_...

[View in documentation](modeling_autoformer.py_docs.md)

### `lag_index`

Occurrences: 4

Context: ...ed indices         lagged_values = []         for lag_index in indices:             begin_index = -lag_index ...

[View in documentation](modeling_autoformer.py_docs.md)

### `lagged_sequence`

Occurrences: 6

Context: ...else self.config.context_length         )         lagged_sequence = self.get_lagged_subsequences(sequence=inputs, s...

[View in documentation](modeling_autoformer.py_docs.md)

### `lagged_values`

Occurrences: 3

Context: ...put sequence using the calculated indices         lagged_values = []         for lag_index in indices:           ...

[View in documentation](modeling_autoformer.py_docs.md)

### `lags_sequence`

Occurrences: 8

Context: ...turn self.config.context_length + max(self.config.lags_sequence)      def get_lagged_subsequences(         self, ...

[View in documentation](modeling_autoformer.py_docs.md)

### `lags_shape`

Occurrences: 6

Context: ... subsequences_length=subsequences_length)         lags_shape = lagged_sequence.shape         reshaped_lagged_s...

[View in documentation](modeling_autoformer.py_docs.md)

### `last_hidden_state`

Occurrences: 18

Context: ...utoFormerDecoderOutput(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_autoformer.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ...utocorrelation_factor: Optional[int] = 3,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_autoformer.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...p = True              if to_drop:                 layer_outputs = (None, None)             else:                 ...

[View in documentation](modeling_autoformer.py_docs.md)

### `layernorm_embedding`

Occurrences: 4

Context: ... _ in range(config.encoder_layers)])         self.layernorm_embedding = nn.LayerNorm(config.d_model)          self.grad...

[View in documentation](modeling_autoformer.py_docs.md)

### `log_abs_loc`

Occurrences: 2

Context: ...cale         )          # static features         log_abs_loc = loc.abs().log1p() if self.config.input_size == ...

[View in documentation](modeling_autoformer.py_docs.md)

### `log_prob`

Occurrences: 1

Context: ...with respect to target.     """     return -input.log_prob(target)   # Copied from transformers.models.maria...

[View in documentation](modeling_autoformer.py_docs.md)

### `log_scale`

Occurrences: 2

Context: ...ze == 1 else loc.squeeze(1).abs().log1p()         log_scale = scale.log() if self.config.input_size == 1 else...

[View in documentation](modeling_autoformer.py_docs.md)

### `loss_weights`

Occurrences: 3

Context: ...  if len(self.target_shape) == 0:                 loss_weights = future_observed_mask             else:         ...

[View in documentation](modeling_autoformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...refix = "model"     input_modalities = "time"     main_input_name = "past_values"     supports_gradient_checkpointi...

[View in documentation](modeling_autoformer.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...):     from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_autoformer.py_docs.md)

### `math`

Occurrences: 2

Context: ... License. """PyTorch Autoformer model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_autoformer.py_docs.md)

### `mean_prediction`

Occurrences: 1

Context: ...uture_time_features"],         ... )          >>> mean_prediction = outputs.sequences.mean(dim=1)         ```      ...

[View in documentation](modeling_autoformer.py_docs.md)

### `minimum_scale`

Occurrences: 9

Context: ...hasattr(config, "keepdim") else True         self.minimum_scale = config.minimum_scale if hasattr(config, "minimu...

[View in documentation](modeling_autoformer.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ... Cache, DynamicCache, EncoderDecoderCache from ...modeling_attn_mask_utils import (     _prepare_4d_attention_mask,     _pre...

[View in documentation](modeling_autoformer.py_docs.md)

### `modeling_bart`

Occurrences: 1

Context: ...bias)      # copied from transformers.models.bart.modeling_bart.BartPreTrainedModel._update_full_mask     def _up...

[View in documentation](modeling_autoformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...   _prepare_4d_attention_mask_for_sdpa, ) from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_autoformer.py_docs.md)

### `modeling_marian`

Occurrences: 1

Context: ...arget)   # Copied from transformers.models.marian.modeling_marian.MarianSinusoidalPositionalEmbedding with Marian->...

[View in documentation](modeling_autoformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ModelOutput, SampleTSPred...

[View in documentation](modeling_autoformer.py_docs.md)

### `modeling_time_series_transformer`

Occurrences: 8

Context: ... from transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesFeatureEmbedder with TimeSeries->Autofo...

[View in documentation](modeling_autoformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...edictionOutput, Seq2SeqTSPredictionOutput from ...modeling_utils import PreTrainedModel from ...time_series_utils ...

[View in documentation](modeling_autoformer.py_docs.md)

### `moving_average`

Occurrences: 2

Context: ...formerSeriesDecompositionLayer is series_decomp + moving_average class AutoformerSeriesDecompositionLayer(nn.Modul...

[View in documentation](modeling_autoformer.py_docs.md)

### `n_pos`

Occurrences: 3

Context: ...lf of the vector. [dim // 2:]         """         n_pos, dim = self.weight.shape         position_enc = n...

[View in documentation](modeling_autoformer.py_docs.md)

### `negative_binomial`

Occurrences: 1

Context: ...size)         elif config.distribution_output == "negative_binomial":             self.distribution_output = Negative...

[View in documentation](modeling_autoformer.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...ion_enc[:, 1::2]))         return out      @torch.no_grad()     def forward(         self, input_ids_shape:...

[View in documentation](modeling_autoformer.py_docs.md)

### `num_categorical_features`

Occurrences: 1

Context: ...        An optional tensor of shape `(batch_size, num_categorical_features)` containing the static categorical              ...

[View in documentation](modeling_autoformer.py_docs.md)

### `num_dynamic_real_features`

Occurrences: 2

Context: ...is equal to `config.`num_time_features` + `config.num_dynamic_real_features`.             future_time_features (`torch.FloatT...

[View in documentation](modeling_autoformer.py_docs.md)

### `num_features`

Occurrences: 14

Context: ...-> None:         super().__init__()          self.num_features = len(cardinalities)         self.embedders = nn....

[View in documentation](modeling_autoformer.py_docs.md)

### `num_heads`

Occurrences: 28

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`.     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `num_input_channels`

Occurrences: 14

Context: ...h.Tensor` of shape `(batch_size, sequence_length, num_input_channels)`):                 input for Batch norm calculat...

[View in documentation](modeling_autoformer.py_docs.md)

### `num_lags`

Occurrences: 1

Context: ... A tensor of shape `(batch_size, sequence_length, num_lags *               input_size)` containing the lagge...

[View in documentation](modeling_autoformer.py_docs.md)

### `num_observed`

Occurrences: 4

Context: ...icator).abs().sum(self.dim, keepdim=True)         num_observed = observed_indicator.sum(self.dim, keepdim=True) ...

[View in documentation](modeling_autoformer.py_docs.md)

### `num_of_pads`

Occurrences: 3

Context: ...# padding on the both ends of time series         num_of_pads = (self.kernel_size - 1) // 2         front = x[:...

[View in documentation](modeling_autoformer.py_docs.md)

### `num_parallel_samples`

Occurrences: 8

Context: ...   static_feat = outputs.static_features          num_parallel_samples = self.config.num_parallel_samples         repeat...

[View in documentation](modeling_autoformer.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...eddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_autoformer.py_docs.md)

### `num_real_features`

Occurrences: 1

Context: ...        An optional tensor of shape `(batch_size, num_real_features)` containing the static real features.           ...

[View in documentation](modeling_autoformer.py_docs.md)

### `num_static_categorical_features`

Occurrences: 1

Context: ... = AutoformerNOPScaler(config)          if config.num_static_categorical_features > 0:             self.embedder = AutoformerFeatur...

[View in documentation](modeling_autoformer.py_docs.md)

### `num_static_features`

Occurrences: 1

Context: ...(`torch.Tensor`): A tensor of shape `(batch_size, num_static_features)` containing the               concatenated stati...

[View in documentation](modeling_autoformer.py_docs.md)

### `num_static_real_features`

Occurrences: 6

Context: ... can also use static_real_features. To do so, set num_static_real_features in         AutoformerConfig based on number of su...

[View in documentation](modeling_autoformer.py_docs.md)

### `num_time_features`

Occurrences: 2

Context: ...     The `num_features` here is equal to `config.`num_time_features` + `config.num_dynamic_real_features`.           ...

[View in documentation](modeling_autoformer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import nn  from ......

[View in documentation](modeling_autoformer.py_docs.md)

### `observed_context`

Occurrences: 2

Context: ..._values[:, -self.config.context_length :]         observed_context = past_observed_mask[:, -self.config.context_leng...

[View in documentation](modeling_autoformer.py_docs.md)

### `observed_indicator`

Occurrences: 10

Context: ...   def forward(         self, data: torch.Tensor, observed_indicator: torch.Tensor     ) -> tuple[torch.Tensor, torch....

[View in documentation](modeling_autoformer.py_docs.md)

### `ones_like`

Occurrences: 4

Context: ...       default_scale = self.default_scale * torch.ones_like(scale)          # apply default scale where there...

[View in documentation](modeling_autoformer.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...          in_channels=self.embed_dim,             out_channels=config.feature_size,             kernel_size=3,  ...

[View in documentation](modeling_autoformer.py_docs.md)

### `out_features`

Occurrences: 1

Context: ..._projection = nn.Linear(in_features=feature_size, out_features=d_model, bias=False)      def forward(self, x):  ...

[View in documentation](modeling_autoformer.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `output_attentions`

Occurrences: 53

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` and `config.add_cross_attention=True` is pa...

[View in documentation](modeling_autoformer.py_docs.md)

### `output_distribution`

Occurrences: 3

Context: ...odel.get_decoder()      @torch.jit.ignore     def output_distribution(self, params, loc=None, scale=None, trailing_n=No...

[View in documentation](modeling_autoformer.py_docs.md)

### `output_hidden_states`

Occurrences: 34

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_autoformer.py_docs.md)

### `output_params`

Occurrences: 3

Context: ...inal processing         self.post_init()      def output_params(self, decoder_output):         return self.parame...

[View in documentation](modeling_autoformer.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ...t__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None) -> None:         super()._...

[View in documentation](modeling_autoformer.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...     stride=1,             padding=1,             padding_mode="circular",             bias=False,         )    ...

[View in documentation](modeling_autoformer.py_docs.md)

### `parameter_projection`

Occurrences: 2

Context: ...tput {config.distribution_output}")          self.parameter_projection = self.distribution_output.get_parameter_projecti...

[View in documentation](modeling_autoformer.py_docs.md)

### `past_key_values`

Occurrences: 48

Context: ...tput of the last layer of the model.          If `past_key_values` is used only the last hidden-state of the sequen...

[View in documentation](modeling_autoformer.py_docs.md)

### `past_key_values_length`

Occurrences: 4

Context: ...rward(         self, input_ids_shape: torch.Size, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = ...

[View in documentation](modeling_autoformer.py_docs.md)

### `past_length`

Occurrences: 3

Context: ...:                 A tensor of shape `(batch_size, past_length, input_size)` containing the past values.        ...

[View in documentation](modeling_autoformer.py_docs.md)

### `past_observed_mask`

Occurrences: 26

Context: ..._features: Optional[torch.Tensor] = None,         past_observed_mask: Optional[torch.Tensor] = None,         future_va...

[View in documentation](modeling_autoformer.py_docs.md)

### `past_time_features`

Occurrences: 28

Context: ... self,         past_values: torch.Tensor,         past_time_features: torch.Tensor,         static_categorical_feature...

[View in documentation](modeling_autoformer.py_docs.md)

### `past_values`

Occurrences: 39

Context: ... input_modalities = "time"     main_input_name = "past_values"     supports_gradient_checkpointing = True      ...

[View in documentation](modeling_autoformer.py_docs.md)

### `position_enc`

Occurrences: 3

Context: ...""         n_pos, dim = self.weight.shape         position_enc = np.array(             [[pos / np.power(10000, 2...

[View in documentation](modeling_autoformer.py_docs.md)

### `position_ids`

Occurrences: 4

Context: ...ape: torch.Size, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = None     ) -> torch.Ten...

[View in documentation](modeling_autoformer.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         attenti...

[View in documentation](modeling_autoformer.py_docs.md)

### `prediction_length`

Occurrences: 23

Context: ...drop = config.encoder_layerdrop         if config.prediction_length is None:             raise ValueError("The `predi...

[View in documentation](modeling_autoformer.py_docs.md)

### `prediction_loss`

Occurrences: 5

Context: ...      return_dict=return_dict,         )          prediction_loss = None         params = None         if future_va...

[View in documentation](modeling_autoformer.py_docs.md)

### `present_key_value`

Occurrences: 1

Context: ...      Whether or not the model should return the `present_key_value` state to be used for subsequent                 ...

[View in documentation](modeling_autoformer.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...values.is_updated[self.layer_idx] = True          proj_shape = (bsz * self.num_heads, -1, self.head_dim)      ...

[View in documentation](modeling_autoformer.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `queries_time_length`

Occurrences: 5

Context: ...    # Resize (truncation or zero filling)         queries_time_length = query_states.size(1)         values_time_length...

[View in documentation](modeling_autoformer.py_docs.md)

### `query_states`

Occurrences: 10

Context: ...n_states.size()          # get query proj         query_states = self.q_proj(hidden_states)          is_updated ...

[View in documentation](modeling_autoformer.py_docs.md)

### `query_states_fft`

Occurrences: 2

Context: ...= key_states[:, :queries_time_length, :]          query_states_fft = torch.fft.rfft(query_states, n=tgt_len, dim=1) ...

[View in documentation](modeling_autoformer.py_docs.md)

### `repeat_interleave`

Occurrences: 5

Context: ...g.num_parallel_samples         repeated_loc = loc.repeat_interleave(repeats=num_parallel_samples, dim=0)         repe...

[View in documentation](modeling_autoformer.py_docs.md)

### `repeated_enc_last_hidden`

Occurrences: 2

Context: ...ave(repeats=num_parallel_samples, dim=0)          repeated_enc_last_hidden = enc_last_hidden.repeat_interleave(repeats=num_p...

[View in documentation](modeling_autoformer.py_docs.md)

### `repeated_features`

Occurrences: 3

Context: ...nded_static_feat, time_features), dim=-1)         repeated_features = features.repeat_interleave(repeats=num_parallel...

[View in documentation](modeling_autoformer.py_docs.md)

### `repeated_loc`

Occurrences: 3

Context: ...amples = self.config.num_parallel_samples         repeated_loc = loc.repeat_interleave(repeats=num_parallel_samp...

[View in documentation](modeling_autoformer.py_docs.md)

### `repeated_past_values`

Occurrences: 2

Context: ...ave(repeats=num_parallel_samples, dim=0)          repeated_past_values = (             past_values.repeat_interleave(rep...

[View in documentation](modeling_autoformer.py_docs.md)

### `repeated_scale`

Occurrences: 3

Context: ...eave(repeats=num_parallel_samples, dim=0)         repeated_scale = scale.repeat_interleave(repeats=num_parallel_sa...

[View in documentation](modeling_autoformer.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...      >>> file = hf_hub_download(         ...     repo_id="hf-internal-testing/tourism-monthly-batch", file...

[View in documentation](modeling_autoformer.py_docs.md)

### `repo_type`

Occurrences: 3

Context: ...ourism-monthly-batch", filename="train-batch.pt", repo_type="dataset"         ... )         >>> batch = torch...

[View in documentation](modeling_autoformer.py_docs.md)

### `requires_grad`

Occurrences: 3

Context: ...        """         scale = torch.ones_like(data, requires_grad=False).mean(dim=self.dim, keepdim=self.keepdim)  ...

[View in documentation](modeling_autoformer.py_docs.md)

### `reshaped_lagged_sequence`

Occurrences: 11

Context: ...e containing the following tensors:             - reshaped_lagged_sequence (`torch.Tensor`): A tensor of shape `(batch_size,...

[View in documentation](modeling_autoformer.py_docs.md)

### `residual_trend`

Occurrences: 7

Context: ...if encoder_hidden_states is not None:             residual_trend = trend1 + trend2 + trend3         else:         ...

[View in documentation](modeling_autoformer.py_docs.md)

### `return_dict`

Occurrences: 31

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_autoformer.py_docs.md)

### `scaled_data`

Occurrences: 2

Context: ...orch.clamp(scale, min=self.minimum_scale)         scaled_data = data / scale          if not self.keepdim:     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `scaling_dim`

Occurrences: 6

Context: ...     super().__init__()         self.dim = config.scaling_dim if hasattr(config, "scaling_dim") else 1         ...

[View in documentation](modeling_autoformer.py_docs.md)

### `scratch`

Occurrences: 6

Context: ...          the position encodings are learned from scratch internally as parameters of the model, the Time S...

[View in documentation](modeling_autoformer.py_docs.md)

### `seasonal_input`

Occurrences: 4

Context: ...onality and trend from context length             seasonal_input, trend_input = self.decomposition_layer(         ...

[View in documentation](modeling_autoformer.py_docs.md)

### `seasonality_projection`

Occurrences: 2

Context: ...14c5176f864/models/Autoformer.py#L74         self.seasonality_projection = nn.Linear(config.d_model, config.feature_size) ...

[View in documentation](modeling_autoformer.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_autoformer.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...     self.embed_dim = config.d_model         self.self_attn = AutoformerAttention(             embed_dim=self...

[View in documentation](modeling_autoformer.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...ig.autocorrelation_factor,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_autoformer.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_autoformer.py_docs.md)

### `seq_len`

Occurrences: 8

Context: ...        if position_ids is None:             bsz, seq_len = input_ids_shape[:2]             position_ids = ...

[View in documentation](modeling_autoformer.py_docs.md)

### `sequence_length`

Occurrences: 40

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_autoformer.py_docs.md)

### `series_decomp`

Occurrences: 1

Context: ...L39 # where AutoformerSeriesDecompositionLayer is series_decomp + moving_average class AutoformerSeriesDecomposit...

[View in documentation](modeling_autoformer.py_docs.md)

### `sliced_params`

Occurrences: 3

Context: ...one) -> torch.distributions.Distribution:         sliced_params = params         if trailing_n is not None:      ...

[View in documentation](modeling_autoformer.py_docs.md)

### `src_len`

Occurrences: 8

Context: ...=tgt_len, dim=1)  # Autocorrelation(Q,K)          src_len = key_states.size(1)         channel = key_states...

[View in documentation](modeling_autoformer.py_docs.md)

### `src_seq_len`

Occurrences: 3

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]                 attention_mask = _prepare_4d_att...

[View in documentation](modeling_autoformer.py_docs.md)

### `static_categorical_features`

Occurrences: 33

Context: ...        past_time_features: torch.Tensor,         static_categorical_features: Optional[torch.Tensor] = None,         static_re...

[View in documentation](modeling_autoformer.py_docs.md)

### `static_feat`

Occurrences: 13

Context: ... of the input               values.             - static_feat (`torch.Tensor`): A tensor of shape `(batch_size,...

[View in documentation](modeling_autoformer.py_docs.md)

### `static_features`

Occurrences: 6

Context: ...ed to rescale back to the original magnitude.     static_features: (`torch.FloatTensor` of shape `(batch_size, feat...

[View in documentation](modeling_autoformer.py_docs.md)

### `static_real_features`

Occurrences: 23

Context: ..._features: Optional[torch.Tensor] = None,         static_real_features: Optional[torch.Tensor] = None,         past_obse...

[View in documentation](modeling_autoformer.py_docs.md)

### `student_t`

Occurrences: 1

Context: ...config)         if config.distribution_output == "student_t":             self.distribution_output = StudentT...

[View in documentation](modeling_autoformer.py_docs.md)

### `subsequences_length`

Occurrences: 10

Context: ...bsequences(         self, sequence: torch.Tensor, subsequences_length: int, shift: int = 0     ) -> torch.Tensor:      ...

[View in documentation](modeling_autoformer.py_docs.md)

### `sum_weights`

Occurrences: 2

Context: ... weights, torch.zeros_like(input_tensor))         sum_weights = torch.clamp(weights.sum(dim=dim) if dim else we...

[View in documentation](modeling_autoformer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... = "time"     main_input_name = "past_values"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_autoformer.py_docs.md)

### `target_shape`

Occurrences: 3

Context: ...tion(self.model.config.feature_size)         self.target_shape = self.distribution_output.event_shape          i...

[View in documentation](modeling_autoformer.py_docs.md)

### `temporal_features`

Occurrences: 4

Context: ...nfig.use_return_dict          transformer_inputs, temporal_features, loc, scale, static_feat = self.create_network_in...

[View in documentation](modeling_autoformer.py_docs.md)

### `tgt_len`

Occurrences: 25

Context: ...ntion = key_value_states is not None         bsz, tgt_len, _ = hidden_states.size()          # get query pr...

[View in documentation](modeling_autoformer.py_docs.md)

### `tgt_seq_len`

Occurrences: 3

Context: ...pa":                 # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]                 attention_mask = _p...

[View in documentation](modeling_autoformer.py_docs.md)

### `time_feat`

Occurrences: 5

Context: ...tures.         """         # time feature         time_feat = (             torch.cat(                 (     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `time_features`

Occurrences: 3

Context: ... repeated_loc         ) / repeated_scale          time_features = torch.cat((past_time_features, future_time_feat...

[View in documentation](modeling_autoformer.py_docs.md)

### `time_length`

Occurrences: 4

Context: ... = None          # time delay aggregation         time_length = value_states.size(1)         autocorrelations =...

[View in documentation](modeling_autoformer.py_docs.md)

### `time_series_transformer`

Occurrences: 8

Context: ...ensor] = None   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesFeatur...

[View in documentation](modeling_autoformer.py_docs.md)

### `time_series_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...time_series_utils import NegativeBinomialOutput, NormalOutput, Stud...

[View in documentation](modeling_autoformer.py_docs.md)

### `tmp_delay`

Occurrences: 2

Context: ...            if not self.training:                 tmp_delay = init_index + top_k_delays_index[:, i].view(-1, ...

[View in documentation](modeling_autoformer.py_docs.md)

### `tmp_values`

Occurrences: 2

Context: ...alues_states.roll(delay) in inference             tmp_values = value_states.repeat(1, 2, 1)             init_i...

[View in documentation](modeling_autoformer.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modeling_autoformer.py_docs.md)

### `top_k`

Occurrences: 6

Context: ...     # find top k autocorrelations delays         top_k = int(self.autocorrelation_factor * math.log(time...

[View in documentation](modeling_autoformer.py_docs.md)

### `top_k_autocorrelations`

Occurrences: 6

Context: ...(autocorrelations_mean_on_bsz, top_k)             top_k_autocorrelations = torch.stack(                 [autocorrelations_...

[View in documentation](modeling_autoformer.py_docs.md)

### `top_k_autocorrelations_at_delay`

Occurrences: 2

Context: ...), dims=1)              # aggregation             top_k_autocorrelations_at_delay = (                 top_k_autocorrelations[:, i]....

[View in documentation](modeling_autoformer.py_docs.md)

### `top_k_delays_index`

Occurrences: 5

Context: ...tions_mean_on_head_channel, dim=0)             _, top_k_delays_index = torch.topk(autocorrelations_mean_on_bsz, top_k)...

[View in documentation](modeling_autoformer.py_docs.md)

### `torch`

Occurrences: 263

Context: ...import Optional, Union  import numpy as np import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_autoformer.py_docs.md)

### `tourism_monthly`

Occurrences: 1

Context: ...umber of such features in the dataset (in case of tourism_monthly dataset it         is equal to 1), initialize the...

[View in documentation](modeling_autoformer.py_docs.md)

### `trailing_n`

Occurrences: 3

Context: ..._distribution(self, params, loc=None, scale=None, trailing_n=None) -> torch.distributions.Distribution:       ...

[View in documentation](modeling_autoformer.py_docs.md)

### `transformer_inputs`

Occurrences: 6

Context: ...ot None else self.config.use_return_dict          transformer_inputs, temporal_features, loc, scale, static_feat = sel...

[View in documentation](modeling_autoformer.py_docs.md)

### `transformers`

Occurrences: 16

Context: ... our [kv cache guide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidd...

[View in documentation](modeling_autoformer.py_docs.md)

### `transformers.models.bart.modeling_bart.BartPreTrainedModel._update_full_mask`

Occurrences: 1

Context: ...      init.zeros_(module.bias)      # copied from transformers.models.bart.modeling_bart.BartPreTrainedModel._update_full_mask     def _update_full_mask(         self,         ...

[View in documentation](modeling_autoformer.py_docs.md)

### `transformers.models.marian.modeling_marian.MarianSinusoidalPositionalEmbedding`

Occurrences: 1

Context: ...   return -input.log_prob(target)   # Copied from transformers.models.marian.modeling_marian.MarianSinusoidalPositionalEmbedding with Marian->Autoformer class AutoformerSinusoida...

[View in documentation](modeling_autoformer.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesFeatureEmbedder`

Occurrences: 1

Context: ...ptional[torch.FloatTensor] = None   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesFeatureEmbedder with TimeSeries->Autoformer class AutoformerFeatu...

[View in documentation](modeling_autoformer.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesMeanScaler`

Occurrences: 1

Context: ... (data - loc) / scale, loc, scale   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesMeanScaler with TimeSeriesTransformer->Autoformer,TimeSeries...

[View in documentation](modeling_autoformer.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesNOPScaler`

Occurrences: 1

Context: ...a, torch.zeros_like(scale), scale   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesNOPScaler with TimeSeriesTransformer->Autoformer,TimeSeries...

[View in documentation](modeling_autoformer.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesStdScaler`

Occurrences: 1

Context: ... ],             dim=-1,         )   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesStdScaler with TimeSeriesTransformer->Autoformer,TimeSeries...

[View in documentation](modeling_autoformer.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesTransformerEncoder`

Occurrences: 1

Context: ...e)          return attention_mask   # copied from transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesTransformerEncoder with TimeSeriesTransformer->Autoformer,TimeSeries...

[View in documentation](modeling_autoformer.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesValueEmbedding`

Occurrences: 1

Context: ...urn super().forward(position_ids)   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesValueEmbedding with TimeSeries->Autoformer class AutoformerValue...

[View in documentation](modeling_autoformer.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.nll`

Occurrences: 1

Context: ...return input_tensor.mean(dim=dim)   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.nll def nll(input: torch.distributions.Distribution, ...

[View in documentation](modeling_autoformer.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.weighted_average`

Occurrences: 1

Context: ...)         return data, loc, scale   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.weighted_average def weighted_average(input_tensor: torch.Tensor, ...

[View in documentation](modeling_autoformer.py_docs.md)

### `trend_init`

Occurrences: 4

Context: ...                dim=-1,             )             trend_init = torch.cat(                 (                   ...

[View in documentation](modeling_autoformer.py_docs.md)

### `trend_input`

Occurrences: 4

Context: ...d from context length             seasonal_input, trend_input = self.decomposition_layer(                 trans...

[View in documentation](modeling_autoformer.py_docs.md)

### `trend_projection`

Occurrences: 2

Context: ...864/layers/Autoformer_EncDec.py#L128         self.trend_projection = nn.Conv1d(             in_channels=self.embed_d...

[View in documentation](modeling_autoformer.py_docs.md)

### `ts_sum`

Occurrences: 3

Context: ...ize, 1, num_input_channels)`)         """         ts_sum = (data * observed_indicator).abs().sum(self.dim,...

[View in documentation](modeling_autoformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_autoformer.py_docs.md)

### `use_cache`

Occurrences: 38

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_autoformer.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          hidden_states = self.value_embedding(inp...

[View in documentation](modeling_autoformer.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `value_embedding`

Occurrences: 4

Context: ...th` config needs to be specified.")          self.value_embedding = AutoformerValueEmbedding(feature_size=config.fe...

[View in documentation](modeling_autoformer.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ... generated id, we can subsequently re-use all key/value_layer from cache                     curr_past_key_valu...

[View in documentation](modeling_autoformer.py_docs.md)

### `value_projection`

Occurrences: 2

Context: ...d_model):         super().__init__()         self.value_projection = nn.Linear(in_features=feature_size, out_feature...

[View in documentation](modeling_autoformer.py_docs.md)

### `value_states`

Occurrences: 20

Context: ...ey_values.layers[self.layer_idx].keys             value_states = curr_past_key_values.layers[self.layer_idx].val...

[View in documentation](modeling_autoformer.py_docs.md)

### `value_states_roll_delay`

Occurrences: 3

Context: ...gt_len, channel                 )                 value_states_roll_delay = torch.gather(tmp_values, dim=1, index=tmp_delay...

[View in documentation](modeling_autoformer.py_docs.md)

### `values_states`

Occurrences: 1

Context: ...not self.training:             # used for compute values_states.roll(delay) in inference             tmp_values =...

[View in documentation](modeling_autoformer.py_docs.md)

### `values_time_length`

Occurrences: 3

Context: ...ueries_time_length = query_states.size(1)         values_time_length = value_states.size(1)         if queries_time_le...

[View in documentation](modeling_autoformer.py_docs.md)

### `weighted_average`

Occurrences: 3

Context: ...ries_transformer.modeling_time_series_transformer.weighted_average def weighted_average(input_tensor: torch.Tensor, ...

[View in documentation](modeling_autoformer.py_docs.md)

### `weighted_tensor`

Occurrences: 3

Context: ...dim`.     """     if weights is not None:         weighted_tensor = torch.where(weights != 0, input_tensor * weight...

[View in documentation](modeling_autoformer.py_docs.md)

### `which`

Occurrences: 51

Context: ... Shift values of each time series' context window which is used to give the model inputs of the same     ...

[View in documentation](modeling_autoformer.py_docs.md)

### `x_hat`

Occurrences: 3

Context: ...onfig.d_model)      def forward(self, x):         x_hat = self.layernorm(x)         bias = torch.mean(x_h...

[View in documentation](modeling_autoformer.py_docs.md)

### `x_padded`

Occurrences: 2

Context: ... = x[:, -1:, :].repeat(1, num_of_pads, 1)         x_padded = torch.cat([front, x, end], dim=1)          # ca...

[View in documentation](modeling_autoformer.py_docs.md)

### `x_seasonal`

Occurrences: 3

Context: ...ed as:          x_trend = AvgPool(Padding(X)) and x_seasonal = X - x_trend     """      def __init__(self, con...

[View in documentation](modeling_autoformer.py_docs.md)

### `x_trend`

Occurrences: 5

Context: ...parts of the time series. Calculated as:          x_trend = AvgPool(Padding(X)) and x_seasonal = X - x_tren...

[View in documentation](modeling_autoformer.py_docs.md)

### `zeros_like`

Occurrences: 5

Context: ...(dim=self.dim)          return scaled_data, torch.zeros_like(scale), scale   # Copied from transformers.models...

[View in documentation](modeling_autoformer.py_docs.md)

