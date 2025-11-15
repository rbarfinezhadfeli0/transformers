# Keywords: modeling_dia.py

**File**: `src/transformers/models/dia/modeling_dia.py`
**Keywords extracted**: 223

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_dia.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_dia.py_docs.md)

### `BaseModelOutput`

Occurrences: 8

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_dia.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput, ) f...

[View in documentation](modeling_dia.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...integr...

[View in documentation](modeling_dia.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...s under the License.  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_dia.py_docs.md)

### `DenseGeneral`

Occurrences: 1

Context: ...nedModel):     """Transformer Decoder Stack using DenseGeneral."""      def __init__(self, config: DiaDecoderCon...

[View in documentation](modeling_dia.py_docs.md)

### `DiaConfig`

Occurrences: 6

Context: ...compiling, logging from .configuration_dia import DiaConfig, DiaDecoderConfig, DiaEncoderConfig from .generat...

[View in documentation](modeling_dia.py_docs.md)

### `DiaCrossAttention`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class DiaCrossAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_dia.py_docs.md)

### `DiaDecoder`

Occurrences: 2

Context: ...es, self_attn_weights, cross_attn_weights   class DiaDecoder(DiaPreTrainedModel):     """Transformer Decoder S...

[View in documentation](modeling_dia.py_docs.md)

### `DiaDecoderConfig`

Occurrences: 6

Context: ...logging from .configuration_dia import DiaConfig, DiaDecoderConfig, DiaEncoderConfig from .generation_dia import Dia...

[View in documentation](modeling_dia.py_docs.md)

### `DiaDecoderLayer`

Occurrences: 3

Context: ...ids"     _no_split_modules = ["DiaEncoderLayer", "DiaDecoderLayer"]   class DiaMultiChannelEmbedding(nn.Module):   ...

[View in documentation](modeling_dia.py_docs.md)

### `DiaEncoder`

Occurrences: 2

Context: ...  return hidden_states, self_attn_weights   class DiaEncoder(DiaPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_dia.py_docs.md)

### `DiaEncoderConfig`

Occurrences: 4

Context: ...iguration_dia import DiaConfig, DiaDecoderConfig, DiaEncoderConfig from .generation_dia import DiaGenerationMixin   ...

[View in documentation](modeling_dia.py_docs.md)

### `DiaEncoderLayer`

Occurrences: 3

Context: ...nput_name = "input_ids"     _no_split_modules = ["DiaEncoderLayer", "DiaDecoderLayer"]   class DiaMultiChannelEmbed...

[View in documentation](modeling_dia.py_docs.md)

### `DiaForConditionalGeneration`

Occurrences: 2

Context: ...er with a prediction head on top.     """ ) class DiaForConditionalGeneration(DiaPreTrainedModel, DiaGenerationMixin):     base...

[View in documentation](modeling_dia.py_docs.md)

### `DiaGenerationMixin`

Occurrences: 2

Context: ...fig, DiaEncoderConfig from .generation_dia import DiaGenerationMixin   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](modeling_dia.py_docs.md)

### `DiaMLP`

Occurrences: 3

Context: ...en_size)         return embeds.sum(dim=2)   class DiaMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_dia.py_docs.md)

### `DiaModel`

Occurrences: 3

Context: ...without any specific head on top.     """ ) class DiaModel(DiaPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_dia.py_docs.md)

### `DiaMultiChannelEmbedding`

Occurrences: 2

Context: ... = ["DiaEncoderLayer", "DiaDecoderLayer"]   class DiaMultiChannelEmbedding(nn.Module):     """In order to efficiently comput...

[View in documentation](modeling_dia.py_docs.md)

### `DiaPreTrainedModel`

Occurrences: 6

Context: ...ging.get_logger(__name__)   @auto_docstring class DiaPreTrainedModel(PreTrainedModel):     config: DiaConfig     base_...

[View in documentation](modeling_dia.py_docs.md)

### `DiaProcessor`

Occurrences: 4

