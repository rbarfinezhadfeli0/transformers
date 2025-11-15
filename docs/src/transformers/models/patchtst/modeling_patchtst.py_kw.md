# Keywords: modeling_patchtst.py

**File**: `src/transformers/models/patchtst/modeling_patchtst.py`
**Keywords extracted**: 263

---

## Keyword Index

### `ACT2CLS`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2CLS from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_patchtst.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ort BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_patchtst.py_docs.md)

### `BERT`

Occurrences: 1

Context: ...l connection and Norm - Standard Transformer from BERT             attn_output, attn_weights, _ = self.s...

[View in documentation](modeling_patchtst.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...shAttentionKwargs from ...modeling_outputs import BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_patchtst.py_docs.md)

### `BoolTensor`

Occurrences: 11

Context: ...alculation             observed_indicator (`torch.BoolTensor` of shape `(batch_size, sequence_length, num_inpu...

[View in documentation](modeling_patchtst.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_patchtst.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ... target_values is not None:             loss = nn.CrossEntropyLoss()             loss_val = loss(y_hat, target_value...

[View in documentation](modeling_patchtst.py_docs.md)

### `DistributionOutput`

Occurrences: 1

Context: ...the input sequence.         distribution_output (`DistributionOutput`, *optional*):             The distribution outpu...

[View in documentation](modeling_patchtst.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...CLS from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modeling_patchtst.py_docs.md)

### `FloatTensor`

Occurrences: 51

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, num_channels, num_patches...

[View in documentation](modeling_patchtst.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ..."layernorm":             self.norm_sublayer1 = nn.LayerNorm(config.d_model, eps=config.norm_eps)         else...

[View in documentation](modeling_patchtst.py_docs.md)

### `ModelOutput`

Occurrences: 11

Context: ...NormalOutput, StudentTOutput from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from...

[View in documentation](modeling_patchtst.py_docs.md)

### `ModuleList`

Occurrences: 5

Context: ...      else:             self.input_embedding = nn.ModuleList()             for _ in range(config.num_input_cha...

[View in documentation](modeling_patchtst.py_docs.md)

### `NaNs`

Occurrences: 7

Context: ...        - 0 for values that are **missing** (i.e. NaNs that were replaced by zeros).             future_...

[View in documentation](modeling_patchtst.py_docs.md)

### `NegativeBinomialOutput`

Occurrences: 3

Context: ...ls import Unpack from ...time_series_utils import NegativeBinomialOutput, NormalOutput, StudentTOutput from ...utils impor...

[View in documentation](modeling_patchtst.py_docs.md)

### `NormalOutput`

Occurrences: 3

Context: ....time_series_utils import NegativeBinomialOutput, NormalOutput, StudentTOutput from ...utils import ModelOutput,...

[View in documentation](modeling_patchtst.py_docs.md)

### `Optional`

Occurrences: 68

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTAttention`

Occurrences: 2

Context: ...2.Wav2Vec2Attention with Wav2Vec2->PatchTST class PatchTSTAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTBatchNorm`

Occurrences: 5

Context: ...   return attn_output, attn_weights, None   class PatchTSTBatchNorm(nn.Module):     """     Compute batch normalizati...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTClassificationHead`

Occurrences: 2

Context: ...entions=model_output.attentions         )   class PatchTSTClassificationHead(nn.Module):     def __init__(self, config: PatchT...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTConfig`

Occurrences: 32

Context: ...ring, logging from .configuration_patchtst import PatchTSTConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTEmbedding`

Occurrences: 2

Context: ...    module.gradient_checkpointing = value   class PatchTSTEmbedding(nn.Module):     def __init__(self, config: PatchT...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTEncoder`

Occurrences: 3

Context: ...ule, value=False):         if isinstance(module, (PatchTSTEncoder)):             module.gradient_checkpointing = va...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTEncoderLayer`

Occurrences: 2

Context: ....bool()         return masked_input, mask   class PatchTSTEncoderLayer(nn.Module):     """     PatchTST encoder layer   ...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTForClassification`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`PatchTSTForClassification`].     """ ) class PatchTSTForClassificationOutpu...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTForClassificationOutput`

Occurrences: 3

Context: ...of [`PatchTSTForClassification`].     """ ) class PatchTSTForClassificationOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTForPrediction`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`PatchTSTForPrediction`].     """ ) class PatchTSTForPredictionOutput(Mo...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTForPredictionOutput`

Occurrences: 4

Context: ...ype of [`PatchTSTForPrediction`].     """ ) class PatchTSTForPredictionOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTForPretraining`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`PatchTSTForPretraining`].     """ ) class PatchTSTForPretrainingOutput(M...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTForPretrainingOutput`

Occurrences: 4

Context: ...pe of [`PatchTSTForPretraining`].     """ ) class PatchTSTForPretrainingOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTForRegression`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`PatchTSTForRegression`].     """ ) class PatchTSTForRegressionOutput(Mo...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTForRegressionOutput`

Occurrences: 3

Context: ...ype of [`PatchTSTForRegression`].     """ ) class PatchTSTForRegressionOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTMaskPretrainHead`

Occurrences: 2

Context: ...    patch_input=patched_values,         )   class PatchTSTMaskPretrainHead(nn.Module):     """     Pretraining head for mask...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTMasking`

Occurrences: 2

Context: ...2, -3).contiguous()         return output   class PatchTSTMasking(nn.Module):     """     Class to perform random o...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTMeanScaler`

Occurrences: 2

Context: ...sTransformer->PatchTST,TimeSeries->PatchTST class PatchTSTMeanScaler(nn.Module):     """     Computes a scaling factor...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTModel`

Occurrences: 8

