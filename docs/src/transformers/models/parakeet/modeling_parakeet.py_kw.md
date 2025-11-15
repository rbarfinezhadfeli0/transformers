# Keywords: modeling_parakeet.py

**File**: `src/transformers/models/parakeet/modeling_parakeet.py`
**Keywords extracted**: 216

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_parakeet.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...put, CausalLMOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_parakeet.py_docs.md)

### `AutoProcessor`

Occurrences: 6

Context: ...   ```python         >>> from transformers import AutoProcessor, ParakeetEncoder         >>> from datasets import...

[View in documentation](modeling_parakeet.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, CausalLMOutput from ...modeling_utils import ALL...

[View in documentation](modeling_parakeet.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...License.  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_parakeet.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ... the `eos_token_id`.         logits (`tuple(torch.FloatTensor)` *optional*, returned when `output_logits=True`)...

[View in documentation](modeling_parakeet.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_parakeet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_parakeet.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...r encoder_layer in self.layers:             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_parakeet.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...ard(config)          self.norm_feed_forward1 = nn.LayerNorm(config.hidden_size)         self.norm_self_att = ...

[View in documentation](modeling_parakeet.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...keet models.      Args:         sequences (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_parakeet.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_t...

[View in documentation](modeling_parakeet.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...         # define layers         self.layers = nn.ModuleList()         self.layers.append(             nn.Conv...

[View in documentation](modeling_parakeet.py_docs.md)

### `NeMo`

Occurrences: 2

Context: ...0.0s             # see: https://github.com/NVIDIA-NeMo/NeMo/blob/8cfedd7203462cb251a914e700e560544427756...

[View in documentation](modeling_parakeet.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_parakeet.py_docs.md)

### `ParakeetCTCConfig`

Occurrences: 5

Context: ..._model_inputs from .configuration_parakeet import ParakeetCTCConfig, ParakeetEncoderConfig   @dataclass @auto_docstri...

[View in documentation](modeling_parakeet.py_docs.md)

### `ParakeetEncoder`

Occurrences: 5

Context: ...uggingface.co/papers/2305.05084).     """ ) class ParakeetEncoder(ParakeetPreTrainedModel):     config: ParakeetEnc...

[View in documentation](modeling_parakeet.py_docs.md)

### `ParakeetEncoderAttention`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class ParakeetEncoderAttention(nn.Module):     """Multi-head attention with rela...

[View in documentation](modeling_parakeet.py_docs.md)

### `ParakeetEncoderBlock`

Occurrences: 4

Context: ...den_states)          return hidden_states   class ParakeetEncoderBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_parakeet.py_docs.md)

### `ParakeetEncoderConfig`

Occurrences: 10

Context: ....configuration_parakeet import ParakeetCTCConfig, ParakeetEncoderConfig   @dataclass @auto_docstring(     custom_intro=""...

[View in documentation](modeling_parakeet.py_docs.md)

### `ParakeetEncoderConvolutionModule`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class ParakeetEncoderConvolutionModule(nn.Module):     def __init__(self, config: Parake...

[View in documentation](modeling_parakeet.py_docs.md)

### `ParakeetEncoderEncoderConfig`

Occurrences: 1

Context: ... module_config is None:             # e.g. using `ParakeetEncoderEncoderConfig` in src/transformers/models/parakeet_encoder/conf...

[View in documentation](modeling_parakeet.py_docs.md)

### `ParakeetEncoderFeedForward`

Occurrences: 3

Context: ...n pos_embed.to(dtype=hidden_states.dtype)   class ParakeetEncoderFeedForward(nn.Module):     def __init__(self, config: Parake...

[View in documentation](modeling_parakeet.py_docs.md)

### `ParakeetEncoderModelOutput`

Occurrences: 2

Context: ...preserved in the model's forward.     """ ) class ParakeetEncoderModelOutput(BaseModelOutput):     attention_mask: Optional[to...

[View in documentation](modeling_parakeet.py_docs.md)

### `ParakeetEncoderRelPositionalEncoding`

Occurrences: 2

Context: ...ntion_mask: Optional[torch.Tensor] = None   class ParakeetEncoderRelPositionalEncoding(nn.Module):     """Relative positional encoding f...

[View in documentation](modeling_parakeet.py_docs.md)

### `ParakeetEncoderSubsamplingConv2D`

Occurrences: 2

Context: ...n_length)         return attention_scores   class ParakeetEncoderSubsamplingConv2D(nn.Module):     def __init__(self, config: Parake...

[View in documentation](modeling_parakeet.py_docs.md)

### `ParakeetForCTC`

Occurrences: 6

Context: ...mporal Classification (CTC) head.     """ ) class ParakeetForCTC(ParakeetPreTrainedModel):     config: ParakeetCTC...

[View in documentation](modeling_parakeet.py_docs.md)

### `ParakeetGenerateOutput`

Occurrences: 3

Context: ...ntion_mask else None         )   @dataclass class ParakeetGenerateOutput(ModelOutput):     """     Outputs of Parakeet mod...

[View in documentation](modeling_parakeet.py_docs.md)

### `ParakeetPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class ParakeetPreTrainedModel(PreTrainedModel):     config: ParakeetCTCConfig  ...

