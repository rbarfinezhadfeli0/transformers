# Keywords: modeling_granitemoehybrid.py

**File**: `src/transformers/models/granitemoehybrid/modeling_granitemoehybrid.py`
**Keywords extracted**: 353

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...tional as F  from transformers.activations import ACT2FN  from ... import initialization as init from ...c...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, GraniteMoeHybridForCausalLM          >>> model =...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, MoeCausalLMOutputWithPast, MoeModelOutputWithPas...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...initialization as init from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...ns under the License. from collections.abc import Callable from typing import Any, Optional, TypedDict, Unio...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `DataDependentOutputException`

Occurrences: 1

Context: ...with a fake tensor exception at`)         # (and `DataDependentOutputException`)         expert_size = expert_size.tolist()     ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...raniteFlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteFlashAttentionKwargs`

Occurrences: 3

Context: ....to(dtype=x.dtype), sin.to(dtype=x.dtype)   class GraniteFlashAttentionKwargs(TypedDict, total=False):     """     Keyword argu...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybrid`

Occurrences: 1

Context: ...           logger.warning_once("The fast path for GraniteMoeHybrid will be used when running the model on a GPU")   ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class GraniteMoeHybridAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridConfig`

Occurrences: 12

Context: ...lable from .configuration_granitemoehybrid import GraniteMoeHybridConfig   if is_mamba_2_ssm_available():     from mamba_s...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridDecoderLayer`

Occurrences: 4

Context: ...f.input_size)         return layer_output   class GraniteMoeHybridDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridForCausalLM`

Occurrences: 4

Context: ...verall_loss * num_experts   @auto_docstring class GraniteMoeHybridForCausalLM(GraniteMoeHybridPreTrainedModel, GenerationMixin)...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridMLP`

Occurrences: 2

Context: ...lf.weight * hidden_states.to(input_dtype)   class GraniteMoeHybridMLP(nn.Module):     """     MLP layer for shared expe...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridMambaLayer`

Occurrences: 3

Context: ...s.models.mamba2.modeling_mamba2.Mamba2Mixer class GraniteMoeHybridMambaLayer(nn.Module):     """     Compute ∆, A, B, C, and D...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridMoE`

Occurrences: 2

Context: ...h_index, batch_gates, expert_size, logits   class GraniteMoeHybridMoE(nn.Module):     """     A Sparsely gated mixture ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridModel`

Occurrences: 3

Context: ...init.ones_(module.weight)   @auto_docstring class GraniteMoeHybridModel(GraniteMoeHybridPreTrainedModel):     def __init_...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridParallelExperts`

Occurrences: 6

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class GraniteMoeHybridParallelExperts(nn.Module):     def __init__(self, num_experts: i...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class GraniteMoeHybridPreTrainedModel(PreTrainedModel):     config: GraniteMoeHybridCon...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridRMSNorm`

Occurrences: 5

Context: ...r   @use_kernel_forward_from_hub("RMSNorm") class GraniteMoeHybridRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridRMSNormGated`

Occurrences: 3

Context: ... = nn.Parameter(torch.log(A))         self.norm = GraniteMoeHybridRMSNormGated(self.intermediate_size, eps=self.layer_norm_epsil...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridRotaryEmbedding`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class GraniteMoeHybridRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridTopKGating`

Occurrences: 2

Context: ...utput_list, dim=0)         return results   class GraniteMoeHybridTopKGating(nn.Module):     def __init__(self, input_size: in...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 IBM and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `HybridMambaAttentionDynamicCache`

Occurrences: 6

Context: ...         return attn_output, attn_weights   class HybridMambaAttentionDynamicCache:     """     A dynamic cache that can handle both...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `IntTensor`

Occurrences: 4

Context: ...h.Tensor] = None,         seq_idx: Optional[torch.IntTensor] = None,     ):         # 1. Gated MLP's linear p...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `LongTensor`