Context: ...  return data, loc, scale   @auto_docstring class PatchTSTModel(PatchTSTPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTModelOutput`

Occurrences: 4

Context: ...ts, with potential hidden states.     """ ) class PatchTSTModelOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTNOPScaler`

Occurrences: 2

Context: ...sTransformer->PatchTST,TimeSeries->PatchTST class PatchTSTNOPScaler(nn.Module):     """     Assigns a scaling factor ...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTPatchify`

Occurrences: 3

Context: ...lue)     return inputs_mask, mask[..., 0]   class PatchTSTPatchify(nn.Module):     """     A class to patchify the t...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTPositionalEncoding`

Occurrences: 3

Context: ...weights         """         if isinstance(module, PatchTSTPositionalEncoding):             # get the number of patches        ...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTPreTrainedModel`

Occurrences: 8

Context: ...)          return outputs   @auto_docstring class PatchTSTPreTrainedModel(PreTrainedModel):     config: PatchTSTConfig     ...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTPredictionHead`

Occurrences: 2

Context: ...he PatchTST for regression Model.     """ ) class PatchTSTPredictionHead(nn.Module):     def __init__(self, config: PatchT...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTRegressionHead`

Occurrences: 2

Context: ...n SamplePatchTSTOutput(sequences=samples)   class PatchTSTRegressionHead(nn.Module):     """     Regression head     """  ...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTScaler`

Occurrences: 2

Context: ....keepdim)         return data, loc, scale   class PatchTSTScaler(nn.Module):     def __init__(self, config: PatchT...

[View in documentation](modeling_patchtst.py_docs.md)

### `PatchTSTStdScaler`

Occurrences: 2

Context: ...sTransformer->PatchTST,TimeSeries->PatchTST class PatchTSTStdScaler(nn.Module):     """     Standardize features by c...

[View in documentation](modeling_patchtst.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ti...

[View in documentation](modeling_patchtst.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch PatchTST model."""  import math from collections....

[View in documentation](modeling_patchtst.py_docs.md)

### `SamplePatchTSTOutput`

Occurrences: 7

Context: ...from the chosen     distribution.     """ ) class SamplePatchTSTOutput(ModelOutput):     r"""     sequences (`torch.Floa...

