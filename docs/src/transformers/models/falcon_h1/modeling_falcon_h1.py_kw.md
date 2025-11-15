# Keywords: modeling_falcon_h1.py

**File**: `src/transformers/models/falcon_h1/modeling_falcon_h1.py`
**Keywords extracted**: 349

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...h import nn  from transformers.activations import ACT2FN  from ... import initialization as init from ...c...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ..._from_hub from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, FalconH1ForCausalLM          >>> model = FalconH...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...initialization as init from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_falcon_h1.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...s under the License.  from collections.abc import Callable from typing import Any, Optional, Union  import t...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `DynamicCache`

Occurrences: 1

Context: ...he subclass. No additional arguments are used in `DynamicCache`.          Return:             A tuple containing...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `FalconH1Attention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class FalconH1Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `FalconH1Config`

Occurrences: 11

Context: ...sm_available from .configuration_falcon_h1 import FalconH1Config   if is_mamba_2_ssm_available():     from mamba_s...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `FalconH1DecoderLayer`

Occurrences: 3

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class FalconH1DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `FalconH1ForCausalLM`

Occurrences: 4

Context: ...       return causal_mask   @auto_docstring class FalconH1ForCausalLM(FalconH1PreTrainedModel, GenerationMixin):     _t...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `FalconH1MLP`

Occurrences: 2

Context: ...e_params, cache_position, attention_mask)   class FalconH1MLP(nn.Module):     def __init__(self, config: Falcon...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `FalconH1Mixer`

Occurrences: 4

Context: ...s.models.mamba2.modeling_mamba2.Mamba2Mixer class FalconH1Mixer(nn.Module):     """     FalconH1Mixer is identica...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `FalconH1Model`

Occurrences: 3

Context: ...mers.models.jamba.modeling_jamba.JambaModel class FalconH1Model(FalconH1PreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `FalconH1PreTrainedModel`

Occurrences: 4

Context: ...)          return outputs   @auto_docstring class FalconH1PreTrainedModel(PreTrainedModel):     config: FalconH1Config     ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `FalconH1RMSNorm`

Occurrences: 5

Context: ...y   @use_kernel_forward_from_hub("RMSNorm") class FalconH1RMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `FalconH1RMSNormGated`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class FalconH1RMSNormGated(torch.nn.Module):     def __init__(self, hidden_s...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `FalconH1RotaryEmbedding`

Occurrences: 2

Context: ...s.zero_()         self.ssm_states.zero_()   class FalconH1RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `FalconHybridMambaAttentionDynamicCache`

Occurrences: 12

Context: ...e   logger = logging.get_logger(__name__)   class FalconHybridMambaAttentionDynamicCache:     """     A dynamic cache that can handle both...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ter from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...]] = None,         **kwargs,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ight 2025 Technology Innovation Institute and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `JambaModel`

Occurrences: 1

Context: ...ted from transformers.models.jamba.modeling_jamba.JambaModel class FalconH1Model(FalconH1PreTrainedModel):    ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `LongTensor`

Occurrences: 16

Context: ...idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache for beam search, ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...er(config, layer_idx=i))         self.layers = nn.ModuleList(decoder_layers)          self._attn_implementatio...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `PretrainedModel`

Occurrences: 1

Context: ...stantiate once and copy inv_dt in init_weights of PretrainedModel         self.dt_bias = nn.Parameter(torch.ones(se...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...elf):         return len(self.key_cache)      def __getitem__(self, layer_idx):         return self.key_cache[l...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `__init__`

Occurrences: 19

Context: ...e)`.     """      is_compileable = False      def __init__(         self,         config: FalconH1Config,   ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...elf.value_cache: list[torch.Tensor] = []      def __len__(self):         return len(self.key_cache)      de...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ..._is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 2

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `_update_causal_mask`

Occurrences: 2

Context: ...position.unsqueeze(0)          causal_mask = self._update_causal_mask(             attention_mask, inputs_embeds, cache...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `_update_mamba_mask`

Occurrences: 2

Context: ...ut_attentions         )         mamba_mask = self._update_mamba_mask(attention_mask, cache_position)         position_...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...f.hidden_size, bias=config.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]         self.gate_mul...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...idden_states, position_ids=position_ids)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `apply_mask_to_padding_states`

Occurrences: 4

Context: ...~mask, -torch.inf)     return tensor_segsum   def apply_mask_to_padding_states(hidden_states, attention_mask):     """     Tunes...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `attention_hidden_states`