Context: ..._codebooks)`. Indices can be obtained using the [`DiaProcessor`]. See             [`DiaProcessor.__call__`] for ...

[View in documentation](modeling_dia.py_docs.md)

### `DiaRMSNorm`

Occurrences: 9

Context: ...)   @use_kernel_forward_from_hub("RMSNorm") class DiaRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_dia.py_docs.md)

### `DiaRotaryEmbedding`

Occurrences: 3

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class DiaRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_dia.py_docs.md)

### `DiaSelfAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class DiaSelfAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_dia.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...integrations import ...

[View in documentation](modeling_dia.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 8

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_dia.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 4

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_dia.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ..._act]      def forward(self, hidden_states: torch.FloatTensor) -> torch.FloatTensor:         up_states = self.g...

[View in documentation](modeling_dia.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_dia.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The Nari Labs and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_dia.py_docs.md)

### `LongTensor`

Occurrences: 25

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modeling_dia.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...ize, config.hidden_size)         self.layers = nn.ModuleList(             [DiaEncoderLayer(config, layer_idx) ...

[View in documentation](modeling_dia.py_docs.md)

### `Optional`

Occurrences: 58

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_dia.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_dia.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_dia.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...ModelOutput, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_dia.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo...

[View in documentation](modeling_dia.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_dia.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ne and encoder_outputs is None:             raise ValueError(                 "You should either provide text ...

[View in documentation](modeling_dia.py_docs.md)

### `__init__`

Occurrences: 24

Context: ...mbedding layer for all channels.     """      def __init__(self, config: DiaDecoderConfig):         super()....

[View in documentation](modeling_dia.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...ize, config.hidden_size, bias=False)         self.activation_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_dia.py_docs.md)

### `all_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_dia.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_dia.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...idden_states, position_ids=position_ids)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_dia.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_dia.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_dia.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ....num_heads)         self.scaling = 1         self.attention_dropout = 0.0         self.is_causal = is_causal         ...

[View in documentation](modeling_dia.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_dia.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_dia.py_docs.md)

### `attention_mask`

Occurrences: 35

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_dia.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_dia.py_docs.md)

### `attn_output`

Occurrences: 16

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_dia.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_dia.py_docs.md)

### `audio_codes`

Occurrences: 6

Context: ...= 3     We would have offsets = [0, 8, 16]     If audio_codes = [0, 1, 2, 3], [1, 3, 4, 7], [5, 6, 7, 8],     t...

[View in documentation](modeling_dia.py_docs.md)

### `audio_logits`

Occurrences: 3

Context: ...es it necessary to prioritize channel dim         audio_logits = (             self.logits_dense(last_hidden_sta...

[View in documentation](modeling_dia.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo_compiling, logg...

[View in documentation](modeling_dia.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...Model(PreTrainedModel):     config: DiaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_dia.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_dia.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...ut_ids` are provided, it will create a tensor of `bos_token_id` with shape             `(batch_size, 1, num_code...

[View in documentation](modeling_dia.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_dia.py_docs.md)

### `cache_position`

Occurrences: 21

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_dia.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_dia.py_docs.md)

### `can_return_tuple`

Occurrences: 5

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo_compiling, logging from .configur...

[View in documentation](modeling_dia.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_dia.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_dia.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_dia.py_docs.md)

### `configuration_dia`

Occurrences: 1

Context: ...rn_tuple, is_torchdynamo_compiling, logging from .configuration_dia import DiaConfig, DiaDecoderConfig, DiaEncoderCon...

[View in documentation](modeling_dia.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ...nel_forward_from_hub from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attent...

[View in documentation](modeling_dia.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_dia.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...n(config, layer_idx, is_causal=True)         self.cross_attention = DiaCrossAttention(config, layer_idx)         se...

[View in documentation](modeling_dia.py_docs.md)

### `cross_attention_cache`

Occurrences: 3

Context: ...tentions             key_states = past_key_values.cross_attention_cache.layers[self.layer_idx].keys             value_sta...

[View in documentation](modeling_dia.py_docs.md)

### `cross_attention_states`

Occurrences: 4

Context: ...elf,         hidden_states: torch.Tensor,         cross_attention_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_dia.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = past_key_values.cross_at...

[View in documentation](modeling_dia.py_docs.md)

### `cross_attn_weights`

Occurrences: 2

Context: ....pre_ca_norm(hidden_states)         cross_states, cross_attn_weights = self.cross_attention(             normed_states...

[View in documentation](modeling_dia.py_docs.md)

### `cross_head_dim`

Occurrences: 1

Context: ...um_key_value_heads         self.head_dim = config.cross_head_dim         self.scaling = 1         self.attention_d...

[View in documentation](modeling_dia.py_docs.md)

### `cross_hidden_size`

Occurrences: 4

Context: ...elf.hidden_size = config.hidden_size         self.cross_hidden_size = config.cross_hidden_size         self.num_heads...

[View in documentation](modeling_dia.py_docs.md)

### `cross_num_attention_heads`

Occurrences: 1

Context: ..._hidden_size         self.num_heads = self.config.cross_num_attention_heads         self.num_key_value_heads = self.config.cr...

[View in documentation](modeling_dia.py_docs.md)

### `cross_num_key_value_heads`

Occurrences: 1

Context: ...ds         self.num_key_value_heads = self.config.cross_num_key_value_heads         self.num_key_value_groups = self.num_head...

[View in documentation](modeling_dia.py_docs.md)

### `cross_shape`

Occurrences: 3

Context: ...shape = (*input_shape, -1, self.head_dim)         cross_shape = (*cross_attention_states.shape[:-1], -1, self.h...

[View in documentation](modeling_dia.py_docs.md)

### `cross_states`

Occurrences: 2

Context: ..._states = self.pre_ca_norm(hidden_states)         cross_states, cross_attn_weights = self.cross_attention(      ...

[View in documentation](modeling_dia.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ross_attentions,         )   @auto_docstring(     custom_intro="""     The bare Dia model outputting raw hidden-...

[View in documentation](modeling_dia.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...n_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_dia.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_dia.py_docs.md)

### `decoder_config`

Occurrences: 8

Context: ..._config)         self.decoder = DiaDecoder(config.decoder_config)         self.post_init()      def get_encoder(se...

[View in documentation](modeling_dia.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_dia.py_docs.md)

### `decoder_input_ids`

Occurrences: 15

Context: ...ngth, num_codebooks)`):             The original `decoder_input_ids` in 3D shape to facilitate more efficient computa...

[View in documentation](modeling_dia.py_docs.md)

### `decoder_outputs`

Occurrences: 6

Context: ...(bsz, channels, seq_len).transpose(1, 2)          decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_dia.py_docs.md)

### `decoder_position_ids`

Occurrences: 7

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_position_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modeling_dia.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_dia.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...onfig.intermediate_size, bias=False)         self.down_proj = nn.Linear(config.intermediate_size, config.hidd...

[View in documentation](modeling_dia.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_dia.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_dia.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...dx: int):         super().__init__()         self.embed_dim = config.hidden_size         self.self_attention ...

[View in documentation](modeling_dia.py_docs.md)

### `encoder_attention_mask`

Occurrences: 8

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_dia.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_dia.py_docs.md)

### `encoder_config`

Occurrences: 1

Context: ...= config         self.encoder = DiaEncoder(config.encoder_config)         self.decoder = DiaDecoder(config.decoder...

[View in documentation](modeling_dia.py_docs.md)

### `encoder_hidden_states`

Occurrences: 12

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_dia.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs[0],             encoder_hidden_st...

[View in documentation](modeling_dia.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for encoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_dia.py_docs.md)

### `encoder_outputs`

Occurrences: 20

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[Union[BaseModelOutput, tuple]] = None, ...

[View in documentation](modeling_dia.py_docs.md)

### `encoder_states`

Occurrences: 5

Context: ...idden_states, position_ids=position_ids)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_dia.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_dia.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...ch.full(                 size=(bsz, 1, channels), fill_value=self.config.bos_token_id, device=self.device     ...

[View in documentation](modeling_dia.py_docs.md)

### `forward`

Occurrences: 12

Context: ...er("offsets", offsets, persistent=False)      def forward(self, audio_codes: torch.Tensor) -> torch.Tensor:...

[View in documentation](modeling_dia.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ...it__()          self.config = config         self.gate_up_proj = nn.Linear(config.hidden_size, 2 * config.interm...

[View in documentation](modeling_dia.py_docs.md)

### `generation_dia`

Occurrences: 1

Context: ...aConfig, DiaDecoderConfig, DiaEncoderConfig from .generation_dia import DiaGenerationMixin   logger = logging.get_...

[View in documentation](modeling_dia.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modeling_dia.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ...decoder_config)         self.post_init()      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_dia.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._dia import DiaGenerationMixin   logger = logging.get_logger(__name__)   @auto_docstring class DiaPreTrainedMo...

[View in documentation](modeling_dia.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_dia.py_docs.md)

### `head_dim`

Occurrences: 23

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_dia.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...False)         self.activation_fn = ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.Floa...

[View in documentation](modeling_dia.py_docs.md)

### `hidden_shape`

Occurrences: 6

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_dia.py_docs.md)

### `hidden_size`

Occurrences: 30

Context: ...g(config.vocab_size * config.num_channels, config.hidden_size)         self.hidden_size = config.hidden_size   ...

[View in documentation](modeling_dia.py_docs.md)

### `hidden_states`

Occurrences: 69

Context: ... ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.FloatTensor) -> torch.FloatTensor:        ...

[View in documentation](modeling_dia.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_dia.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...mask(             config=self.config,             input_embeds=hidden_states,             attention_mask=attenti...

[View in documentation](modeling_dia.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ...n_compile_fullgraph = True     main_input_name = "input_ids"     _no_split_modules = ["DiaEncoderLayer", "Dia...

[View in documentation](modeling_dia.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_dia.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...p_proj = nn.Linear(config.hidden_size, 2 * config.intermediate_size, bias=False)         self.down_proj = nn.Linear(c...

[View in documentation](modeling_dia.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...ilon}"   class DiaRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_dia.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_dia.py_docs.md)

### `is_causal`

Occurrences: 6

Context: ...EncoderConfig, DiaDecoderConfig], layer_idx: int, is_causal: bool = False):         super().__init__()       ...

[View in documentation](modeling_dia.py_docs.md)

### `is_gradient_checkpointing`

Occurrences: 1

Context: ... None else self.config.use_cache          if self.is_gradient_checkpointing and self.training:             if use_cache:     ...

[View in documentation](modeling_dia.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ...sformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo_compiling, logging from .configuration_dia import DiaConfig...

[View in documentation](modeling_dia.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...ates).view(hidden_shape).transpose(1, 2)          is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_dia.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_dia.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...m_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_dia.py_docs.md)

### `key_states`

Occurrences: 14

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_dia.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...es,)          return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_dia.py_docs.md)

### `layer_idx`

Occurrences: 21

Context: ...onfig: Union[DiaEncoderConfig, DiaDecoderConfig], layer_idx: int, is_causal: bool = False):         super()._...

[View in documentation](modeling_dia.py_docs.md)

### `layer_outputs`

Occurrences: 7

Context: ... = encoder_states + (hidden_states,)              layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_dia.py_docs.md)

### `logits_dense`

Occurrences: 2

Context: ...e = config.decoder_config.vocab_size         self.logits_dense = nn.Linear(             config.decoder_config.hi...

[View in documentation](modeling_dia.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=audio_logits, labels=labels, vocab_size=se...

[View in documentation](modeling_dia.py_docs.md)

### `loss_type`

Occurrences: 1

Context: ...lf.vocab_size), bias=False         )         self.loss_type = "ForMaskedLM"          # Initialize weights and...

[View in documentation](modeling_dia.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...attn = True     _can_compile_fullgraph = True     main_input_name = "input_ids"     _no_split_modules = ["DiaEncode...

[View in documentation](modeling_dia.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ...e calculated via length of past cache             mask_seq_length = past_key_values_length + seq_length            ...

[View in documentation](modeling_dia.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_dia.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_dia.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_dia.py_docs.md)

### `mlp_out`

Occurrences: 4

Context: ...states = self.post_sa_norm(hidden_states)         mlp_out = self.mlp(normed_states)         hidden_states =...

[View in documentation](modeling_dia.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_dia.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_dia.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_dia.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...eq2SeqLMOutput,     Seq2SeqModelOutput, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_dia.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_dia.py_docs.md)

### `modular_dia`

Occurrences: 2

Context: ...ically generated from src/transformers/models/dia/modular_dia.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_dia.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_dia.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_dia.py_docs.md)

### `norm_eps`

Occurrences: 7

Context: ..._norm = DiaRMSNorm(config.hidden_size, eps=config.norm_eps)         self.self_attention = DiaSelfAttention(c...

[View in documentation](modeling_dia.py_docs.md)

### `normed_states`

Occurrences: 10

Context: ...ensor]]:         residual = hidden_states         normed_states = self.pre_sa_norm(hidden_states)         self_at...

[View in documentation](modeling_dia.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_dia.py_docs.md)

### `num_channels`

Occurrences: 13

Context: ...:     - num_embeds = 4     - vocab_size = 8     - num_channels = 3     We would have offsets = [0, 8, 16]     If...

[View in documentation](modeling_dia.py_docs.md)

### `num_codebooks`

Occurrences: 12

Context: ...ngTensor` of shape `(batch_size, sequence_length, num_codebooks)`):             The original `decoder_input_ids` ...

[View in documentation](modeling_dia.py_docs.md)

### `num_embeds`

Occurrences: 1

Context: ...embedding layer and an offset.     Example:     - num_embeds = 4     - vocab_size = 8     - num_channels = 3  ...

[View in documentation](modeling_dia.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...elf.hidden_size = config.hidden_size         self.num_heads = self.config.num_attention_heads         self.nu...

[View in documentation](modeling_dia.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = DiaRMSNorm(config...

[View in documentation](modeling_dia.py_docs.md)

### `num_key_value_groups`

Occurrences: 4

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_dia.py_docs.md)

### `num_key_value_heads`

Occurrences: 13

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_dia.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...e_heads * self.head_dim, bias=False)         self.o_proj = nn.Linear(self.num_heads * self.head_dim, self....

[View in documentation](modeling_dia.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_dia.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_dia.py_docs.md)

### `output_attentions`

Occurrences: 19

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,         output_hidden_st...

[View in documentation](modeling_dia.py_docs.md)

### `output_hidden_states`

Occurrences: 20

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         **kwargs: Unpack...

[View in documentation](modeling_dia.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...rationMixin):     base_model_prefix = "model"     output_modalities = "audio"      def __init__(self, config: DiaConf...

[View in documentation](modeling_dia.py_docs.md)

### `past_key_values`

Occurrences: 37

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_dia.py_docs.md)

### `past_key_values_length`

Occurrences: 4

Context: ..._size, seq_length = input_ids.size()[:-1]         past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_dia.py_docs.md)

### `position_embeddings`

Occurrences: 12

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_dia.py_docs.md)

### `position_ids`

Occurrences: 25

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_dia.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_dia.py_docs.md)

### `post_init`

Occurrences: 2

Context: ... = DiaDecoder(config.decoder_config)         self.post_init()      def get_encoder(self):         return self...

[View in documentation](modeling_dia.py_docs.md)

### `post_sa_norm`

Occurrences: 2

Context: ...(config, layer_idx, is_causal=False)         self.post_sa_norm = DiaRMSNorm(config.hidden_size, eps=config.norm_...

[View in documentation](modeling_dia.py_docs.md)

### `pre_ca_norm`

Occurrences: 2

Context: ...ig.hidden_size, eps=config.norm_eps)         self.pre_ca_norm = DiaRMSNorm(config.hidden_size, eps=config.norm_...

[View in documentation](modeling_dia.py_docs.md)

### `pre_mlp_norm`

Occurrences: 2

Context: ...ig.hidden_size, eps=config.norm_eps)         self.pre_mlp_norm = DiaRMSNorm(config.hidden_size, eps=config.norm_...

[View in documentation](modeling_dia.py_docs.md)

### `pre_sa_norm`

Occurrences: 4

Context: ...dx: int):         super().__init__()         self.pre_sa_norm = DiaRMSNorm(config.hidden_size, eps=config.norm_...

[View in documentation](modeling_dia.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_dia.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_dia.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...         self.is_causal = is_causal          self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_dia.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_dia.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...ch.long) * config.vocab_size  # (C,)         self.register_buffer("offsets", offsets, persistent=False)      def fo...

[View in documentation](modeling_dia.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_dia.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_dia.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_dia.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_dia.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_dia.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_dia.py_docs.md)

### `rotary_emb`

Occurrences: 4

Context: ...ig.hidden_size, eps=config.norm_eps)         self.rotary_emb = DiaRotaryEmbedding(config=config)      @auto_do...

[View in documentation](modeling_dia.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_dia.py_docs.md)

### `self_attention`

Occurrences: 4

Context: ...ig.hidden_size, eps=config.norm_eps)         self.self_attention = DiaSelfAttention(config, layer_idx, is_causal=F...

[View in documentation](modeling_dia.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...e):             self_attn_cache = self_attn_cache.self_attention_cache          residual = hidden_states         normed_...

[View in documentation](modeling_dia.py_docs.md)

### `self_attn_cache`

Occurrences: 5

Context: ...l[torch.Tensor], Optional[torch.Tensor]]:         self_attn_cache = past_key_values         if isinstance(self_attn...

[View in documentation](modeling_dia.py_docs.md)

### `self_attn_output`

Occurrences: 4

Context: ..._states = self.pre_sa_norm(hidden_states)         self_attn_output, self_attn_weights = self.self_attention(        ...

[View in documentation](modeling_dia.py_docs.md)

### `self_attn_weights`

Occurrences: 4

Context: ..._sa_norm(hidden_states)         self_attn_output, self_attn_weights = self.self_attention(             normed_states,...

[View in documentation](modeling_dia.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_dia.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...ssary#input-ids)         """          batch_size, seq_length = input_ids.size()[:-1]         past_key_values_l...

[View in documentation](modeling_dia.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length, num_codebooks)`):             The original `deco...

[View in documentation](modeling_dia.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ig: DiaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modeling_dia.py_docs.md)

### `target_sequence_length`

Occurrences: 8

Context: ...ongTensor` of shape `(batch_size * num_codebooks, target_sequence_length)         or (batch_size, target_sequence_length, ...

[View in documentation](modeling_dia.py_docs.md)

### `torch`

Occurrences: 99

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_dia.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_dia.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_dia.py_docs.md)

### `up_states`

Occurrences: 6

Context: ... torch.FloatTensor) -> torch.FloatTensor:         up_states = self.gate_up_proj(hidden_states)          gate,...

[View in documentation](modeling_dia.py_docs.md)

### `use_cache`

Occurrences: 15

Context: ...es: Optional[EncoderDecoderCache] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_dia.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ..., EncoderDecoderCache from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_bidirectional...

[View in documentation](modeling_dia.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...e_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_dia.py_docs.md)

### `value_states`

Occurrences: 11

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_dia.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_dia.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ...n offset.     Example:     - num_embeds = 4     - vocab_size = 8     - num_channels = 3     We would have offs...

[View in documentation](modeling_dia.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_dia.py_docs.md)