[View in documentation](modeling_patchtst.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ores of the PatchTST modeling head (scores before SoftMax).     """      loss: Optional[torch.FloatTensor] ...

[View in documentation](modeling_patchtst.py_docs.md)

### `TimeSeries`

Occurrences: 3

Context: ...iesStdScaler with TimeSeriesTransformer->PatchTST,TimeSeries->PatchTST class PatchTSTStdScaler(nn.Module):    ...

[View in documentation](modeling_patchtst.py_docs.md)

### `TimeSeriesMeanScaler`

Occurrences: 1

Context: ...ries_transformer.modeling_time_series_transformer.TimeSeriesMeanScaler with TimeSeriesTransformer->PatchTST,TimeSeries->...

[View in documentation](modeling_patchtst.py_docs.md)

### `TimeSeriesStdScaler`

Occurrences: 1

Context: ...ries_transformer.modeling_time_series_transformer.TimeSeriesStdScaler with TimeSeriesTransformer->PatchTST,TimeSeries->...

[View in documentation](modeling_patchtst.py_docs.md)

### `TimeSeriesTransformer`

Occurrences: 3

Context: ..._time_series_transformer.TimeSeriesStdScaler with TimeSeriesTransformer->PatchTST,TimeSeries->PatchTST class PatchTSTStdS...

[View in documentation](modeling_patchtst.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ... StudentTOutput from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from .configuration_patc...

[View in documentation](modeling_patchtst.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...time_series_utils import NegativeBinomial...

[View in documentation](modeling_patchtst.py_docs.md)

### `ValueError`

Occurrences: 15

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_patchtst.py_docs.md)

### `__init__`

Occurrences: 42

Context: ...rom 'Attention Is All You Need' paper"""      def __init__(         self,         embed_dim: int,         nu...

[View in documentation](modeling_patchtst.py_docs.md)

### `_init_pe`

Occurrences: 3

Context: ...           init.copy_(module.position_enc, module._init_pe(self.config, num_patches))         elif isinstanc...

[View in documentation](modeling_patchtst.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...eckpointing = False      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """         Ini...

[View in documentation](modeling_patchtst.py_docs.md)

### `_set_gradient_checkpointing`

Occurrences: 1

Context: ...                init.zeros_(module.bias)      def _set_gradient_checkpointing(self, module, value=False):         if isinstance...

[View in documentation](modeling_patchtst.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...im, bias=config.bias),             ACT2CLS[config.activation_function](),             nn.Dropout(config.ff_dropout) if ...

[View in documentation](modeling_patchtst.py_docs.md)

### `all_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         for e...

[View in documentation](modeling_patchtst.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...g.num_attention_heads,             dropout=config.attention_dropout,             config=config,         )          # ...

[View in documentation](modeling_patchtst.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...s).view(*kv_input_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_patchtst.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_patchtst.py_docs.md)

### `attn_output`

Occurrences: 18

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_patchtst.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_patchtst.py_docs.md)

### `auto_docstring`

Occurrences: 16

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from .configuration_patchtst import Patc...

[View in documentation](modeling_patchtst.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: PatchTSTConfig     base_model_prefix = "model"     main_input_name = "past_values"    ...

[View in documentation](modeling_patchtst.py_docs.md)

### `batch_observations`

Occurrences: 2

Context: ...        batch_sum = ts_sum.sum(dim=0)             batch_observations = torch.clamp(num_observed.sum(0), min=1)        ...

[View in documentation](modeling_patchtst.py_docs.md)

### `batch_size`

Occurrences: 86

Context: ...rs:             inputs (`torch.Tensor` of shape `(batch_size, sequence_length, d_model)`):                 inp...

[View in documentation](modeling_patchtst.py_docs.md)

### `batch_sum`

Occurrences: 2

Context: ...       if self.default_scale is None:             batch_sum = ts_sum.sum(dim=0)             batch_observation...

[View in documentation](modeling_patchtst.py_docs.md)

### `channel_attention`

Occurrences: 5

Context: ...Config):         super().__init__()          self.channel_attention = config.channel_attention         # Multi-Head a...

[View in documentation](modeling_patchtst.py_docs.md)

### `channel_attn_weights`

Occurrences: 3

Context: ... residual connection                 attn_output, channel_attn_weights, _ = self.self_attn(                     hidden_s...

[View in documentation](modeling_patchtst.py_docs.md)

### `channel_consistent_masking`

Occurrences: 7

Context: ...asked_channel_indices: Optional[list] = None,     channel_consistent_masking: bool = False,     mask_value: int = 0, ):     ""...

[View in documentation](modeling_patchtst.py_docs.md)

### `clamp_min`

Occurrences: 1

Context: ...m=self.keepdim)         denominator = denominator.clamp_min(1.0)         loc = (data * observed_indicator).su...

[View in documentation](modeling_patchtst.py_docs.md)

### `cls_token`

Occurrences: 17

Context: ....config.patch_stride + 1             # initialize cls_token             if self.config.use_cls_token:        ...

[View in documentation](modeling_patchtst.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ...ch: [bs x num_channels x 1 x d_model]             cls_tokens = cls_token.expand(patch_input.shape[0], self.num...

[View in documentation](modeling_patchtst.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: .... """PyTorch PatchTST model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_patchtst.py_docs.md)

### `configuration_patchtst`

Occurrences: 1

Context: ...TransformersKwargs, auto_docstring, logging from .configuration_patchtst import PatchTSTConfig   logger = logging.get_logg...

[View in documentation](modeling_patchtst.py_docs.md)

### `context_length`

Occurrences: 5

Context: ...__init__()          self.sequence_length = config.context_length         self.patch_length = config.patch_length  ...

[View in documentation](modeling_patchtst.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...es).view(*q_input_shape).transpose(1, 2)          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_patchtst.py_docs.md)

### `custom_intro`

Occurrences: 11

Context: ...all_attentions)   @dataclass @auto_docstring(     custom_intro="""     Base class for model's outputs, with pote...

[View in documentation](modeling_patchtst.py_docs.md)

### `d_model`

Occurrences: 80

Context: ...()         self.batchnorm = nn.BatchNorm1d(config.d_model, eps=config.norm_eps)      def forward(self, inpu...

[View in documentation](modeling_patchtst.py_docs.md)

### `dataclass`

Occurrences: 7

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_patchtst.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_patchtst.py_docs.md)

### `default_scale`

Occurrences: 9

Context: ...(config, "minimum_scale") else 1e-10         self.default_scale = config.default_scale if hasattr(config, "defaul...

[View in documentation](modeling_patchtst.py_docs.md)

### `distribution_output`

Occurrences: 39

Context: ..._(self, config: PatchTSTConfig, num_patches: int, distribution_output=None):         r"""         num_patches (`int`): ...

[View in documentation](modeling_patchtst.py_docs.md)

### `div_term`

Occurrences: 3

Context: ...h.arange(0, num_patches).unsqueeze(1)             div_term = torch.exp(torch.arange(0, config.d_model, 2) * ...

[View in documentation](modeling_patchtst.py_docs.md)

### `do_mask_input`

Occurrences: 14

Context: ...atchifier = PatchTSTPatchify(config)         self.do_mask_input = config.do_mask_input         # get num_patches ...

[View in documentation](modeling_patchtst.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_patchtst.py_docs.md)

### `embed_dim`

Occurrences: 17

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_patchtst.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...s = () if output_attentions else None         for encoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_patchtst.py_docs.md)

### `encoder_output`

Occurrences: 7

Context: ...ask = self.masking(patched_values), None          encoder_output = self.encoder(             patch_input=masked_va...

[View in documentation](modeling_patchtst.py_docs.md)

### `encoder_states`

Occurrences: 6

Context: ...e = self.positional_encoder(patch_input)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_patchtst.py_docs.md)

### `ff_dropout`

Occurrences: 2

Context: ...vation_function](),             nn.Dropout(config.ff_dropout) if config.ff_dropout > 0 else nn.Identity(),    ...

[View in documentation](modeling_patchtst.py_docs.md)

### `ffn_dim`

Occurrences: 2