Occurrences: 4

Context: ..._hidden_states * self.ssm_out_multiplier          attention_hidden_states, self_attn_weights = self.self_attn(             ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `attention_in_multiplier`

Occurrences: 3

Context: ...alconH1Attention(config, layer_idx)          self.attention_in_multiplier = config.attention_in_multiplier         self.ssm...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `attention_mask`

Occurrences: 70

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `attention_out_multiplier`

Occurrences: 1

Context: ...tiplier         self.attn_out_multiplier = config.attention_out_multiplier          self.input_layernorm = FalconH1RMSNorm(c...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `attn_out_multiplier`

Occurrences: 2

Context: ...ltiplier = config.ssm_out_multiplier         self.attn_out_multiplier = config.attention_out_multiplier          self.i...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo_compiling, logg...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: FalconH1Config     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `batch_size`

Occurrences: 54

Context: ..., `key_cache` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `beam_idx`

Occurrences: 5

Context: ...lue_cache[layer_idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `cache`

Occurrences: 30

Context: ...MambaAttentionDynamicCache:     """     A dynamic cache that can handle both the attention cache (which h...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `cache_device`

Occurrences: 3

Context: ...rding the cache is on the same device             cache_device = cache_params.ssm_states[self.layer_idx].device ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `cache_kwargs`

Occurrences: 4

Context: ...es: torch.Tensor,         layer_idx: int,         cache_kwargs: Optional[dict[str, Any]] = None,     ) -> tuple[...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `cache_params`

Occurrences: 35

Context: ...elf,         hidden_states: torch.Tensor,         cache_params: Optional[FalconHybridMambaAttentionDynamicCache]...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `cache_position`

Occurrences: 56

Context: ...eam_idx.to(device))      def get_mask_sizes(self, cache_position: torch.Tensor, layer_idx: int) -> tuple[int, int]...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...N  from ... import initialization as init from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo_compiling, logging from ...utils....

[View in documentation](modeling_falcon_h1.py_docs.md)

### `causal_conv1d`

Occurrences: 1

Context: ...= None  if is_causal_conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update els...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `causal_conv1d_fn`

Occurrences: 6

Context: ...conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update else:     causal_conv1d_upd...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `causal_mask`

Occurrences: 22

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `channels_attn`

Occurrences: 1

Context: ...n_size // config.num_attention_heads         self.channels_attn = config.num_attention_heads * head_dim + 2 * con...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `chunk_size`

Occurrences: 29

Context: ...  def reshape_into_chunks(input_tensor, pad_size, chunk_size):     """     Padding input_tensor with `pad_size...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Any, Optional,...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `compute_mup_vector`

Occurrences: 2

Context: ...ads + 1)))             init.ones_(module.D)   def compute_mup_vector(config):     """     Computes the MuP vector base...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `contextualized_states`

Occurrences: 2

Context: ...ive          # 4. Final linear projection         contextualized_states = self.out_proj(scan_output.to(dtype))  # [batch,...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `conv_dim`

Occurrences: 8

Context: ...01         self.time_step_max = 0.1          self.conv_dim = self.intermediate_size + 2 * self.n_groups * se...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `conv_kernel_size`

Occurrences: 8

Context: ...     self.has_previous_state = False         self.conv_kernel_size = config.mamba_d_conv          self.intermediate_...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `conv_state`

Occurrences: 8

Context: ... torch.LongTensor,     ) -> torch.Tensor:         conv_state = self.conv_states[layer_idx]         cache_posit...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `conv_states`

Occurrences: 27

Context: ...cache` and `value_cache` for attention cache and `conv_states`     and `ssm_states` for mamba cache. Each of th...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `cuda_kernels_forward`

Occurrences: 2

Context: ...in_multiplier = config.ssm_in_multiplier      def cuda_kernels_forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `d_conv`

Occurrences: 1

Context: ...n state and has a shape of `(batch_size, d_inner, d_conv)`,     and `ssm_states` represents the ssm state ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `d_inner`

Occurrences: 3

Context: ...onvolution state and has a shape of `(batch_size, d_inner, d_conv)`,     and `ssm_states` represents the ss...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `d_mlp`

Occurrences: 6

Context: ...ts         if use_precomputed_states:             d_mlp = (projected_states.squeeze(1).shape[-1] - d_to_r...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `d_state`

Occurrences: 2

Context: ...m state and has a shape of `(batch_size, d_inner, d_state)`.     """      is_compileable = False      def _...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `d_to_remove`

Occurrences: 2

Context: ... * self.mup_vector  # ADD Mup Multipliers         d_to_remove = 2 * self.intermediate_size + 2 * self.n_groups ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(             input_...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(         ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `decay_chunk`

Occurrences: 4

Context: ...cat([previous_states, states], dim=1)             decay_chunk = torch.exp(segment_sum(nn.functional.pad(A_cumsu...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `decay_states`

Occurrences: 2

Context: ...tion of off-diagonal blocks; B terms)             decay_states = torch.exp(A_cumsum[:, :, :, -1:] - A_cumsum)   ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for decoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `decoder_layers`

Occurrences: 3

Context: ...ze, config.hidden_size, self.padding_idx)         decoder_layers = []         for i in range(config.num_hidden_lay...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `down_multiplier`

Occurrences: 2

Context: ...ig.hidden_act]         self.gate_multiplier, self.down_multiplier = config.mlp_multipliers      def forward(self, x...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `dt_bias`

Occurrences: 13

Context: ...t in init_weights of PretrainedModel         self.dt_bias = nn.Parameter(torch.ones(self.num_heads))       ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `dt_limit`

Occurrences: 1

Context: ...elf.time_step_limit == (0.0, float("inf")) else {"dt_limit": self.time_step_limit}              # 2-4. Fused...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `dt_limit_kwargs`

Occurrences: 3

Context: ...s) or (intermediate_size, state_size)             dt_limit_kwargs = {} if self.time_step_limit == (0.0, float("inf"...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `dt_softplus`

Occurrences: 1

Context: ...                 dt_bias=dt_bias,                 dt_softplus=True,             )             hidden_states = h...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.FloatTensor`...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `embedding_multiplier`

Occurrences: 3

Context: ...conH1RotaryEmbedding(config=config)          self.embedding_multiplier = config.embedding_multiplier         self.lm_hea...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `empty_past_kv`

Occurrences: 4

Context: ...`FalconHybridMambaAttentionDynamicCache`          empty_past_kv = past_key_values is None          # If we have c...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...dx: int):         super().__init__()         self.feed_forward = FalconH1MLP(config)          head_dim = config....

[View in documentation](modeling_falcon_h1.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `final_layernorm`

Occurrences: 2

Context: ...tation = config._attn_implementation         self.final_layernorm = FalconH1RMSNorm(config.hidden_size, eps=config....

[View in documentation](modeling_falcon_h1.py_docs.md)

### `forward`

Occurrences: 13

Context: ...h advanced RoPE types (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...CausalLM          >>> model = FalconH1ForCausalLM.from_pretrained("...")         >>> tokenizer = AutoTokenizer.from...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `gate_multiplier`

Occurrences: 2

Context: ...f.act_fn = ACT2FN[config.hidden_act]         self.gate_multiplier, self.down_multiplier = config.mlp_multipliers   ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... causal_conv1d_fn = None, None   logger = logging.get_logger(__name__)   class FalconHybridMambaAttentionDynam...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `get_mask_sizes`

Occurrences: 1

Context: ...dx].index_select(0, beam_idx.to(device))      def get_mask_sizes(self, cache_position: torch.Tensor, layer_idx: in...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `get_seq_length`

Occurrences: 4

Context: ...ven the selected beam indices."""         if self.get_seq_length() > 0:             for layer_idx in range(len(sel...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...tiplier = config.lm_head_multiplier          self.gradient_checkpointing = False         # Compute the MuP vector once and...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `groups_time_state_size`

Occurrences: 12

Context: ...r_norm_epsilon = config.rms_norm_eps         self.groups_time_state_size = config.mamba_n_groups * self.ssm_state_size    ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `has_previous_state`

Occurrences: 5

Context: ...ffset = 0         self.dtype = dtype         self.has_previous_state = False         self.conv_kernel_size = config.ma...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `head_dim`

Occurrences: 53

Context: ...have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_states` and `ssm_states` have ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ....mamba_conv_bias         self.activation = config.hidden_act         self.act = ACT2FN[config.hidden_act]     ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `hidden_size`

Occurrences: 29

Context: ...is not None else int(config.mamba_expand * config.hidden_size)         )          self.conv_states = {         ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `hidden_states`

Occurrences: 128

Context: ... sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `hidden_states_reshaped`

Occurrences: 2

Context: ..._groups, C.shape[1] // self.n_groups)             hidden_states_reshaped = hidden_states.view(batch_size, self.num_heads, ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ..., is_torchdynamo_compiling, logging from ...utils.import_utils import is_causal_conv1d_available, is_mamba_2_ssm...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...size         self.conv1d = nn.Conv1d(             in_channels=self.conv_dim,             out_channels=self.conv...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `in_proj`

Occurrences: 4

Context: ...ize + self.conv_dim + self.num_heads         self.in_proj = nn.Linear(             self.hidden_size,       ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `index_select`

Occurrences: 4

Context: ....key_cache[layer_idx] = self.key_cache[layer_idx].index_select(0, beam_idx.to(device))                 device = ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `init_weights`

Occurrences: 1

Context: ...on)         # instantiate once and copy inv_dt in init_weights of PretrainedModel         self.dt_bias = nn.Para...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `initialization`

Occurrences: 3

Context: ...ormers.activations import ACT2FN  from ... import initialization as init from ...cache_utils import Cache from ......

[View in documentation](modeling_falcon_h1.py_docs.md)

### `input_dtype`

Occurrences: 4

Context: ... forward(self, hidden_states, gate=None):         input_dtype = hidden_states.dtype          if not self.norm_b...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...cessed tokens         # Exception 1: when passing input_embeds, input_ids may be missing entries         # Excep...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `input_ids`

Occurrences: 22

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...r = config.attention_out_multiplier          self.input_layernorm = FalconH1RMSNorm(config.hidden_size, eps=config....

[View in documentation](modeling_falcon_h1.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `input_states`

Occurrences: 8

Context: ... off     def torch_forward(         self,         input_states,         cache_params: Optional[FalconHybridMamba...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `input_tensor`

Occurrences: 30

Context: ... segment sum computation   def pad_tensor_by_size(input_tensor: torch.Tensor, pad_size: int):     """     Paddin...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `inputs_embeds`

Occurrences: 17

Context: ...HybridMambaAttentionDynamicCache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `intermediate_size`

Occurrences: 34

Context: ...v_kernel_size = config.mamba_d_conv          self.intermediate_size = (             config.mamba_d_ssm if config.mamb...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `inv_dt`

Occurrences: 1

Context: ...scretization)         # instantiate once and copy inv_dt in init_weights of PretrainedModel         self.d...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...)   class FalconH1RotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `is_causal_conv1d_available`

Occurrences: 2

Context: ...piling, logging from ...utils.import_utils import is_causal_conv1d_available, is_mamba_2_ssm_available from .configuration_fal...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...of `(batch_size, d_inner, d_state)`.     """      is_compileable = False      def __init__(         self,         ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `is_fast_path_available`

Occurrences: 3

Context: ..., :, None]).to(dtype)      return hidden_states   is_fast_path_available = all((selective_state_update, causal_conv1d_fn, ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ...sformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo_compiling, logging from ...utils.import_utils import is_cau...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         bias=config.mamba_conv_bias,             kernel_size=self.conv_kernel_size,             groups=self.co...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `key_cache`

Occurrences: 22

Context: ...    This cache has two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `key_multiplier`

Occurrences: 3

Context: ...bias=config.attention_bias         )         self.key_multiplier = config.key_multiplier      def forward(        ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `key_states`

Occurrences: 15

Context: ...layer_idx]      def update(         self,         key_states: torch.Tensor,         value_states: torch.Tensor...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `kv_length`

Occurrences: 2

Context: ...   query_length = cache_position.shape[0]         kv_length = self.get_seq_length(layer_idx) + query_length  ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `kv_offset`

Occurrences: 2

Context: ...f the cache, used to generate the mask"""         kv_offset = 0         query_length = cache_position.shape[0...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=next_c...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `layer_idx`

Occurrences: 76

Context: ...rn len(self.key_cache)      def __getitem__(self, layer_idx):         return self.key_cache[layer_idx], self....

[View in documentation](modeling_falcon_h1.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 2

Context: ...f.use_bias = config.mamba_proj_bias          self.layer_norm_epsilon = config.rms_norm_eps         self.groups_time_st...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `lm_head_multiplier`

Occurrences: 3

Context: ...iplier = config.embedding_multiplier         self.lm_head_multiplier = config.lm_head_multiplier          self.gradien...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `logits_to_keep`

Occurrences: 5

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_attention_mask`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         mamba_attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_chunk_scan_combined`

Occurrences: 2

Context: ...    from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_conv1d_scan_combined else:     selec...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_chunk_size`

Occurrences: 1

Context: ...fig.mamba_d_head         self.chunk_size = config.mamba_chunk_size          # FIXME:         self.time_step_limit = ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_conv_bias`

Occurrences: 2

Context: ...x = layer_idx         self.use_conv_bias = config.mamba_conv_bias         self.activation = config.hidden_act      ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_d_conv`

Occurrences: 2

Context: ...te = False         self.conv_kernel_size = config.mamba_d_conv          self.intermediate_size = (             c...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_d_head`

Occurrences: 2

Context: ...     config.mamba_n_heads,                 config.mamba_d_head,                 config.mamba_d_state,           ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_d_ssm`

Occurrences: 7

Context: ...    self.intermediate_size = (             config.mamba_d_ssm if config.mamba_d_ssm is not None else int(config...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_d_state`

Occurrences: 4

Context: ...mediate_size + 2 * config.mamba_n_groups * config.mamba_d_state,                 self.conv_kernel_size,          ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_expand`

Occurrences: 3

Context: ...if config.mamba_d_ssm is not None else int(config.mamba_expand * config.hidden_size)         )          self.con...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_hidden_states`

Occurrences: 4

Context: ...es = self.input_layernorm(hidden_states)          mamba_hidden_states = self.mamba(             hidden_states=hidden_st...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_mask`

Occurrences: 5

Context: ...t_key_values, output_attentions         )         mamba_mask = self._update_mamba_mask(attention_mask, cache_p...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_n_groups`

Occurrences: 4

Context: ...              self.intermediate_size + 2 * config.mamba_n_groups * config.mamba_d_state,                 self.conv...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_n_heads`

Occurrences: 3

Context: ...               batch_size,                 config.mamba_n_heads,                 config.mamba_d_head,            ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_norm_before_gate`

Occurrences: 1

Context: ...n_groups,                 norm_before_gate=config.mamba_norm_before_gate,             )         self.D = nn.Parameter(torc...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_proj_bias`

Occurrences: 1

Context: ...config.hidden_act]         self.use_bias = config.mamba_proj_bias          self.layer_norm_epsilon = config.rms_nor...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_rms_norm`

Occurrences: 9

Context: ...f.A_log = nn.Parameter(torch.log(A))         self.mamba_rms_norm = config.mamba_rms_norm          if self.mamba_rm...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_ssm`

Occurrences: 2

Context: ...1Config   if is_mamba_2_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selectiv...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_ssm.ops.triton.selective_state_update`

Occurrences: 1

Context: ...1Config   if is_mamba_2_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selective_state_update     from mamba_ssm....

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mamba_ssm.ops.triton.ssd_combined`

Occurrences: 1

Context: ...ate_update import selective_state_update     from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_con...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `masked_fill`

Occurrences: 3

Context: ...ol), diagonal=-1)     input_tensor = input_tensor.masked_fill(~mask, 0)     # 3. compute actual cumsum     tens...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...sk.long().cumsum(-1) - 1             position_ids.masked_fill_(attention_mask == 0, 1)             if not empty_...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mlp_bias`

Occurrences: 3

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mlp_multipliers`

Occurrences: 1

Context: ...lf.gate_multiplier, self.down_multiplier = config.mlp_multipliers      def forward(self, x):         y = self.up_pr...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `model_inputs`

Occurrences: 6

Context: ...embeds is not None and empty_past_kv:             model_inputs = {"inputs_embeds": inputs_embeds}         else: ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_fl...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `modeling_jamba`

Occurrences: 1

Context: ...ocstring # Adapted from transformers.models.jamba.modeling_jamba.JambaModel class FalconH1Model(FalconH1PreTrained...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `mup_vector`

Occurrences: 12

Context: ...       projected_states = projected_states * self.mup_vector  # ADD Mup Multipliers         d_to_remove = 2 * ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `n_groups`

Occurrences: 35

Context: ...e):     def __init__(self, hidden_size, eps=1e-6, n_groups=1, norm_before_gate=True):         super().__init...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `new_conv_state`

Occurrences: 3

Context: ...te(         self,         layer_idx: int,         new_conv_state: torch.Tensor,         cache_position: torch.Long...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `new_states`

Occurrences: 3

Context: ...y_chunk = decay_chunk.transpose(1, 3)             new_states = (decay_chunk[..., None, None] * states[:, :, No...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `next_cache`

Occurrences: 2

Context: ...ast_key_values.has_previous_state = True          next_cache = None if not use_cache else past_key_values     ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `norm_before_gate`

Occurrences: 7

Context: ...__init__(self, hidden_size, eps=1e-6, n_groups=1, norm_before_gate=True):         super().__init__()         self.we...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `num_heads`

Occurrences: 49

Context: ...` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_states` and...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...,             )             for i in range(config.num_hidden_layers)         }         self.ssm_states = {           ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...states` for mamba cache. Each of these lists has `num_layers` tensors. The expected shape for each tensor     ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `num_logits_to_keep`

Occurrences: 1

Context: ...sk,                 "logits_to_keep": self.config.num_logits_to_keep,                 "cache_position": cache_position...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...           in_channels=self.conv_dim,             out_channels=self.conv_dim,             bias=config.mamba_conv...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ...rameter(torch.ones(self.num_heads))          self.out_proj = nn.Linear(self.intermediate_size, config.hidden...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `outproj_bias`

Occurrences: 1

Context: ..._weight=self.out_proj.weight,                     outproj_bias=self.out_proj.bias,                     headdim=s...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `outproj_weight`

Occurrences: 1

Context: ...elf.mamba_rms_norm else None,                     outproj_weight=self.out_proj.weight,                     outproj...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `output_attentions`

Occurrences: 25

Context: ...HybridMambaAttentionDynamicCache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...nterleave(self.num_heads // self.n_groups, dim=2, output_size=self.num_heads)             C = C.repeat_interlea...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `pad_shape`

Occurrences: 2

Context: ...ly have tensors of either size 4 or 3     """     pad_shape = (0, 0, 0, 0, 0, pad_size, 0, 0) if len(input_te...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `pad_size`

Occurrences: 11

Context: ...ef pad_tensor_by_size(input_tensor: torch.Tensor, pad_size: int):     """     Padding x tensor with `pad_siz...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `pad_tensor_by_size`

Occurrences: 3

Context: ... Helper methods for segment sum computation   def pad_tensor_by_size(input_tensor: torch.Tensor, pad_size: int):     "...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `padding_attention_mask`

Occurrences: 2

Context: ...length = attention_mask.shape[-1]                 padding_attention_mask = (attention_mask[:, None, None, :] == attention_...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...h:, :                 ].to(dtype)                 padding_mask = causal_mask[:, :, :, :mask_length] + padding_at...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `past_key_values`

Occurrences: 34

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `past_key_values_length`

Occurrences: 1

Context: ...      inputs_embeds=input_tensor,                 past_key_values_length=past_seen_tokens,                 is_training=sel...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `position_embeddings`

Occurrences: 9

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `position_ids`

Occurrences: 33

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @can_return_tuple     @auto_docstring     ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `pre_ff_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.pre_ff_layernorm = FalconH1RMSNorm(config.hidden_size, eps=config....

[View in documentation](modeling_falcon_h1.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `previous_states`

Occurrences: 3

Context: ...       if use_precomputed_states:                 previous_states = cache_params.ssm_states[self.layer_idx][:, None...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `projected_states`

Occurrences: 14

Context: ... = hidden_states * self.ssm_in_multiplier         projected_states = self.in_proj(hidden_states)         projected_s...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `projection_size`

Occurrences: 2

Context: ...  # projection of the input hidden states         projection_size = self.intermediate_size + self.conv_dim + self.n...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `projectors_bias`

Occurrences: 1

Context: ...ntermediate_size, config.hidden_size, bias=config.projectors_bias)          if not is_fast_path_available:         ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `query_length`

Occurrences: 4

Context: ...enerate the mask"""         kv_offset = 0         query_length = cache_position.shape[0]         kv_length = sel...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: FalconH1Config, ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `reorder_cache`

Occurrences: 1

Context: ...[layer_idx], self.value_cache[layer_idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reo...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `reset`

Occurrences: 1

Context: ...      return self.conv_states[layer_idx]      def reset(self):         self.conv_states.zero_()         s...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `reshape_into_chunks`

Occurrences: 2

Context: ...ensor, pad_shape, mode="constant", value=0)   def reshape_into_chunks(input_tensor, pad_size, chunk_size):     """     ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `return_final_states`

Occurrences: 2

Context: ...      norm_before_gate=False,                     return_final_states=False,                     **dt_limit_kwargs,    ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...oj_bias          self.layer_norm_epsilon = config.rms_norm_eps         self.groups_time_state_size = config.mamb...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `rmsnorm_eps`

Occurrences: 1

Context: ...elf.mamba_rms_norm else None,                     rmsnorm_eps=self.norm.variance_epsilon if self.mamba_rms_norm...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `rmsnorm_weight`

Occurrences: 1

Context: ...  activation=self.activation,                     rmsnorm_weight=self.norm.weight if self.mamba_rms_norm else None...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = FalconH1RotaryEmbedding(config=config)         ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `scan_output`

Occurrences: 8

Context: ...device(hidden_states.device):                     scan_output, ssm_state = mamba_chunk_scan_combined(          ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `segment_sum`

Occurrences: 3

Context: ...r.shape[2], input_tensor.shape[3]         )   def segment_sum(input_tensor):     """     More stable segment su...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `selective_state_update`

Occurrences: 6

Context: ..._2_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selective_state_update     from mamba_ssm....

[View in documentation](modeling_falcon_h1.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...config=config, layer_idx=layer_idx)          self.self_attn = FalconH1Attention(config, layer_idx)          s...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ..._out_multiplier          attention_hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `seq_idx`

Occurrences: 3

Context: ...  chunk_size=self.chunk_size,                     seq_idx=None,  # was seq_idx                     activati...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `seq_len`

Occurrences: 40

Context: ... can handle both the attention cache (which has a seq_len dimension) and the mamba cache     (which has a c...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `seqlen_offset`

Occurrences: 1

Context: ...: Optional[list[str]] = None,     ):         self.seqlen_offset = 0         self.dtype = dtype         self.has_p...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `sequence_length`

Occurrences: 11

Context: ...: attention mask of size                 `(batch, sequence_length)` where padding elements are indicated by 0.     ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `ssd_combined`

Occurrences: 1

Context: ...ective_state_update     from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_con...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `ssm_in_multiplier`

Occurrences: 4

Context: ...multipliers = config.ssm_multipliers         self.ssm_in_multiplier = config.ssm_in_multiplier      def cuda_kernels_...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `ssm_multipliers`

Occurrences: 2

Context: ...a GPU")          self.zxbcdt_multipliers = config.ssm_multipliers         self.ssm_in_multiplier = config.ssm_in_mu...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `ssm_out_multiplier`

Occurrences: 3

Context: ...ier = config.attention_in_multiplier         self.ssm_out_multiplier = config.ssm_out_multiplier         self.attn_out...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `ssm_state`

Occurrences: 6

Context: ..._states.device):                     scan_output, ssm_state = mamba_chunk_scan_combined(                     ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `ssm_state_size`

Occurrences: 14

Context: ...elf.hidden_size = config.hidden_size         self.ssm_state_size = config.mamba_d_state         self.conv_kernel_s...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `ssm_states`

Occurrences: 21

Context: ...e` for attention cache and `conv_states`     and `ssm_states` for mamba cache. Each of these lists has `num_la...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `ssm_states_reshaped`

Occurrences: 2

Context: ...tes to merge the first two dimensions             ssm_states_reshaped = ssm_states.view(batch_size * self.num_heads, se...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `state_decay_out`

Occurrences: 2

Context: ...tion of off-diagonal blocks; C terms)             state_decay_out = torch.exp(A_cumsum)             C_times_states ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `state_decay_out_permuted`

Occurrences: 2

Context: ..., None, :] * states[:, :, None, ...])             state_decay_out_permuted = state_decay_out.permute(0, 2, 3, 1)            ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `state_size`

Occurrences: 11

Context: ...en multiple of chunk_size, num_heads, head_dim or state_size] -> [bsz, -1, chunk_size, num_heads, head_dim or ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...alconH1Config     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["FalconH1DecoderL...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `target_length`

Occurrences: 7

Context: ...  sequence_length = input_tensor.shape[1]         target_length = (             attention_mask.shape[-1]         ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `tensor_segsum`

Occurrences: 4

Context: ...fill(~mask, 0)     # 3. compute actual cumsum     tensor_segsum = torch.cumsum(input_tensor, dim=-2)      # 4. ap...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `time_step`

Occurrences: 2

Context: ...dx, conv_states, cache_position)                  time_step = nn.functional.softplus(dt + self.dt_bias)      ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `time_step_limit`

Occurrences: 7

Context: ...g.mamba_chunk_size          # FIXME:         self.time_step_limit = (0.0, float("inf"))         self.time_step_min ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `time_step_max`

Occurrences: 1

Context: ...)         self.time_step_min = 0.001         self.time_step_max = 0.1          self.conv_dim = self.intermediate_...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `time_step_min`

Occurrences: 1

Context: ...ime_step_limit = (0.0, float("inf"))         self.time_step_min = 0.001         self.time_step_max = 0.1         ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `torch`

Occurrences: 162

Context: ...e from typing import Any, Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `torch.nn.functional`

Occurrences: 5

Context: ... import Any, Optional, Union  import torch import torch.nn.functional as F from torch import nn  from transformers.acti...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `torch_forward`

Occurrences: 2

Context: ...j(out)         return out      # fmt: off     def torch_forward(         self,         input_states,         cach...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `transformer_layers`

Occurrences: 4

Context: ...config.num_hidden_layers)         }          self.transformer_layers = []         for i in range(config.num_hidden_lay...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...   This file was automatically generated from src/transformers/models/falcon_h1/modular_falcon_h1.py. #         ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `transformers.activations`

Occurrences: 1

Context: ...rch.nn.functional as F from torch import nn  from transformers.activations import ACT2FN  from ... import initialization as ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `transformers.models.jamba.modeling_jamba.JambaModel`

Occurrences: 1

Context: ...eturn mup_vector   @auto_docstring # Adapted from transformers.models.jamba.modeling_jamba.JambaModel class FalconH1Model(FalconH1PreTrainedModel):    ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `transformers.models.mamba2.modeling_mamba2.Mamba2Mixer`

Occurrences: 1

Context: ...onv1d_fn, causal_conv1d_update))   # Adapted from transformers.models.mamba2.modeling_mamba2.Mamba2Mixer class FalconH1Mixer(nn.Module):     """     Falco...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Any, Optional, Union  import torch import ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `update`

Occurrences: 3

Context: ...[layer_idx], self.value_cache[layer_idx]      def update(         self,         key_states: torch.Tensor, ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `update_conv_state`

Occurrences: 2

Context: ...turn self.key_cache[layer_idx].shape[-2]      def update_conv_state(         self,         layer_idx: int,         ne...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `use_bias`

Occurrences: 2

Context: ...self.act = ACT2FN[config.hidden_act]         self.use_bias = config.mamba_proj_bias          self.layer_norm...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `use_cache`

Occurrences: 24

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `use_conv_bias`

Occurrences: 2

Context: ...)         self.layer_idx = layer_idx         self.use_conv_bias = config.mamba_conv_bias         self.activation ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `use_precomputed_states`

Occurrences: 6

Context: ...ze = self.n_groups * self.ssm_state_size          use_precomputed_states = (             cache_params is not None         ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `value_cache`

Occurrences: 14

Context: ...as two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_states`     and `s...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `value_states`

Occurrences: 12

Context: ...  self,         key_states: torch.Tensor,         value_states: torch.Tensor,         layer_idx: int,         ca...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `variance_epsilon`

Occurrences: 6

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps         self.n_groups = n_groups         se...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `vector_shape`

Occurrences: 2

Context: ... zxbcdt_multipliers = config.ssm_multipliers      vector_shape = 2 * intermediate_size + 2 * groups_time_state_s...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `warning_once`

Occurrences: 4

Context: ...if not is_fast_path_available:             logger.warning_once(                 "The fast path is not available ...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...    else:                 previous_states = torch.zeros_like(states[:, :1])             states = torch.cat([pr...

[View in documentation](modeling_falcon_h1.py_docs.md)

### `zxbcdt_multipliers`

Occurrences: 7

Context: ...d when running the model on a GPU")          self.zxbcdt_multipliers = config.ssm_multipliers         self.ssm_in_mult...

[View in documentation](modeling_falcon_h1.py_docs.md)