[View in documentation](modeling_parakeet.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_parakeet.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax)             at each generation step. Tuple of `t...

[View in documentation](modeling_parakeet.py_docs.md)

### `TransformersKwargs`

Occurrences: 7

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_parakeet.py_docs.md)

### `Unpack`

Occurrences: 7

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_parakeet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...> self.max_position_embeddings:             raise ValueError(                 f"Sequence Length: {seq_length} ...

[View in documentation](modeling_parakeet.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...sor  # fix linting for `register_buffer`      def __init__(self, config: ParakeetEncoderConfig, device=None)...

[View in documentation](modeling_parakeet.py_docs.md)

### `_get_output_attention_mask`

Occurrences: 3

Context: ...      return lengths.to(dtype=torch.int)      def _get_output_attention_mask(self, attention_mask: torch.Tensor, target_length...

[View in documentation](modeling_parakeet.py_docs.md)

### `_get_output_length`

Occurrences: 2

Context: ...t_length, config.hidden_size, bias=True)      def _get_output_length(self, input_lengths: torch.Tensor, conv_layer: nn...

[View in documentation](modeling_parakeet.py_docs.md)

### `_get_subsampling_output_length`

Occurrences: 3

Context: ...ormal_(module.bias_v, mean=0.0, std=std)      def _get_subsampling_output_length(self, input_lengths: torch.Tensor):         encod...

[View in documentation](modeling_parakeet.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...derAttention,     }      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_parakeet.py_docs.md)

### `_rel_shift`

Occurrences: 2

Context: ...ates.permute(0, 2, 3, 1)         matrix_bd = self._rel_shift(matrix_bd)         matrix_bd = matrix_bd[..., :se...

[View in documentation](modeling_parakeet.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...en_size, bias=config.attention_bias)         self.activation_dropout = config.activation_dropout      def forward(self...

[View in documentation](modeling_parakeet.py_docs.md)

### `add_pad`

Occurrences: 2

Context: ...all_paddings = (kernel_size - 1) // 2 * 2         add_pad = all_paddings - kernel_size         lengths = in...

[View in documentation](modeling_parakeet.py_docs.md)

### `all_masked_rows`

Occurrences: 2

Context: ...       if attention_mask is not None:             all_masked_rows = torch.all(~attention_mask, dim=-1)             ...

[View in documentation](modeling_parakeet.py_docs.md)

### `all_paddings`

Occurrences: 2

Context: ...log2(encoder_config.subsampling_factor))          all_paddings = (kernel_size - 1) // 2 * 2         add_pad = al...

[View in documentation](modeling_parakeet.py_docs.md)

### `attention_bias`

Occurrences: 6

Context: ...idden_size, config.intermediate_size, bias=config.attention_bias)         self.activation = ACT2FN[config.hidden_a...

[View in documentation](modeling_parakeet.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_parakeet.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ates).view(hidden_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_parakeet.py_docs.md)

### `attention_mask`

Occurrences: 55

Context: ... ParakeetEncoderModelOutput(BaseModelOutput):     attention_mask: Optional[torch.Tensor] = None   class ParakeetEn...

[View in documentation](modeling_parakeet.py_docs.md)

### `attention_scores`

Occurrences: 9

Context: ...tn_output, attn_weights      def _rel_shift(self, attention_scores):         """Relative position shift for Shaw et ...

[View in documentation](modeling_parakeet.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_parakeet.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_parakeet.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import ch...

[View in documentation](modeling_parakeet.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...eTrainedModel):     config: ParakeetCTCConfig     base_model_prefix = "model"     main_input_name = "input_features" ...

[View in documentation](modeling_parakeet.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...e(**inputs)         >>> transcription = processor.batch_decode(predicted_ids, skip_special_tokens=True)         ...

[View in documentation](modeling_parakeet.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...states.transpose(1, 2)          # GLU mechanism, (batch_size, 2*channel, dim)         hidden_states = self.poi...

[View in documentation](modeling_parakeet.py_docs.md)

### `bias_u`

Occurrences: 3

Context: ...False)         # global content bias         self.bias_u = nn.Parameter(torch.zeros(config.num_attention_h...

[View in documentation](modeling_parakeet.py_docs.md)

### `bias_v`

Occurrences: 3

Context: ...m))         # global positional bias         self.bias_v = nn.Parameter(torch.zeros(config.num_attention_h...

[View in documentation](modeling_parakeet.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ... ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_parakeet.py_docs.md)

### `cast_column`

Occurrences: 3

Context: ... "clean", split="validation")         >>> ds = ds.cast_column("audio", Audio(sampling_rate=processor.feature_ex...

[View in documentation](modeling_parakeet.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_parakeet.py_docs.md)

### `channel_mask`

Occurrences: 2

Context: ...q_length = hidden_states.shape[2]                 channel_mask = (                     torch.arange(current_seq_...

[View in documentation](modeling_parakeet.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import check_model_inputs from .configuration_parakeet import ParakeetCTCCo...

[View in documentation](modeling_parakeet.py_docs.md)

### `class`

Occurrences: 11

Context: ...s not preserved in the model's forward.     """ ) class ParakeetEncoderModelOutput(BaseModelOutput):     ...

[View in documentation](modeling_parakeet.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_parakeet.py_docs.md)

### `configuration_parakeet`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_parakeet import ParakeetCTCConfig, ParakeetEncoderConfig  ...

[View in documentation](modeling_parakeet.py_docs.md)

### `configuration_parakeet_encoder`

Occurrences: 1

Context: ...nfig` in src/transformers/models/parakeet_encoder/configuration_parakeet_encoder.py             kernel_size = config.conv_kernel_s...

