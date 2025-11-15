# Keywords: modeling_timesfm.py

**File**: `src/transformers/models/timesfm/modeling_timesfm.py`
**Keywords extracted**: 214

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ort BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_timesfm.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...shAttentionKwargs from ...modeling_outputs import BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_timesfm.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ... feature_dim = seq.shape          new_mask: torch.BoolTensor = mask == 0          # Use argmax to find the fir...

[View in documentation](modeling_timesfm.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...License.  import math from collections.abc import Callable, Sequence from dataclasses import dataclass from ...

[View in documentation](modeling_timesfm.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...hub from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modeling_timesfm.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...mOutput:         r"""         past_values (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_timesfm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨 # coding=utf-8 # Copyright 2025 Google LLC and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_timesfm.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...e_size, hidden_size)         self.layer_norm = nn.LayerNorm(normalized_shape=hidden_size, eps=1e-6)      def ...

[View in documentation](modeling_timesfm.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ... torch.Tensor,         past_values_padding: torch.LongTensor,         freq: torch.Tensor,         output_atten...

[View in documentation](modeling_timesfm.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._dim=config.hidden_size)         self.layers = nn.ModuleList(             [TimesFmDecoderLayer(config, layer_i...

[View in documentation](modeling_timesfm.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn import...

[View in documentation](modeling_timesfm.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_timesfm.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...dding` is 1.          Args:             inputs: A PyTorch tensor of shape [b, n, p].             padding: A...

[View in documentation](modeling_timesfm.py_docs.md)

### `TimesFmAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class TimesFmAttention(nn.Module):     """Implements the attention used ...

[View in documentation](modeling_timesfm.py_docs.md)

### `TimesFmConfig`

Occurrences: 8

Context: ...tuple, logging from .configuration_timesfm import TimesFmConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_timesfm.py_docs.md)

### `TimesFmDecoderLayer`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class TimesFmDecoderLayer(nn.Module):     """Transformer layer."""      def...

[View in documentation](modeling_timesfm.py_docs.md)

### `TimesFmMLP`

Occurrences: 2

Context: ...tional[Union[torch.Tensor, float]] = None   class TimesFmMLP(nn.Module):     """Pax MLP in pytorch."""      de...

[View in documentation](modeling_timesfm.py_docs.md)

### `TimesFmModel`

Occurrences: 3

Context: ...nit.ones_(module.scaling)   @auto_docstring class TimesFmModel(TimesFmPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_timesfm.py_docs.md)

### `TimesFmModelForPrediction`

Occurrences: 4

Context: ... shifted_idx)          return shifted_seq   class TimesFmModelForPrediction(TimesFmPreTrainedModel):     """TimesFM model for...

[View in documentation](modeling_timesfm.py_docs.md)

### `TimesFmOutput`

Occurrences: 3

Context: ...gger(__name__)   @dataclass @auto_docstring class TimesFmOutput(BaseModelOutput):     r"""     loc (`torch.Tensor...

[View in documentation](modeling_timesfm.py_docs.md)

### `TimesFmOutputForPrediction`

Occurrences: 3

Context: ...Tensor] = None   @dataclass @auto_docstring class TimesFmOutputForPrediction(BaseModelOutput):     r"""     mean_predictions (...

[View in documentation](modeling_timesfm.py_docs.md)

### `TimesFmPositionalEmbedding`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class TimesFmPositionalEmbedding(nn.Module):     """Generates position embedding f...

[View in documentation](modeling_timesfm.py_docs.md)

### `TimesFmPreTrainedModel`

Occurrences: 4

Context: ...urn scores, hidden_states   @auto_docstring class TimesFmPreTrainedModel(PreTrainedModel):     config: TimesFmConfig     b...

[View in documentation](modeling_timesfm.py_docs.md)

### `TimesFmRMSNorm`

Occurrences: 3

Context: ...l   @use_kernel_forward_from_hub("RMSNorm") class TimesFmRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_timesfm.py_docs.md)

### `TimesFmResidualBlock`

Occurrences: 3

Context: ...s[:, :, None])         return outputs + x   class TimesFmResidualBlock(nn.Module):     """TimesFM residual block."""    ...

[View in documentation](modeling_timesfm.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_timesfm.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_timesfm.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...is None and seq_length is None:             raise ValueError("Either position or seq_length must be provided")...

[View in documentation](modeling_timesfm.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...n.Module):     """Pax MLP in pytorch."""      def __init__(self, config: TimesFmConfig):         super().__i...

[View in documentation](modeling_timesfm.py_docs.md)

### `_forward_transform`

Occurrences: 2

Context: ...inal processing         self.post_init()      def _forward_transform(         self, inputs: torch.Tensor, patched_pads...

[View in documentation](modeling_timesfm.py_docs.md)

### `_get_patch_index`

Occurrences: 2

Context: ...tch with more than 3 unpadded values.         def _get_patch_index(arr: torch.Tensor):             indices = torch.a...

[View in documentation](modeling_timesfm.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...upports_sdpa = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_timesfm.py_docs.md)

### `_postprocess_output`

Occurrences: 2

Context: ...e=torch.int32).reshape(-1, 1),         )      def _postprocess_output(         self, model_output: torch.Tensor, stats:...

[View in documentation](modeling_timesfm.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...tates = model_input         attention_mask = self._prepare_4d_attention_mask(             attention_mask=patched_padding,     ...

[View in documentation](modeling_timesfm.py_docs.md)

### `_preprocess`

Occurrences: 2

Context: ...inal processing         self.post_init()      def _preprocess(         self, inputs: Sequence[torch.Tensor], fr...

[View in documentation](modeling_timesfm.py_docs.md)

### `_quantile_loss`

Occurrences: 2

Context: ...e, None, None] + mu[:, None, None, None]      def _quantile_loss(self, predictions: torch.Tensor, targets: torch.T...

[View in documentation](modeling_timesfm.py_docs.md)

### `_scale_query`

Occurrences: 2

Context: ...heads * self.head_dim, self.hidden_size)      def _scale_query(self, query: torch.Tensor) -> torch.Tensor:      ...

[View in documentation](modeling_timesfm.py_docs.md)

### `_timesfm_masked_mean_std`

Occurrences: 2

Context: ...s of shape [B, N, P]."""         mu, sigma = self._timesfm_masked_mean_std(inputs, patched_pads)         sigma = torch.where...

[View in documentation](modeling_timesfm.py_docs.md)

### `_timesfm_moving_average`

Occurrences: 2

Context: ...e(inputs):                 new_inputs.extend(self._timesfm_moving_average(ts, window_size))                 if freq is not ...

[View in documentation](modeling_timesfm.py_docs.md)

### `_timesfm_shift_padded_seq`

Occurrences: 2

Context: ...input.shape[0], dim=0)             pos_emb = self._timesfm_shift_padded_seq(patched_padding, pos_emb)             model_input...

[View in documentation](modeling_timesfm.py_docs.md)

### `all_attentions`

Occurrences: 3

Context: ...e,             is_causal=True,         )          all_attentions = []         all_hidden_states = []          for ...

[View in documentation](modeling_timesfm.py_docs.md)

### `all_hidden_states`

Occurrences: 6

Context: ...e,         )          all_attentions = []         all_hidden_states = []          for layer in self.layers[: self.con...

[View in documentation](modeling_timesfm.py_docs.md)

### `arr_padded`

Occurrences: 2

Context: ... zeros to handle initial window positions         arr_padded = F.pad(arr, (window_size - 1, 0), "constant", 0)...

[View in documentation](modeling_timesfm.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...config         self.is_causal = True         self.attention_dropout = config.attention_dropout         self.layer_idx...

[View in documentation](modeling_timesfm.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ates).view(hidden_shape).transpose(1, 2)          attention_interface: Callable = simple_eager_attention_forward       ...

[View in documentation](modeling_timesfm.py_docs.md)

### `attention_mask`

Occurrences: 25

Context: ...torch.Tensor,     value_states: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_timesfm.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_timesfm.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     attn_weights = torch.matmul(query_states, key_states.transpose...

[View in documentation](modeling_timesfm.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from .configuration_ti...

[View in documentation](modeling_timesfm.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: TimesFmConfig     base_model_prefix = "timesfm"     _no_split_modules = ["TimesFmDeco...

[View in documentation](modeling_timesfm.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...put):     r"""     loc (`torch.Tensor` of shape `(batch_size, )`):         The mean of the time series inputs....

[View in documentation](modeling_timesfm.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from .configuration_timesfm import Times...

[View in documentation](modeling_timesfm.py_docs.md)

### `causal_mask`

Occurrences: 7

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_timesfm.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable, Sequence from dataclasses import...

[View in documentation](modeling_timesfm.py_docs.md)

### `concat_inputs`

Occurrences: 2

Context: ...s = patched_inputs * (1.0 - patched_pads)         concat_inputs = torch.cat([patched_inputs, patched_pads], dim=-...

[View in documentation](modeling_timesfm.py_docs.md)

### `configuration_timesfm`

Occurrences: 1

Context: ..., auto_docstring, can_return_tuple, logging from .configuration_timesfm import TimesFmConfig   logger = logging.get_logge...

[View in documentation](modeling_timesfm.py_docs.md)

### `context_len`

Occurrences: 9

Context: ...onfig)          self.config = config         self.context_len = config.context_length         self.horizon_len ...

[View in documentation](modeling_timesfm.py_docs.md)

### `context_length`

Occurrences: 1

Context: ...config = config         self.context_len = config.context_length         self.horizon_len = config.horizon_length ...

[View in documentation](modeling_timesfm.py_docs.md)

### `current_padding`

Occurrences: 2

Context: ...p_index in range(num_decode_patches):             current_padding = input_padding[:, 0 : final_out.shape[1]]       ...

[View in documentation](modeling_timesfm.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...import Callable, Sequence from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_timesfm.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...om collections.abc import Callable, Sequence from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_timesfm.py_docs.md)

### `decoder_output`

Occurrences: 7

Context: ... = current_padding[:, -fcontext_len:]             decoder_output = self.decoder(                 past_values=input...

[View in documentation](modeling_timesfm.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...near(hidden_size, intermediate_size)         self.down_proj = nn.Linear(intermediate_size, hidden_size)      ...

[View in documentation](modeling_timesfm.py_docs.md)

### `embedding_dim`

Occurrences: 1

Context: ...b = nn.Embedding(num_embeddings=config.freq_size, embedding_dim=config.hidden_size)         self.layers = nn.Modu...

[View in documentation](modeling_timesfm.py_docs.md)

### `embedding_dims`

Occurrences: 3

Context: ...max_timescale = config.max_timescale         self.embedding_dims = config.hidden_size          num_timescales = se...

[View in documentation](modeling_timesfm.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_timesfm.py_docs.md)

### `f_emb`

Occurrences: 2

Context: ..._emb)             model_input += pos_emb          f_emb = self.freq_emb(freq)  # B x 1 x D         model_...

[View in documentation](modeling_timesfm.py_docs.md)

### `fcontext_len`

Occurrences: 5

Context: ...     if forecast_context_len is None:             fcontext_len = self.context_len         else:             fcon...

[View in documentation](modeling_timesfm.py_docs.md)

### `feature_dim`

Occurrences: 2

Context: ...equence.         """         batch_size, num_seq, feature_dim = seq.shape          new_mask: torch.BoolTensor =...

[View in documentation](modeling_timesfm.py_docs.md)

### `final_out`

Occurrences: 8

Context: ...)         inp_freq = inp_freq.to(device)          final_out = input_ts         context_len = final_out.shape[...

[View in documentation](modeling_timesfm.py_docs.md)

### `first`

Occurrences: 9

Context: ...tion.             We return the statistics of the first patch with more than three non-padded values.    ...

[View in documentation](modeling_timesfm.py_docs.md)

### `forecast_context_len`

Occurrences: 5

Context: ...re_values: Optional[torch.Tensor] = None,         forecast_context_len: Optional[int] = None,         return_forecast_on...

[View in documentation](modeling_timesfm.py_docs.md)

### `forecast_input`

Occurrences: 2

Context: ...d("google/timesfm-2.0-500m-pytorch")          >>> forecast_input = [torch.linspace(0, 20, 100).sin(), torch.linspa...

[View in documentation](modeling_timesfm.py_docs.md)

### `forward`

Occurrences: 8

Context: ...(normalized_shape=hidden_size, eps=1e-6)      def forward(self, x, paddings=None):         gate_inp = self....

[View in documentation](modeling_timesfm.py_docs.md)

### `fprop_outputs`

Occurrences: 4

Context: ...s=output_hidden_states,             )             fprop_outputs = self._postprocess_output(                 decod...

[View in documentation](modeling_timesfm.py_docs.md)

### `freq_emb`

Occurrences: 2

Context: ...=config.intermediate_size,         )         self.freq_emb = nn.Embedding(num_embeddings=config.freq_size, e...

[View in documentation](modeling_timesfm.py_docs.md)

### `freq_size`

Occurrences: 1

Context: ...elf.freq_emb = nn.Embedding(num_embeddings=config.freq_size, embedding_dim=config.hidden_size)         self.l...

[View in documentation](modeling_timesfm.py_docs.md)

### `frequency_input`

Occurrences: 2

Context: ...(), torch.linspace(0, 20, 400).sin()]         >>> frequency_input = torch.tensor([0, 1, 2], dtype=torch.long)      ...

[View in documentation](modeling_timesfm.py_docs.md)

### `from`

Occurrences: 17

Context: ...#           This file was automatically generated from src/transformers/models/timesfm/modular_timesfm.p...

[View in documentation](modeling_timesfm.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...on          >>> model = TimesFmModelForPrediction.from_pretrained("google/timesfm-2.0-500m-pytorch")          >>> f...

[View in documentation](modeling_timesfm.py_docs.md)

### `full_outputs`

Occurrences: 17

Context: ...         context_len = final_out.shape[1]         full_outputs = []          if input_padding.shape[1] != final_...

[View in documentation](modeling_timesfm.py_docs.md)

### `full_predictions`

Occurrences: 4

Context: ...     The mean predictions of the time series.     full_predictions (`torch.Tensor` of shape `(batch_size, sequence_l...

[View in documentation](modeling_timesfm.py_docs.md)

### `future_values`

Occurrences: 6

Context: ...nsor` of shape `(1,)`, *optional*, returned when `future_values` is provided):         The loss of the TimesFM mo...

[View in documentation](modeling_timesfm.py_docs.md)

### `gate_inp`

Occurrences: 2

Context: ...     def forward(self, x, paddings=None):         gate_inp = self.layer_norm(x)         gate = self.gate_pro...

[View in documentation](modeling_timesfm.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...ate_size = config.intermediate_size          self.gate_proj = nn.Linear(hidden_size, intermediate_size)      ...

[View in documentation](modeling_timesfm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n_timesfm import TimesFmConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring class Time...

[View in documentation](modeling_timesfm.py_docs.md)

### `head_dim`

Occurrences: 11

Context: ...elf.hidden_size = config.hidden_size         self.head_dim = config.head_dim          self.q_size = self.num...

[View in documentation](modeling_timesfm.py_docs.md)

### `hidden_dims`

Occurrences: 7

Context: ...ual block."""      def __init__(self, input_dims, hidden_dims, output_dims):         super().__init__()        ...

[View in documentation](modeling_timesfm.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_timesfm.py_docs.md)

### `hidden_size`

Occurrences: 18

Context: ...imesFmConfig):         super().__init__()         hidden_size = config.hidden_size         intermediate_size = ...

[View in documentation](modeling_timesfm.py_docs.md)

### `hidden_states`

Occurrences: 37

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_timesfm.py_docs.md)

### `horizon_ff_layer`

Occurrences: 2

Context: ...          # quantile and mean output         self.horizon_ff_layer = TimesFmResidualBlock(             input_dims=co...

[View in documentation](modeling_timesfm.py_docs.md)

### `horizon_len`

Occurrences: 9

Context: ....context_len = config.context_length         self.horizon_len = config.horizon_length          self.decoder = T...

[View in documentation](modeling_timesfm.py_docs.md)

### `horizon_length`

Occurrences: 4

Context: ....context_length         self.horizon_len = config.horizon_length          self.decoder = TimesFmModel(config)     ...

[View in documentation](modeling_timesfm.py_docs.md)

### `idx_range`

Occurrences: 2

Context: ...dex ranges for each sequence in the batch         idx_range = torch.arange(num_seq, device=seq.device).view(1...

[View in documentation](modeling_timesfm.py_docs.md)

### `initialization`

Occurrences: 1

Context: ... import torch.nn.functional as F  from ... import initialization as init from ...integrations import use_kernel_fo...

[View in documentation](modeling_timesfm.py_docs.md)

### `inp_freq`

Occurrences: 7

Context: ...les.         """         input_ts, input_padding, inp_freq = [], [], []          for i, ts in enumerate(inpu...

[View in documentation](modeling_timesfm.py_docs.md)

### `inp_min`

Occurrences: 2

Context: ...ts[-fcontext_len:] for ts in past_values]         inp_min = torch.min(torch.stack([torch.min(ts) for ts in ...

[View in documentation](modeling_timesfm.py_docs.md)

### `input_dims`

Occurrences: 7

Context: ...imesFM residual block."""      def __init__(self, input_dims, hidden_dims, output_dims):         super().__ini...

[View in documentation](modeling_timesfm.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_timesfm.py_docs.md)

### `input_ff_layer`

Occurrences: 2

Context: ...onfig)          self.config = config         self.input_ff_layer = TimesFmResidualBlock(             input_dims=2 ...

[View in documentation](modeling_timesfm.py_docs.md)

### `input_layer`

Occurrences: 2

Context: ...     self.output_dims = output_dims          self.input_layer = nn.Linear(input_dims, hidden_dims)         self...

[View in documentation](modeling_timesfm.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...       self.mlp = TimesFmMLP(config)         self.input_layernorm = TimesFmRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_timesfm.py_docs.md)

### `input_len`

Occurrences: 5

Context: ...      for i, ts in enumerate(inputs):             input_len = ts.shape[0]             padding = torch.zeros(i...

[View in documentation](modeling_timesfm.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...erLayer"]     main_input_name = "past_values"     input_modalities = "time"     _supports_sdpa = True      @torch.no...

[View in documentation](modeling_timesfm.py_docs.md)

### `input_padding`

Occurrences: 11

Context: ...size`) of examples.         """         input_ts, input_padding, inp_freq = [], [], []          for i, ts in enum...

[View in documentation](modeling_timesfm.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_timesfm.py_docs.md)

### `input_ts`

Occurrences: 9

Context: ...of `batch_size`) of examples.         """         input_ts, input_padding, inp_freq = [], [], []          fo...

[View in documentation](modeling_timesfm.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ...         hidden_size = config.hidden_size         intermediate_size = config.intermediate_size          self.gate_pro...

[View in documentation](modeling_timesfm.py_docs.md)

### `inv_timescales`

Occurrences: 3

Context: ... 1, 1)         self.register_buffer(             "inv_timescales",             min_timescale * torch.exp(torch.ara...

[View in documentation](modeling_timesfm.py_docs.md)

### `is_causal`

Occurrences: 5

Context: ...nit__()         self.config = config         self.is_causal = True         self.attention_dropout = config.at...

[View in documentation](modeling_timesfm.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ...      min_value = torch.finfo(dtype).min if dtype.is_floating_point else torch.iinfo(dtype).min          # Handle pad...

[View in documentation](modeling_timesfm.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...ize, self.num_heads * self.head_dim)         self.k_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_timesfm.py_docs.md)

### `key_states`

Occurrences: 5

Context: ...e: nn.Module,     query_states: torch.Tensor,     key_states: torch.Tensor,     value_states: torch.Tensor,   ...

[View in documentation](modeling_timesfm.py_docs.md)

### `kv_size`

Occurrences: 1

Context: ...ize = self.num_heads * self.head_dim         self.kv_size = self.num_heads * self.head_dim         self.sca...

[View in documentation](modeling_timesfm.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...= None          return TimesFmOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_timesfm.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...""      def __init__(self, config: TimesFmConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_timesfm.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...near(intermediate_size, hidden_size)         self.layer_norm = nn.LayerNorm(normalized_shape=hidden_size, eps=...

[View in documentation](modeling_timesfm.py_docs.md)

### `log_timescale_increment`

Occurrences: 2

Context: ...num_timescales = self.embedding_dims // 2         log_timescale_increment = math.log(float(max_timescale) / float(min_times...

[View in documentation](modeling_timesfm.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...  _no_split_modules = ["TimesFmDecoderLayer"]     main_input_name = "past_values"     input_modalities = "time"    ...

[View in documentation](modeling_timesfm.py_docs.md)

### `masked_mean`

Occurrences: 3

Context: ...te the masked mean and standard deviation         masked_mean = masked_sum / num_valid_elements         masked_...

[View in documentation](modeling_timesfm.py_docs.md)

### `masked_squared_sum`

Occurrences: 2

Context: ...masked_sum = torch.sum(arr * mask, dim=1)         masked_squared_sum = torch.sum((arr * mask) ** 2, dim=1)          # ...

[View in documentation](modeling_timesfm.py_docs.md)

### `masked_std`

Occurrences: 2

Context: ...evice),             masked_var,         )         masked_std = torch.sqrt(masked_var)          return masked_m...

[View in documentation](modeling_timesfm.py_docs.md)

### `masked_sum`

Occurrences: 2

Context: ... Calculate the masked sum and squared sum         masked_sum = torch.sum(arr * mask, dim=1)         masked_squ...

[View in documentation](modeling_timesfm.py_docs.md)

### `masked_var`

Occurrences: 7

Context: ...ed_mean = masked_sum / num_valid_elements         masked_var = masked_squared_sum / num_valid_elements - maske...

[View in documentation](modeling_timesfm.py_docs.md)

### `math`

Occurrences: 3

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable, Sequence fr...

[View in documentation](modeling_timesfm.py_docs.md)

### `max_timescale`

Occurrences: 3

Context: ...     min_timescale = config.min_timescale         max_timescale = config.max_timescale         self.embedding_dim...

[View in documentation](modeling_timesfm.py_docs.md)

### `mean_outputs`

Occurrences: 8

Context: ...uts, axis=1)[:, 0 : self.horizon_len, :]          mean_outputs = full_outputs[:, :, 0]         if window_size is...

[View in documentation](modeling_timesfm.py_docs.md)

### `mean_predictions`

Occurrences: 4

Context: ...utputForPrediction(BaseModelOutput):     r"""     mean_predictions (`torch.Tensor` of shape `(batch_size, sequence_l...

[View in documentation](modeling_timesfm.py_docs.md)

### `min_timescale`

Occurrences: 4

Context: ...imesFmConfig):         super().__init__()         min_timescale = config.min_timescale         max_timescale = co...

[View in documentation](modeling_timesfm.py_docs.md)

### `min_value`

Occurrences: 3

Context: ...        # Get minimum value for the dtype         min_value = torch.finfo(dtype).min if dtype.is_floating_poi...

[View in documentation](modeling_timesfm.py_docs.md)

### `model_input`

Occurrences: 7

Context: ...t([patched_inputs, patched_pads], dim=-1)         model_input = self.input_ff_layer(concat_inputs)          # A...

[View in documentation](modeling_timesfm.py_docs.md)

### `model_output`

Occurrences: 2

Context: ...    )      def _postprocess_output(         self, model_output: torch.Tensor, stats: tuple[torch.Tensor, torch.T...

[View in documentation](modeling_timesfm.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modeling_timesfm.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutput from ...modeling_utils imp...

[View in documentation](modeling_timesfm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_timesfm.py_docs.md)

### `modular_timesfm`

Occurrences: 2

Context: ...ly generated from src/transformers/models/timesfm/modular_timesfm.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_timesfm.py_docs.md)

### `mse_loss`

Occurrences: 3

Context: ...        if future_values is not None:             mse_loss = F.mse_loss(mean_outputs, future_values)        ...

[View in documentation](modeling_timesfm.py_docs.md)

### `new_freqs`

Occurrences: 3

Context: ...not None:             new_inputs = []             new_freqs = []             for i, ts in enumerate(inputs): ...

[View in documentation](modeling_timesfm.py_docs.md)

### `new_full_ts`

Occurrences: 8

Context: ...lable first input batch forecast.                 new_full_ts = fprop_outputs[:, :-1, : self.config.patch_lengt...

[View in documentation](modeling_timesfm.py_docs.md)

### `new_inputs`

Occurrences: 3

Context: ...          if window_size is not None:             new_inputs = []             new_freqs = []             for i...

[View in documentation](modeling_timesfm.py_docs.md)

### `new_mask`

Occurrences: 3

Context: ...h_size, num_seq, feature_dim = seq.shape          new_mask: torch.BoolTensor = mask == 0          # Use argm...

[View in documentation](modeling_timesfm.py_docs.md)

### `new_ts`

Occurrences: 2

Context: ...atch_len, index of mean forecast = 0)             new_ts = fprop_outputs[:, -1, :output_patch_len, 0]     ...

[View in documentation](modeling_timesfm.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...es = "time"     _supports_sdpa = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modeling_timesfm.py_docs.md)

### `normalized_shape`

Occurrences: 1

Context: ...dden_size)         self.layer_norm = nn.LayerNorm(normalized_shape=hidden_size, eps=1e-6)      def forward(self, x, ...

[View in documentation](modeling_timesfm.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..._idx = layer_idx          self.num_heads = config.num_attention_heads         self.hidden_size = config.hidden_size    ...

[View in documentation](modeling_timesfm.py_docs.md)

### `num_decode_patches`

Occurrences: 2

Context: ...t_patch_len = self.config.horizon_length          num_decode_patches = (self.horizon_len + output_patch_len - 1) // ou...

[View in documentation](modeling_timesfm.py_docs.md)

### `num_embeddings`

Occurrences: 1

Context: ...e,         )         self.freq_emb = nn.Embedding(num_embeddings=config.freq_size, embedding_dim=config.hidden_siz...

[View in documentation](modeling_timesfm.py_docs.md)

### `num_front_pad`

Occurrences: 3

Context: ... if input_len < self.context_len:                 num_front_pad = self.context_len - input_len                 ts...

[View in documentation](modeling_timesfm.py_docs.md)

### `num_heads`

Occurrences: 7

Context: ...         self.layer_idx = layer_idx          self.num_heads = config.num_attention_heads         self.hidden_...

[View in documentation](modeling_timesfm.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         if self.config.use_positional...

[View in documentation](modeling_timesfm.py_docs.md)

### `num_seq`

Occurrences: 3

Context: ...shifted sequence.         """         batch_size, num_seq, feature_dim = seq.shape          new_mask: torch...

[View in documentation](modeling_timesfm.py_docs.md)

### `num_timescales`

Occurrences: 3

Context: ...self.embedding_dims = config.hidden_size          num_timescales = self.embedding_dims // 2         log_timescale_...

[View in documentation](modeling_timesfm.py_docs.md)

### `num_valid_elements`

Occurrences: 8

Context: ... # Calculate the number of valid elements         num_valid_elements = torch.sum(mask, dim=1)         num_valid_elemen...

[View in documentation](modeling_timesfm.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...ize, self.num_heads * self.head_dim)         self.o_proj = nn.Linear(self.num_heads * self.head_dim, self....

[View in documentation](modeling_timesfm.py_docs.md)

### `output_attentions`

Occurrences: 16

Context: ...h.Tensor,         paddings: torch.Tensor,         output_attentions: bool = False,     ) -> tuple[Optional[torch.Tens...

[View in documentation](modeling_timesfm.py_docs.md)

### `output_dims`

Occurrences: 7

Context: ...      def __init__(self, input_dims, hidden_dims, output_dims):         super().__init__()         self.input_d...

[View in documentation](modeling_timesfm.py_docs.md)

### `output_hidden_states`

Occurrences: 11

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,     ) -> TimesFmOutput:         r"...

[View in documentation](modeling_timesfm.py_docs.md)

### `output_layer`

Occurrences: 2

Context: ...         self.activation = nn.SiLU()         self.output_layer = nn.Linear(hidden_dims, output_dims)         sel...

[View in documentation](modeling_timesfm.py_docs.md)

### `output_patch_len`

Occurrences: 7

Context: ...e[1]} + {self.horizon_len}"             )         output_patch_len = self.config.horizon_length          num_decode_...

[View in documentation](modeling_timesfm.py_docs.md)

### `output_ts`

Occurrences: 5

Context: ... transformer."""          # B x N x (H.Q)         output_ts = self.horizon_ff_layer(model_output)          # ...

[View in documentation](modeling_timesfm.py_docs.md)

### `pad_sum`

Occurrences: 2

Context: ...row_sum == 0, arr.shape[1] - 1, indices)          pad_sum = torch.sum(1 - padding, dim=2)         patch_ind...

[View in documentation](modeling_timesfm.py_docs.md)

### `pad_val`

Occurrences: 3

Context: ...where(             torch.abs(inputs - self.config.pad_val) < self.config.tolerance,             torch.tenso...

[View in documentation](modeling_timesfm.py_docs.md)

### `past_values`

Occurrences: 11

Context: ... = ["TimesFmDecoderLayer"]     main_input_name = "past_values"     input_modalities = "time"     _supports_sdpa...

[View in documentation](modeling_timesfm.py_docs.md)

### `past_values_padding`

Occurrences: 4

Context: ... self,         past_values: torch.Tensor,         past_values_padding: torch.LongTensor,         freq: torch.Tensor,   ...

[View in documentation](modeling_timesfm.py_docs.md)

### `patch_indices`

Occurrences: 3

Context: ...  pad_sum = torch.sum(1 - padding, dim=2)         patch_indices = _get_patch_index(pad_sum)         bidxs = torch...

[View in documentation](modeling_timesfm.py_docs.md)

### `patch_length`

Occurrences: 5

Context: ...mResidualBlock(             input_dims=2 * config.patch_length,             output_dims=config.hidden_size,     ...

[View in documentation](modeling_timesfm.py_docs.md)

### `patched_inputs`

Occurrences: 11

Context: ...ncy)         bsize = past_values.shape[0]         patched_inputs = past_values.view(bsize, -1, self.config.patch_l...

[View in documentation](modeling_timesfm.py_docs.md)

### `patched_padding`

Occurrences: 4

Context: ...added even if there is at least one zero.         patched_padding = torch.min(patched_pads, dim=-1)[0]  # Get the v...

[View in documentation](modeling_timesfm.py_docs.md)

### `patched_pads`

Occurrences: 12

Context: ...rd_transform(         self, inputs: torch.Tensor, patched_pads: torch.Tensor     ) -> tuple[torch.Tensor, tuple[...

[View in documentation](modeling_timesfm.py_docs.md)

### `point_forecast_conv`

Occurrences: 1

Context: ...requency_input, return_dict=True)         >>>     point_forecast_conv = outputs.mean_predictions         >>>     quanti...

[View in documentation](modeling_timesfm.py_docs.md)

### `pos_emb`

Occurrences: 6

Context: ...self.config.use_positional_embedding:             pos_emb = self.position_emb(model_input.shape[1])        ...

[View in documentation](modeling_timesfm.py_docs.md)

### `position_emb`

Occurrences: 2

Context: ...config.use_positional_embedding:             self.position_emb = TimesFmPositionalEmbedding(config=config)      ...

[View in documentation](modeling_timesfm.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def _forward_transform(         self, inpu...

[View in documentation](modeling_timesfm.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_timesfm.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...eter(torch.empty((self.head_dim,)))          self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_timesfm.py_docs.md)

### `q_size`

Occurrences: 1

Context: ...    self.head_dim = config.head_dim          self.q_size = self.num_heads * self.head_dim         self.kv_...

[View in documentation](modeling_timesfm.py_docs.md)

### `quantile_forecast_conv`

Occurrences: 1

Context: ...t_conv = outputs.mean_predictions         >>>     quantile_forecast_conv = outputs.full_predictions         ```         ""...

[View in documentation](modeling_timesfm.py_docs.md)

### `quantile_loss`

Occurrences: 2

Context: ...mse_loss(mean_outputs, future_values)             quantile_loss = self._quantile_loss(full_outputs[:, :, 1:], fut...

[View in documentation](modeling_timesfm.py_docs.md)

### `query_states`

Occurrences: 7

Context: ...ger_attention_forward(     module: nn.Module,     query_states: torch.Tensor,     key_states: torch.Tensor,     ...

[View in documentation](modeling_timesfm.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...scale)) / max(num_timescales - 1, 1)         self.register_buffer(             "inv_timescales",             min_ti...

[View in documentation](modeling_timesfm.py_docs.md)

### `residual_layer`

Occurrences: 2

Context: ... nn.Linear(hidden_dims, output_dims)         self.residual_layer = nn.Linear(input_dims, output_dims)      def for...

[View in documentation](modeling_timesfm.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...past_values=forecast_input, freq=frequency_input, return_dict=True)         >>>     point_forecast_conv = outpu...

[View in documentation](modeling_timesfm.py_docs.md)

### `return_forecast_on_context`

Occurrences: 4

Context: ...recast_context_len: Optional[int] = None,         return_forecast_on_context: bool = False,         truncate_negative: bool = ...

[View in documentation](modeling_timesfm.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...m = TimesFmRMSNorm(config.hidden_size, eps=config.rms_norm_eps)      def forward(         self,         hidden_s...

[View in documentation](modeling_timesfm.py_docs.md)

### `row_sum`

Occurrences: 2

Context: ...ax((arr >= 3).to(torch.int32), dim=1)             row_sum = (arr >= 3).to(torch.int32).sum(dim=1)          ...

[View in documentation](modeling_timesfm.py_docs.md)

### `scaled_time`

Occurrences: 3

Context: ...imensional, got shape {position.shape}")          scaled_time = position.view(*position.shape, 1) * self.inv_ti...

[View in documentation](modeling_timesfm.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...x: int):         super().__init__()          self.self_attn = TimesFmAttention(config, layer_idx=layer_idx)  ...

[View in documentation](modeling_timesfm.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...cale_increment),         )      def forward(self, seq_length=None, position=None):         """Generates a Tens...

[View in documentation](modeling_timesfm.py_docs.md)

### `sequence_length`

Occurrences: 12

Context: ...redictions (`torch.Tensor` of shape `(batch_size, sequence_length)`):         The mean predictions of the time seri...

[View in documentation](modeling_timesfm.py_docs.md)

### `shifted_idx`

Occurrences: 2

Context: ...indices for each element in each sequence         shifted_idx = (idx_range - indices[:, None, None]) % num_seq ...

[View in documentation](modeling_timesfm.py_docs.md)

### `shifted_seq`

Occurrences: 2

Context: ...her values from seq using shifted indices         shifted_seq = seq.gather(1, shifted_idx)          return shif...

[View in documentation](modeling_timesfm.py_docs.md)

### `simple_eager_attention_forward`

Occurrences: 2

Context: ....embedding_dims % 2))         return signal   def simple_eager_attention_forward(     module: nn.Module,     query_states: torch.T...

[View in documentation](modeling_timesfm.py_docs.md)

### `smoothed_arr`

Occurrences: 3

Context: ...nvolution to calculate the moving average         smoothed_arr = F.conv1d(arr_padded.view(1, 1, -1), kernel.view...

[View in documentation](modeling_timesfm.py_docs.md)

### `step_index`

Occurrences: 2

Context: ...ut_patch_len - 1) // output_patch_len         for step_index in range(num_decode_patches):             current...

[View in documentation](modeling_timesfm.py_docs.md)

### `torch`

Occurrences: 148

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_timesfm.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn import torch.nn.functional as F  from ... i...

[View in documentation](modeling_timesfm.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... Union  import torch import torch.nn as nn import torch.nn.functional as F  from ... import initialization as init from...

[View in documentation](modeling_timesfm.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/timesfm/modular_timesfm.py. #             ...

[View in documentation](modeling_timesfm.py_docs.md)

### `truncate_negative`

Occurrences: 3

Context: ...return_forecast_on_context: bool = False,         truncate_negative: bool = False,         output_attentions: Optiona...

[View in documentation](modeling_timesfm.py_docs.md)

### `typing`

Occurrences: 1

Context: ..., Sequence from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_timesfm.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...nitialization as init from ...integrations import use_kernel_forward_from_hub from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_timesfm.py_docs.md)

### `use_positional_embedding`

Occurrences: 2

Context: ..._hidden_layers)]         )         if self.config.use_positional_embedding:             self.position_emb = TimesFmPositiona...

[View in documentation](modeling_timesfm.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ize, self.num_heads * self.head_dim)         self.v_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_timesfm.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...: torch.Tensor,     key_states: torch.Tensor,     value_states: torch.Tensor,     attention_mask: Optional[torch...

[View in documentation](modeling_timesfm.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_timesfm.py_docs.md)

### `window_size`

Occurrences: 9

Context: ...quence[Union[torch.Tensor, int]]] = None,         window_size: Optional[int] = None,         future_values: Opt...

[View in documentation](modeling_timesfm.py_docs.md)

