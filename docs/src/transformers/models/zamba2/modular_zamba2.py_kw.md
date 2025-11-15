# Keywords: modular_zamba2.py

**File**: `src/transformers/models/zamba2/modular_zamba2.py`
**Keywords extracted**: 277

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_zamba2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_zamba2.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...shAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_zamba2.py_docs.md)

### `Callable`

Occurrences: 2

Context: ... License. import math from collections.abc import Callable from itertools import cycle from typing import Op...

[View in documentation](modular_zamba2.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...2FN from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_zamba2.py_docs.md)

### `FloatTensor`

Occurrences: 17

Context: ...npack[FlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_zamba2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2024 Zyphra Technologies and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_zamba2.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...m_available, ) from ..llama.modeling_llama import LlamaRotaryEmbedding, apply_rotary_pos_emb from ..mamba2.modeling_mamb...

[View in documentation](modular_zamba2.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...w_conv_state: torch.Tensor, cache_position: torch.LongTensor     ) -> torch.Tensor:         conv_state = self....

[View in documentation](modular_zamba2.py_docs.md)

### `MistralAttention`

Occurrences: 1

Context: ...from transformers.models.mistral.modeling_mistral.MistralAttention:     The input dimension here is attention_hidden...

[View in documentation](modular_zamba2.py_docs.md)

### `ModuleList`

Occurrences: 5

Context: ...pter:             self.linear_q_adapter_list = nn.ModuleList([])             self.linear_k_adapter_list = nn.M...

[View in documentation](modular_zamba2.py_docs.md)

### `Optional`

Occurrences: 47

Context: ...le from itertools import cycle from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_zamba2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_zamba2.py_docs.md)

### `PretrainedModel`

Occurrences: 1