Context: ...ial(             nn.Linear(config.d_model, config.ffn_dim, bias=config.bias),             ACT2CLS[config.ac...

[View in documentation](modeling_patchtst.py_docs.md)

### `forecast_len`

Occurrences: 14

Context: ...eturns:             `torch.Tensor` of shape `(bs, forecast_len, num_channels)`          """         if self.use_...

[View in documentation](modeling_patchtst.py_docs.md)

### `forecast_mask_ratios`

Occurrences: 3

Context: ...st_mask_patches = [num_forecast_mask_patches]     forecast_mask_ratios = [1 for _ in num_forecast_mask_patches]      bat...

[View in documentation](modeling_patchtst.py_docs.md)

### `forecast_masking`

Occurrences: 2

Context: ...value)     return inputs_mask, mask[..., 0]   def forecast_masking(     inputs: torch.Tensor,     num_forecast_mask_...

[View in documentation](modeling_patchtst.py_docs.md)

### `forward`

Occurrences: 21

Context: ....Linear(embed_dim, embed_dim, bias=bias)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_patchtst.py_docs.md)

### `from`

Occurrences: 42

Context: ...cense. """PyTorch PatchTST model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_patchtst.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...rch.load(file)          >>> model = PatchTSTModel.from_pretrained("namctin/patchtst_etth1_pretrain")          >>> #...

[View in documentation](modeling_patchtst.py_docs.md)

### `future_values`

Occurrences: 12

Context: ...rved_mask: Optional[torch.Tensor] = None,         future_values: Optional[torch.Tensor] = None,         output_hi...

[View in documentation](modeling_patchtst.py_docs.md)

### `generate`

Occurrences: 2

Context: ...le=scale,         )      @torch.no_grad()     def generate(         self,         past_values: torch.Tensor,...

[View in documentation](modeling_patchtst.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...patchtst import PatchTSTConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.ber...

[View in documentation](modeling_patchtst.py_docs.md)

### `get_parameter_projection`

Occurrences: 3

Context: ...      self.projections.append(distribution_output.get_parameter_projection(head_dim))                 self.dropouts.append(n...

[View in documentation](modeling_patchtst.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...ce(module, (PatchTSTEncoder)):             module.gradient_checkpointing = value   class PatchTSTEmbedding(nn.Module):    ...

[View in documentation](modeling_patchtst.py_docs.md)

### `head_dim`

Occurrences: 14

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_patchtst.py_docs.md)

### `head_dropout`

Occurrences: 10

Context: ...init__()         self.dropout = nn.Dropout(config.head_dropout) if config.head_dropout > 0 else nn.Identity()   ...

[View in documentation](modeling_patchtst.py_docs.md)

### `hf_hub_download`

Occurrences: 6

Context: ...```python         >>> from huggingface_hub import hf_hub_download         >>> import torch         >>> from transfo...

[View in documentation](modeling_patchtst.py_docs.md)

### `hidden_state`

Occurrences: 56

Context: ...pre_norm = config.pre_norm      def forward(self, hidden_state: torch.Tensor, output_attentions: Optional[bool] ...

[View in documentation](modeling_patchtst.py_docs.md)

### `hidden_states`

Occurrences: 31

Context: ...ias=bias)      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modeling_patchtst.py_docs.md)

### `huggingface_hub`

Occurrences: 3

Context: ...    Examples:          ```python         >>> from huggingface_hub import hf_hub_download         >>> import torch  ...

[View in documentation](modeling_patchtst.py_docs.md)

### `ids_restore`

Occurrences: 3

Context: ...-1)  # ascend: small is keep, large is remove     ids_restore = torch.argsort(ids_shuffle, dim=-1)  # ids_resto...

[View in documentation](modeling_patchtst.py_docs.md)

### `ids_shuffle`

Occurrences: 2

Context: ...n_keep] = 0      # sort noise for each sample     ids_shuffle = torch.argsort(noise, dim=-1)  # ascend: small i...

[View in documentation](modeling_patchtst.py_docs.md)

### `init_std`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.init_std)             if module.bias is not None:         ...

[View in documentation](modeling_patchtst.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2CLS from ....

[View in documentation](modeling_patchtst.py_docs.md)

### `input`

Occurrences: 31

Context: ...key_value_states is not None          # determine input shapes         bsz, tgt_len = hidden_states.shape...

[View in documentation](modeling_patchtst.py_docs.md)

### `input_embedding`

Occurrences: 5

Context: ...        if self.share_embedding:             self.input_embedding = nn.Linear(config.patch_length, config.d_model) ...

[View in documentation](modeling_patchtst.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...= "model"     main_input_name = "past_values"     input_modalities = "time"     supports_gradient_checkpointing = Fa...

[View in documentation](modeling_patchtst.py_docs.md)

### `input_tensor`

Occurrences: 7

Context: ...transformer.weighted_average def weighted_average(input_tensor: torch.Tensor, weights: Optional[torch.Tensor] = ...

[View in documentation](modeling_patchtst.py_docs.md)

### `inputs_mask`

Occurrences: 6

Context: ...ing.      Returns:         `tuple(torch.Tensor)`: inputs_mask, masked input, same shape as input Tensor and mas...

[View in documentation](modeling_patchtst.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[PatchTSTC...

[View in documentation](modeling_patchtst.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          # determi...

[View in documentation](modeling_patchtst.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_patchtst.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.is_causal = is_causal          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_patchtst.py_docs.md)

### `key_states`

Occurrences: 2

Context: ... if is_cross_attention else hidden_states         key_states = self.k_proj(current_states).view(*kv_input_shap...

[View in documentation](modeling_patchtst.py_docs.md)

### `key_value_states`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         attention...

[View in documentation](modeling_patchtst.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...shape = (bsz, tgt_len, -1, self.head_dim)         kv_input_shape = (bsz, src_len, -1, self.head_dim)          # ge...

[View in documentation](modeling_patchtst.py_docs.md)

### `last_hidden_state`

Occurrences: 13

Context: ...ues, hidden_states         return BaseModelOutput(last_hidden_state=hidden_state, hidden_states=encoder_states, atten...

[View in documentation](modeling_patchtst.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...s = encoder_states + (hidden_state,)              layer_outputs = encoder_layer(hidden_state=hidden_state, output...

[View in documentation](modeling_patchtst.py_docs.md)

### `len_keep`

Occurrences: 2

Context: ...es = inputs.shape     device = inputs.device      len_keep = int(sequence_length * (1 - mask_ratio))      if...

[View in documentation](modeling_patchtst.py_docs.md)

### `log_prob`

Occurrences: 1

Context: ...with respect to target.     """     return -input.log_prob(target)   # Copied from transformers.models.time_...

[View in documentation](modeling_patchtst.py_docs.md)

### `loss_val`

Occurrences: 15

Context: ...      loss = nn.MSELoss(reduction="none")         loss_val = loss(x_hat, model_output.patch_input)         m...

[View in documentation](modeling_patchtst.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...atchTSTConfig     base_model_prefix = "model"     main_input_name = "past_values"     input_modalities = "time"    ...

[View in documentation](modeling_patchtst.py_docs.md)

### `mask_ratio`

Occurrences: 7

Context: ...def random_masking(     inputs: torch.Tensor,     mask_ratio: float,     unmasked_channel_indices: Optional[li...

[View in documentation](modeling_patchtst.py_docs.md)

### `mask_type`

Occurrences: 7

Context: ... = config.channel_consistent_masking         self.mask_type = config.mask_type         self.num_forecast_mask...

[View in documentation](modeling_patchtst.py_docs.md)

### `mask_value`

Occurrences: 13

Context: ...    channel_consistent_masking: bool = False,     mask_value: int = 0, ):     """random_masking: Mask the inpu...

[View in documentation](modeling_patchtst.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...nnel_indices, :, :] = 0      inputs_mask = inputs.masked_fill(mask.bool(), mask_value)     return inputs_mask, ...

[View in documentation](modeling_patchtst.py_docs.md)

### `masked_input`

Occurrences: 4

Context: ...         Patch input          Return:             masked_input (`torch.Tensor` of shape `(batch_size, num_channe...

[View in documentation](modeling_patchtst.py_docs.md)

### `masked_loss`

Occurrences: 5

Context: ...el_output.last_hidden_state)          # calculate masked_loss         loss = nn.MSELoss(reduction="none")      ...

[View in documentation](modeling_patchtst.py_docs.md)

### `masked_values`

Occurrences: 3

Context: ...alues)         if self.do_mask_input:             masked_values, mask = self.masking(patched_values)         else...

[View in documentation](modeling_patchtst.py_docs.md)

### `math`

Occurrences: 2

Context: ...he License. """PyTorch PatchTST model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_patchtst.py_docs.md)

### `minimum_scale`

Occurrences: 9

Context: ...hasattr(config, "keepdim") else True         self.minimum_scale = config.minimum_scale if hasattr(config, "minimu...

[View in documentation](modeling_patchtst.py_docs.md)

### `model_output`

Occurrences: 29

Context: ...um_patches+1) x d_model] if use cls_token         model_output = self.model(             past_values=past_values...

[View in documentation](modeling_patchtst.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ..._name__)   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_patchtst.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...s init from ...activations import ACT2CLS from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modeling_patchtst.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutput from ...modeling_utils imp...

[View in documentation](modeling_patchtst.py_docs.md)

### `modeling_time_series_transformer`

Occurrences: 5

Context: ... from transformers.models.time_series_transformer.modeling_time_series_transformer.nll def nll(input: torch.distributions.Distributi...

[View in documentation](modeling_patchtst.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_patchtst.py_docs.md)

### `n_classes`

Occurrences: 1

Context: ....flatten(pooled_embedding)         # output: bs x n_classes         output = self.linear(self.dropout(pooled_...

[View in documentation](modeling_patchtst.py_docs.md)

### `negative_binomial`

Occurrences: 2

Context: ...)             elif config.distribution_output == "negative_binomial":                 self.distribution_output = Nega...

[View in documentation](modeling_patchtst.py_docs.md)

### `new_sequence_length`

Occurrences: 3

Context: ...lf.patch_length) // self.patch_stride + 1         new_sequence_length = self.patch_length + self.patch_stride * (self.n...

[View in documentation](modeling_patchtst.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...pports_gradient_checkpointing = False      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_patchtst.py_docs.md)

### `norm_eps`

Occurrences: 4

Context: ...hnorm = nn.BatchNorm1d(config.d_model, eps=config.norm_eps)      def forward(self, inputs: torch.Tensor):   ...

[View in documentation](modeling_patchtst.py_docs.md)

### `norm_type`

Occurrences: 9

Context: ..._dropout > 0 else nn.Identity()         if config.norm_type == "batchnorm":             self.norm_sublayer1 =...

[View in documentation](modeling_patchtst.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..._dim=config.d_model,             num_heads=config.num_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_patchtst.py_docs.md)

### `num_channels`

Occurrences: 99

Context: ...    inputs (`torch.Tensor` of shape `(batch_size, num_channels, sequence_length, num_features)`):             Th...

[View in documentation](modeling_patchtst.py_docs.md)

### `num_features`

Occurrences: 5

Context: ...hape `(batch_size, num_channels, sequence_length, num_features)`):             The input tensor to mask.        ...

[View in documentation](modeling_patchtst.py_docs.md)

### `num_forecast_mask_patches`

Occurrences: 15

Context: ...f forecast_masking(     inputs: torch.Tensor,     num_forecast_mask_patches: Union[list, int],     unmasked_channel_indices: ...

[View in documentation](modeling_patchtst.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_patchtst.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...atchTSTEncoderLayer(config) for i in range(config.num_hidden_layers)])          # Initialize weights and apply final ...

[View in documentation](modeling_patchtst.py_docs.md)

### `num_input_channels`

Occurrences: 70

Context: ...start :, :]         # output: [bs x num_patches x num_input_channels x patch_length]         output = output.unfold(di...

[View in documentation](modeling_patchtst.py_docs.md)

### `num_observed`

Occurrences: 4

Context: ...icator).abs().sum(self.dim, keepdim=True)         num_observed = observed_indicator.sum(self.dim, keepdim=True) ...

[View in documentation](modeling_patchtst.py_docs.md)

### `num_parallel_samples`

Occurrences: 7

Context: ...      """         # get number of samples         num_parallel_samples = self.config.num_parallel_samples          # get...

[View in documentation](modeling_patchtst.py_docs.md)

### `num_patch`

Occurrences: 6

Context: ... device=device)      # mask: [bs x num_channels x num_patch]     mask = torch.ones(batch_size, num_channels, ...

[View in documentation](modeling_patchtst.py_docs.md)

### `num_patches`

Occurrences: 65

Context: ...1, 1, num_features)  # mask: [bs x num_channels x num_patches x patch_length]     if unmasked_channel_indices i...

[View in documentation](modeling_patchtst.py_docs.md)

### `num_samples`

Occurrences: 3

Context: ...ences (`torch.FloatTensor` of shape `(batch_size, num_samples, prediction_length, num_targets)`):         Sampl...

[View in documentation](modeling_patchtst.py_docs.md)

### `num_targets`

Occurrences: 17

Context: ...tputs (`torch.FloatTensor` of shape `(batch_size, num_targets)`):         Regression outputs of the time series...

[View in documentation](modeling_patchtst.py_docs.md)

### `observed_indicator`

Occurrences: 13

Context: ...   def forward(         self, data: torch.Tensor, observed_indicator: torch.Tensor     ) -> tuple[torch.Tensor, torch....

[View in documentation](modeling_patchtst.py_docs.md)

### `ones_like`

Occurrences: 3

Context: ...       default_scale = self.default_scale * torch.ones_like(scale)          # apply default scale where there...

[View in documentation](modeling_patchtst.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_patchtst.py_docs.md)

### `output_attentions`

Occurrences: 48

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,         # TODO: we need ...

[View in documentation](modeling_patchtst.py_docs.md)

### `output_dim`

Occurrences: 2

Context: ...eturns:             `torch.Tensor` of shape `(bs, output_dim)`          """         if self.use_cls_token:    ...

[View in documentation](modeling_patchtst.py_docs.md)

### `output_hidden_states`

Occurrences: 34

Context: ... self,         patch_input: torch.Tensor,         output_hidden_states: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_patchtst.py_docs.md)

### `output_range`

Occurrences: 1

Context: ... super().__init__()         self.y_range = config.output_range         self.use_cls_token = config.use_cls_token...

[View in documentation](modeling_patchtst.py_docs.md)

### `past_observed_mask`

Occurrences: 29

Context: ... self,         past_values: torch.Tensor,         past_observed_mask: Optional[torch.Tensor] = None,         future_va...

[View in documentation](modeling_patchtst.py_docs.md)

### `past_values`

Occurrences: 60

Context: ...ngth - new_sequence_length      def forward(self, past_values: torch.Tensor):         """         Parameters:  ...

[View in documentation](modeling_patchtst.py_docs.md)

### `patch_input`

Occurrences: 26

Context: ....unmasked_channel_indices)      def forward(self, patch_input: torch.Tensor):         """         Parameters:  ...

[View in documentation](modeling_patchtst.py_docs.md)

### `patch_len`

Occurrences: 3

Context: ...otal_length - batch_size)      batch1 = 0     for patch_len, _, temp_len in t_list:         batch2 = batch1 +...

[View in documentation](modeling_patchtst.py_docs.md)

### `patch_length`

Occurrences: 38

Context: ...ures)  # mask: [bs x num_channels x num_patches x patch_length]     if unmasked_channel_indices is not None:    ...

[View in documentation](modeling_patchtst.py_docs.md)

### `patch_stride`

Occurrences: 6

Context: ...f.patch_length = config.patch_length         self.patch_stride = config.patch_stride          if self.sequence_l...

[View in documentation](modeling_patchtst.py_docs.md)

### `patched_values`

Occurrences: 6

Context: ...caler(past_values, past_observed_mask)          # patched_values: [bs x num_input_channels x num_patches x patch_l...

[View in documentation](modeling_patchtst.py_docs.md)

### `path_dropout`

Occurrences: 6

Context: ... 1         self.dropout_path1 = nn.Dropout(config.path_dropout) if config.path_dropout > 0 else nn.Identity()   ...

[View in documentation](modeling_patchtst.py_docs.md)

### `pooled_embedding`

Occurrences: 43

Context: ..._token:             # use the first output token, pooled_embedding: bs x num_channels x d_model             pooled_e...

[View in documentation](modeling_patchtst.py_docs.md)

### `pooling_type`

Occurrences: 15

Context: ...use_cls_token = config.use_cls_token         self.pooling_type = config.pooling_type         self.flatten = nn.F...

[View in documentation](modeling_patchtst.py_docs.md)

### `position_enc`

Occurrences: 18

Context: ...positional encoding             init.copy_(module.position_enc, module._init_pe(self.config, num_patches))      ...

[View in documentation](modeling_patchtst.py_docs.md)

### `positional_dropout`

Occurrences: 5

Context: ...atches)         # Positional dropout         self.positional_dropout = (             nn.Dropout(config.positional_drop...

[View in documentation](modeling_patchtst.py_docs.md)

### `positional_encoder`

Occurrences: 2

Context: ...onfig)         # Positional encoding         self.positional_encoder = PatchTSTPositionalEncoding(config, num_patches)...

[View in documentation](modeling_patchtst.py_docs.md)

### `positional_encoding_type`

Occurrences: 3

Context: ...:         # Positional encoding         if config.positional_encoding_type == "random":             position_enc = nn.Parame...

[View in documentation](modeling_patchtst.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         patch_i...

[View in documentation](modeling_patchtst.py_docs.md)

### `pre_norm`

Occurrences: 5

Context: ... not a supported norm layer type.")          self.pre_norm = config.pre_norm      def forward(self, hidden_s...

[View in documentation](modeling_patchtst.py_docs.md)

### `prediction_length`

Occurrences: 10

Context: ...tputs (`torch.FloatTensor` of shape `(batch_size, prediction_length, -1)`):         Prediction outputs of the time se...

[View in documentation](modeling_patchtst.py_docs.md)

### `prediction_logits`

Occurrences: 4

Context: ...nce prediction         (classification) loss.     prediction_logits (`torch.FloatTensor` of shape `(batch_size, num_t...

[View in documentation](modeling_patchtst.py_docs.md)

### `prediction_output`

Occurrences: 3

Context: ...atTensor` of shape `(1,)`):         MSE loss.     prediction_output (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_patchtst.py_docs.md)

### `prediction_outputs`

Occurrences: 7

Context: ...atTensor` of shape `(1,)`):         MSE loss.     prediction_outputs (`torch.FloatTensor` of shape `(batch_size, predi...

[View in documentation](modeling_patchtst.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...time_series_utils import Ne...

[View in documentation](modeling_patchtst.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...pe[1] if is_cross_attention else tgt_len          q_input_shape = (bsz, tgt_len, -1, self.head_dim)         kv_in...

[View in documentation](modeling_patchtst.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_patchtst.py_docs.md)

### `query_states`

Occurrences: 2

Context: ... self.head_dim)          # get query proj         query_states = self.q_proj(hidden_states).view(*q_input_shape)...

[View in documentation](modeling_patchtst.py_docs.md)

### `random_mask_ratio`

Occurrences: 4

Context: ...TConfig):         super().__init__()         self.random_mask_ratio = config.random_mask_ratio         self.channel_c...

[View in documentation](modeling_patchtst.py_docs.md)

### `random_masking`

Occurrences: 3

Context: ...tput)         return output.transpose(1, 2)   def random_masking(     inputs: torch.Tensor,     mask_ratio: float,...

[View in documentation](modeling_patchtst.py_docs.md)

### `regression_outputs`

Occurrences: 6

Context: ...atTensor` of shape `(1,)`):         MSE loss.     regression_outputs (`torch.FloatTensor` of shape `(batch_size, num_t...

[View in documentation](modeling_patchtst.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...      >>> file = hf_hub_download(         ...     repo_id="hf-internal-testing/etth1-hourly-batch", filenam...

[View in documentation](modeling_patchtst.py_docs.md)

### `repo_type`

Occurrences: 3

Context: ...g/etth1-hourly-batch", filename="train-batch.pt", repo_type="dataset"         ... )         >>> batch = torch...

[View in documentation](modeling_patchtst.py_docs.md)

### `requires_grad`

Occurrences: 4

Context: ...rameter(torch.randn(num_patches, config.d_model), requires_grad=True)         elif config.positional_encoding_typ...

[View in documentation](modeling_patchtst.py_docs.md)

### `return_dict`

Occurrences: 38

Context: ...output_attentions: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Pat...

[View in documentation](modeling_patchtst.py_docs.md)

### `scaled_data`

Occurrences: 2

Context: ...orch.clamp(scale, min=self.minimum_scale)         scaled_data = data / scale          if not self.keepdim:     ...

[View in documentation](modeling_patchtst.py_docs.md)

### `scaled_past_values`

Occurrences: 2

Context: ...s x sequence_length x num_input_channels]         scaled_past_values, loc, scale = self.scaler(past_values, past_obser...

[View in documentation](modeling_patchtst.py_docs.md)

### `scaling_dim`

Occurrences: 6

Context: ...     super().__init__()         self.dim = config.scaling_dim if hasattr(config, "scaling_dim") else 1         ...

[View in documentation](modeling_patchtst.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...ntion         # Multi-Head attention         self.self_attn = PatchTSTAttention(             embed_dim=config...

[View in documentation](modeling_patchtst.py_docs.md)

### `sequence_length`

Occurrences: 79

Context: ...    inputs (`torch.Tensor` of shape `(batch_size, sequence_length, d_model)`):                 input for Batch norm...

[View in documentation](modeling_patchtst.py_docs.md)

### `sequence_start`

Occurrences: 2

Context: ...atch_stride * (self.num_patches - 1)         self.sequence_start = self.sequence_length - new_sequence_length     ...

[View in documentation](modeling_patchtst.py_docs.md)

### `share_embedding`

Occurrences: 4

Context: ...channels = config.num_input_channels         self.share_embedding = config.share_embedding         # Input encoding...

[View in documentation](modeling_patchtst.py_docs.md)

### `share_projection`

Occurrences: 4

Context: ...     """         super().__init__()          self.share_projection = config.share_projection         self.num_input_...

[View in documentation](modeling_patchtst.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_patchtst.py_docs.md)

### `start_dim`

Occurrences: 4

Context: ...ig.pooling_type         self.flatten = nn.Flatten(start_dim=1)         self.dropout = nn.Dropout(config.head_...

[View in documentation](modeling_patchtst.py_docs.md)

### `student_t`

Occurrences: 2

Context: ...se:             if config.distribution_output == "student_t":                 self.distribution_output = Stud...

[View in documentation](modeling_patchtst.py_docs.md)

### `sum_weights`

Occurrences: 2

Context: ... weights, torch.zeros_like(input_tensor))         sum_weights = torch.clamp(weights.sum(dim=dim) if dim else we...

[View in documentation](modeling_patchtst.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...= "past_values"     input_modalities = "time"     supports_gradient_checkpointing = False      @torch.no_grad()     def _init_weigh...

[View in documentation](modeling_patchtst.py_docs.md)

### `t_list`

Occurrences: 9

Context: ...nels, sequence_length, device=inputs.device)      t_list = []     total_length = 0     total_ratio = sum(f...

[View in documentation](modeling_patchtst.py_docs.md)

### `target_values`

Occurrences: 10

Context: ... self,         past_values: torch.Tensor,         target_values: Optional[torch.Tensor] = None,         past_obse...

[View in documentation](modeling_patchtst.py_docs.md)

### `temp_len`

Occurrences: 5

Context: ...d less than total patches."             )         temp_len = int(batch_size * ratio / total_ratio)         t...

[View in documentation](modeling_patchtst.py_docs.md)

### `tgt_len`

Occurrences: 4

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_...

[View in documentation](modeling_patchtst.py_docs.md)

### `time_series_transformer`

Occurrences: 5

Context: ...ensor] = None   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.nll def nll(inpu...

[View in documentation](modeling_patchtst.py_docs.md)

### `time_series_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...time_series_utils import NegativeBinomialOutput, NormalOutput, Stud...

[View in documentation](modeling_patchtst.py_docs.md)

### `torch`

Occurrences: 226

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_patchtst.py_docs.md)

### `total_length`

Occurrences: 6

Context: ...ength, device=inputs.device)      t_list = []     total_length = 0     total_ratio = sum(forecast_mask_ratios)  ...

[View in documentation](modeling_patchtst.py_docs.md)

### `total_ratio`

Occurrences: 2

Context: ...device)      t_list = []     total_length = 0     total_ratio = sum(forecast_mask_ratios)      for patch_length...

[View in documentation](modeling_patchtst.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward...

[View in documentation](modeling_patchtst.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_patchtst.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesMeanScaler`

Occurrences: 1

Context: ... (data - loc) / scale, loc, scale   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesMeanScaler with TimeSeriesTransformer->PatchTST,TimeSeries->...

[View in documentation](modeling_patchtst.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesNOPScaler`

Occurrences: 1

Context: ...a, torch.zeros_like(scale), scale   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesNOPScaler with TimeSeriesTransformer->PatchTST,TimeSeries->...

[View in documentation](modeling_patchtst.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesStdScaler`

Occurrences: 1

Context: ...return input_tensor.mean(dim=dim)   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.TimeSeriesStdScaler with TimeSeriesTransformer->PatchTST,TimeSeries->...

[View in documentation](modeling_patchtst.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.nll`

Occurrences: 1

Context: ...ptional[torch.FloatTensor] = None   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.nll def nll(input: torch.distributions.Distribution, ...

[View in documentation](modeling_patchtst.py_docs.md)

### `transformers.models.time_series_transformer.modeling_time_series_transformer.weighted_average`

Occurrences: 1

Context: ...   return -input.log_prob(target)   # Copied from transformers.models.time_series_transformer.modeling_time_series_transformer.weighted_average def weighted_average(input_tensor: torch.Tensor, ...

[View in documentation](modeling_patchtst.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2Attention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2Attention with Wav2Vec2->PatchTST class PatchTSTAttention(n...

[View in documentation](modeling_patchtst.py_docs.md)

### `ts_sum`

Occurrences: 3

Context: ...ize, 1, num_input_channels)`)         """         ts_sum = (data * observed_indicator).abs().sum(self.dim,...

[View in documentation](modeling_patchtst.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_patchtst.py_docs.md)

### `um_input_channels`

Occurrences: 1

Context: ...nput_channels)`,                 `(batch_size, 1, um_input_channels)`)         """         data, loc, scale = self.sc...

[View in documentation](modeling_patchtst.py_docs.md)

### `unmasked_channel_indices`

Occurrences: 17

Context: ... inputs: torch.Tensor,     mask_ratio: float,     unmasked_channel_indices: Optional[list] = None,     channel_consistent_ma...

[View in documentation](modeling_patchtst.py_docs.md)

### `use_cls_token`

Occurrences: 21

Context: ...# initialize cls_token             if self.config.use_cls_token:                 init.normal_(module.cls_token, s...

[View in documentation](modeling_patchtst.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_attentions = output_attentions if ...

[View in documentation](modeling_patchtst.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_patchtst.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...es).view(*kv_input_shape).transpose(1, 2)         value_states = self.v_proj(current_states).view(*kv_input_shap...

[View in documentation](modeling_patchtst.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction outputs of the time series...

[View in documentation](modeling_patchtst.py_docs.md)

### `weighted_average`

Occurrences: 4

Context: ...ries_transformer.modeling_time_series_transformer.weighted_average def weighted_average(input_tensor: torch.Tensor, ...

[View in documentation](modeling_patchtst.py_docs.md)

### `weighted_tensor`

Occurrences: 3

Context: ...dim`.     """     if weights is not None:         weighted_tensor = torch.where(weights != 0, input_tensor * weight...

[View in documentation](modeling_patchtst.py_docs.md)

### `x_hat`

Occurrences: 4

Context: ...tches+1) x patch_length] if use cls_token         x_hat = self.head(model_output.last_hidden_state)      ...

[View in documentation](modeling_patchtst.py_docs.md)

### `x_mask`

Occurrences: 1

Context: ...tchTSTConfig`): model config     Returns:         x_mask (`torch.Tensor` of shape `(batch_size, num_channe...

[View in documentation](modeling_patchtst.py_docs.md)

### `y_hat`

Occurrences: 17

Context: ...,             return_dict=True,         )         y_hat = self.head(model_output.last_hidden_state)      ...

[View in documentation](modeling_patchtst.py_docs.md)

### `y_hat_out`

Occurrences: 5

Context: ...         if self.distribution_output:             y_hat_out = y_hat         else:             y_hat_out = y_h...

[View in documentation](modeling_patchtst.py_docs.md)

### `y_range`

Occurrences: 5

Context: ...ut=None):         super().__init__()         self.y_range = config.output_range         self.use_cls_token ...

[View in documentation](modeling_patchtst.py_docs.md)

### `zeros_like`

Occurrences: 3

Context: ...where(weights != 0, input_tensor * weights, torch.zeros_like(input_tensor))         sum_weights = torch.clamp(...

[View in documentation](modeling_patchtst.py_docs.md)

