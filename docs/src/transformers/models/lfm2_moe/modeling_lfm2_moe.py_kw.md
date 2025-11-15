# Keywords: modeling_lfm2_moe.py

**File**: `src/transformers/models/lfm2_moe/modeling_lfm2_moe.py`
**Keywords extracted**: 244

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Lfm2MoeForCausalLM          >>> model = Lfm2MoeF...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast, MoeModelOutputWithPast f...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...ns under the License. from collections.abc import Callable from typing import Any, Optional, Union  import t...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `DynamicCache`

Occurrences: 1

Context: ...he subclass. No additional arguments are used in `DynamicCache`.          Return:             A tuple containing...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class Lfm2MoeAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeConfig`

Occurrences: 10

Context: ...v1d_available from .configuration_lfm2_moe import Lfm2MoeConfig   if is_causal_conv1d_available():     from causa...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeDecoderLayer`

Occurrences: 4

Context: ...y_values, cache_position, attention_mask)   class Lfm2MoeDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeExperts`

Occurrences: 2

Context: ... self.w2(F.silu(self.w1(x)) * self.w3(x))   class Lfm2MoeExperts(nn.Module):     """Collection of expert weights s...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeForCausalLM`

Occurrences: 4

Context: ...ast_key_values,         )   @auto_docstring class Lfm2MoeForCausalLM(Lfm2MoePreTrainedModel, GenerationMixin):     _ti...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeHybridConvCache`

Occurrences: 8

Context: ...(batch_size, sequence_length, hidden_dim)   class Lfm2MoeHybridConvCache:     """     Attention and conv cache for Lfm2Moe...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeMLP`

Occurrences: 2