Context: ...stantiate once and copy inv_dt in init_weights of PretrainedModel         self.dt_bias = nn.Parameter(torch.ones(se...

[View in documentation](modular_zamba2.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import logging from ...utils.import...

[View in documentation](modular_zamba2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError(                 "You cannot specify both input_i...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2Attention`

Occurrences: 2

Context: ...Embedding(LlamaRotaryEmbedding):     pass   class Zamba2Attention(ZambaAttention):     """     Multi-headed attenti...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2AttentionDecoderLayer`

Occurrences: 4

Context: ..._proj(hidden_state)         return output   class Zamba2AttentionDecoderLayer(ZambaAttentionDecoderLayer):     def __init__(sel...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2Config`

Occurrences: 10

Context: ...tion_forward, ) from .configuration_zamba2 import Zamba2Config   if is_mamba_ssm_available():     from mamba_ssm...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2ForCausalLM`

Occurrences: 2

Context: ...put if return_dict else output.to_tuple()   class Zamba2ForCausalLM(ZambaForCausalLM):     pass   class Zamba2ForSequ...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2ForSequenceClassification`

Occurrences: 2

Context: ...a2ForCausalLM(ZambaForCausalLM):     pass   class Zamba2ForSequenceClassification(ZambaForSequenceClassification):     pass   __all...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2HybridDynamicCache`

Occurrences: 12

Context: ...ass Zamba2RMSNorm(ZambaRMSNorm):     pass   class Zamba2HybridDynamicCache(ZambaHybridDynamicCache):     """     A dynamic c...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2HybridLayer`

Occurrences: 2

Context: ...fig.hidden_size, eps=config.rms_norm_eps)   class Zamba2HybridLayer(ZambaHybridLayer):     def __init__(         self...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2MLP`

Occurrences: 2

Context: ...den_states, cache_params, attention_mask)   class Zamba2MLP(nn.Module):     def __init__(self, config: Zamba2...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2MambaDecoderLayer`

Occurrences: 5

Context: ...lf_attn_weights,)          return outputs   class Zamba2MambaDecoderLayer(ZambaMambaDecoderLayer):     def __init__(self, c...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2MambaMixer`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class Zamba2MambaMixer(nn.Module):     """     Compute ∆, A, B, C, and D...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2Model`

Occurrences: 2

Context: ....log(A))             init.ones_(module.D)   class Zamba2Model(ZambaModel, Zamba2PreTrainedModel):     """     M...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2PreTrainedModel`

Occurrences: 4

Context: ...outputs[2:]          return layer_outputs   class Zamba2PreTrainedModel(PreTrainedModel):     config: Zamba2Config     ba...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2RMSNorm`

Occurrences: 3

Context: ...lf.weight * hidden_states.to(input_dtype)   class Zamba2RMSNorm(ZambaRMSNorm):     pass   class Zamba2HybridDynam...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2RMSNormGated`

Occurrences: 2

Context: ...B"  logger = logging.get_logger(__name__)   class Zamba2RMSNormGated(torch.nn.Module):     def __init__(self, hidden_s...

[View in documentation](modular_zamba2.py_docs.md)

### `Zamba2RotaryEmbedding`

Occurrences: 2

Context: ...eturn self.key_cache[layer_idx].shape[-2]   class Zamba2RotaryEmbedding(LlamaRotaryEmbedding):     pass   class Zamba2Att...

[View in documentation](modular_zamba2.py_docs.md)

### `ZambaAttention`

Occurrences: 2

Context: ...ment_sum from ..zamba.modeling_zamba import (     ZambaAttention,     ZambaAttentionDecoderLayer,     ZambaForCaus...

[View in documentation](modular_zamba2.py_docs.md)

### `ZambaAttentionDecoderLayer`

Occurrences: 2

Context: ...a.modeling_zamba import (     ZambaAttention,     ZambaAttentionDecoderLayer,     ZambaForCausalLM,     ZambaForSequenceClassi...

[View in documentation](modular_zamba2.py_docs.md)

### `ZambaForSequenceClassification`

Occurrences: 2

Context: ...aAttentionDecoderLayer,     ZambaForCausalLM,     ZambaForSequenceClassification,     ZambaHybridDynamicCache,     ZambaHybridLaye...

[View in documentation](modular_zamba2.py_docs.md)

### `ZambaHybridDynamicCache`

Occurrences: 2

Context: ...CausalLM,     ZambaForSequenceClassification,     ZambaHybridDynamicCache,     ZambaHybridLayer,     ZambaMambaDecoderLayer...

[View in documentation](modular_zamba2.py_docs.md)

### `ZambaHybridLayer`

Occurrences: 2

Context: ...eClassification,     ZambaHybridDynamicCache,     ZambaHybridLayer,     ZambaMambaDecoderLayer,     ZambaModel,     ...

[View in documentation](modular_zamba2.py_docs.md)

### `ZambaMambaDecoderLayer`

Occurrences: 2

Context: ...ambaHybridDynamicCache,     ZambaHybridLayer,     ZambaMambaDecoderLayer,     ZambaModel,     ZambaRMSNorm,     eager_atte...

[View in documentation](modular_zamba2.py_docs.md)

### `ZambaModel`

Occurrences: 2

Context: ...ZambaHybridLayer,     ZambaMambaDecoderLayer,     ZambaModel,     ZambaRMSNorm,     eager_attention_forward, )...

[View in documentation](modular_zamba2.py_docs.md)

### `__init__`

Occurrences: 17

Context: ...lass Zamba2RMSNormGated(torch.nn.Module):     def __init__(self, hidden_size, group_size, eps=1e-6):        ...

[View in documentation](modular_zamba2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ..._is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modular_zamba2.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...n_size, bias=config.add_bias_linear)         self.act_fn = ACT2FN[config.hidden_act]          self.gate_up...

[View in documentation](modular_zamba2.py_docs.md)

### `adapter_layer_idx`

Occurrences: 4

Context: ....config.use_shared_attention_adapter:             adapter_layer_idx = self.layer_dic[layer_idx]             query_sta...

[View in documentation](modular_zamba2.py_docs.md)

### `adapter_rank`

Occurrences: 8

Context: ...nn.Linear(self.attention_hidden_size, self.config.adapter_rank, bias=False),                         nn.Linear(s...

[View in documentation](modular_zamba2.py_docs.md)

### `add_bias_linear`

Occurrences: 4

Context: ...         projection_size,             bias=config.add_bias_linear,         )         # selective projection used to...

[View in documentation](modular_zamba2.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...idden_states, position_ids=position_ids)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_zamba2.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modular_zamba2.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...llama.modeling_llama import LlamaRotaryEmbedding, apply_rotary_pos_emb from ..mamba2.modeling_mamba2 import pad_tensor_b...

[View in documentation](modular_zamba2.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             **...

[View in documentation](modular_zamba2.py_docs.md)

### `attention_hidden_size`

Occurrences: 8

Context: ...MistralAttention:     The input dimension here is attention_hidden_size = 2 * hidden_size, and head_dim = attention_hidde...

[View in documentation](modular_zamba2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ate(key_states, value_states, layer_idx)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_zamba2.py_docs.md)

### `attention_mask`

Occurrences: 33

Context: ...es: torch.Tensor,         layer_idx: int,         attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modular_zamba2.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_zamba2.py_docs.md)

### `attn_weights`

Occurrences: 4

Context: ...apers/2405.16712).     Additionally, replaced     attn_weights = torch.matmul(query_states, key_states.transpose...

[View in documentation](modular_zamba2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: Zamba2Config     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modular_zamba2.py_docs.md)

### `batch_size`

Occurrences: 42

Context: ..., `key_cache` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_...

[View in documentation](modular_zamba2.py_docs.md)

### `block_id`

Occurrences: 16

Context: ...num_fwd_mem_blocks: Optional[int] = None,         block_id: Optional[int] = None,     ):         super().__i...

[View in documentation](modular_zamba2.py_docs.md)

### `cache`

Occurrences: 9

Context: ...e(ZambaHybridDynamicCache):     """     A dynamic cache that can handle both the attention cache (which h...

[View in documentation](modular_zamba2.py_docs.md)

### `cache_params`

Occurrences: 32

Context: ...elf,         hidden_states: torch.Tensor,         cache_params: Optional[Zamba2HybridDynamicCache] = None,      ...

[View in documentation](modular_zamba2.py_docs.md)

### `cache_position`

Occurrences: 9

Context: ...lf, layer_idx: int, new_conv_state: torch.Tensor, cache_position: torch.LongTensor     ) -> torch.Tensor:         ...

[View in documentation](modular_zamba2.py_docs.md)

### `causal_conv1d`

Occurrences: 1

Context: ..., None  if is_causal_conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update els...

[View in documentation](modular_zamba2.py_docs.md)

### `causal_conv1d_fn`

Occurrences: 6

Context: ...conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update else:     causal_conv1d_upd...

[View in documentation](modular_zamba2.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...tion_mask: Optional[torch.Tensor] = None,         causal_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modular_zamba2.py_docs.md)

### `chunk_size`

Occurrences: 13

Context: ...um_heads = self.config.n_mamba_heads         self.chunk_size = config.chunk_size          self.time_step_limit...

[View in documentation](modular_zamba2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...# limitations under the License. import math from collections.abc import Callable from itertools import cycle from ...

[View in documentation](modular_zamba2.py_docs.md)

### `contextualized_states`

Occurrences: 3

Context: ...and D the state space parameters and compute the `contextualized_states`.     A, D are input independent (see Mamba paper...

[View in documentation](modular_zamba2.py_docs.md)

### `conv_dim`

Occurrences: 8

Context: ...ime_step_max = config.time_step_max          self.conv_dim = self.intermediate_size + 2 * self.n_groups * se...

[View in documentation](modular_zamba2.py_docs.md)

### `conv_kernel_size`

Occurrences: 7

Context: ...sm_state_size = config.mamba_d_state         self.conv_kernel_size = config.mamba_d_conv         self.n_mamba_heads ...

[View in documentation](modular_zamba2.py_docs.md)

### `conv_state`

Occurrences: 16

Context: ...: torch.LongTensor     ) -> torch.Tensor:         conv_state = self.conv_states[layer_idx]         cache_posit...

[View in documentation](modular_zamba2.py_docs.md)

### `conv_states`

Occurrences: 15

Context: ...cache` and `value_cache` for attention cache and `conv_states`     and `ssm_states` for mamba cache. Each of th...

[View in documentation](modular_zamba2.py_docs.md)

### `cuda_kernels_forward`

Occurrences: 2

Context: ...m/Dao-AILab/causal-conv1d"             )      def cuda_kernels_forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_zamba2.py_docs.md)

### `cycle`

Occurrences: 2

Context: ...ections.abc import Callable from itertools import cycle from typing import Optional, Union  import torch ...

[View in documentation](modular_zamba2.py_docs.md)

### `d_conv`

Occurrences: 1

Context: ...n state and has a shape of `(batch_size, d_inner, d_conv)`,     and `ssm_states` represents the ssm state ...

[View in documentation](modular_zamba2.py_docs.md)

### `d_inner`

Occurrences: 3

Context: ...onvolution state and has a shape of `(batch_size, d_inner, d_conv)`,     and `ssm_states` represents the ss...

[View in documentation](modular_zamba2.py_docs.md)

### `d_mlp`

Occurrences: 6

Context: ...j(hidden_states.squeeze(1))  # (B 2D)             d_mlp = (in_projected_states.shape[-1] - d_to_remove) /...

[View in documentation](modular_zamba2.py_docs.md)

### `d_state`

Occurrences: 2

Context: ...m state and has a shape of `(batch_size, d_inner, d_state)`.     """      def __init__(         self, confi...

[View in documentation](modular_zamba2.py_docs.md)

### `d_to_remove`

Occurrences: 2

Context: ...ize = self.n_groups * self.ssm_state_size         d_to_remove = 2 * self.intermediate_size + 2 * self.n_groups ...

[View in documentation](modular_zamba2.py_docs.md)

### `decay_chunk`

Occurrences: 2

Context: ...cat([previous_states, states], dim=1)             decay_chunk = torch.exp(segment_sum(nn.functional.pad(A_cumsu...

[View in documentation](modular_zamba2.py_docs.md)

### `decay_states`

Occurrences: 2

Context: ...ion of off-diagonal blocks; B terms)              decay_states = torch.exp(A_cumsum[:, :, :, -1:] - A_cumsum)   ...

[View in documentation](modular_zamba2.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...e_size, bias=config.add_bias_linear)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_zamba2.py_docs.md)

### `dt_bias`

Occurrences: 14

Context: ...t in init_weights of PretrainedModel         self.dt_bias = nn.Parameter(torch.ones(self.num_heads))       ...

[View in documentation](modular_zamba2.py_docs.md)

### `dt_limit`

Occurrences: 1

Context: ...wargs = {} if self.time_step_limit is None else {"dt_limit": self.time_step_limit}             if attention_...

[View in documentation](modular_zamba2.py_docs.md)

### `dt_limit_kwargs`

Occurrences: 3

Context: ...s) or (intermediate_size, state_size)             dt_limit_kwargs = {} if self.time_step_limit is None else {"dt_li...

[View in documentation](modular_zamba2.py_docs.md)

### `dt_softplus`

Occurrences: 2

Context: ...                 dt_bias=dt_bias,                 dt_softplus=True,             )             hidden_states = h...

[View in documentation](modular_zamba2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...coderLayer,     ZambaModel,     ZambaRMSNorm,     eager_attention_forward, ) from .configuration_zamba2 import Zamba2Config...

[View in documentation](modular_zamba2.py_docs.md)

### `embed_dim`

Occurrences: 3

Context: ...f previous Mamba layer of shape `(batch, seq_len, embed_dim)`             original_hidden_states (`torch.Floa...

[View in documentation](modular_zamba2.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modular_zamba2.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...em_blocks=num_gs, block_id=block_id)         self.feed_forward = Zamba2MLP(config, num_fwd_mem_blocks=num_gs, bl...

[View in documentation](modular_zamba2.py_docs.md)

### `final_layernorm`

Occurrences: 2

Context: ...tation = config._attn_implementation         self.final_layernorm = Zamba2RMSNorm(config.hidden_size, eps=config.rm...

[View in documentation](modular_zamba2.py_docs.md)

### `first_transformer_layer_id`

Occurrences: 2

Context: ...        self._tied_weights_keys = {}         self.first_transformer_layer_id = 0         for layer_id, layer_type in enumerate...

[View in documentation](modular_zamba2.py_docs.md)

### `forward`

Occurrences: 7

Context: ...eps         self.group_size = group_size      def forward(self, hidden_states, gate=None):         input_dt...

[View in documentation](modular_zamba2.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ...ks         self.block_id = block_id          self.gate_up_proj = nn.Linear(self.hidden_size, 2 * self.intermedia...

[View in documentation](modular_zamba2.py_docs.md)

### `gate_up_proj_adapter`

Occurrences: 3

Context: ...onfig.num_mem_blocks == block_id:                 gate_up_proj_adapter = nn.Sequential(                     nn.Linear(se...

[View in documentation](modular_zamba2.py_docs.md)

### `gate_up_proj_adapter_list`

Occurrences: 3

Context: ....act_fn = ACT2FN[config.hidden_act]          self.gate_up_proj_adapter_list = nn.ModuleList([])         for i in range(self.n...

[View in documentation](modular_zamba2.py_docs.md)

### `gate_up_state`

Occurrences: 7

Context: ...ward(self, hidden_state, layer_idx=None):         gate_up_state = self.gate_up_proj(hidden_state)         layer_i...

[View in documentation](modular_zamba2.py_docs.md)

### `get_layers`

Occurrences: 2

Context: ...     blocks = cycle(blocks)         layers = self.get_layers(blocks, linear_layers, mamba_layers)         self...

[View in documentation](modular_zamba2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._FOR_DOC = "Zyphra/Zamba2-2.7B"  logger = logging.get_logger(__name__)   class Zamba2RMSNormGated(torch.nn.Mod...

[View in documentation](modular_zamba2.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ....zero_()         self.ssm_states.zero_()      def get_seq_length(self, layer_idx: Optional[int] = 0) -> int:      ...

[View in documentation](modular_zamba2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ..._emb = Zamba2RotaryEmbedding(config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modular_zamba2.py_docs.md)

### `group_count`

Occurrences: 3

Context: ...efix_dims, last_dim = hidden_states.shape         group_count = last_dim // self.group_size         hidden_stat...

[View in documentation](modular_zamba2.py_docs.md)

### `group_size`

Occurrences: 7

Context: ...h.nn.Module):     def __init__(self, hidden_size, group_size, eps=1e-6):         super().__init__()         se...

[View in documentation](modular_zamba2.py_docs.md)

### `groups_time_state_size`

Occurrences: 5

Context: ...ch_size, seq_len, _ = hidden_states.shape         groups_time_state_size = self.n_groups * self.ssm_state_size         d_t...

[View in documentation](modular_zamba2.py_docs.md)

### `has_previous_state`

Occurrences: 8

Context: ...lock_type = config.layers_block_type         self.has_previous_state = False         self.intermediate_size = int(conf...

[View in documentation](modular_zamba2.py_docs.md)

### `head_dim`

Occurrences: 37

Context: ...have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_states` and `ssm_states` have ...

[View in documentation](modular_zamba2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ..._bias_linear)         self.act_fn = ACT2FN[config.hidden_act]          self.gate_up_proj_adapter_list = nn.Mod...

[View in documentation](modular_zamba2.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_zamba2.py_docs.md)

### `hidden_size`

Occurrences: 20

Context: ...ormGated(torch.nn.Module):     def __init__(self, hidden_size, group_size, eps=1e-6):         super().__init__(...

[View in documentation](modular_zamba2.py_docs.md)

### `hidden_state`

Occurrences: 5

Context: ...numerate(layer_block_map)}      def forward(self, hidden_state, layer_idx=None):         gate_up_state = self.ga...

[View in documentation](modular_zamba2.py_docs.md)

### `hidden_states`

Occurrences: 107

Context: ...lf.group_size = group_size      def forward(self, hidden_states, gate=None):         input_dtype = hidden_states....

[View in documentation](modular_zamba2.py_docs.md)

### `hidden_states_group`

Occurrences: 5

Context: ...group_count = last_dim // self.group_size         hidden_states_group = hidden_states.view(*prefix_dims, group_count, s...

[View in documentation](modular_zamba2.py_docs.md)

### `hidden_states_reshaped`

Occurrences: 2

Context: ..._groups, C.shape[1] // self.n_groups)             hidden_states_reshaped = hidden_states.view(batch_size, self.num_heads, ...

[View in documentation](modular_zamba2.py_docs.md)

### `hybrid_layer_ids`

Occurrences: 4

Context: ..._mem_blocks         self.layer_block_map = config.hybrid_layer_ids         self.block_id = block_id          if conf...

[View in documentation](modular_zamba2.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...Unpack from ...utils import logging from ...utils.import_utils import (     is_causal_conv1d_available,     is_m...

[View in documentation](modular_zamba2.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...size         self.conv1d = nn.Conv1d(             in_channels=self.conv_dim,             out_channels=self.conv...

[View in documentation](modular_zamba2.py_docs.md)

### `in_proj`

Occurrences: 6

Context: ...ize + self.conv_dim + self.num_heads         self.in_proj = nn.Linear(             self.hidden_size,       ...

[View in documentation](modular_zamba2.py_docs.md)

### `in_projected_states`

Occurrences: 3

Context: ... and cache_params.has_previous_state:             in_projected_states = self.in_proj(hidden_states.squeeze(1))  # (B 2D...

[View in documentation](modular_zamba2.py_docs.md)

### `init_weights`

Occurrences: 1

Context: ...on)         # instantiate once and copy inv_dt in init_weights of PretrainedModel         self.dt_bias = nn.Para...

[View in documentation](modular_zamba2.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_zamba2.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ... forward(self, hidden_states, gate=None):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modular_zamba2.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...rn layers      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_zamba2.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...den_states], dim=-1)         hidden_states = self.input_layernorm(hidden_states)         hidden_states, self_attn_w...

[View in documentation](modular_zamba2.py_docs.md)

### `input_not_masked`

Occurrences: 3

Context: ...   if attention_mask is not None:                 input_not_masked = torch.all(attention_mask == 1)             else...

[View in documentation](modular_zamba2.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_zamba2.py_docs.md)

### `input_states`

Occurrences: 7

Context: ...n out      # fmt: off     def torch_forward(self, input_states, cache_params: Optional[Zamba2HybridDynamicCache]...

[View in documentation](modular_zamba2.py_docs.md)

### `inputs_embeds`

Occurrences: 11

Context: ...ptional[Zamba2HybridDynamicCache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_zamba2.py_docs.md)

### `intermediate_size`

Occurrences: 27

Context: ...     self.has_previous_state = False         self.intermediate_size = int(config.mamba_expand * config.hidden_size)  ...

[View in documentation](modular_zamba2.py_docs.md)

### `inv_dt`

Occurrences: 3

Context: ...scretization)         # instantiate once and copy inv_dt in init_weights of PretrainedModel         self.d...

[View in documentation](modular_zamba2.py_docs.md)

### `is_fast_path_available`

Occurrences: 3

Context: ...sal_conv1d_update, causal_conv1d_fn = None, None  is_fast_path_available = all((selective_state_update, causal_conv1d_fn, ...

[View in documentation](modular_zamba2.py_docs.md)

### `is_mamba_ssm_available`

Occurrences: 2

Context: ...tils import (     is_causal_conv1d_available,     is_mamba_ssm_available, ) from ..llama.modeling_llama import LlamaRotary...

[View in documentation](modular_zamba2.py_docs.md)

### `itertools`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from itertools import cycle from typing import Optional, Union  ...

[View in documentation](modular_zamba2.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...f.q_proj(hidden_states)         key_states = self.k_proj(hidden_states)         value_states = self.v_proj...

[View in documentation](modular_zamba2.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...self.conv_dim,             bias=True,             kernel_size=config.mamba_d_conv,             groups=self.conv...

[View in documentation](modular_zamba2.py_docs.md)

### `key_cache`

Occurrences: 7

Context: ...    This cache has two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_...

[View in documentation](modular_zamba2.py_docs.md)

### `key_states`

Occurrences: 12

Context: ...ced     attn_weights = torch.matmul(query_states, key_states.transpose(2, 3)) / math.sqrt(self.head_dim) with ...

[View in documentation](modular_zamba2.py_docs.md)

### `last_dim`

Occurrences: 2

Context: ...ilu(gate.to(torch.float32))         *prefix_dims, last_dim = hidden_states.shape         group_count = last_...

[View in documentation](modular_zamba2.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...    output = BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_zamba2.py_docs.md)

### `layer_block_map`

Occurrences: 4

Context: ..._fwd_mem_blocks = num_fwd_mem_blocks         self.layer_block_map = config.hybrid_layer_ids         self.block_id =...

[View in documentation](modular_zamba2.py_docs.md)

### `layer_dic`

Occurrences: 4

Context: ...apter_list.append(linear_v_adapter)          self.layer_dic = {value: index for index, value in enumerate(sel...

[View in documentation](modular_zamba2.py_docs.md)

### `layer_id`

Occurrences: 2

Context: ...  self.first_transformer_layer_id = 0         for layer_id, layer_type in enumerate(self.layers_block_type):...

[View in documentation](modular_zamba2.py_docs.md)

### `layer_idx`

Occurrences: 57

Context: ...ayers)]      def update_conv_state(         self, layer_idx: int, new_conv_state: torch.Tensor, cache_positio...

[View in documentation](modular_zamba2.py_docs.md)

### `layer_outputs`

Occurrences: 12

Context: ...sion of each attention head.         """          layer_outputs = self.shared_transformer(             hidden_sta...

[View in documentation](modular_zamba2.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...st_transformer_layer_id = 0         for layer_id, layer_type in enumerate(self.layers_block_type):            ...

[View in documentation](modular_zamba2.py_docs.md)

### `layers_block_type`

Occurrences: 8

Context: ...ne     ):         self.dtype = dtype         self.layers_block_type = config.layers_block_type         self.has_previ...

[View in documentation](modular_zamba2.py_docs.md)

### `linear_k_adapter`

Occurrences: 3

Context: ...False),                     )                     linear_k_adapter = nn.Sequential(                         nn.Linea...

[View in documentation](modular_zamba2.py_docs.md)

### `linear_k_adapter_list`

Occurrences: 3

Context: ...adapter_list = nn.ModuleList([])             self.linear_k_adapter_list = nn.ModuleList([])             self.linear_v_ada...

[View in documentation](modular_zamba2.py_docs.md)

### `linear_layers`

Occurrences: 7

Context: ...um_mem_blocks)]         mamba_layers = []         linear_layers = []         self.layers_block_type = config.laye...

[View in documentation](modular_zamba2.py_docs.md)

### `linear_q_adapter`

Occurrences: 3

Context: ...g.num_mem_blocks == block_id:                     linear_q_adapter = nn.Sequential(                         nn.Linea...

[View in documentation](modular_zamba2.py_docs.md)

### `linear_q_adapter_list`

Occurrences: 3

Context: ...ig.use_shared_attention_adapter:             self.linear_q_adapter_list = nn.ModuleList([])             self.linear_k_ada...

[View in documentation](modular_zamba2.py_docs.md)

### `linear_v_adapter`

Occurrences: 3

Context: ...False),                     )                     linear_v_adapter = nn.Sequential(                         nn.Linea...

[View in documentation](modular_zamba2.py_docs.md)

### `linear_v_adapter_list`

Occurrences: 3

Context: ...adapter_list = nn.ModuleList([])             self.linear_v_adapter_list = nn.ModuleList([])              for i in range(s...

[View in documentation](modular_zamba2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import logging from ...utils.import_utils import (     is_causal...

[View in documentation](modular_zamba2.py_docs.md)

### `mamba_chunk_scan_combined`

Occurrences: 3

Context: ...    from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_conv1d_scan_combined else:     selec...

[View in documentation](modular_zamba2.py_docs.md)

### `mamba_d_conv`

Occurrences: 4

Context: ...ba_d_state         self.conv_kernel_size = config.mamba_d_conv         self.n_mamba_heads = config.n_mamba_heads...

[View in documentation](modular_zamba2.py_docs.md)

### `mamba_d_state`

Occurrences: 3

Context: ...hidden_size)         self.ssm_state_size = config.mamba_d_state         self.conv_kernel_size = config.mamba_d_co...

[View in documentation](modular_zamba2.py_docs.md)

### `mamba_decoder`

Occurrences: 1

Context: ...rmer_hidden_states)          layer_outputs = self.mamba_decoder(             hidden_states,             transform...

[View in documentation](modular_zamba2.py_docs.md)

### `mamba_expand`

Occurrences: 2

Context: ...False         self.intermediate_size = int(config.mamba_expand * config.hidden_size)         self.ssm_state_size...

[View in documentation](modular_zamba2.py_docs.md)

### `mamba_headdim`

Occurrences: 2

Context: ...           batch_size, self.n_mamba_heads, config.mamba_headdim, self.ssm_state_size, device=device, dtype=dtype ...

[View in documentation](modular_zamba2.py_docs.md)

### `mamba_layers`

Occurrences: 9

Context: ...k) for k in range(config.num_mem_blocks)]         mamba_layers = []         linear_layers = []         self.laye...

[View in documentation](modular_zamba2.py_docs.md)

### `mamba_ngroups`

Occurrences: 2

Context: ...              self.intermediate_size + 2 * config.mamba_ngroups * config.mamba_d_state,                 self.conv...

[View in documentation](modular_zamba2.py_docs.md)

### `mamba_ssm`

Occurrences: 2

Context: ...ba2Config   if is_mamba_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selectiv...

[View in documentation](modular_zamba2.py_docs.md)

### `mamba_ssm.ops.triton.selective_state_update`

Occurrences: 1

Context: ...ba2Config   if is_mamba_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selective_state_update     from mamba_ssm....

[View in documentation](modular_zamba2.py_docs.md)

### `mamba_ssm.ops.triton.ssd_combined`

Occurrences: 1

Context: ...ate_update import selective_state_update     from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_con...

[View in documentation](modular_zamba2.py_docs.md)

### `math`

Occurrences: 6

Context: ...sions and # limitations under the License. import math from collections.abc import Callable from itertoo...

[View in documentation](modular_zamba2.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...`True`: using rescaled `rope_theta` and extended `max_position_embeddings`."                 )             self.rotary_emb ...

[View in documentation](modular_zamba2.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modular_zamba2.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...lable,     is_mamba_ssm_available, ) from ..llama.modeling_llama import LlamaRotaryEmbedding, apply_rotary_pos_emb...

[View in documentation](modular_zamba2.py_docs.md)

### `modeling_mistral`

Occurrences: 1

Context: ...er.      Adapted from transformers.models.mistral.modeling_mistral.MistralAttention:     The input dimension here is...

[View in documentation](modular_zamba2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_u...

[View in documentation](modular_zamba2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_zamba2.py_docs.md)

### `modeling_zamba`

Occurrences: 1

Context: ...ze, reshape_into_chunks, segment_sum from ..zamba.modeling_zamba import (     ZambaAttention,     ZambaAttentionDe...

[View in documentation](modular_zamba2.py_docs.md)

### `n_groups`

Occurrences: 27

Context: ..._eff_path = config.use_mem_eff_path          self.n_groups = config.mamba_ngroups         self.head_dim = co...

[View in documentation](modular_zamba2.py_docs.md)

### `n_mamba_heads`

Occurrences: 5

Context: ...nv_kernel_size = config.mamba_d_conv         self.n_mamba_heads = config.n_mamba_heads         self.transformer_l...

[View in documentation](modular_zamba2.py_docs.md)

### `new_conv_state`

Occurrences: 2

Context: ... update_conv_state(         self, layer_idx: int, new_conv_state: torch.Tensor, cache_position: torch.LongTensor  ...

[View in documentation](modular_zamba2.py_docs.md)

### `new_states`

Occurrences: 3

Context: ...permuted[:, :, None, ...]).sum(dim=2)             new_states = result.permute(0, 2, 1, 3, 4)             state...

[View in documentation](modular_zamba2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...dDynamicCache     _is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modular_zamba2.py_docs.md)

### `norm_before_gate`

Occurrences: 1

Context: ...       ngroups=self.n_groups,                     norm_before_gate=False,                     return_final_states=Tr...

[View in documentation](modular_zamba2.py_docs.md)

### `num_fwd_mem_blocks`

Occurrences: 10

Context: ...         layer_idx: Optional[int] = None,         num_fwd_mem_blocks: Optional[int] = None,         block_id: Optional...

[View in documentation](modular_zamba2.py_docs.md)

### `num_gs`

Occurrences: 3

Context: ...= None):         self.block_id = block_id         num_gs = len(config.hybrid_layer_ids)         super().__...

[View in documentation](modular_zamba2.py_docs.md)

### `num_heads`

Occurrences: 44

Context: ...` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_states` and...

[View in documentation](modular_zamba2.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...elf.ssm_states = {}         for i in range(config.num_hidden_layers):             self.conv_states[i] = torch.zeros( ...

[View in documentation](modular_zamba2.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...states` for mamba cache. Each of these lists has `num_layers` tensors. The expected shape for each tensor     ...

[View in documentation](modular_zamba2.py_docs.md)

### `num_mem_blocks`

Occurrences: 4

Context: ...um_fwd_mem_blocks):                 if i % config.num_mem_blocks == block_id:                     linear_q_adapter...

[View in documentation](modular_zamba2.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...hape, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_zamba2.py_docs.md)

### `original_hidden_states`

Occurrences: 11

Context: ...2 comes from the input being the concatenation of original_hidden_states with the output of the previous (mamba) layer    ...

[View in documentation](modular_zamba2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...           in_channels=self.conv_dim,             out_channels=self.conv_dim,             bias=True,            ...

[View in documentation](modular_zamba2.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ...rameter(torch.ones(self.num_heads))          self.out_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_zamba2.py_docs.md)

### `outproj_bias`

Occurrences: 1

Context: ..._weight=self.out_proj.weight,                     outproj_bias=self.out_proj.bias,                     headdim=s...

[View in documentation](modular_zamba2.py_docs.md)

### `outproj_weight`

Occurrences: 1

Context: ...s=self.norm.variance_epsilon,                     outproj_weight=self.out_proj.weight,                     outproj...

[View in documentation](modular_zamba2.py_docs.md)

### `output_attentions`

Occurrences: 22

Context: ...ptional[Zamba2HybridDynamicCache] = None,         output_attentions: Optional[bool] = False,         position_embeddi...

[View in documentation](modular_zamba2.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_zamba2.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...nterleave(self.num_heads // self.n_groups, dim=2, output_size=self.num_heads)             C = C.repeat_interlea...

[View in documentation](modular_zamba2.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ...s, dim=2, output_size=self.num_heads)             pad_size = (self.chunk_size - seq_len % self.chunk_size) %...

[View in documentation](modular_zamba2.py_docs.md)

### `pad_tensor_by_size`

Occurrences: 2

Context: ...tary_pos_emb from ..mamba2.modeling_mamba2 import pad_tensor_by_size, reshape_into_chunks, segment_sum from ..zamba.mo...

[View in documentation](modular_zamba2.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...config = config         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modular_zamba2.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...config)         self.config = config         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modular_zamba2.py_docs.md)

### `past_key_values`

Occurrences: 30

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Zamba2HybridDynamicCache] = None,      ...

[View in documentation](modular_zamba2.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = (                 past_key_values.get_seq_lengt...

[View in documentation](modular_zamba2.py_docs.md)

### `position_embeddings`

Occurrences: 15

Context: ...ptional[Zamba2HybridDynamicCache] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_zamba2.py_docs.md)

### `position_ids`

Occurrences: 11

Context: ...uple[torch.Tensor, torch.Tensor]] = None,         position_ids: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_zamba2.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def get_layers(self, blocks, linear_layers...

[View in documentation](modular_zamba2.py_docs.md)

### `pre_ff_layernorm`

Occurrences: 1

Context: ...**kwargs,         )          hidden_states = self.pre_ff_layernorm(hidden_states)         hidden_states = self.feed_...

[View in documentation](modular_zamba2.py_docs.md)

### `prefix_dims`

Occurrences: 3

Context: ....functional.silu(gate.to(torch.float32))         *prefix_dims, last_dim = hidden_states.shape         group_cou...

[View in documentation](modular_zamba2.py_docs.md)

### `prefix_pattern`

Occurrences: 2

Context: ...config.hybrid_layer_ids) > 1:                     prefix_pattern = f"layers.{layer_id}.shared_transformer"        ...

[View in documentation](modular_zamba2.py_docs.md)

### `previous_states`

Occurrences: 3

Context: ... cache_params.has_previous_state:                 previous_states = cache_params.ssm_states[self.layer_idx][:, None...

[View in documentation](modular_zamba2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import logging from ....

[View in documentation](modular_zamba2.py_docs.md)

### `projected_states`

Occurrences: 8

Context: ...   # 1. Gated MLP's linear projection             projected_states = self.in_proj(hidden_states)             A = -to...

[View in documentation](modular_zamba2.py_docs.md)

### `projection_size`

Occurrences: 2

Context: ...  # projection of the input hidden states         projection_size = self.intermediate_size + self.conv_dim + self.n...

[View in documentation](modular_zamba2.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ..., -1, self.head_dim)          query_states = self.q_proj(hidden_states)         key_states = self.k_proj(h...

[View in documentation](modular_zamba2.py_docs.md)

### `query_states`

Occurrences: 10

Context: ...ionally, replaced     attn_weights = torch.matmul(query_states, key_states.transpose(2, 3)) / math.sqrt(self.hea...

[View in documentation](modular_zamba2.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...1, self.ssm_state_size).float()             B = B.repeat_interleave(self.num_heads // self.n_groups, dim=2, output_si...

[View in documentation](modular_zamba2.py_docs.md)

### `reset`

Occurrences: 1

Context: ...      return self.conv_states[layer_idx]      def reset(self):         self.conv_states.zero_()         s...

[View in documentation](modular_zamba2.py_docs.md)

### `reshape_into_chunks`

Occurrences: 2

Context: ...mamba2.modeling_mamba2 import pad_tensor_by_size, reshape_into_chunks, segment_sum from ..zamba.modeling_zamba import (...

[View in documentation](modular_zamba2.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_zamba2.py_docs.md)

### `return_final_states`

Occurrences: 2

Context: ...      norm_before_gate=False,                     return_final_states=True,                     **dt_limit_kwargs,     ...

[View in documentation](modular_zamba2.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ...rm = Zamba2RMSNorm(config.hidden_size, eps=config.rms_norm_eps)   class Zamba2HybridLayer(ZambaHybridLayer):    ...

[View in documentation](modular_zamba2.py_docs.md)

### `rmsnorm_eps`

Occurrences: 1

Context: ...norm_weight=self.norm.weight,                     rmsnorm_eps=self.norm.variance_epsilon,                     o...

[View in documentation](modular_zamba2.py_docs.md)

### `rmsnorm_weight`

Occurrences: 1

Context: ...  activation=self.activation,                     rmsnorm_weight=self.norm.weight,                     rmsnorm_eps...

[View in documentation](modular_zamba2.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...`use_long_context` set to `True`: using rescaled `rope_theta` and extended `max_position_embeddings`."        ...

[View in documentation](modular_zamba2.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ..._embeddings`."                 )             self.rotary_emb = Zamba2RotaryEmbedding(config)         self.grad...

[View in documentation](modular_zamba2.py_docs.md)

### `scan_output`

Occurrences: 8

Context: ...ntion_mask[:, :, None]).to(dtype)                 scan_output, ssm_state = mamba_chunk_scan_combined(          ...

[View in documentation](modular_zamba2.py_docs.md)

### `segment_sum`

Occurrences: 3

Context: ...2 import pad_tensor_by_size, reshape_into_chunks, segment_sum from ..zamba.modeling_zamba import (     ZambaAtt...

[View in documentation](modular_zamba2.py_docs.md)

### `selective_state_update`

Occurrences: 6

Context: ...ba_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selective_state_update     from mamba_ssm....

[View in documentation](modular_zamba2.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.self_attn = Zamba2Attention(config, layer_idx=-1, num_fwd_m...

[View in documentation](modular_zamba2.py_docs.md)

### `self_attn_weights`

Occurrences: 4

Context: ...t_layernorm(hidden_states)         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modular_zamba2.py_docs.md)

### `seq_idx`

Occurrences: 2

Context: ...  chunk_size=self.chunk_size,                     seq_idx=None,                     activation=self.activat...

[View in documentation](modular_zamba2.py_docs.md)

### `seq_len`

Occurrences: 27

Context: ... can handle both the attention cache (which has a seq_len dimension) and the mamba cache     (which has a c...

[View in documentation](modular_zamba2.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...: attention mask of size                 `(batch, sequence_length)` where padding elements are indicated by 0.     ...

[View in documentation](modular_zamba2.py_docs.md)

### `shared_transf`

Occurrences: 1

Context: ...ared_transformer, linear, mamba)         del self.shared_transf         self.shared_transformer = shared_transfor...

[View in documentation](modular_zamba2.py_docs.md)

### `shared_transformer`

Occurrences: 7

Context: ...ambaHybridLayer):     def __init__(         self, shared_transformer: Zamba2AttentionDecoderLayer, linear: nn.Linear, ...

[View in documentation](modular_zamba2.py_docs.md)

### `split_projection_dim`

Occurrences: 2

Context: ..._states.shape[-1] - d_to_remove) // 2             split_projection_dim = [d_mlp, d_mlp, self.intermediate_size, self.con...

[View in documentation](modular_zamba2.py_docs.md)

### `ssd_combined`

Occurrences: 1

Context: ...ective_state_update     from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_con...

[View in documentation](modular_zamba2.py_docs.md)

### `ssm_state`

Occurrences: 11

Context: ...s None and input_not_masked:                 out, ssm_state = mamba_split_conv1d_scan_combined(              ...

[View in documentation](modular_zamba2.py_docs.md)

### `ssm_state_size`

Occurrences: 16

Context: ...g.mamba_expand * config.hidden_size)         self.ssm_state_size = config.mamba_d_state         self.conv_kernel_s...

[View in documentation](modular_zamba2.py_docs.md)

### `ssm_states`

Occurrences: 17

Context: ...e` for attention cache and `conv_states`     and `ssm_states` for mamba cache. Each of these lists has `num_la...

[View in documentation](modular_zamba2.py_docs.md)

### `ssm_states_reshaped`

Occurrences: 2

Context: ...tes to merge the first two dimensions             ssm_states_reshaped = ssm_states.view(batch_size * self.num_heads, se...

[View in documentation](modular_zamba2.py_docs.md)

### `state_decay_out`

Occurrences: 2

Context: ...tion of off-diagonal blocks; C terms)             state_decay_out = torch.exp(A_cumsum)             # compute Yoff ...

[View in documentation](modular_zamba2.py_docs.md)

### `state_decay_out_permuted`

Occurrences: 2

Context: ..., None, :] * states[:, :, None, ...])             state_decay_out_permuted = state_decay_out.permute(0, 2, 3, 1)            ...

[View in documentation](modular_zamba2.py_docs.md)

### `state_size`

Occurrences: 9

Context: ...og.float())  # (num_heads) or (intermediate_size, state_size)             dt_limit_kwargs = {} if self.time_st...

[View in documentation](modular_zamba2.py_docs.md)

### `states_permuted`

Occurrences: 2

Context: ...pad(A_cumsum[:, :, :, -1], (1, 0))))              states_permuted = states.permute(0, 2, 1, 3, 4)             resul...

[View in documentation](modular_zamba2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... Zamba2Config     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["Zamba2AttentionD...

[View in documentation](modular_zamba2.py_docs.md)

### `time_step`

Occurrences: 2

Context: ...   else:                 gate, hidden_states_B_C, time_step = torch.split(                     projected_stat...

[View in documentation](modular_zamba2.py_docs.md)

### `time_step_floor`

Occurrences: 1

Context: ...ime_step_min)             ).clamp(min=self.config.time_step_floor)             # # Inverse of softplus: https://git...

[View in documentation](modular_zamba2.py_docs.md)

### `time_step_limit`

Occurrences: 4

Context: ...self.chunk_size = config.chunk_size          self.time_step_limit = config.time_step_limit         self.time_step_m...

[View in documentation](modular_zamba2.py_docs.md)

### `time_step_max`

Occurrences: 4

Context: ...time_step_min = config.time_step_min         self.time_step_max = config.time_step_max          self.conv_dim = s...

[View in documentation](modular_zamba2.py_docs.md)

### `time_step_min`

Occurrences: 6

Context: ..._step_limit = config.time_step_limit         self.time_step_min = config.time_step_min         self.time_step_max...

[View in documentation](modular_zamba2.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...         return output if return_dict else output.to_tuple()   class Zamba2ForCausalLM(ZambaForCausalLM):   ...

[View in documentation](modular_zamba2.py_docs.md)

### `torch`

Occurrences: 106

Context: ... cycle from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modular_zamba2.py_docs.md)

### `torch_forward`

Occurrences: 2

Context: ...utput)         return out      # fmt: off     def torch_forward(self, input_states, cache_params: Optional[Zamba2...

[View in documentation](modular_zamba2.py_docs.md)

### `transformer_hidden_states`

Occurrences: 5

Context: ...    position_ids=position_ids,         )          transformer_hidden_states = layer_outputs[0]          if output_attentions:...

[View in documentation](modular_zamba2.py_docs.md)

### `transformer_layers`

Occurrences: 4

Context: ...n_mamba_heads = config.n_mamba_heads         self.transformer_layers = []         self._modules = {}         self._par...

[View in documentation](modular_zamba2.py_docs.md)

### `transformers.models.mistral.modeling_mistral.MistralAttention`

Occurrences: 1

Context: ...tention Is All You Need' paper.      Adapted from transformers.models.mistral.modeling_mistral.MistralAttention:     The input dimension here is attention_hidden...

[View in documentation](modular_zamba2.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import Callable from itertools import cycle from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_zamba2.py_docs.md)

### `update_conv_state`

Occurrences: 1

Context: ...or _ in range(config.num_hidden_layers)]      def update_conv_state(         self, layer_idx: int, new_conv_state: to...

[View in documentation](modular_zamba2.py_docs.md)

### `use_cache`

Occurrences: 18

Context: ...    returned tensors for more detail.             use_cache (`bool`, *optional*):                 If set to `...

[View in documentation](modular_zamba2.py_docs.md)

### `use_conv_bias`

Occurrences: 3

Context: ...)         self.layer_idx = layer_idx         self.use_conv_bias = config.use_conv_bias         self.activation = ...

[View in documentation](modular_zamba2.py_docs.md)

### `use_long_context`

Occurrences: 2

Context: ...    if config.use_mem_rope:             if config.use_long_context:                 logger.warning_once(            ...

[View in documentation](modular_zamba2.py_docs.md)

### `use_mem_eff_path`

Occurrences: 3

Context: ... "silu"         self.act = nn.SiLU()         self.use_mem_eff_path = config.use_mem_eff_path          self.n_groups ...

[View in documentation](modular_zamba2.py_docs.md)

### `use_mem_rope`

Occurrences: 2

Context: ...en_shape).transpose(1, 2)          if self.config.use_mem_rope:             cos, sin = position_embeddings      ...

[View in documentation](modular_zamba2.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modular_zamba2.py_docs.md)

### `use_shared_attention_adapter`

Occurrences: 2

Context: ...      self.block_id = block_id          if config.use_shared_attention_adapter:             self.linear_q_adapter_list = nn.Modu...

[View in documentation](modular_zamba2.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...k_proj(hidden_states)         value_states = self.v_proj(hidden_states)         if self.config.use_shared_...

[View in documentation](modular_zamba2.py_docs.md)

### `value_cache`

Occurrences: 4

Context: ...as two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_states`     and `s...

[View in documentation](modular_zamba2.py_docs.md)

### `value_states`

Occurrences: 8

Context: ...  key_states = self.k_proj(hidden_states)         value_states = self.v_proj(hidden_states)         if self.conf...

[View in documentation](modular_zamba2.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps         self.group_size = group_size      d...

[View in documentation](modular_zamba2.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modular_zamba2.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...if not is_fast_path_available:             logger.warning_once(                 "The fast path is not available ...

[View in documentation](modular_zamba2.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...    else:                 previous_states = torch.zeros_like(states[:, :1])             states = torch.cat([pr...

[View in documentation](modular_zamba2.py_docs.md)