[View in documentation](modeling_parakeet.py_docs.md)

### `conv_kernel_size`

Occurrences: 1

Context: ...akeet_encoder.py             kernel_size = config.conv_kernel_size             self.activation = ACT2FN[getattr(conf...

[View in documentation](modeling_parakeet.py_docs.md)

### `conv_layer`

Occurrences: 6

Context: ..._output_length(self, input_lengths: torch.Tensor, conv_layer: nn.Conv2d):         if hasattr(conv_layer, "stri...

[View in documentation](modeling_parakeet.py_docs.md)

### `conv_output`

Occurrences: 2

Context: ...den_states = hidden_states + attn_output          conv_output = self.conv(self.norm_conv(hidden_states), attent...

[View in documentation](modeling_parakeet.py_docs.md)

### `convolution_bias`

Occurrences: 3

Context: ..., kernel_size=1, stride=1, padding=0, bias=config.convolution_bias         )         self.depthwise_conv = nn.Conv1d...

[View in documentation](modeling_parakeet.py_docs.md)

### `ctc_head`

Occurrences: 2

Context: ... consistent with NeMO decoding layer         self.ctc_head = nn.Conv1d(config.encoder_config.hidden_size, co...

[View in documentation](modeling_parakeet.py_docs.md)

### `ctc_loss`

Occurrences: 2

Context: ... labels.masked_select(labels_mask)              # ctc_loss doesn't support fp16             log_probs = nn.f...

[View in documentation](modeling_parakeet.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 1

Context: ...ken_id,                     reduction=self.config.ctc_loss_reduction,                     zero_infinity=self.config.ct...

[View in documentation](modeling_parakeet.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 1

Context: ...on,                     zero_infinity=self.config.ctc_zero_infinity,                 )          return CausalLMOutput...

[View in documentation](modeling_parakeet.py_docs.md)

### `current_lengths`

Occurrences: 4

Context: ...dden_states = input_features.unsqueeze(1)         current_lengths = attention_mask.sum(-1) if attention_mask is not...

[View in documentation](modeling_parakeet.py_docs.md)

### `current_seq_length`

Occurrences: 2

Context: ...ut_length(current_lengths, layer)                 current_seq_length = hidden_states.shape[2]                 channel_...

[View in documentation](modeling_parakeet.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...etEncoderConfig   @dataclass @auto_docstring(     custom_intro="""     Extends [~modeling_outputs.BaseModelOutpu...

[View in documentation](modeling_parakeet.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_parakeet.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_parakeet.py_docs.md)

### `datasets`

Occurrences: 3

Context: ...t AutoProcessor, ParakeetEncoder         >>> from datasets import load_dataset, Audio          >>> model_id ...

[View in documentation](modeling_parakeet.py_docs.md)

### `depthwise_conv`

Occurrences: 2

Context: ...as=config.convolution_bias         )         self.depthwise_conv = nn.Conv1d(             channels,             ch...

[View in documentation](modeling_parakeet.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...ed = position_ids[None, None, :].float()          device_type = (             hidden_states.device.type        ...

[View in documentation](modeling_parakeet.py_docs.md)

### `dropout_positions`

Occurrences: 3

Context: ...       self.dropout = config.dropout         self.dropout_positions = config.dropout_positions         self.layerdrop...

[View in documentation](modeling_parakeet.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...lse             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_parakeet.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_parakeet.py_docs.md)

### `encode_positions`

Occurrences: 2

Context: ...keetEncoderSubsamplingConv2D(config)         self.encode_positions = ParakeetEncoderRelPositionalEncoding(config)   ...

[View in documentation](modeling_parakeet.py_docs.md)

### `encoder_config`

Occurrences: 7

Context: ...ength(self, input_lengths: torch.Tensor):         encoder_config = self.config.encoder_config if isinstance(self.c...

[View in documentation](modeling_parakeet.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...n_mask = attention_mask.unsqueeze(1)          for encoder_layer in self.layers:             # add LayerDrop (see ...

[View in documentation](modeling_parakeet.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ... = processor(ds[0]["audio"]["array"])         >>> encoder_outputs = encoder(**inputs)          >>> print(encoder_ou...

[View in documentation](modeling_parakeet.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...        if all batches finished early due to the `eos_token_id`.         logits (`tuple(torch.FloatTensor)` *opt...

[View in documentation](modeling_parakeet.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...ast_column("audio", Audio(sampling_rate=processor.feature_extractor.sampling_rate))          >>> inputs = processor(d...

[View in documentation](modeling_parakeet.py_docs.md)

### `flattened_targets`

Occurrences: 2

Context: ... target_lengths = labels_mask.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              ...

[View in documentation](modeling_parakeet.py_docs.md)

### `forward`

Occurrences: 11

Context: ...e sequence length is not preserved in the model's forward.     """ ) class ParakeetEncoderModelOutput(BaseM...

[View in documentation](modeling_parakeet.py_docs.md)

### `from`

Occurrences: 24

Context: ...#           This file was automatically generated from src/transformers/models/parakeet/modular_parakeet...

[View in documentation](modeling_parakeet.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...t-ctc-1.1b"         >>> processor = AutoProcessor.from_pretrained(model_id)         >>> encoder = ParakeetEncoder.f...

[View in documentation](modeling_parakeet.py_docs.md)

### `generate`

Occurrences: 2

Context: ...tentions,         )      @torch.no_grad()     def generate(         self,         input_features: torch.Tens...

[View in documentation](modeling_parakeet.py_docs.md)

### `generated_length`

Occurrences: 2

Context: ...ch.FloatTensor` of shape `(batch_size, num_heads, generated_length, sequence_length)`.         hidden_states (`tuple...

[View in documentation](modeling_parakeet.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...the library             std = getattr(self.config.get_text_config(), "initializer_range", 0.02)          if isinsta...

[View in documentation](modeling_parakeet.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ... = None):         super().__init__()         self.gradient_checkpointing = False          self.feed_forward1 = ParakeetEnc...

[View in documentation](modeling_parakeet.py_docs.md)

### `head_dim`

Occurrences: 19

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](modeling_parakeet.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...ion_bias)         self.activation = ACT2FN[config.hidden_act]         self.linear2 = nn.Linear(config.intermed...

[View in documentation](modeling_parakeet.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...     batch_size, seq_length = input_shape         hidden_shape = (batch_size, seq_length, -1, self.head_dim)    ...

[View in documentation](modeling_parakeet.py_docs.md)

### `hidden_size`

Occurrences: 20

Context: ...      ** (                 torch.arange(0, config.hidden_size, 2, dtype=torch.int64).to(device=device, dtype=to...

[View in documentation](modeling_parakeet.py_docs.md)

### `hidden_states`

Occurrences: 98

Context: ...alse)      @torch.no_grad()     def forward(self, hidden_states: torch.Tensor):         seq_length = hidden_state...

[View in documentation](modeling_parakeet.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_parakeet.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...weights(module)          if hasattr(self.config, "initializer_range"):             std = self.config.initializer_rang...

[View in documentation](modeling_parakeet.py_docs.md)

### `input_features`

Occurrences: 12

Context: ...      return input_lengths      def forward(self, input_features: torch.Tensor, attention_mask: torch.Tensor = Non...

[View in documentation](modeling_parakeet.py_docs.md)

### `input_lengths`

Occurrences: 8

Context: ...ize, bias=True)      def _get_output_length(self, input_lengths: torch.Tensor, conv_layer: nn.Conv2d):         if...

[View in documentation](modeling_parakeet.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...model"     main_input_name = "input_features"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modeling_parakeet.py_docs.md)

### `input_scale`

Occurrences: 2

Context: ...  self.layerdrop = config.layerdrop          self.input_scale = math.sqrt(config.hidden_size) if config.scale_i...

[View in documentation](modeling_parakeet.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         batch_size, se...

[View in documentation](modeling_parakeet.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...lf.linear1 = nn.Linear(config.hidden_size, config.intermediate_size, bias=config.attention_bias)         self.activat...

[View in documentation](modeling_parakeet.py_docs.md)

### `inv_freq`

Occurrences: 5

Context: ...elative positional encoding for Parakeet."""      inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_parakeet.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ..._length, -1, device=hidden_states.device)         inv_freq_expanded = (             self.inv_freq[None, :, None].floa...

[View in documentation](modeling_parakeet.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = False          self.q_proj = nn.Linear(        ...

[View in documentation](modeling_parakeet.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_parakeet.py_docs.md)

### `kernel_size`

Occurrences: 22

Context: ...)         channels = config.hidden_size         # kernel_size should be an odd number for 'SAME' padding       ...

[View in documentation](modeling_parakeet.py_docs.md)

### `key_states`

Occurrences: 5

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_parakeet.py_docs.md)

### `labels_mask`

Occurrences: 3

Context: ...         # when not being attended to             labels_mask = labels != self.config.pad_token_id             ...

[View in documentation](modeling_parakeet.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...oder(**inputs)          >>> print(encoder_outputs.last_hidden_state.shape)         ```         """          hidden_st...

[View in documentation](modeling_parakeet.py_docs.md)

### `layer_idx`

Occurrences: 7

Context: ...def __init__(self, config: ParakeetEncoderConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_parakeet.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 3

Context: ...       >>> ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         >>> ds = d...

[View in documentation](modeling_parakeet.py_docs.md)

### `load_dataset`

Occurrences: 6

Context: ... ParakeetEncoder         >>> from datasets import load_dataset, Audio          >>> model_id = "nvidia/parakeet-c...

[View in documentation](modeling_parakeet.py_docs.md)

### `log_probs`

Occurrences: 2

Context: ...      # ctc_loss doesn't support fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype...

[View in documentation](modeling_parakeet.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...upport fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype=torch.float32).transpose(0,...

[View in documentation](modeling_parakeet.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...matrix_bd = matrix_bd.masked_fill_(attention_mask.logical_not(), float("-inf"))          # will compute matrix_...

[View in documentation](modeling_parakeet.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...keetCTCConfig     base_model_prefix = "model"     main_input_name = "input_features"     input_modalities = "audio"...

[View in documentation](modeling_parakeet.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...dim=-1)             hidden_states = hidden_states.masked_fill(all_masked_rows, 0.0)          # 1D Depthwise Con...

[View in documentation](modeling_parakeet.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...h float("-inf")             matrix_bd = matrix_bd.masked_fill_(attention_mask.logical_not(), float("-inf"))     ...

[View in documentation](modeling_parakeet.py_docs.md)

### `masked_select`

Occurrences: 1

Context: ...sk.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              # ctc_loss doesn't supp...

[View in documentation](modeling_parakeet.py_docs.md)

### `math`

Occurrences: 4

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_parakeet.py_docs.md)

### `matrix_ac`

Occurrences: 1

Context: ...cal_not(), float("-inf"))          # will compute matrix_ac - terms (a) and (c) - and add matrix_bd         a...

[View in documentation](modeling_parakeet.py_docs.md)

### `matrix_bd`

Occurrences: 11

Context: ...lf.head_dim)          # terms (b) and (d)         matrix_bd = query_states_with_bias_v @ relative_key_states....

[View in documentation](modeling_parakeet.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...ovided, otherwise use max length in batch         max_length = target_length if target_length is not None else...

[View in documentation](modeling_parakeet.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...on step. Tuple of `torch.FloatTensor` with up to `max_new_tokens` elements (one element for             each gener...

[View in documentation](modeling_parakeet.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...ce=None):         super().__init__()         self.max_position_embeddings = config.max_position_embeddings         base = 1...

[View in documentation](modeling_parakeet.py_docs.md)

### `model_id`

Occurrences: 9

Context: ... datasets import load_dataset, Audio          >>> model_id = "nvidia/parakeet-ctc-1.1b"         >>> processo...

[View in documentation](modeling_parakeet.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_parakeet.py_docs.md)

### `modeling_outputs`

Occurrences: 2

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, CausalLMOutput from ...mo...

[View in documentation](modeling_parakeet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ts import BaseModelOutput, CausalLMOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_parakeet.py_docs.md)

### `modular_parakeet`

Occurrences: 2

Context: ...y generated from src/transformers/models/parakeet/modular_parakeet.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_parakeet.py_docs.md)

### `module_config`

Occurrences: 5

Context: ...def __init__(self, config: ParakeetEncoderConfig, module_config=None):         """         Args:             conf...

[View in documentation](modeling_parakeet.py_docs.md)

### `multi_head_attention`

Occurrences: 1

Context: ...05444277561/nemo/collections/asr/parts/submodules/multi_head_attention.py#L320-L340             # we rather went for a s...

[View in documentation](modeling_parakeet.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ..., 2)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_parakeet.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...nv_freq", inv_freq, persistent=False)      @torch.no_grad()     def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_parakeet.py_docs.md)

### `norm_conv`

Occurrences: 2

Context: ...t = nn.LayerNorm(config.hidden_size)         self.norm_conv = nn.LayerNorm(config.hidden_size)         self.n...

[View in documentation](modeling_parakeet.py_docs.md)

### `norm_out`

Occurrences: 2

Context: ...2 = nn.LayerNorm(config.hidden_size)         self.norm_out = nn.LayerNorm(config.hidden_size)      def forwa...

[View in documentation](modeling_parakeet.py_docs.md)

### `norm_self_att`

Occurrences: 2

Context: ...1 = nn.LayerNorm(config.hidden_size)         self.norm_self_att = nn.LayerNorm(config.hidden_size)         self.n...

[View in documentation](modeling_parakeet.py_docs.md)

### `normalized_hidden_states`

Occurrences: 2

Context: ...former architecture uses a factor of 0.5          normalized_hidden_states = self.norm_self_att(hidden_states)         attn_...

[View in documentation](modeling_parakeet.py_docs.md)

### `num_attention_heads`

Occurrences: 11

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_parakeet.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...face.co/papers/1901.02860."""         batch_size, num_heads, query_length, position_length = attention_scores...

[View in documentation](modeling_parakeet.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )          self.post_init()      @auto_...

[View in documentation](modeling_parakeet.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_parakeet.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_parakeet.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...adding = (self.kernel_size - 1) // 2         self.num_layers = int(math.log2(config.subsampling_factor))      ...

[View in documentation](modeling_parakeet.py_docs.md)

### `num_mel_bins`

Occurrences: 1

Context: ...rs.append(nn.ReLU())          out_length = config.num_mel_bins // (self.stride**self.num_layers)         self.li...

[View in documentation](modeling_parakeet.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_parakeet.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ion_mask if attention_mask is not None else torch.ones_like(input_features, dtype=torch.long)             )  ...

[View in documentation](modeling_parakeet.py_docs.md)

### `out_length`

Occurrences: 2

Context: ...           self.layers.append(nn.ReLU())          out_length = config.num_mel_bins // (self.stride**self.num_l...

[View in documentation](modeling_parakeet.py_docs.md)

### `output_attention_mask`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attention_mask: Optional[bool] = None,         **kwargs: Unpack[...

[View in documentation](modeling_parakeet.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...(torch.FloatTensor))`, *optional*, returned when `output_attentions=True`):             Tuple (one element for each g...

[View in documentation](modeling_parakeet.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...(torch.FloatTensor))`, *optional*, returned when `output_hidden_states=True`):             Tuple (one element for each g...

[View in documentation](modeling_parakeet.py_docs.md)

### `output_lengths`

Occurrences: 5

Context: ...       stride = conv_layer.stride[0]              output_lengths = (input_lengths + padding[0] + padding[1] - kern...

[View in documentation](modeling_parakeet.py_docs.md)

### `output_logits`

Occurrences: 1

Context: ...le(torch.FloatTensor)` *optional*, returned when `output_logits=True`):             Unprocessed prediction scores...

[View in documentation](modeling_parakeet.py_docs.md)

### `output_mask`

Occurrences: 3

Context: ...       if attention_mask is not None:             output_mask = self._get_output_attention_mask(attention_mask,...

[View in documentation](modeling_parakeet.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...o             labels_mask = labels != self.config.pad_token_id             target_lengths = labels_mask.sum(-1) ...

[View in documentation](modeling_parakeet.py_docs.md)

### `parakeet_encoder`

Occurrences: 1

Context: ...tEncoderEncoderConfig` in src/transformers/models/parakeet_encoder/configuration_parakeet_encoder.py             ker...

[View in documentation](modeling_parakeet.py_docs.md)

### `pos_embed`

Occurrences: 5

Context: ...             # interleave sin and cos             pos_embed = torch.stack([sin, cos], dim=-1)             pos...

[View in documentation](modeling_parakeet.py_docs.md)

### `position_embeddings`

Occurrences: 10

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[torch.Tensor],         attention_mask: ...

[View in documentation](modeling_parakeet.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...max_position_embeddings}."             )          position_ids = torch.arange(seq_length - 1, -seq_length, -1, d...

[View in documentation](modeling_parakeet.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...-1, 1).to(hidden_states.device)         )         position_ids_expanded = position_ids[None, None, :].float()          de...

[View in documentation](modeling_parakeet.py_docs.md)

### `position_length`

Occurrences: 2

Context: ...."""         batch_size, num_heads, query_length, position_length = attention_scores.shape         attention_scores...

[View in documentation](modeling_parakeet.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...onfig.num_hidden_layers)]         )          self.post_init()      @auto_docstring     @check_model_inputs() ...

[View in documentation](modeling_parakeet.py_docs.md)

### `predicted_ids`

Occurrences: 2

Context: ...audio"]["array"], text=ds[0]["text"])         >>> predicted_ids = model.generate(**inputs)         >>> transcript...

[View in documentation](modeling_parakeet.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_parakeet.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...pout         self.is_causal = False          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_parakeet.py_docs.md)

### `query_length`

Occurrences: 3

Context: ...ers/1901.02860."""         batch_size, num_heads, query_length, position_length = attention_scores.shape        ...

[View in documentation](modeling_parakeet.py_docs.md)

### `query_states`

Occurrences: 3

Context: ...tch_size, seq_length, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_parakeet.py_docs.md)

### `query_states_with_bias_u`

Occurrences: 2

Context: ...CTIONS[self.config._attn_implementation]          query_states_with_bias_u = query_states + self.bias_u.view(             1,...

[View in documentation](modeling_parakeet.py_docs.md)

### `query_states_with_bias_v`

Occurrences: 2

Context: ...tention_heads, 1, self.head_dim         )         query_states_with_bias_v = query_states + self.bias_v.view(             1,...

[View in documentation](modeling_parakeet.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ..."      inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: ParakeetEncoderC...

[View in documentation](modeling_parakeet.py_docs.md)

### `relative_k_proj`

Occurrences: 2

Context: ...      )         # W_{k,R} projection         self.relative_k_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modeling_parakeet.py_docs.md)

### `relative_key_states`

Occurrences: 4

Context: ...ention_heads, 1, self.head_dim         )          relative_key_states = self.relative_k_proj(position_embeddings)      ...

[View in documentation](modeling_parakeet.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_parakeet.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...       return hidden_states.transpose(1, 2)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_parakeet.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...cription)         ```         """         kwargs["return_dict"] = True         outputs: CausalLMOutput = self.f...

[View in documentation](modeling_parakeet.py_docs.md)

### `return_dict_in_generate`

Occurrences: 2

Context: ...tion_mask: Optional[torch.Tensor] = None,         return_dict_in_generate: bool = False,         **kwargs: Unpack[Transform...

[View in documentation](modeling_parakeet.py_docs.md)

### `sampling_rate`

Occurrences: 6

Context: ...")         >>> ds = ds.cast_column("audio", Audio(sampling_rate=processor.feature_extractor.sampling_rate))      ...

[View in documentation](modeling_parakeet.py_docs.md)

### `scale_input`

Occurrences: 1

Context: ...t_scale = math.sqrt(config.hidden_size) if config.scale_input else 1.0         self.subsampling = ParakeetEncod...

[View in documentation](modeling_parakeet.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...= ParakeetEncoderFeedForward(config)         self.self_attn = ParakeetEncoderAttention(config, layer_idx)    ...

[View in documentation](modeling_parakeet.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ...rward(self, hidden_states: torch.Tensor):         seq_length = hidden_states.shape[1]         if seq_length > ...

[View in documentation](modeling_parakeet.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...uences (`torch.LongTensor` of shape `(batch_size, sequence_length)`):             The generated sequences. The seco...

[View in documentation](modeling_parakeet.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...scription = processor.batch_decode(predicted_ids, skip_special_tokens=True)          >>> print(transcription)         `...

[View in documentation](modeling_parakeet.py_docs.md)

### `subsampling_conv_channels`

Occurrences: 2

Context: ...mpling_conv_stride         self.channels = config.subsampling_conv_channels         self.padding = (self.kernel_size - 1) // ...

[View in documentation](modeling_parakeet.py_docs.md)

### `subsampling_conv_kernel_size`

Occurrences: 2

Context: ...r().__init__()          self.kernel_size = config.subsampling_conv_kernel_size         self.stride = config.subsampling_conv_str...

[View in documentation](modeling_parakeet.py_docs.md)

### `subsampling_conv_stride`

Occurrences: 2

Context: ...ing_conv_kernel_size         self.stride = config.subsampling_conv_stride         self.channels = config.subsampling_conv_c...

[View in documentation](modeling_parakeet.py_docs.md)

### `subsampling_factor`

Occurrences: 2

Context: ... 2         self.num_layers = int(math.log2(config.subsampling_factor))          # define layers         self.layers = ...

[View in documentation](modeling_parakeet.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nput_features"     input_modalities = "audio"     supports_gradient_checkpointing = True     _no_split_modules = ["ParakeetEncoderB...

[View in documentation](modeling_parakeet.py_docs.md)

### `target_length`

Occurrences: 7

Context: ...ttention_mask(self, attention_mask: torch.Tensor, target_length: Optional[int] = None):         """         Conve...

[View in documentation](modeling_parakeet.py_docs.md)

### `target_lengths`

Occurrences: 2

Context: ... = labels != self.config.pad_token_id             target_lengths = labels_mask.sum(-1)             flattened_targe...

[View in documentation](modeling_parakeet.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modeling_parakeet.py_docs.md)

### `torch`

Occurrences: 74

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_parakeet.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...   This file was automatically generated from src/transformers/models/parakeet/modular_parakeet.py. #           ...

[View in documentation](modeling_parakeet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_parakeet.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_parakeet.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_parakeet.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...), with each tensor of shape `(batch_size, config.vocab_size)`.         attentions (`tuple(tuple(torch.FloatTe...

[View in documentation](modeling_parakeet.py_docs.md)

### `zero_infinity`

Occurrences: 1

Context: ...lf.config.ctc_loss_reduction,                     zero_infinity=self.config.ctc_zero_infinity,                 ) ...

[View in documentation](modeling_parakeet.py_docs.md)