Context: ....to(dtype=x.dtype), sin.to(dtype=x.dtype)   class Lfm2MoeMLP(nn.Module):     def __init__(self, config: Lfm2Mo...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeModel`

Occurrences: 3

Context: ...: Lfm2MoeAttention,     }   @auto_docstring class Lfm2MoeModel(Lfm2MoePreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Lfm2MoePreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class Lfm2MoePreTrainedModel(PreTrainedModel):     config: Lfm2MoeConfig     b...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeRMSNorm`

Occurrences: 7

Context: ...e   @use_kernel_forward_from_hub("RMSNorm") class Lfm2MoeRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeRotaryEmbedding`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Lfm2MoeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeShortConv`

Occurrences: 2

Context: ...fast_path_available = all(kernel_modules)   class Lfm2MoeShortConv(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeSparseMoeBlock`

Occurrences: 2

Context: ...ype))          return final_hidden_states   class Lfm2MoeSparseMoeBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `LongTensor`

Occurrences: 15

Context: ...idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache for beam search, ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [Lfm2MoeDecoderLayer(config, layer_i...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 3

Context: ... BaseModelOutputWithPast, CausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `__init__`

Occurrences: 21

Context: ...MSNorm") class Lfm2MoeRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...lf.value_cache[idx][..., :max_length, :]      def __len__(self) -> int:         return len(self.key_cache) ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ....hidden_dim, self.intermediate_dim))         self.act_fn = ACT2FN[config.hidden_act]      def forward(    ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `apply_mask_to_padding_states`

Occurrences: 3

Context: ...output)         return output, attn_weights   def apply_mask_to_padding_states(hidden_states, attention_mask):     """     Tunes...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `attention_mask`

Occurrences: 30

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import ch...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: Lfm2MoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...or) -> tuple[torch.Tensor, torch.Tensor]:         batch_size, sequence_length, hidden_dim = hidden_states.shap...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `beam_idx`

Occurrences: 4

Context: ...lue_cache[layer_idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `cache_kwargs`

Occurrences: 4

Context: ...es: torch.Tensor,         layer_idx: int,         cache_kwargs: Optional[dict[str, Any]] = None,     ) -> tuple[...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `cache_position`

Occurrences: 31

Context: ...ayer_idx].shape[-2]      def get_mask_sizes(self, cache_position: torch.Tensor, layer_idx: int) -> tuple[int, int]...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `causal_conv1d`

Occurrences: 1

Context: ...onfig   if is_causal_conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update els...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `causal_conv1d_fn`

Occurrences: 4

Context: ...conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update else:     causal_conv1d_fn,...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import check_model_inputs from ...utils.import_utils import is_causal_conv1...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `chunk_size`

Occurrences: 1

Context: ...th, kv_offset) and patterns (i.e. sliding_window, chunk_size),         for each layer.         """         ful...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Any, Optional,...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `conv_bias`

Occurrences: 1

Context: ... = config.conv_L_cache         self.bias = config.conv_bias          self.conv = nn.Conv1d(             in_ch...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `conv_cache`

Occurrences: 13

Context: ...L_cache         self._dtype = dtype          self.conv_cache: list[torch.Tensor] = []         device = torch.d...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `conv_out`

Occurrences: 11

Context: ...s not None and cache_position[0] > 0:             conv_out = causal_conv1d_update(                 Bx.squeez...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `conv_state`

Occurrences: 14

Context: ..._ in range(config.num_hidden_layers):             conv_state = torch.zeros(                 self.max_batch_siz...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `conv_weights`

Occurrences: 3

Context: ...BCx.chunk(3, dim=-2)          Bx = B * x          conv_weights = self.conv.weight.view(self.conv.weight.size(0),...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `crop`

Occurrences: 1

Context: ...   return kv_length, full_mask_kv_offset      def crop(self, max_length: int):         """Crop the cache...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `cuda_kernels_forward`

Occurrences: 2

Context: ...ize, config.hidden_size, bias=self.bias)      def cuda_kernels_forward(         self,         x: torch.Tensor,         p...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `current_hidden_states`

Occurrences: 6

Context: ...up_proj[expert_idx]).chunk(2, dim=-1)             current_hidden_states = self.act_fn(gate) * up             current_hidd...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `current_state`

Occurrences: 2

Context: ... torch.where(expert_mask[expert_idx])             current_state = hidden_states[token_idx]             gate, up =...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...sition_ids)          # decoder layers         for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ....intermediate_dim, self.hidden_dim))         self.down_proj = nn.Parameter(torch.empty(self.num_experts, self...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `embedding_norm`

Occurrences: 2

Context: ...emb = Lfm2MoeRotaryEmbedding(config)         self.embedding_norm = Lfm2MoeRMSNorm(config.hidden_size, eps=config.n...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `expert_bias`

Occurrences: 2

Context: ...se_expert_bias:             self.register_buffer("expert_bias", torch.zeros(config.num_experts, dtype=torch.flo...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...t_mask = expert_mask.permute(2, 1, 0)             expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `expert_idx`

Occurrences: 8

Context: ...mask.sum(dim=(-1, -2)), 0).nonzero()          for expert_idx in expert_hit:             expert_idx = expert_id...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `expert_mask`

Occurrences: 5

Context: ...hape[1]         with torch.no_grad():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_cl...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ... Lfm2MoeShortConv(config, layer_idx)         self.feed_forward = (             Lfm2MoeMLP(config, intermediate_s...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `ffn_norm`

Occurrences: 2

Context: ...ig.hidden_size, eps=config.norm_eps)         self.ffn_norm = Lfm2MoeRMSNorm(config.hidden_size, eps=config.n...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `final_hidden_states`

Occurrences: 6

Context: ...hts: torch.Tensor,     ) -> torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_exp...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `first_attention_layer`

Occurrences: 2

Context: ...elf.layer_types = config.layer_types         self.first_attention_layer = self.layer_types.index("full_attention")       ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `forward`

Occurrences: 10

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...rCausalLM          >>> model = Lfm2MoeForCausalLM.from_pretrained("meta-lfm2_moe/Lfm2Moe-2-7b-hf")         >>> toke...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `full_attention`

Occurrences: 3

Context: ...f.first_attention_layer = self.layer_types.index("full_attention")         self.conv_L_cache = config.conv_L_cache...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `full_mask_kv_offset`

Occurrences: 2

Context: ...ize),         for each layer.         """         full_mask_kv_offset = 0         query_length = cache_position.shape[0...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ...e_dim = config.moe_intermediate_size         self.gate_up_proj = nn.Parameter(torch.empty(self.num_experts, 2 * ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `get_mask_sizes`

Occurrences: 1

Context: ...turn self.key_cache[layer_idx].shape[-2]      def get_mask_sizes(self, cache_position: torch.Tensor, layer_idx: in...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `get_seq_length`

Occurrences: 5

Context: ...dx].index_select(0, beam_idx.to(device))      def get_seq_length(self, layer_idx: Optional[int] = 0) -> int:      ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...config.num_hidden_layers)]         )         self.gradient_checkpointing = False         self.pos_emb = Lfm2MoeRotaryEmbed...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `head_dim`

Occurrences: 20

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...mediate_dim))         self.act_fn = ACT2FN[config.hidden_act]      def forward(         self,         hidden_s...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `hidden_dim`

Occurrences: 6

Context: ...elf.num_experts = config.num_experts         self.hidden_dim = config.hidden_size         self.intermediate_di...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `hidden_size`

Occurrences: 29

Context: ...Lfm2MoeRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         Lfm2MoeRMSNorm is...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `hidden_states`

Occurrences: 61

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `hidden_states_reshaped`

Occurrences: 3

Context: ..._length, hidden_dim = hidden_states.shape         hidden_states_reshaped = hidden_states.view(-1, hidden_dim)         rout...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...s.generic import check_model_inputs from ...utils.import_utils import is_causal_conv1d_available from .configura...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ..._bias          self.conv = nn.Conv1d(             in_channels=config.hidden_size,             out_channels=conf...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `in_proj`

Occurrences: 3

Context: ... padding=self.L_cache - 1,         )         self.in_proj = nn.Linear(config.hidden_size, 3 * config.hidden...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...expert_idx, None]             final_hidden_states.index_add_(0, token_idx, current_hidden_states.to(final_hidd...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `index_select`

Occurrences: 3

Context: ....key_cache[layer_idx] = self.key_cache[layer_idx].index_select(0, beam_idx.to(device))                 device = ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 14

Context: ... Optional[Lfm2MoeHybridConvCache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `intermediate_dim`

Occurrences: 3

Context: ...self.hidden_dim = config.hidden_size         self.intermediate_dim = config.moe_intermediate_size         self.gate_...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ...e):     def __init__(self, config: Lfm2MoeConfig, intermediate_size: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...}"   class Lfm2MoeRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `is_attention_layer`

Occurrences: 4

Context: ...dx: int):         super().__init__()         self.is_attention_layer = config.layer_types[layer_idx] == "full_attentio...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...  self.scaling = self.head_dim**-0.5         self.is_causal = True         self.q_proj = nn.Linear(config.hid...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `is_causal_conv1d_available`

Occurrences: 2

Context: ...ck_model_inputs from ...utils.import_utils import is_causal_conv1d_available from .configuration_lfm2_moe import Lfm2MoeConfig...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...y existing in Cache     max_batch_size = None     is_compileable = False     key_cache = None     value_cache = No...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `is_compiling`

Occurrences: 1

Context: ...n hidden_states.device.type and not torch._dynamo.is_compiling():             return self.cuda_kernels_forward(h...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `is_fast_path_available`

Occurrences: 2

Context: ...odules = (causal_conv1d_fn, causal_conv1d_update) is_fast_path_available = all(kernel_modules)   class Lfm2MoeShortConv(nn...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `k_layernorm`

Occurrences: 2

Context: ...(self.head_dim, eps=config.norm_eps)         self.k_layernorm = Lfm2MoeRMSNorm(self.head_dim, eps=config.norm_e...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...n_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `kernel_modules`

Occurrences: 2

Context: ..., :, None]).to(dtype)      return hidden_states   kernel_modules = (causal_conv1d_fn, causal_conv1d_update) is_fas...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...     out_channels=config.hidden_size,             kernel_size=self.L_cache,             groups=config.hidden_si...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `key_cache`

Occurrences: 21

Context: ..._batch_size = None     is_compileable = False     key_cache = None     value_cache = None      def __init__( ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `key_states`

Occurrences: 14

Context: ...ensor([]))      def update(         self,         key_states: torch.Tensor,         value_states: torch.Tensor...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `kv_length`

Occurrences: 4

Context: ...le[int, int]:         """         Return a tuple (kv_length, kv_offset) corresponding to the length and offse...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `kv_offset`

Occurrences: 2

Context: ...]:         """         Return a tuple (kv_length, kv_offset) corresponding to the length and offset that will...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...       return MoeModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `layer_idx`

Occurrences: 54

Context: ...nsor,         value_states: torch.Tensor,         layer_idx: int,         cache_kwargs: Optional[dict[str, An...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `layer_mask`

Occurrences: 2

Context: ...ers[: self.config.num_hidden_layers]:             layer_mask = causal_mask if decoder_layer.is_attention_layer...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `layer_types`

Occurrences: 5

Context: ...self.max_batch_size = max_batch_size         self.layer_types = config.layer_types         self.first_attention...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `linear_attention`

Occurrences: 2

Context: ...e check shape here to be compile-friendly         linear_attention = attention_mask if inputs_embeds.shape[1] != 1 e...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `max_batch_size`

Occurrences: 6

Context: ..."      # Override @property existing in Cache     max_batch_size = None     is_compileable = False     key_cache =...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `max_length`

Occurrences: 8

Context: ...v_length, full_mask_kv_offset      def crop(self, max_length: int):         """Crop the cache to the given len...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 1

Context: ...idden_size         self.intermediate_dim = config.moe_intermediate_size         self.gate_up_proj = nn.Parameter(torch.em...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `norm_eps`

Occurrences: 5

Context: ...ernorm = Lfm2MoeRMSNorm(self.head_dim, eps=config.norm_eps)         self.k_layernorm = Lfm2MoeRMSNorm(self.h...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 3

Context: ...actor = config.routed_scaling_factor         self.norm_topk_prob = config.norm_topk_prob         self.use_expert_b...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...t_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)             expert_mask = expert...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `num_dense_layers`

Occurrences: 1

Context: ...ermediate_size)             if layer_idx < config.num_dense_layers             else Lfm2MoeSparseMoeBlock(config)   ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `num_experts`

Occurrences: 9

Context: ... config):         super().__init__()         self.num_experts = config.num_experts         self.hidden_dim = co...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ...   super().__init__()         self.top_k = config.num_experts_per_tok         self.routed_scaling_factor = config.route...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...r.     Attention layer cache shape: `[batch_size, num_heads, seq_len, head_dim]`.     Conv layer cache shape:...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...not None else None          for _ in range(config.num_hidden_layers):             conv_state = torch.zeros(          ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)        ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `operator_norm`

Occurrences: 3

Context: ...2MoeSparseMoeBlock(config)         )         self.operator_norm = Lfm2MoeRMSNorm(config.hidden_size, eps=config.n...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...      in_channels=config.hidden_size,             out_channels=config.hidden_size,             kernel_size=self....

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `out_proj`

Occurrences: 5

Context: ...e_heads * self.head_dim, bias=False)         self.out_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `past_key_values`

Occurrences: 39

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Lfm2MoeHybridConvCache] = None,        ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `past_seen_tokens`

Occurrences: 5

Context: ...   query_length = cache_position.shape[0]         past_seen_tokens = self.get_seq_length()         kv_length = query...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `pos_emb`

Occurrences: 2

Context: ... self.gradient_checkpointing = False         self.pos_emb = Lfm2MoeRotaryEmbedding(config)         self.emb...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `position_ids`

Occurrences: 27

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `q_layernorm`

Occurrences: 2

Context: ...dim, config.hidden_size, bias=False)         self.q_layernorm = Lfm2MoeRMSNorm(self.head_dim, eps=config.norm_e...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...**-0.5         self.is_causal = True         self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...      """         full_mask_kv_offset = 0         query_length = cache_position.shape[0]         past_seen_token...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_layernorm(self.q_proj(hidden_states).vie...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: Lfm2MoeConfig, d...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `reorder_cache`

Occurrences: 1

Context: ...[layer_idx], self.value_cache[layer_idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reo...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `reset`

Occurrences: 1

Context: ... int:         return len(self.key_cache)      def reset(self):         for layer_idx in range(len(self.co...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...         self.conv_cache[layer_idx].zero_()   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `route_tokens_to_experts`

Occurrences: 2

Context: ...onfig.num_experts, dtype=torch.float32))      def route_tokens_to_experts(self, router_logits):         routing_weights = r...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `routed_scaling_factor`

Occurrences: 3

Context: ...f.top_k = config.num_experts_per_tok         self.routed_scaling_factor = config.routed_scaling_factor         self.norm_...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `router_logits`

Occurrences: 5

Context: ....float32))      def route_tokens_to_experts(self, router_logits):         routing_weights = router_logits.sigmoid...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `routing_weights`

Occurrences: 14

Context: ...e_tokens_to_experts(self, router_logits):         routing_weights = router_logits.sigmoid()         if self.use_exp...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `scores_for_routing`

Occurrences: 2

Context: ...id()         if self.use_expert_bias:             scores_for_routing = routing_weights + self.expert_bias             ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `selected_experts`

Occurrences: 6

Context: ...routing_weights + self.expert_bias             _, selected_experts = torch.topk(scores_for_routing, k=self.top_k, di...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...     if self.is_attention_layer:             self.self_attn = Lfm2MoeAttention(config, layer_idx)         els...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...[torch.Tensor, torch.Tensor]:         batch_size, sequence_length, hidden_dim = hidden_states.shape         hidden_...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...lengths (kv_length, kv_offset) and patterns (i.e. sliding_window, chunk_size),         for each layer.         """...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `slow_forward`

Occurrences: 2

Context: ...e(-1, -2).contiguous())         return y      def slow_forward(         self,         x: torch.Tensor,         p...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...Lfm2MoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["Lfm2MoeDecoderLa...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `token_idx`

Occurrences: 4

Context: ..._experts:                 continue             _, token_idx = torch.where(expert_mask[expert_idx])           ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `top_k`

Occurrences: 3

Context: ... config):         super().__init__()         self.top_k = config.num_experts_per_tok         self.routed_...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `top_k_index`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tenso...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `top_k_weights`

Occurrences: 3

Context: ...ensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tensor,     ) -> torch.Tensor:         fin...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `torch`

Occurrences: 110

Context: ...e from typing import Any, Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ... import Any, Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ...activations im...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/lfm2_moe/modular_lfm2_moe.py. #           ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...r(routing_weights, dim=1, index=selected_experts).type_as(router_logits)         else:             routing_...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Any, Optional, Union  import torch import ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `update`

Occurrences: 2

Context: ...elf.value_cache.append(torch.tensor([]))      def update(         self,         key_states: torch.Tensor, ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `use_expert_bias`

Occurrences: 4

Context: ...rm_topk_prob = config.norm_topk_prob         self.use_expert_bias = config.use_expert_bias          self.gate = nn....

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...e_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `value_cache`

Occurrences: 12

Context: ...  is_compileable = False     key_cache = None     value_cache = None      def __init__(         self,         c...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `value_states`

Occurrences: 11

Context: ...  self,         key_states: torch.Tensor,         value_states: torch.Tensor,         layer_idx: int,         ca...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_lfm2_moe.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_experts = top_k_weight...

[View in documentation](modeling_lfm2_moe.py_docs.md)

