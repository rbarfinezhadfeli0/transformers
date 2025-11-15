# Keywords: modeling_patchtsmixer.py

**File**: `src/transformers/models/patchtsmixer/modeling_patchtsmixer.py`
**Keywords extracted**: 280

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...lashAttentionKwargs from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ti...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `BoolTensor`

Occurrences: 3

Context: ...alculation             observed_indicator (`torch.BoolTensor` of shape `(batch_size, sequence_length, num_inpu...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...rward` call.         """          loss = torch.nn.CrossEntropyLoss()          return_dict = return_dict if return_di...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `FeatureMixerBlock`

Occurrences: 2

Context: ...idden_state + residual         return out   class FeatureMixerBlock(nn.Module):     """This module mixes the hidden f...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...nit from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `FloatTensor`

Occurrences: 74

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, num_channels, num_patches...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 IBM and HuggingFace Inc. team. All Rights Reserved. # # Licensed unde...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `InjectScalerStatistics4D`

Occurrences: 3

Context: ...", "mean", True]:             self.inject_scale = InjectScalerStatistics4D(d_model=config.d_model, num_patches=config.num_pa...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...(config)         else:             self.norm = nn.LayerNorm(config.d_model, eps=config.norm_eps)      def for...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `ModelOutput`

Occurrences: 9

Context: ...rt PreTrainedModel from transformers.utils import ModelOutput  from ... import initialization as init from ...m...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ers = config.num_layers          self.mixers = nn.ModuleList([PatchTSMixerLayer(config=config) for _ in range(...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `NaNs`

Occurrences: 4

Context: ...        - 0 for values that are **missing** (i.e. NaNs that were replaced by zeros).         """        ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `NegativeBinomialOutput`

Occurrences: 3

Context: ...ls import Unpack from ...time_series_utils import NegativeBinomialOutput, NormalOutput, StudentTOutput from ...utils impor...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `NormalOutput`

Occurrences: 3

Context: ....time_series_utils import NegativeBinomialOutput, NormalOutput, StudentTOutput from ...utils import Transformers...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `Optional`

Occurrences: 60

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchMixerBlock`

Occurrences: 2

Context: ...   return attn_output, attn_weights, None   class PatchMixerBlock(nn.Module):     """This module mixes the patch di...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerAttention`

Occurrences: 2

Context: ...v2Vec2Attention with Wav2Vec2->PatchTSMixer class PatchTSMixerAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerBatchNorm`

Occurrences: 3

Context: ...tchTSTBatchNorm with PatchTST->PatchTSMixer class PatchTSMixerBatchNorm(nn.Module):     """     Compute batch normalizati...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerBlock`

Occurrences: 2

Context: ..._patches x d_model)         return hidden   class PatchTSMixerBlock(nn.Module):     """The main computing framework o...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerChannelFeatureMixerBlock`

Occurrences: 2

Context: ...lf.dropout2(inputs)         return inputs   class PatchTSMixerChannelFeatureMixerBlock(nn.Module):     """This module mixes the features...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerConfig`

Occurrences: 39

Context: ..., logging from .configuration_patchtsmixer import PatchTSMixerConfig   logger = logging.get_logger(__name__)   class P...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerEncoder`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class PatchTSMixerEncoder(PatchTSMixerPreTrainedModel):     """     Encoder...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerEncoderOutput`

Occurrences: 5

Context: ...cstring(     custom_intro="""     Base class for `PatchTSMixerEncoderOutput`, with potential hidden states.     """ ) class P...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerForPreTrainingOutput`

Occurrences: 4

Context: ...string(     custom_intro="""     Output type of [`PatchTSMixerForPreTrainingOutput`].     """ ) class PatchTSMixerForPreTrainingOutp...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerForPrediction`

Occurrences: 2

Context: ...        return input_tensor.mean(dim=dim)   class PatchTSMixerForPrediction(PatchTSMixerPreTrainedModel):     r"""     `Patch...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerForPredictionHead`

Occurrences: 2

Context: ... else:             return embedding, None   class PatchTSMixerForPredictionHead(nn.Module):     """Prediction Head for Forecastin...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerForPredictionOutput`

Occurrences: 4

Context: ...string(     custom_intro="""     Output type of [`PatchTSMixerForPredictionOutput`].     """ ) class PatchTSMixerForPredictionOutpu...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerForPretraining`

Occurrences: 2

Context: ...tchTSMixer` for mask pretraining.     """ ) class PatchTSMixerForPretraining(PatchTSMixerPreTrainedModel):     def __init__(se...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerForRegression`

Occurrences: 2

Context: ...ixer` for regression application.     """ ) class PatchTSMixerForRegression(PatchTSMixerPreTrainedModel):     def __init__(se...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerForRegressionOutput`

Occurrences: 4

Context: ...string(     custom_intro="""     Output type of [`PatchTSMixerForRegressionOutput`].     """ ) class PatchTSMixerForRegressionOutpu...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerForTimeSeriesClassification`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class PatchTSMixerForTimeSeriesClassification(PatchTSMixerPreTrainedModel):     r"""     `Patch...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerForTimeSeriesClassificationOutput`

Occurrences: 4

Context: ...string(     custom_intro="""     Output type of [`PatchTSMixerForTimeSeriesClassificationOutput`].     """ ) class PatchTSMixerForTimeSeriesClass...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerGatedAttention`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class PatchTSMixerGatedAttention(nn.Module):     """     Module that applies gated...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerLayer`

Occurrences: 2

Context: ...ut = hidden + residual         return out   class PatchTSMixerLayer(nn.Module):     """     The `PatchTSMixer` layer ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerLinearHead`

Occurrences: 3

Context: ...length x n_vars]          return forecast   class PatchTSMixerLinearHead(nn.Module):     """Linear head for Classification...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerMLP`

Occurrences: 4

Context: ... self.norm(inputs)          return inputs   class PatchTSMixerMLP(nn.Module):     def __init__(self, in_features, o...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerMasking`

Occurrences: 3

Context: ...PatchTSTMasking with PatchTST->PatchTSMixer class PatchTSMixerMasking(nn.Module):     """     Class to perform random o...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerMeanScaler`

Occurrences: 2

Context: ...chTSTMeanScaler with PatchTST->PatchTSMixer class PatchTSMixerMeanScaler(nn.Module):     """     Computes a scaling factor...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerModel`

Occurrences: 6

Context: ...odel for time-series forecasting.     """ ) class PatchTSMixerModel(PatchTSMixerPreTrainedModel):     def __init__(se...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerModelOutput`

Occurrences: 7

Context: ...ts, with potential hidden states.     """ ) class PatchTSMixerModelOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerNOPScaler`

Occurrences: 2

Context: ...tchTSTNOPScaler with PatchTST->PatchTSMixer class PatchTSMixerNOPScaler(nn.Module):     """     Assigns a scaling factor ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerNormLayer`

Occurrences: 5

Context: ....position_enc         return hidden_state   class PatchTSMixerNormLayer(nn.Module):     """Normalization block      Args:...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerPatchify`

Occurrences: 2

Context: ...atchTSTPatchify with PatchTST->PatchTSMixer class PatchTSMixerPatchify(nn.Module):     """     A class to patchify the t...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerPositionalEncoding`

Occurrences: 3

Context: ...ut)         return output.transpose(1, 2)   class PatchTSMixerPositionalEncoding(nn.Module):     """     Class for positional enco...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerPreTrainedModel`

Occurrences: 8

Context: ...   return hidden_features   @auto_docstring class PatchTSMixerPreTrainedModel(PreTrainedModel):     # Weight initialization    ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerPretrainHead`

Occurrences: 2

Context: ...                 init.zeros_(module.bias)   class PatchTSMixerPretrainHead(nn.Module):     """Pretraining head.      Args:  ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerStdScaler`

Occurrences: 2

Context: ...tchTSTStdScaler with PatchTST->PatchTSMixer class PatchTSMixerStdScaler(nn.Module):     """     Standardize features by c...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...nn as nn  from transformers.modeling_utils import PreTrainedModel from transformers.utils import ModelOutput  from ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch PatchTSMixer model."""  import math from collecti...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `SamplePatchTSMixerPredictionOutput`

Occurrences: 4

Context: ...from the chosen     distribution.     """ ) class SamplePatchTSMixerPredictionOutput(ModelOutput):     r"""     sequences (`torch.Floa...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `SamplePatchTSMixerRegressionOutput`

Occurrences: 4

Context: ...from the chosen     distribution.     """ ) class SamplePatchTSMixerRegressionOutput(ModelOutput):     r"""     sequences (`torch.Floa...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...NormalOutput, StudentTOutput from ...utils import TransformersKwargs, auto_docstring, logging from .configuration_patc...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...time_series_utils import NegativeBinomial...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ...uires_grad=False)         else:             raise ValueError(                 f"{config.positional_encoding_ty...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `__init__`

Occurrences: 52

Context: ...t_size (`int`): The output size.     """      def __init__(self, in_size: int, out_size: int):         super...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `_init_pe`

Occurrences: 2

Context: ...al_encoding:             self.position_enc = self._init_pe(config)         else:             self.position_e...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...eckpointing = False      @torch.no_grad()     def _init_weights(self, module):         """Initialize weights"""  ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `all_hidden_states`

Occurrences: 3

Context: ...is set to             `True`.         """         all_hidden_states = []          embedding = hidden_state          f...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...s).view(*kv_input_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `attn_layer`

Occurrences: 2

Context: ...ze: int):         super().__init__()         self.attn_layer = nn.Linear(in_size, out_size)         self.attn_...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `attn_softmax`

Occurrences: 2

Context: ...layer = nn.Linear(in_size, out_size)         self.attn_softmax = nn.Softmax(dim=-1)      def forward(self, input...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `attn_weight`

Occurrences: 2

Context: ...x(dim=-1)      def forward(self, inputs):         attn_weight = self.attn_softmax(self.attn_layer(inputs))     ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `auto_docstring`

Occurrences: 19

Context: ...tTOutput from ...utils import TransformersKwargs, auto_docstring, logging from .configuration_patchtsmixer import ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `avg_pool`

Occurrences: 1

Context: ...-1).values         elif self.head_aggregation == "avg_pool":             # batch_size x n_vars x d_model or ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `base_forecast_block`

Occurrences: 3

Context: ... if distribution_output is None:             self.base_forecast_block = nn.Linear((config.num_patches * config.d_model)...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...initialization     config: PatchTSMixerConfig     base_model_prefix = "model"     main_input_name = "past_values"    ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `base_pt_block`

Occurrences: 2

Context: ...er = nn.Dropout(config.head_dropout)         self.base_pt_block = nn.Linear(config.d_model, config.patch_length) ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `batch_observations`

Occurrences: 2

Context: ...        batch_sum = ts_sum.sum(dim=0)             batch_observations = torch.clamp(num_observed.sum(0), min=1)        ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `batch_size`

Occurrences: 165

Context: ...rs:             inputs (`torch.Tensor` of shape `(batch_size, sequence_length, d_model)`):                 inp...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `batch_sum`

Occurrences: 2

Context: ...       if self.default_scale is None:             batch_sum = ts_sum.sum(dim=0)             batch_observation...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `channel_consistent_masking`

Occurrences: 7

Context: ...asked_channel_indices: Optional[list] = None,     channel_consistent_masking: bool = False,     mask_value: int = 0, ):     ""...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `channel_feature_mixer`

Occurrences: 2

Context: ...if config.mode == "mix_channel":             self.channel_feature_mixer = PatchTSMixerChannelFeatureMixerBlock(config=con...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `clamp_min`

Occurrences: 1

Context: ...m=self.keepdim)         denominator = denominator.clamp_min(1.0)         loc = (data * observed_indicator).su...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ..."PyTorch PatchTSMixer model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `common_channel`

Occurrences: 5

Context: ...or `(batch_size, n_vars, num_patch, d_model)` in `common_channel`/`mix_channel` mode.): Input hidden              ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `concat_stats`

Occurrences: 6

Context: ...batch_size x n_channels x num_patch x 1]          concat_stats = torch.cat([mean, stdev], dim=-1)  # [batch_size...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `configuration_patchtsmixer`

Occurrences: 1

Context: ...TransformersKwargs, auto_docstring, logging from .configuration_patchtsmixer import PatchTSMixerConfig   logger = logging.get_...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `context_length`

Occurrences: 3

Context: ...__init__()          self.sequence_length = config.context_length         self.patch_length = config.patch_length  ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...es).view(*q_input_shape).transpose(1, 2)          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `custom_intro`

Occurrences: 11

Context: ...ata, loc, scale   @dataclass @auto_docstring(     custom_intro="""     Base class for `PatchTSMixerEncoderOutput...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `d_model`

Occurrences: 84

Context: ...()         self.batchnorm = nn.BatchNorm1d(config.d_model, eps=config.norm_eps)      def forward(self, inpu...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `dataclass`

Occurrences: 9

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `default_scale`

Occurrences: 9

Context: ...(config, "minimum_scale") else 1e-10         self.default_scale = config.default_scale if hasattr(config, "defaul...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `distribution_output`

Occurrences: 32

Context: ...   def __init__(self, config: PatchTSMixerConfig, distribution_output=None):         super().__init__()          self.p...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `distribution_output_map`

Occurrences: 4

Context: ...       dim = config.prediction_length             distribution_output_map = {                 "student_t": StudentTOutput, ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `div_term`

Occurrences: 3

Context: ...e(0, config.num_patches).unsqueeze(1)             div_term = torch.exp(torch.arange(0, config.d_model, 2) * ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `dropout_layer`

Occurrences: 4

Context: ...f.prediction_channel_indices.sort()          self.dropout_layer = nn.Dropout(config.head_dropout)         if dist...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `embed_dim`

Occurrences: 17

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `enc_input`

Occurrences: 4

Context: ...nput_channels x num_patch x patch_length          enc_input = patched_x         if self.masking is not None: ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `encoder_output`

Occurrences: 8

Context: ...h_size x num_input_channels x num_patch]          encoder_output = self.encoder(             enc_input,           ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `expansion_factor`

Occurrences: 1

Context: ...nit__()         num_hidden = in_features * config.expansion_factor         self.fc1 = nn.Linear(in_features, num_hid...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `feature_mixer`

Occurrences: 2

Context: ...xer = PatchMixerBlock(config=config)         self.feature_mixer = FeatureMixerBlock(config=config)          self....

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `forecast_mask_ratios`

Occurrences: 3

Context: ...st_mask_patches = [num_forecast_mask_patches]     forecast_mask_ratios = [1 for _ in num_forecast_mask_patches]      bat...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `forecast_masking`

Occurrences: 3

Context: ...om transformers.models.patchtst.modeling_patchtst.forecast_masking def forecast_masking(     inputs: torch.Tensor,  ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `forward`

Occurrences: 30

Context: ...  self.attn_softmax = nn.Softmax(dim=-1)      def forward(self, inputs):         attn_weight = self.attn_so...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `from`

Occurrences: 38

Context: ...e. """PyTorch PatchTSMixer model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `future_values`

Occurrences: 12

Context: ...rved_mask: Optional[torch.Tensor] = None,         future_values: Optional[torch.Tensor] = None,         output_hi...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `gated_attn`

Occurrences: 12

Context: ...norm = PatchTSMixerNormLayer(config)         self.gated_attn = config.gated_attn         self.mlp = PatchTSMix...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `gating_block`

Occurrences: 6

Context: ...)          if config.gated_attn:             self.gating_block = PatchTSMixerGatedAttention(                 in_...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `generate`

Occurrences: 2

Context: ...le=scale,         )      @torch.no_grad()     def generate(         self,         past_values: torch.Tensor,...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ixer import PatchTSMixerConfig   logger = logging.get_logger(__name__)   class PatchTSMixerGatedAttention(nn.M...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `get_parameter_projection`

Occurrences: 2

Context: ...   self.base_forecast_block = distribution_output.get_parameter_projection(                 config.num_patches * config.d_mo...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `head_aggregation`

Occurrences: 7

Context: ...t=None):         super().__init__()          self.head_aggregation = config.head_aggregation         self.output_ran...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `head_dropout`

Occurrences: 3

Context: ...)          self.dropout_layer = nn.Dropout(config.head_dropout)         if distribution_output is None:         ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `hidden_features`

Occurrences: 31

Context: ...= nn.Flatten(start_dim=-2)      def forward(self, hidden_features):         """          Args:             hidden_f...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `hidden_state`

Occurrences: 24

Context: ...rward(self, patch_input: torch.Tensor):         # hidden_state: [bs x num_channels x num_patches x d_model]     ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `hidden_state_reshaped`

Occurrences: 2

Context: ...patches, d_model = hidden_state.shape             hidden_state_reshaped = hidden_state.reshape(batch_size * n_vars, num_p...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `hidden_states`

Occurrences: 35

Context: ...ias=bias)      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `ids_restore`

Occurrences: 3

Context: ...-1)  # ascend: small is keep, large is remove     ids_restore = torch.argsort(ids_shuffle, dim=-1)  # ids_resto...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `ids_shuffle`

Occurrences: 2

Context: ...n_keep] = 0      # sort noise for each sample     ids_shuffle = torch.argsort(noise, dim=-1)  # ascend: small i...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `in_features`

Occurrences: 6

Context: ...atchTSMixerMLP(nn.Module):     def __init__(self, in_features, out_features, config):         super().__init__(...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `in_size`

Occurrences: 6

Context: ...gated attention to input data.      Args:         in_size (`int`): The input size.         out_size (`int`)...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `init_std`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.init_std)             if module.bias is not None:         ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...formers.utils import ModelOutput  from ... import initialization as init from ...modeling_flash_attention_utils im...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `inject_scale`

Occurrences: 8

Context: ...caling in ["std", "mean", True]:             self.inject_scale = InjectScalerStatistics4D(d_model=config.d_model...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `input`

Occurrences: 30

Context: ...   """     Module that applies gated attention to input data.      Args:         in_size (`int`): The inp...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...= "model"     main_input_name = "past_values"     input_modalities = "time"     supports_gradient_checkpointing = Fa...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `input_tensor`

Occurrences: 7

Context: ...transformer.weighted_average def weighted_average(input_tensor: torch.Tensor, weights: Optional[torch.Tensor] = ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `inputs_mask`

Occurrences: 6

Context: ...ing.      Returns:         `tuple(torch.Tensor)`: inputs_mask, masked input, same shape as input Tensor and mas...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `inputs_reshaped`

Occurrences: 6

Context: ...wer():             # reshape the data             inputs_reshaped = torch.reshape(                 inputs,         ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `inverse_trans_compression`

Occurrences: 2

Context: ...ar(d_model + 2, expansion * d_model)         self.inverse_trans_compression = nn.Linear(expansion * d_model, d_model)        ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `inverse_trans_expansion`

Occurrences: 2

Context: ...nt = 2):         super().__init__()          self.inverse_trans_expansion = nn.Linear(d_model + 2, expansion * d_model)    ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[PatchTSMi...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          # determi...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.is_causal = is_causal          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `key_states`

Occurrences: 2

Context: ... if is_cross_attention else hidden_states         key_states = self.k_proj(current_states).view(*kv_input_shap...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `key_value_states`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         attention...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...shape = (bsz, tgt_len, -1, self.head_dim)         kv_input_shape = (bsz, src_len, -1, self.head_dim)          # ge...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `last_hidden_state`

Occurrences: 40

Context: ...chTSMixerEncoderOutput(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `len_keep`

Occurrences: 2

Context: ...es = inputs.shape     device = inputs.device      len_keep = int(sequence_length * (1 - mask_ratio))      if...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `log_prob`

Occurrences: 1

Context: ...with respect to target.     """     return -input.log_prob(target)   # Copied from transformers.models.time_...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `loss_val`

Occurrences: 29

Context: ...gth]          if return_loss is True:             loss_val = loss(x_hat, model_output.patch_input)         e...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...TSMixerConfig     base_model_prefix = "model"     main_input_name = "past_values"     input_modalities = "time"    ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `map_scale_compression`

Occurrences: 2

Context: ...ansion = nn.Linear(2, 2 * expansion)         self.map_scale_compression = nn.Linear(2 * expansion, 2)         self.num_pa...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `map_scale_expansion`

Occurrences: 2

Context: ...Linear(expansion * d_model, d_model)         self.map_scale_expansion = nn.Linear(2, 2 * expansion)         self.map_sc...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `mask_input`

Occurrences: 4

Context: ...   def __init__(self, config: PatchTSMixerConfig, mask_input: bool = False):         r"""         mask_input (...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `mask_ratio`

Occurrences: 7

Context: ...def random_masking(     inputs: torch.Tensor,     mask_ratio: float,     unmasked_channel_indices: Optional[li...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `mask_type`

Occurrences: 5

Context: ... = config.channel_consistent_masking         self.mask_type = config.mask_type         self.num_forecast_mask...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `mask_value`

Occurrences: 13

Context: ...    channel_consistent_masking: bool = False,     mask_value: int = 0, ):     """random_masking: Mask the inpu...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...nnel_indices, :, :] = 0      inputs_mask = inputs.masked_fill(mask.bool(), mask_value)     return inputs_mask, ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `masked_input`

Occurrences: 4

Context: ...         Patch input          Return:             masked_input (`torch.Tensor` of shape `(batch_size, num_channe...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `masked_loss`

Occurrences: 5

Context: ...chTSMixerPretrainHead(config=config)         self.masked_loss = config.masked_loss         self.use_return_dict...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `math`

Occurrences: 2

Context: ...icense. """PyTorch PatchTSMixer model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `max_pool`

Occurrences: 1

Context: ...s[..., -1]         elif self.head_aggregation == "max_pool":             # batch_size x n_vars x d_model or ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `minimum_scale`

Occurrences: 9

Context: ...hasattr(config, "keepdim") else True         self.minimum_scale = config.minimum_scale if hasattr(config, "minimu...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `mix_channel`

Occurrences: 6

Context: ...lf.mode = config.mode          if config.mode == "mix_channel":             self.channel_feature_mixer = PatchT...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `mlp_mixer_encoder`

Occurrences: 2

Context: ...      self.positional_encoder = None         self.mlp_mixer_encoder = PatchTSMixerBlock(config=config)          # Ini...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `model_output`

Occurrences: 61

Context: ...ze x context_length x num_input_channels]         model_output = self.model(             past_values,           ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...turn out   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...t  from ... import initialization as init from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_util...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `modeling_patchtst`

Occurrences: 8

Context: ...puts   # Copied from transformers.models.patchtst.modeling_patchtst.PatchTSTBatchNorm with PatchTST->PatchTSMixer cla...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `modeling_time_series_transformer`

Occurrences: 2

Context: ... from transformers.models.time_series_transformer.modeling_time_series_transformer.nll def nll(input: torch.distributions.Distributi...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `modeling_utils`

Occurrences: 2

Context: ...rt torch import torch.nn as nn  from transformers.modeling_utils import PreTrainedModel from transformers.utils im...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `mul_factor`

Occurrences: 4

Context: ...  if config.head_aggregation is None:             mul_factor = config.num_patches         else:             mu...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `n_channels`

Occurrences: 9

Context: ...    mean = loc.transpose(-1, -2)  # [batch_size x n_channels x 1 ]         mean = mean.unsqueeze(-2)  # [batch...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `n_labels`

Occurrences: 2

Context: ...output.last_hidden_state)  # tensor [batch_size x n_labels]          if target_values is not None and return...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `n_vars`

Occurrences: 19

Context: ...       if self.self_attn:             batch_size, n_vars, num_patches, d_model = hidden_state.shape       ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `negative_binomial`

Occurrences: 4

Context: ...         "normal": NormalOutput,                 "negative_binomial": NegativeBinomialOutput,             }          ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `new_sequence_length`

Occurrences: 3

Context: ...lf.patch_length) // self.patch_stride + 1         new_sequence_length = self.patch_length + self.patch_stride * (self.n...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...pports_gradient_checkpointing = False      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `norm_attn`

Occurrences: 2

Context: ...    config=config,             )             self.norm_attn = PatchTSMixerNormLayer(config)      def forward(...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `norm_eps`

Occurrences: 2

Context: ...hnorm = nn.BatchNorm1d(config.d_model, eps=config.norm_eps)      def forward(self, inputs: torch.Tensor):   ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `norm_mlp`

Occurrences: 4

Context: ...Config):         super().__init__()          self.norm_mlp = config.norm_mlp          if "batch" in config.n...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `num_channels`

Occurrences: 40

Context: ...put: torch.Tensor):         # hidden_state: [bs x num_channels x num_patches x d_model]         hidden_state = p...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `num_features`

Occurrences: 5

Context: ...hape `(batch_size, num_channels, sequence_length, num_features)`):             The input tensor to mask.        ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `num_forecast_mask_patches`

Occurrences: 14

Context: ...f forecast_masking(     inputs: torch.Tensor,     num_forecast_mask_patches: Union[list, int],     unmasked_channel_indices: ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `num_hidden`

Occurrences: 3

Context: ...ures, config):         super().__init__()         num_hidden = in_features * config.expansion_factor         s...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `num_input_channels`

Occurrences: 67

Context: ...= PatchTSMixerMLP(             in_features=config.num_input_channels,             out_features=config.num_input_channe...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...tputs (`torch.FloatTensor` of shape `(batch_size, num_labels)`):         Prediction output from the classifica...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `num_layers`

Occurrences: 3

Context: ...MixerConfig):         super().__init__()          num_layers = config.num_layers          self.mixers = nn.Mod...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `num_observed`

Occurrences: 4

Context: ...icator).abs().sum(self.dim, keepdim=True)         num_observed = observed_indicator.sum(self.dim, keepdim=True) ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `num_parallel_samples`

Occurrences: 11

Context: ... = config.prediction_channel_indices         self.num_parallel_samples = config.num_parallel_samples          if config....

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `num_patch`

Occurrences: 45

Context: ...n_features (`torch.Tensor` of shape `(batch_size, num_patch, d_model)` in `flatten` mode                 or `...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `num_patches`

Occurrences: 57

Context: ...uper().__init__()         # positional encoding: [num_patches x d_model]         if config.use_positional_encod...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `num_samples`

Occurrences: 4

Context: ...ences (`torch.FloatTensor` of shape `(batch_size, num_samples, prediction_length, number_channels)`):         S...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `num_targets`

Occurrences: 18

Context: ...put_channels * mul_factor,                 config.num_targets,             )         else:             self.pro...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `number_channels`

Occurrences: 2

Context: ...ape `(batch_size, num_samples, prediction_length, number_channels)`):         Sampled values from the chosen distri...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `observed_indicator`

Occurrences: 10

Context: ...   def forward(         self, data: torch.Tensor, observed_indicator: torch.Tensor     ) -> tuple[torch.Tensor, torch....

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `observed_mask`

Occurrences: 17

Context: ... self,         past_values: torch.Tensor,         observed_mask: Optional[torch.Tensor] = None,         output_hi...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `ones_like`

Occurrences: 3

Context: ...       default_scale = self.default_scale * torch.ones_like(scale)          # apply default scale where there...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `out_features`

Occurrences: 5

Context: ...P(nn.Module):     def __init__(self, in_features, out_features, config):         super().__init__()         num_...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `out_size`

Occurrences: 6

Context: ...         in_size (`int`): The input size.         out_size (`int`): The output size.     """      def __init...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `output_attentions`

Occurrences: 4

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,         # TODO: we need ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `output_class`

Occurrences: 6

Context: ...NegativeBinomialOutput,             }             output_class = distribution_output_map.get(config.distribution...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `output_hidden_states`

Occurrences: 25

Context: ...um_layers)])      def forward(self, hidden_state, output_hidden_states: bool = False):         """         Args:        ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `output_range`

Occurrences: 6

Context: ...ggregation = config.head_aggregation         self.output_range = config.output_range          if config.head_agg...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `past_values`

Occurrences: 41

Context: ...ase_model_prefix = "model"     main_input_name = "past_values"     input_modalities = "time"     supports_gradi...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `patch_input`

Occurrences: 10

Context: ...       return position_enc      def forward(self, patch_input: torch.Tensor):         # hidden_state: [bs x num...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `patch_len`

Occurrences: 3

Context: ...otal_length - batch_size)      batch1 = 0     for patch_len, _, temp_len in t_list:         batch2 = batch1 +...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `patch_length`

Occurrences: 32

Context: ....base_pt_block = nn.Linear(config.d_model, config.patch_length)      def forward(self, hidden_features):        ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `patch_mixer`

Occurrences: 2

Context: ...Config):         super().__init__()          self.patch_mixer = PatchMixerBlock(config=config)         self.fea...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `patch_stride`

Occurrences: 5

Context: ...f.patch_length = config.patch_length         self.patch_stride = config.patch_stride          if self.sequence_l...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `patched_x`

Occurrences: 5

Context: ... self.scaler(past_values, observed_mask)          patched_x = self.patching(scaled_past_values)  # [batch_siz...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `position_enc`

Occurrences: 17

Context: ... config.use_positional_encoding:             self.position_enc = self._init_pe(config)         else:            ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `positional_encoder`

Occurrences: 4

Context: ... config.use_positional_encoding:             self.positional_encoder = PatchTSMixerPositionalEncoding(config=config)  ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `positional_encoding_type`

Occurrences: 4

Context: ...:         # Positional encoding         if config.positional_encoding_type == "random":             position_enc = nn.Parame...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `post_init`

Occurrences: 12

Context: ...ghts and apply final processing         if config.post_init:             self.post_init()      @auto_docstrin...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `prediction_channel_indices`

Occurrences: 22

Context: ...t=None):         super().__init__()          self.prediction_channel_indices = config.prediction_channel_indices          if s...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `prediction_length`

Occurrences: 14

Context: ...ear((config.num_patches * config.d_model), config.prediction_length)         else:             self.base_forecast_blo...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `prediction_outputs`

Occurrences: 10

Context: ...oatTensor` of shape `()`):         Total loss     prediction_outputs (`torch.FloatTensor` of shape `(batch_size, num_i...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...time_series_utils import Ne...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...pe[1] if is_cross_attention else tgt_len          q_input_shape = (bsz, tgt_len, -1, self.head_dim)         kv_in...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `query_states`

Occurrences: 2

Context: ... self.head_dim)          # get query proj         query_states = self.q_proj(hidden_states).view(*q_input_shape)...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `random_mask_ratio`

Occurrences: 3

Context: ...rConfig):         super().__init__()         self.random_mask_ratio = config.random_mask_ratio         self.channel_c...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `random_masking`

Occurrences: 4

Context: ...om transformers.models.patchtst.modeling_patchtst.random_masking def random_masking(     inputs: torch.Tensor,    ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `regression_outputs`

Occurrences: 4

Context: ...atTensor` of shape `()`):         Total loss.     regression_outputs (`torch.FloatTensor` of shape `(batch_size, num_t...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `requires_grad`

Occurrences: 4

Context: ...(torch.randn(config.num_patches, config.d_model), requires_grad=True)         elif config.positional_encoding_typ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `return_dict`

Occurrences: 40

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Pat...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `return_loss`

Occurrences: 15

Context: ...ut_hidden_states: Optional[bool] = False,         return_loss: bool = True,         return_dict: Optional[bool]...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `scaled_data`

Occurrences: 2

Context: ...orch.clamp(scale, min=self.minimum_scale)         scaled_data = data / scale          if not self.keepdim:     ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `scaled_past_values`

Occurrences: 2

Context: ...erved_mask = torch.ones_like(past_values)         scaled_past_values, loc, scale = self.scaler(past_values, observed_m...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `scaling_dim`

Occurrences: 6

Context: ...     super().__init__()         self.dim = config.scaling_dim if hasattr(config, "scaling_dim") else 1         ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...orm = PatchTSMixerNormLayer(config)          self.self_attn = config.self_attn         self.gated_attn = conf...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `self_attn_heads`

Occurrences: 1

Context: ...=config.d_model,                 num_heads=config.self_attn_heads,                 dropout=config.dropout,         ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `self_attn_layer`

Occurrences: 2

Context: ...s)          if config.self_attn:             self.self_attn_layer = PatchTSMixerAttention(                 embed_di...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...alues (`torch.FloatTensor` of shape `(batch_size, seq_length, num_input_channels)`):             Context value...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `sequence_length`

Occurrences: 37

Context: ...    inputs (`torch.Tensor` of shape `(batch_size, sequence_length, d_model)`):                 input for Batch norm...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `sequence_start`

Occurrences: 2

Context: ...atch_stride * (self.num_patches - 1)         self.sequence_start = self.sequence_length - new_sequence_length     ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `start_dim`

Occurrences: 3

Context: ...             )          self.flatten = nn.Flatten(start_dim=-2)      def forward(self, hidden_features):     ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `student_t`

Occurrences: 2

Context: ...     distribution_output_map = {                 "student_t": StudentTOutput,                 "normal": Norma...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `sum_weights`

Occurrences: 2

Context: ... weights, torch.zeros_like(input_tensor))         sum_weights = torch.clamp(weights.sum(dim=dim) if dim else we...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...= "past_values"     input_modalities = "time"     supports_gradient_checkpointing = False      @torch.no_grad()     def _init_weigh...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `t_list`

Occurrences: 9

Context: ...nels, sequence_length, device=inputs.device)      t_list = []     total_length = 0     total_ratio = sum(f...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `target_len`

Occurrences: 6

Context: ...alues (`torch.FloatTensor` of shape `(batch_size, target_len, num_input_channels)` for forecasting,:          ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `target_values`

Occurrences: 14

Context: ... self,         past_values: torch.Tensor,         target_values: Optional[torch.Tensor] = None,         output_hi...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `temp_len`

Occurrences: 5

Context: ...d less than total patches."             )         temp_len = int(batch_size * ratio / total_ratio)         t...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `tgt_len`

Occurrences: 4

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `time_series_transformer`

Occurrences: 2

Context: ...ensor] = None   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.nll def nll(inpu...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `time_series_utils`

Occurrences: 1

Context: ...NS from ...processing_utils import Unpack from ...time_series_utils import NegativeBinomialOutput, NormalOutput, Stud...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `torch`

Occurrences: 229

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn  from transformers.modeling...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from transformers.modeling_utils import Pr...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `total_length`

Occurrences: 6

Context: ...ength, device=inputs.device)      t_list = []     total_length = 0     total_ratio = sum(forecast_mask_ratios)  ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `total_ratio`

Occurrences: 2

Context: ...device)      t_list = []     total_length = 0     total_ratio = sum(forecast_mask_ratios)      for patch_length...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `transformers.modeling_utils`

Occurrences: 1

Context: ..., Union  import torch import torch.nn as nn  from transformers.modeling_utils import PreTrainedModel from transformers.utils im...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...uts + residual         return out   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `transformers.models.patchtst.modeling_patchtst.PatchTSTBatchNorm`

Occurrences: 1

Context: ...attn_weight         return inputs   # Copied from transformers.models.patchtst.modeling_patchtst.PatchTSTBatchNorm with PatchTST->PatchTSMixer class PatchTSMixerBat...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `transformers.models.patchtst.modeling_patchtst.PatchTSTMasking`

Occurrences: 1

Context: ...ontiguous()         return output   # Copied from transformers.models.patchtst.modeling_patchtst.PatchTSTMasking with PatchTST->PatchTSMixer class PatchTSMixerMas...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `transformers.models.patchtst.modeling_patchtst.PatchTSTMeanScaler`

Occurrences: 1

Context: ... (data - loc) / scale, loc, scale   # Copied from transformers.models.patchtst.modeling_patchtst.PatchTSTMeanScaler with PatchTST->PatchTSMixer class PatchTSMixerMea...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `transformers.models.patchtst.modeling_patchtst.PatchTSTNOPScaler`

Occurrences: 1

Context: ...a, torch.zeros_like(scale), scale   # Copied from transformers.models.patchtst.modeling_patchtst.PatchTSTNOPScaler with PatchTST->PatchTSMixer class PatchTSMixerNOP...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `transformers.models.patchtst.modeling_patchtst.PatchTSTPatchify`

Occurrences: 1

Context: ... return inputs_mask, mask[..., 0]   # Copied from transformers.models.patchtst.modeling_patchtst.PatchTSTPatchify with PatchTST->PatchTSMixer class PatchTSMixerPat...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `transformers.models.patchtst.modeling_patchtst.PatchTSTStdScaler`

Occurrences: 1

Context: ...        return masked_input, mask   # Copied from transformers.models.patchtst.modeling_patchtst.PatchTSTStdScaler with PatchTST->PatchTSMixer class PatchTSMixerStd...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `transformers.models.patchtst.modeling_patchtst.forecast_masking`

Occurrences: 1

Context: ... return inputs_mask, mask[..., 0]   # Copied from transformers.models.patchtst.modeling_patchtst.forecast_masking def forecast_masking(     inputs: torch.Tensor,  ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `transformers.models.patchtst.modeling_patchtst.random_masking`

Occurrences: 1

Context: ...h_length]         return forecast   # Copied from transformers.models.patchtst.modeling_patchtst.random_masking def random_masking(     inputs: torch.Tensor,    ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.nll`

Occurrences: 1

Context: ...ptional[torch.FloatTensor] = None   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.nll def nll(input: torch.distributions.Distribution, ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.weighted_average`

Occurrences: 1

Context: ...   return -input.log_prob(target)   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.weighted_average def weighted_average(input_tensor: torch.Tensor, ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2Attention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2Attention with Wav2Vec2->PatchTSMixer class PatchTSMixerAtt...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ormers.modeling_utils import PreTrainedModel from transformers.utils import ModelOutput  from ... import initializatio...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `ts_sum`

Occurrences: 3

Context: ...ize, 1, num_input_channels)`)         """         ts_sum = (data * observed_indicator).abs().sum(self.dim,...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `unmasked_channel_indices`

Occurrences: 17

Context: ... inputs: torch.Tensor,     mask_ratio: float,     unmasked_channel_indices: Optional[list] = None,     channel_consistent_ma...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `use_last`

Occurrences: 1

Context: ...pose(-1, -2)         if self.head_aggregation == "use_last":             # batch_size x d_model (flatten) or...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `use_positional_encoding`

Occurrences: 2

Context: ...coding: [num_patches x d_model]         if config.use_positional_encoding:             self.position_enc = self._init_pe(co...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `use_return_dict`

Occurrences: 18

Context: ...):         super().__init__(config)          self.use_return_dict = config.use_return_dict          self.patcher = ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...es).view(*kv_input_shape).transpose(1, 2)         value_states = self.v_proj(current_states).view(*kv_input_shap...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `weighted_average`

Occurrences: 5

Context: ...ries_transformer.modeling_time_series_transformer.weighted_average def weighted_average(input_tensor: torch.Tensor, ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `weighted_tensor`

Occurrences: 3

Context: ...dim`.     """     if weights is not None:         weighted_tensor = torch.where(weights != 0, input_tensor * weight...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `x_attn`

Occurrences: 4

Context: ...size * n_vars, num_patches, d_model)              x_attn, _, _ = self.self_attn_layer(hidden_state_reshape...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `x_hat`

Occurrences: 4

Context: ...= PatchTSMixerModelOutput(*model_output)          x_hat = self.head(model_output.last_hidden_state)  # te...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `x_mask`

Occurrences: 1

Context: ...SMixerConfig`): model config     Returns:         x_mask (`torch.Tensor` of shape `(batch_size, num_channe...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `y_hat`

Occurrences: 23

Context: ...x prediction_length x num_input_channels]         y_hat = self.head(model_output.last_hidden_state)      ...

[View in documentation](modeling_patchtsmixer.py_docs.md)

### `zeros_like`

Occurrences: 3

Context: ...(dim=self.dim)          return scaled_data, torch.zeros_like(scale), scale   # Copied from transformers.models...

[View in documentation](modeling_patchtsmixer.py_docs.md)