Occurrences: 18

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [GraniteMoeHybridDecoderLayer(config...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 2

Context: ...seModelOutputWithPast, MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...        if seq_idx is not None:             raise NotImplementedError(                 "`seq_idx` support requires fast...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `PretrainedModel`

Occurrences: 1

Context: ...stantiate once and copy inv_dt in init_weights of PretrainedModel         self.dt_bias = nn.Parameter(torch.ones(se...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `TypedDict`

Occurrences: 2

Context: ...import Callable from typing import Any, Optional, TypedDict, Union  import torch from torch import nn from to...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...elf):         return len(self.key_cache)      def __getitem__(self, layer_idx):         return self.key_cache[l...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `__init__`

Occurrences: 25

Context: ...rom 'Attention Is All You Need' paper"""      def __init__(self, config: GraniteMoeHybridConfig, layer_idx: ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...or _ in range(config.num_hidden_layers)]      def __len__(self):         return len(self.key_cache)      de...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ..._is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `_update_mamba_mask`

Occurrences: 2

Context: ...t_key_values,         )         mamba_mask = self._update_mamba_mask(attention_mask, cache_position)          # embed ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `apply_mask_to_padding_states`

Occurrences: 5

Context: ...~mask, -torch.inf)     return tensor_segsum   def apply_mask_to_padding_states(hidden_states, attention_mask):     """     Tunes...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...n_multiplier  # Only diff with llama         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `attention_mask`

Occurrences: 53

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `attention_multiplier`

Occurrences: 1

Context: ...num_key_value_heads         self.scaling = config.attention_multiplier  # Only diff with llama         self.attention_dr...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...                 **kwargs,             )          aux_loss = None         if output_router_logits:          ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...nedModel):     config: GraniteMoeHybridConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `batch_gates`

Occurrences: 4

Context: ...k_gates.flatten()  # [num_tokens * top_k]         batch_gates = top_k_gates[index_sorted_experts]  # [num_token...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `batch_index`

Occurrences: 5

Context: ...k_experts.sort(0)  # [num_tokens * top_k]         batch_index = index_sorted_experts.div(self.top_k, rounding_m...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `batch_size`

Occurrences: 49

Context: ..., `key_cache` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `beam_idx`

Occurrences: 5

Context: ...lue_cache[layer_idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `block_sparse_moe`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.block_sparse_moe = GraniteMoeHybridMoE(config)         self.residu...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `cache`

Occurrences: 21

Context: ...MambaAttentionDynamicCache:     """     A dynamic cache that can handle both the attention cache (which h...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `cache_device`

Occurrences: 3

Context: ...rding the cache is on the same device             cache_device = cache_params.ssm_states[self.layer_idx].device ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `cache_kwargs`

Occurrences: 3

Context: ...      if past_key_values is not None:             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `cache_params`

Occurrences: 35

Context: ...elf,         hidden_states: torch.Tensor,         cache_params: Optional[HybridMambaAttentionDynamicCache] = Non...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `cache_position`

Occurrences: 41

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...N  from ... import initialization as init from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import check_model...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `causal_conv1d`

Occurrences: 2

Context: ...= None  if is_causal_conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update els...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `causal_conv1d_fn`

Occurrences: 5

Context: ...conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update else:     causal_conv1d_upd...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...eturn_tuple, logging from ...utils.generic import check_model_inputs from ...utils.import_utils import is_causal_conv1...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `chunk_size`

Occurrences: 29

Context: ...  def reshape_into_chunks(input_tensor, pad_size, chunk_size):     """     Padding input_tensor with `pad_size...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `chunked_hidden_states`

Occurrences: 6

Context: ...states = self.input_linear(hidden_states)         chunked_hidden_states = hidden_states.chunk(2, dim=-1)         hidden_s...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Any, Optional,...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `compute_device`

Occurrences: 4

Context: ...0      if isinstance(gate_logits, tuple):         compute_device = gate_logits[0].device         concatenated_gate...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `concatenated_gate_logits`

Occurrences: 3

Context: ...   compute_device = gate_logits[0].device         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for la...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `configuration_granitemoehybrid`

Occurrences: 1

Context: ..._conv1d_available, is_mamba_2_ssm_available from .configuration_granitemoehybrid import GraniteMoeHybridConfig   if is_mamba_2_ssm...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `contextualized_states`

Occurrences: 3

Context: ...and D the state space parameters and compute the `contextualized_states`.     A, D are input independent (see Mamba paper...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `conv_dim`

Occurrences: 8

Context: ...01         self.time_step_max = 0.1          self.conv_dim = self.intermediate_size + 2 * self.n_groups * se...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `conv_kernel_size`

Occurrences: 7

Context: ...vious_state = False  # only used by mamba         conv_kernel_size = config.mamba_d_conv         ssm_state_size = co...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `conv_states`

Occurrences: 25

Context: ...cache` and `value_cache` for attention cache and `conv_states`     and `ssm_states` for mamba cache. Each of th...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 2

Context: ...mulative sequence length for query state.         cu_seq_lens_k (`torch.LongTensor`)             Gets cumulative ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 2

Context: ...h.compile` graph breaks.      Attributes:         cu_seq_lens_q (`torch.LongTensor`)             Gets cumulative ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `cuda_kernels_forward`

Occurrences: 2

Context: ...e used when running the model on a GPU")      def cuda_kernels_forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `d_conv`

Occurrences: 4

Context: ...n state and has a shape of `(batch_size, d_inner, d_conv)`,     and `ssm_states` represents the ssm state ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `d_inner`

Occurrences: 2

Context: ...onvolution state and has a shape of `(batch_size, d_inner, d_conv)`,     and `ssm_states` represents the ss...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `d_state`

Occurrences: 1

Context: ...m state and has a shape of `(batch_size, d_inner, d_state)`.     """      is_compileable = False      def _...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(             input_...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...         )         # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(         ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `decay_chunk`

Occurrences: 4

Context: ...cat([previous_states, states], dim=1)             decay_chunk = torch.exp(segment_sum(nn.functional.pad(A_cumsu...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `decay_states`

Occurrences: 2

Context: ...tion of off-diagonal blocks; B terms)             decay_states = torch.exp(A_cumsum[:, :, :, -1:] - A_cumsum)   ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers:             # Depending on the la...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `dt_bias`

Occurrences: 14

Context: ...t in init_weights of PretrainedModel         self.dt_bias = nn.Parameter(torch.ones(self.num_heads))       ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `dt_limit`

Occurrences: 1

Context: ...elf.time_step_limit == (0.0, float("inf")) else {"dt_limit": self.time_step_limit}              # 2-4. Fused...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `dt_limit_kwargs`

Occurrences: 3

Context: ...s) or (intermediate_size, state_size)             dt_limit_kwargs = {} if self.time_step_limit == (0.0, float("inf"...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `dt_softplus`

Occurrences: 2

Context: ...                 dt_bias=dt_bias,                 dt_softplus=True,             )             hidden_states = h...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `emb_size`

Occurrences: 2

Context: ... forward(self, layer_input):         bsz, length, emb_size = layer_input.size()         layer_input = layer_...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `embedding_multiplier`

Occurrences: 3

Context: ... self.gradient_checkpointing = False         self.embedding_multiplier = config.embedding_multiplier          # Initiali...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `empty_past_kv`

Occurrences: 4

Context: ...type, `HybridMambaAttentionDynamicCache`          empty_past_kv = past_key_values is None          # If we have c...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None, ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `expert_inputs`

Occurrences: 2

Context: ...xpert_size, _ = self.router(layer_input)          expert_inputs = layer_input[batch_index]         hidden_states ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `expert_mask`

Occurrences: 4

Context: ...= torch.topk(routing_weights, top_k, dim=-1)      expert_mask = torch.nn.functional.one_hot(selected_experts, n...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `expert_outputs`

Occurrences: 6

Context: ...den_states[0]) * chunked_hidden_states[1]         expert_outputs = self.output_linear(hidden_states, expert_size) ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `expert_size`

Occurrences: 10

Context: ...size = output_size      def forward(self, inputs, expert_size):         """         Forward pass of the Granite...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `forward`

Occurrences: 14

Context: ...ze, bias=config.attention_bias         )      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...          >>> model = GraniteMoeHybridForCausalLM.from_pretrained("ibm/PowerMoE-3b")         >>> tokenizer = AutoTo...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `functional`

Occurrences: 12

Context: ...t torch from torch import nn from torch.nn import functional as F  from transformers.activations import ACT2FN...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `fused_moe`

Occurrences: 2

Context: ...project/vllm/blob/main/vllm/model_executor/layers/fused_moe/fused_moe.py)         used in vllm.          Args...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `gate_logits`

Occurrences: 7

Context: ...rn mamba_mask   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... causal_conv1d_fn = None, None   logger = logging.get_logger(__name__)   def repeat_kv(hidden_states: torch.Te...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `get_mask_sizes`

Occurrences: 1

Context: ...dx].index_select(0, beam_idx.to(device))      def get_mask_sizes(self, cache_position: torch.Tensor, layer_idx: in...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `get_seq_length`

Occurrences: 4

Context: ...ven the selected beam indices."""         if self.get_seq_length() > 0:             for layer_idx in range(len(sel...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...HybridRotaryEmbedding(config=config)         self.gradient_checkpointing = False         self.embedding_multiplier = confi...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `groups_time_state_size`

Occurrences: 5

Context: ...ch_size, seq_len, _ = hidden_states.shape         groups_time_state_size = self.n_groups * self.ssm_state_size          us...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `has_experts`

Occurrences: 2

Context: ...: skip MoE if num_local_experts == 0         self.has_experts = getattr(config, "num_local_experts", 0) > 0    ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `has_previous_state`

Occurrences: 5

Context: ...lock_type = config.layers_block_type         self.has_previous_state = False  # only used by mamba         conv_kernel...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `head_dim`

Occurrences: 43

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ....mamba_conv_bias         self.activation = config.hidden_act         self.act = ACT2FN[config.hidden_act]     ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `hidden_size`

Occurrences: 32

Context: ...elf.head_dim = getattr(config, "head_dim", config.hidden_size // config.num_attention_heads)         self.num_k...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `hidden_states`

Occurrences: 121

Context: ...er = logging.get_logger(__name__)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `hidden_states_reshaped`

Occurrences: 2

Context: ..._groups, C.shape[1] // self.n_groups)             hidden_states_reshaped = hidden_states.view(batch_size, self.num_heads, ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...s.generic import check_model_inputs from ...utils.import_utils import is_causal_conv1d_available, is_mamba_2_ssm...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...size         self.conv1d = nn.Conv1d(             in_channels=self.conv_dim,             out_channels=self.conv...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `in_proj`

Occurrences: 4

Context: ...ize + self.conv_dim + self.num_heads         self.in_proj = nn.Linear(             self.hidden_size,       ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `index_add`

Occurrences: 1

Context: ...pert_outputs.device)         layer_output = zeros.index_add(0, batch_index, expert_outputs)         layer_out...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `index_select`

Occurrences: 4

Context: ....key_cache[layer_idx] = self.key_cache[layer_idx].index_select(0, beam_idx.to(device))                 device = ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `index_sorted_experts`

Occurrences: 4

Context: ...ices.flatten()  # [num_tokens * top_k]         _, index_sorted_experts = top_k_experts.sort(0)  # [num_tokens * top_k]  ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `init_weights`

Occurrences: 1

Context: ...on)         # instantiate once and copy inv_dt in init_weights of PretrainedModel         self.dt_bias = nn.Para...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `initialization`

Occurrences: 3

Context: ...ormers.activations import ACT2FN  from ... import initialization as init from ...cache_utils import Cache from ......

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)         if isinstance(module, GraniteMoeHybridMa...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `input_dtype`

Occurrences: 4

Context: ... forward(self, hidden_states, gate=None):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...cessed tokens         # Exception 1: when passing input_embeds, input_ids may be missing entries         # Excep...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ...l_inputs()     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ... type.         self.self_attn = None         self.input_layernorm = GraniteMoeHybridRMSNorm(config.hidden_size, eps...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `input_linear`

Occurrences: 4

Context: ...tivation = ACT2FN[config.hidden_act]         self.input_linear = nn.Linear(self.input_size, self.hidden_size * 2...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `input_list`

Occurrences: 2

Context: ...       Tensor: Output tensor.         """         input_list = inputs.split(expert_size, dim=0)         output...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `input_size`

Occurrences: 21

Context: ...Config):         super().__init__()          self.input_size = config.hidden_size         self.hidden_size = c...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `input_states`

Occurrences: 6

Context: ... off     def torch_forward(         self,         input_states,         cache_params: Optional[HybridMambaAttent...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `input_tensor`

Occurrences: 25

Context: ... segment sum computation   def pad_tensor_by_size(input_tensor: torch.Tensor, pad_size: int):     """     Paddin...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `inputs_embeds`

Occurrences: 20

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `intermediate_size`

Occurrences: 15

Context: ...nv_kernel_size = config.mamba_d_conv         self.intermediate_size = int(config.mamba_expand * self.hidden_size)    ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `inv_dt`

Occurrences: 1

Context: ...scretization)         # instantiate once and copy inv_dt in init_weights of PretrainedModel         self.d...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...s GraniteMoeHybridRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `is_causal_conv1d_available`

Occurrences: 2

Context: ...ck_model_inputs from ...utils.import_utils import is_causal_conv1d_available, is_mamba_2_ssm_available from .configuration_gra...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...of `(batch_size, d_inner, d_state)`.     """      is_compileable = False      def __init__(self, config: GraniteMo...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `is_fast_path_available`

Occurrences: 3

Context: ..., :, None]).to(dtype)      return hidden_states   is_fast_path_available = all((selective_state_update, causal_conv1d_fn, ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         bias=config.mamba_conv_bias,             kernel_size=self.conv_kernel_size,             groups=self.co...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `key_cache`

Occurrences: 18

Context: ...    This cache has two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `kv_length`

Occurrences: 2

Context: ...   query_length = cache_position.shape[0]         kv_length = self.get_seq_length(layer_idx) + query_length  ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `kv_offset`

Occurrences: 2

Context: ...f the cache, used to generate the mask"""         kv_offset = 0         query_length = cache_position.shape[0...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...       return MoeModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `layer_gate`

Occurrences: 2

Context: ...ice         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for layer_gate in gate_logits]...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `layer_idx`

Occurrences: 69

Context: ...ef __init__(self, config: GraniteMoeHybridConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `layer_input`

Occurrences: 6

Context: ...experts_per_tok,         )      def forward(self, layer_input):         bsz, length, emb_size = layer_input.siz...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `layer_mask`

Occurrences: 2

Context: ...(Mamba) or 4D causal mask (Attention)             layer_mask = mamba_mask if decoder_layer.layer_type == "mamb...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 2

Context: ...f.use_bias = config.mamba_proj_bias          self.layer_norm_epsilon = config.rms_norm_eps          self.n_groups = co...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...puts.dtype, device=expert_outputs.device)         layer_output = zeros.index_add(0, batch_index, expert_outputs)...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...oeHybridAttention(config, layer_idx)         self.layer_type = config.layers_block_type[layer_idx]          # ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `layers_block_type`

Occurrences: 5

Context: ..., dtype=torch.float16, device=None):         self.layers_block_type = config.layers_block_type         self.has_previ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ...mamba_mask = None         return mamba_mask   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `logits_scaling`

Occurrences: 3

Context: ...per_tok = config.num_experts_per_tok         self.logits_scaling = config.logits_scaling          # Initialize wei...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...     # Flatten the tokens             loss = self.loss_function(                 logits,                 labels, ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `mamba_chunk_scan_combined`

Occurrences: 2

Context: ...    from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_conv1d_scan_combined else:     selec...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `mamba_chunk_size`

Occurrences: 1

Context: ...fig.mamba_d_head         self.chunk_size = config.mamba_chunk_size          # FIXME:         self.time_step_limit = ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `mamba_conv_bias`

Occurrences: 2

Context: ...x = layer_idx         self.use_conv_bias = config.mamba_conv_bias         self.activation = config.hidden_act      ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `mamba_d_conv`

Occurrences: 2

Context: ...y used by mamba         conv_kernel_size = config.mamba_d_conv         ssm_state_size = config.mamba_d_state    ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `mamba_d_head`

Occurrences: 2

Context: ...fig.mamba_n_heads,                         config.mamba_d_head,                         ssm_state_size,         ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `mamba_d_state`

Occurrences: 2

Context: ...nfig.mamba_d_conv         ssm_state_size = config.mamba_d_state          self.conv_states = []         self.ssm_s...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `mamba_expand`

Occurrences: 2

Context: ...      batch_size,                         (config.mamba_expand * config.hidden_size + 2 * config.mamba_n_groups ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `mamba_mask`

Occurrences: 5

Context: ...n,             past_key_values,         )         mamba_mask = self._update_mamba_mask(attention_mask, cache_p...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `mamba_n_groups`

Occurrences: 2

Context: ...ig.mamba_expand * config.hidden_size + 2 * config.mamba_n_groups * ssm_state_size),                         conv_k...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `mamba_n_heads`

Occurrences: 2

Context: ...       batch_size,                         config.mamba_n_heads,                         config.mamba_d_head,    ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `mamba_proj_bias`

Occurrences: 1

Context: ...config.hidden_act]         self.use_bias = config.mamba_proj_bias          self.layer_norm_epsilon = config.rms_nor...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `mamba_ssm`

Occurrences: 4

Context: ...dConfig   if is_mamba_2_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selectiv...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `mamba_ssm.ops.triton.selective_state_update`

Occurrences: 1

Context: ...dConfig   if is_mamba_2_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selective_state_update     from mamba_ssm....

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `mamba_ssm.ops.triton.ssd_combined`

Occurrences: 1

Context: ...ate_update import selective_state_update     from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_con...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...ol), diagonal=-1)     input_tensor = input_tensor.masked_fill(~mask, 0)     # 3. compute actual cumsum     tens...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...sk.long().cumsum(-1) - 1             position_ids.masked_fill_(attention_mask == 0, 1)             if not empty_...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `max_length_k`

Occurrences: 2

Context: ... Maximum sequence length for query state.         max_length_k (`int`):             Maximum sequence length for ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `max_length_q`

Occurrences: 2

Context: ...cumulative sequence length for key state.         max_length_q (`int`):             Maximum sequence length for ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `model_executor`

Occurrences: 1

Context: ...tps://github.com/vllm-project/vllm/blob/main/vllm/model_executor/layers/fused_moe/fused_moe.py)         used in vl...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `model_inputs`

Occurrences: 6

Context: ...embeds is not None and empty_past_kv:             model_inputs = {"inputs_embeds": inputs_embeds}         else: ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, MoeCausalLMOutput...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `modular_granitemoehybrid`

Occurrences: 2

Context: ...ted from src/transformers/models/granitemoehybrid/modular_granitemoehybrid.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `moe_hidden_states`

Occurrences: 2

Context: ...states)          if self.has_experts:             moe_hidden_states = self.block_sparse_moe(hidden_states)           ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `n_groups`

Occurrences: 24

Context: ..._norm_epsilon = config.rms_norm_eps          self.n_groups = config.mamba_n_groups         self.head_dim = c...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...e__)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `new_states`

Occurrences: 3

Context: ...y_chunk = decay_chunk.transpose(1, 3)             new_states = (decay_chunk[..., None, None] * states[:, :, No...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `norm_before_gate`

Occurrences: 1

Context: ...       ngroups=self.n_groups,                     norm_before_gate=False,                     return_final_states=Fa...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `num_experts`

Occurrences: 29

Context: ...arallelExperts(nn.Module):     def __init__(self, num_experts: int, input_size: int, output_size: int) -> None:...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...onfig.num_local_experts,             top_k=config.num_experts_per_tok,         )      def forward(self, layer_input):  ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `num_heads`

Occurrences: 44

Context: ...` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_states` and...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...sformer_layers = []         for i in range(config.num_hidden_layers):             if self.layers_block_type[i] == "ma...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...states` for mamba cache. Each of these lists has `num_layers` tensors. The expected shape for each tensor     ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `num_local_experts`

Occurrences: 6

Context: ...aniteMoeHybridParallelExperts(             config.num_local_experts, self.input_size, self.hidden_size * 2         ) ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `num_tokens`

Occurrences: 9

Context: ...op_k_indices = logits.topk(self.top_k, dim=1)  # [num_tokens, top_k]         top_k_gates = torch.softmax(top_k...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...k, dim=-1)      expert_mask = torch.nn.functional.one_hot(selected_experts, num_experts)      if attention_...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...           in_channels=self.conv_dim,             out_channels=self.conv_dim,             bias=config.mamba_conv...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ...rameter(torch.ones(self.num_heads))          self.out_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `outproj_bias`

Occurrences: 1

Context: ..._weight=self.out_proj.weight,                     outproj_bias=self.out_proj.bias,                     headdim=s...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `outproj_weight`

Occurrences: 1

Context: ...s=self.norm.variance_epsilon,                     outproj_weight=self.out_proj.weight,                     outproj...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `output_linear`

Occurrences: 4

Context: ...e, self.hidden_size * 2, bias=False)         self.output_linear = nn.Linear(self.hidden_size, self.input_size, bi...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `output_list`

Occurrences: 3

Context: ...t_list = inputs.split(expert_size, dim=0)         output_list = []         for i in range(self.num_experts):   ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `output_router_logits`

Occurrences: 6

Context: ...abels: Optional[torch.LongTensor] = None,         output_router_logits: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `output_size`

Occurrences: 8

Context: ...nterleave(self.num_heads // self.n_groups, dim=2, output_size=self.num_heads)             C = C.repeat_interlea...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `pad_shape`

Occurrences: 2

Context: ...ly have tensors of either size 4 or 3     """     pad_shape = (0, 0, 0, 0, 0, pad_size, 0, 0) if len(input_te...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `pad_size`

Occurrences: 11

Context: ...ef pad_tensor_by_size(input_tensor: torch.Tensor, pad_size: int):     """     Padding x tensor with `pad_siz...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `pad_tensor_by_size`

Occurrences: 3

Context: ... Helper methods for segment sum computation   def pad_tensor_by_size(input_tensor: torch.Tensor, pad_size: int):     "...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `past_key_values`

Occurrences: 29

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...r          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `position_ids`

Occurrences: 19

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = GraniteMoeHybridRMSNorm(config.hidden_size, eps...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     @check_model_inputs() ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ..._logits=outputs.router_logits,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `previous_states`

Occurrences: 3

Context: ...       if use_precomputed_states:                 previous_states = cache_params.ssm_states[self.layer_idx][:, None...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `projected_states`

Occurrences: 6

Context: ...ing_states(hidden_states, attention_mask)         projected_states = self.in_proj(hidden_states)          # Set up d...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `projection_size`

Occurrences: 2

Context: ...  # projection of the input hidden states         projection_size = self.intermediate_size + self.conv_dim + self.n...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...enerate the mask"""         kv_offset = 0         query_length = cache_position.shape[0]         kv_length = sel...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: GraniteMoeHybrid...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `reorder_cache`

Occurrences: 1

Context: ...[layer_idx], self.value_cache[layer_idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reo...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...one   logger = logging.get_logger(__name__)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `reshape_into_chunks`

Occurrences: 2

Context: ...ensor, pad_shape, mode="constant", value=0)   def reshape_into_chunks(input_tensor, pad_size, chunk_size):     """     ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `residual_multiplier`

Occurrences: 4

Context: ...se_moe = GraniteMoeHybridMoE(config)         self.residual_multiplier = config.residual_multiplier  # Only diff with mi...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `return_final_states`

Occurrences: 2

Context: ...      norm_before_gate=False,                     return_final_states=False,                     **dt_limit_kwargs,    ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...oj_bias          self.layer_norm_epsilon = config.rms_norm_eps          self.n_groups = config.mamba_n_groups   ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `rmsnorm_eps`

Occurrences: 1

Context: ...norm_weight=self.norm.weight,                     rmsnorm_eps=self.norm.variance_epsilon,                     o...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `rmsnorm_weight`

Occurrences: 1

Context: ...  activation=self.activation,                     rmsnorm_weight=self.norm.weight,                     rmsnorm_eps...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = GraniteMoeHybridRotaryEmbedding(config=config) ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...atch_index = index_sorted_experts.div(self.top_k, rounding_mode="trunc")  # [num_tokens * top_k]          # gathe...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 3

Context: ...size, config.vocab_size, bias=False)         self.router_aux_loss_coef = config.router_aux_loss_coef         self.num_ex...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `router_logits`

Occurrences: 3

Context: ...load_balancing_loss_func(                 outputs.router_logits,                 self.num_experts,               ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(routing_weights, dim=0)     else:   ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `routing_weights`

Occurrences: 4

Context: ...vice) for layer_gate in gate_logits], dim=0)      routing_weights = torch.nn.functional.softmax(concatenated_gate_l...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `scan_output`

Occurrences: 8

Context: ...          # 3. SSM transformation                 scan_output, ssm_state = mamba_chunk_scan_combined(          ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `segment_sum`

Occurrences: 3

Context: ...r.shape[2], input_tensor.shape[3]         )   def segment_sum(input_tensor):     """     More stable segment su...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `selected_experts`

Occurrences: 2

Context: ...softmax(concatenated_gate_logits, dim=-1)      _, selected_experts = torch.topk(routing_weights, top_k, dim=-1)     ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `selective_state_update`

Occurrences: 6

Context: ..._2_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selective_state_update     from mamba_ssm....

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ...alized, depending on the layer type.         self.self_attn = None         self.input_layernorm = GraniteMoeH...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `seq_idx`

Occurrences: 13

Context: ...tion_mask: Optional[torch.Tensor] = None,         seq_idx: Optional[torch.IntTensor] = None,     ):        ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `seq_len`

Occurrences: 30

Context: ... can handle both the attention cache (which has a seq_len dimension) and the mamba cache     (which has a c...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...layers tensors of             shape [batch_size X sequence_length, num_experts].         num_experts:             N...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `shared_intermediate_size`

Occurrences: 1

Context: ...fig.hidden_size         self.hidden_size = config.shared_intermediate_size         self.activation = ACT2FN[config.hidden_ac...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `shared_mlp`

Occurrences: 3

Context: ...ultiplier  # Only diff with mixtral!         self.shared_mlp = GraniteMoeHybridMLP(config)         self.mamba ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...hidden_states = outputs.last_hidden_state         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `ssd_combined`

Occurrences: 1

Context: ...ective_state_update     from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_con...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `ssm_state`

Occurrences: 6

Context: .... SSM transformation                 scan_output, ssm_state = mamba_chunk_scan_combined(                     ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `ssm_state_size`

Occurrences: 14

Context: ...   conv_kernel_size = config.mamba_d_conv         ssm_state_size = config.mamba_d_state          self.conv_states ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `ssm_states`

Occurrences: 22

Context: ...e` for attention cache and `conv_states`     and `ssm_states` for mamba cache. Each of these lists has `num_la...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `ssm_states_reshaped`

Occurrences: 2

Context: ...tes to merge the first two dimensions             ssm_states_reshaped = ssm_states.view(batch_size * self.num_heads, se...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `state_decay_out`

Occurrences: 2

Context: ...tion of off-diagonal blocks; C terms)             state_decay_out = torch.exp(A_cumsum)             C_times_states ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `state_decay_out_permuted`

Occurrences: 2

Context: ..., None, :] * states[:, :, None, ...])             state_decay_out_permuted = state_decay_out.permute(0, 2, 3, 1)            ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `state_size`

Occurrences: 11

Context: ...en multiple of chunk_size, num_heads, head_dim or state_size] -> [bsz, -1, chunk_size, num_heads, head_dim or ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...eHybridConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["GraniteMoeHybrid...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `tensor_segsum`

Occurrences: 4

Context: ...fill(~mask, 0)     # 3. compute actual cumsum     tensor_segsum = torch.cumsum(input_tensor, dim=-2)      # 4. ap...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `time_step_limit`

Occurrences: 7

Context: ...g.mamba_chunk_size          # FIXME:         self.time_step_limit = (0.0, float("inf"))         self.time_step_min ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `time_step_max`

Occurrences: 1

Context: ...)         self.time_step_min = 0.001         self.time_step_max = 0.1          self.conv_dim = self.intermediate_...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `time_step_min`

Occurrences: 1

Context: ...ime_step_limit = (0.0, float("inf"))         self.time_step_min = 0.001         self.time_step_max = 0.1         ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `tokens_per_expert`

Occurrences: 4

Context: ...rcentage of tokens routed to each experts         tokens_per_expert = torch.mean(expert_mask.float(), dim=0)         ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `top_k`

Occurrences: 20

Context: ...__init__(self, input_size: int, num_experts: int, top_k: int):         """         Initialize the top-k g...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `top_k_experts`

Occurrences: 2

Context: ...put tokens according to expert assignment         top_k_experts = top_k_indices.flatten()  # [num_tokens * top_k]...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `top_k_gates`

Occurrences: 7

Context: ...self.top_k, dim=1)  # [num_tokens, top_k]         top_k_gates = torch.softmax(top_k_logits, dim=1).type_as(hidd...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `top_k_indices`

Occurrences: 3

Context: ...ize x seq_len, num_experts]         top_k_logits, top_k_indices = logits.topk(self.top_k, dim=1)  # [num_tokens, ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `top_k_logits`

Occurrences: 2

Context: ...()  # [batch_size x seq_len, num_experts]         top_k_logits, top_k_indices = logits.topk(self.top_k, dim=1)  ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `torch`

Occurrences: 156

Context: ...ng import Any, Optional, TypedDict, Union  import torch from torch import nn from torch.nn import functio...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `torch.nn`

Occurrences: 6

Context: ...ct, Union  import torch from torch import nn from torch.nn import functional as F  from transformers.activat...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `torch_forward`

Occurrences: 2

Context: ...utput)         return out      # fmt: off     def torch_forward(         self,         input_states,         cach...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `transformer_layers`

Occurrences: 4

Context: ...es = []         self.ssm_states = []         self.transformer_layers = []         for i in range(config.num_hidden_lay...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...   This file was automatically generated from src/transformers/models/granitemoehybrid/modular_granitemoehybrid....

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `transformers.activations`

Occurrences: 1

Context: ...ort nn from torch.nn import functional as F  from transformers.activations import ACT2FN  from ... import initialization as ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `transformers.models.mamba2.modeling_mamba2.Mamba2Mixer`

Occurrences: 1

Context: ...onv1d_fn, causal_conv1d_update))   # Adapted from transformers.models.mamba2.modeling_mamba2.Mamba2Mixer class GraniteMoeHybridMambaLayer(nn.Module):     ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... top_k_gates = torch.softmax(top_k_logits, dim=1).type_as(hidden_states)  # [num_tokens, top_k]          # ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Any, Optional, TypedDict, Union  import to...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `update`

Occurrences: 3

Context: ...       key_states, value_states = past_key_values.update(key_states, value_states, self.layer_idx, cache_k...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `use_bias`

Occurrences: 3

Context: ...self.act = ACT2FN[config.hidden_act]         self.use_bias = config.mamba_proj_bias          self.layer_norm...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `use_cache`

Occurrences: 11

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `use_conv_bias`

Occurrences: 2

Context: ...)         self.layer_idx = layer_idx         self.use_conv_bias = config.mamba_conv_bias         self.activation ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `use_precomputed_states`

Occurrences: 7

Context: ... between this and Mamba2Mixer:     - The variable use_precomputed_states is slightly different due to the hybrid cache str...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `value_cache`

Occurrences: 12

Context: ...as two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_states`     and `s...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `value_states`

Occurrences: 9

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `variance_epsilon`

Occurrences: 6

Context: ...weight,                     rmsnorm_eps=self.norm.variance_epsilon,                     outproj_weight=self.out_proj...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...if not is_fast_path_available:             logger.warning_once(                 "The fast path is not available ...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...    else:                 previous_states = torch.zeros_like(states[:, :1])             states = torch.cat([pr...

[View in documentation](modeling_granitemoehybrid.py_docs.md)

