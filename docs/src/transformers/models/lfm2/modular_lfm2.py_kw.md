# Keywords: modular_lfm2.py

**File**: `src/transformers/models/lfm2/modular_lfm2.py`
**Keywords extracted**: 151

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_lfm2.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_lfm2.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns under the License. from collections.abc import Callable from typing import Any, Optional, Union  import t...

[View in documentation](modular_lfm2.py_docs.md)

### `DynamicCache`

Occurrences: 1

Context: ...he subclass. No additional arguments are used in `DynamicCache`.          Return:             A tuple containing...

[View in documentation](modular_lfm2.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_lfm2.py_docs.md)

### `Gemma2RotaryEmbedding`

Occurrences: 2

Context: ...dding_states from ..gemma2.modeling_gemma2 import Gemma2RotaryEmbedding from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_lfm2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_lfm2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_lfm2.py_docs.md)

### `Lfm2Attention`

Occurrences: 2

Context: ...       self.conv_cache[layer_idx].zero_()   class Lfm2Attention(LlamaAttention):     def __init__(self, config: L...

[View in documentation](modular_lfm2.py_docs.md)

### `Lfm2Config`

Occurrences: 7

Context: ...ention_forward, ) from .configuration_lfm2 import Lfm2Config   if is_causal_conv1d_available():     from causa...

[View in documentation](modular_lfm2.py_docs.md)

### `Lfm2DecoderLayer`

Occurrences: 1

Context: ...y_values, cache_position, attention_mask)   class Lfm2DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_lfm2.py_docs.md)

### `Lfm2ForCausalLM`

Occurrences: 2

Context: ...ast_key_values=past_key_values,         )   class Lfm2ForCausalLM(LlamaForCausalLM):     pass   __all__ = ["Lfm2For...

[View in documentation](modular_lfm2.py_docs.md)

### `Lfm2HybridConvCache`

Occurrences: 8

Context: ... self.w2(F.silu(self.w1(x)) * self.w3(x))   class Lfm2HybridConvCache:     """     Attention and conv cache for Lfm2.  ...

[View in documentation](modular_lfm2.py_docs.md)

### `Lfm2MLP`

Occurrences: 2

Context: ...mbedding(Gemma2RotaryEmbedding):     pass   class Lfm2MLP(nn.Module):     def __init__(self, config: Lfm2Co...

[View in documentation](modular_lfm2.py_docs.md)

### `Lfm2Model`

Occurrences: 2

Context: ...odel):     _can_compile_fullgraph = False   class Lfm2Model(LlamaModel):     def __init__(self, config: Lfm2C...

[View in documentation](modular_lfm2.py_docs.md)

### `Lfm2PreTrainedModel`

Occurrences: 2

Context: ...en_states))          return hidden_states   class Lfm2PreTrainedModel(LlamaPreTrainedModel):     _can_compile_fullgraph...

[View in documentation](modular_lfm2.py_docs.md)

### `Lfm2RMSNorm`

Occurrences: 6

Context: ...)   logger = logging.get_logger(__name__)   class Lfm2RMSNorm(LlamaRMSNorm):     pass   class Lfm2RotaryEmbeddi...

[View in documentation](modular_lfm2.py_docs.md)

### `Lfm2RotaryEmbedding`

Occurrences: 1

Context: ...class Lfm2RMSNorm(LlamaRMSNorm):     pass   class Lfm2RotaryEmbedding(Gemma2RotaryEmbedding):     pass   class Lfm2MLP(...

[View in documentation](modular_lfm2.py_docs.md)

### `Lfm2ShortConv`

Occurrences: 2

Context: ...tput)         return output, attn_weights   class Lfm2ShortConv(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_lfm2.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...mbedding from ..llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM,     LlamaModel,     LlamaP...

[View in documentation](modular_lfm2.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...t (     LlamaAttention,     LlamaForCausalLM,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     ...

[View in documentation](modular_lfm2.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...ention,     LlamaForCausalLM,     LlamaModel,     LlamaPreTrainedModel,     LlamaRMSNorm,     apply_rotary_pos_emb,     ...

[View in documentation](modular_lfm2.py_docs.md)

### `LongTensor`

Occurrences: 11

Context: ...idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache for beam search, ...

[View in documentation](modular_lfm2.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ...utils.import_utils import is_cau...

[View in documentation](modular_lfm2.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_lfm2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_lfm2.py_docs.md)

### `__init__`

Occurrences: 11

Context: ...ng):     pass   class Lfm2MLP(nn.Module):     def __init__(self, config: Lfm2Config):         super().__init...

[View in documentation](modular_lfm2.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...lf.value_cache[idx][..., :max_length, :]      def __len__(self) -> int:         return len(self.key_cache) ...

[View in documentation](modular_lfm2.py_docs.md)

### `apply_mask_to_padding_states`

Occurrences: 3

Context: ...nv1d_available from ..bamba.modeling_bamba import apply_mask_to_padding_states from ..gemma2.modeling_gemma2 import Gemma2Rotary...

[View in documentation](modular_lfm2.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...,     LlamaPreTrainedModel,     LlamaRMSNorm,     apply_rotary_pos_emb,     eager_attention_forward, ) from .configurati...

[View in documentation](modular_lfm2.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...orm_eps)         del self.o_proj         del self.attention_dropout      def forward(         self,         hidden_st...

[View in documentation](modular_lfm2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_lfm2.py_docs.md)

### `attention_mask`

Occurrences: 19

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_lfm2.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_lfm2.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_lfm2.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...or each layer.     Attention layer cache shape: `[batch_size, num_heads, seq_len, head_dim]`.     Conv layer c...

[View in documentation](modular_lfm2.py_docs.md)

### `beam_idx`

Occurrences: 4

Context: ...lue_cache[layer_idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache...

[View in documentation](modular_lfm2.py_docs.md)

### `block_auto_adjust_ff_dim`

Occurrences: 1

Context: ...size = config.intermediate_size         if config.block_auto_adjust_ff_dim:             intermediate_size = int(2 * intermed...

[View in documentation](modular_lfm2.py_docs.md)

### `block_ffn_dim_multiplier`

Occurrences: 2

Context: ...ustom dim factor multiplier             if config.block_ffn_dim_multiplier is not None:                 intermediate_size = ...

[View in documentation](modular_lfm2.py_docs.md)

### `block_multiple_of`

Occurrences: 3

Context: ..._size)                 intermediate_size = config.block_multiple_of * (                     (intermediate_size + conf...

[View in documentation](modular_lfm2.py_docs.md)

### `cache_kwargs`

Occurrences: 4

Context: ...es: torch.Tensor,         layer_idx: int,         cache_kwargs: Optional[dict[str, Any]] = None,     ) -> tuple[...

[View in documentation](modular_lfm2.py_docs.md)

### `cache_position`

Occurrences: 28

Context: ...ayer_idx].shape[-2]      def get_mask_sizes(self, cache_position: torch.Tensor, layer_idx: int) -> tuple[int, int]...

[View in documentation](modular_lfm2.py_docs.md)

### `causal_conv1d`

Occurrences: 1

Context: ...onfig   if is_causal_conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update els...

[View in documentation](modular_lfm2.py_docs.md)

### `causal_conv1d_fn`

Occurrences: 4

Context: ...conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update else:     causal_conv1d_fn,...

[View in documentation](modular_lfm2.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_lfm2.py_docs.md)

### `chunk_size`

Occurrences: 1

Context: ...th, kv_offset) and patterns (i.e. sliding_window, chunk_size),         for each layer.         """         ful...

[View in documentation](modular_lfm2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Any, Optional,...

[View in documentation](modular_lfm2.py_docs.md)

### `conv_bias`

Occurrences: 1

Context: ... = config.conv_L_cache         self.bias = config.conv_bias          self.conv = nn.Conv1d(             in_ch...

[View in documentation](modular_lfm2.py_docs.md)

### `conv_cache`

Occurrences: 13

Context: ...L_cache         self._dtype = dtype          self.conv_cache: list[torch.Tensor] = []         device = torch.d...

[View in documentation](modular_lfm2.py_docs.md)

### `conv_out`

Occurrences: 11

Context: ...s not None and cache_position[0] > 0:             conv_out = causal_conv1d_update(                 Bx.squeez...

[View in documentation](modular_lfm2.py_docs.md)

### `conv_state`

Occurrences: 14

Context: ..._ in range(config.num_hidden_layers):             conv_state = torch.zeros(                 self.max_batch_siz...

[View in documentation](modular_lfm2.py_docs.md)

### `conv_weights`

Occurrences: 3

Context: ...BCx.chunk(3, dim=-2)          Bx = B * x          conv_weights = self.conv.weight.view(self.conv.weight.size(0),...

[View in documentation](modular_lfm2.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...rom torch import nn  from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_lfm2.py_docs.md)

### `crop`

Occurrences: 1

Context: ...   return kv_length, full_mask_kv_offset      def crop(self, max_length: int):         """Crop the cache...

[View in documentation](modular_lfm2.py_docs.md)

### `cuda_kernels_forward`

Occurrences: 2

Context: ...ize, config.hidden_size, bias=self.bias)      def cuda_kernels_forward(         self,         x: torch.Tensor,         p...

[View in documentation](modular_lfm2.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...sition_ids)          # decoder layers         for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_lfm2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...,     LlamaRMSNorm,     apply_rotary_pos_emb,     eager_attention_forward, ) from .configuration_lfm2 import Lfm2Config   i...

[View in documentation](modular_lfm2.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          if use_cache and past_key_val...

[View in documentation](modular_lfm2.py_docs.md)

### `embedding_norm`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.embedding_norm = Lfm2RMSNorm(config.hidden_size, eps=config.norm...

[View in documentation](modular_lfm2.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...v = Lfm2ShortConv(config, layer_idx)         self.feed_forward = Lfm2MLP(config)         self.operator_norm = Lf...

[View in documentation](modular_lfm2.py_docs.md)

### `ffn_norm`

Occurrences: 2

Context: ...ig.hidden_size, eps=config.norm_eps)         self.ffn_norm = Lfm2RMSNorm(config.hidden_size, eps=config.norm...

[View in documentation](modular_lfm2.py_docs.md)

### `first_attention_layer`

Occurrences: 2

Context: ...elf.layer_types = config.layer_types         self.first_attention_layer = self.layer_types.index("full_attention")       ...

[View in documentation](modular_lfm2.py_docs.md)

### `forward`

Occurrences: 5

Context: ...te_size, config.hidden_size, bias=False)      def forward(self, x):         return self.w2(F.silu(self.w1(x...

[View in documentation](modular_lfm2.py_docs.md)

### `full_attention`

Occurrences: 3

Context: ...f.first_attention_layer = self.layer_types.index("full_attention")         self.conv_L_cache = config.conv_L_cache...

[View in documentation](modular_lfm2.py_docs.md)

### `full_mask_kv_offset`

Occurrences: 2

Context: ...ize),         for each layer.         """         full_mask_kv_offset = 0         query_length = cache_position.shape[0...

[View in documentation](modular_lfm2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...vailable = all(kernel_modules)   logger = logging.get_logger(__name__)   class Lfm2RMSNorm(LlamaRMSNorm):     ...

[View in documentation](modular_lfm2.py_docs.md)

### `get_mask_sizes`

Occurrences: 1

Context: ...turn self.key_cache[layer_idx].shape[-2]      def get_mask_sizes(self, cache_position: torch.Tensor, layer_idx: in...

[View in documentation](modular_lfm2.py_docs.md)

### `get_seq_length`

Occurrences: 5

Context: ...dx].index_select(0, beam_idx.to(device))      def get_seq_length(self, layer_idx: Optional[int] = 0) -> int:      ...

[View in documentation](modular_lfm2.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...er cache shape: `[batch_size, num_heads, seq_len, head_dim]`.     Conv layer cache shape: `[batch_size, hidd...

[View in documentation](modular_lfm2.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_lfm2.py_docs.md)

### `hidden_size`

Occurrences: 19

Context: ...             )         self.w1 = nn.Linear(config.hidden_size, intermediate_size, bias=False)         self.w3 =...

[View in documentation](modular_lfm2.py_docs.md)

### `hidden_states`

Occurrences: 30

Context: ...n_dropout      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_lfm2.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ... import TransformersKwargs, logging from ...utils.import_utils import is_causal_conv1d_available from ..bamba.mo...

[View in documentation](modular_lfm2.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ..._bias          self.conv = nn.Conv1d(             in_channels=config.hidden_size,             out_channels=conf...

[View in documentation](modular_lfm2.py_docs.md)

### `in_proj`

Occurrences: 3

Context: ... padding=self.L_cache - 1,         )         self.in_proj = nn.Linear(config.hidden_size, 3 * config.hidden...

[View in documentation](modular_lfm2.py_docs.md)

### `index_select`

Occurrences: 3

Context: ....key_cache[layer_idx] = self.key_cache[layer_idx].index_select(0, beam_idx.to(device))                 device = ...

[View in documentation](modular_lfm2.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_lfm2.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...self.norm      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_lfm2.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_lfm2.py_docs.md)

### `inputs_embeds`

Occurrences: 11

Context: ...es: Optional[Lfm2HybridConvCache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_lfm2.py_docs.md)

### `intermediate_size`

Occurrences: 11

Context: ...: Lfm2Config):         super().__init__()         intermediate_size = config.intermediate_size         if config.bloc...

[View in documentation](modular_lfm2.py_docs.md)

### `is_attention_layer`

Occurrences: 4

Context: ...dx: int):         super().__init__()         self.is_attention_layer = config.layer_types[layer_idx] == "full_attentio...

[View in documentation](modular_lfm2.py_docs.md)

### `is_causal_conv1d_available`

Occurrences: 2

Context: ...Kwargs, logging from ...utils.import_utils import is_causal_conv1d_available from ..bamba.modeling_bamba import apply_mask_to_...

[View in documentation](modular_lfm2.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...y existing in Cache     max_batch_size = None     is_compileable = False     key_cache = None     value_cache = No...

[View in documentation](modular_lfm2.py_docs.md)

### `is_compiling`

Occurrences: 1

Context: ...n hidden_states.device.type and not torch._dynamo.is_compiling():             return self.cuda_kernels_forward(h...

[View in documentation](modular_lfm2.py_docs.md)

### `is_fast_path_available`

Occurrences: 2

Context: ...odules = (causal_conv1d_fn, causal_conv1d_update) is_fast_path_available = all(kernel_modules)   logger = logging.get_logg...

[View in documentation](modular_lfm2.py_docs.md)

### `k_layernorm`

Occurrences: 2

Context: ...(self.head_dim, eps=config.norm_eps)         self.k_layernorm = Lfm2RMSNorm(self.head_dim, eps=config.norm_eps)...

[View in documentation](modular_lfm2.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...n_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_lfm2.py_docs.md)

### `kernel_modules`

Occurrences: 2

Context: ...al_conv1d_fn, causal_conv1d_update = None, None   kernel_modules = (causal_conv1d_fn, causal_conv1d_update) is_fas...

[View in documentation](modular_lfm2.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...     out_channels=config.hidden_size,             kernel_size=self.L_cache,             groups=config.hidden_si...

[View in documentation](modular_lfm2.py_docs.md)

### `key_cache`

Occurrences: 21

Context: ..._batch_size = None     is_compileable = False     key_cache = None     value_cache = None      def __init__( ...

[View in documentation](modular_lfm2.py_docs.md)

### `key_states`

Occurrences: 11

Context: ...ensor([]))      def update(         self,         key_states: torch.Tensor,         value_states: torch.Tensor...

[View in documentation](modular_lfm2.py_docs.md)

### `kv_length`

Occurrences: 4

Context: ...le[int, int]:         """         Return a tuple (kv_length, kv_offset) corresponding to the length and offse...

[View in documentation](modular_lfm2.py_docs.md)

### `kv_offset`

Occurrences: 2

Context: ...]:         """         Return a tuple (kv_length, kv_offset) corresponding to the length and offset that will...

[View in documentation](modular_lfm2.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_lfm2.py_docs.md)

### `layer_idx`

Occurrences: 50

Context: ...nsor,         value_states: torch.Tensor,         layer_idx: int,         cache_kwargs: Optional[dict[str, An...

[View in documentation](modular_lfm2.py_docs.md)

### `layer_mask`

Occurrences: 2

Context: ...ers[: self.config.num_hidden_layers]:             layer_mask = causal_mask if decoder_layer.is_attention_layer...

[View in documentation](modular_lfm2.py_docs.md)

### `layer_types`

Occurrences: 5

Context: ...self.max_batch_size = max_batch_size         self.layer_types = config.layer_types         self.first_attention...

[View in documentation](modular_lfm2.py_docs.md)

### `linear_attention`

Occurrences: 2

Context: ...e check shape here to be compile-friendly         linear_attention = attention_mask if inputs_embeds.shape[1] != 1 e...

[View in documentation](modular_lfm2.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ....nn.functional as F from torch import nn  from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modular_lfm2.py_docs.md)

### `max_batch_size`

Occurrences: 6

Context: ..."      # Override @property existing in Cache     max_batch_size = None     is_compileable = False     key_cache =...

[View in documentation](modular_lfm2.py_docs.md)

### `max_length`

Occurrences: 7

Context: ...v_length, full_mask_kv_offset      def crop(self, max_length: int):         """Crop the cache to the given len...

[View in documentation](modular_lfm2.py_docs.md)

### `modeling_bamba`

Occurrences: 1

Context: ...ls import is_causal_conv1d_available from ..bamba.modeling_bamba import apply_mask_to_padding_states from ..gemma2...

[View in documentation](modular_lfm2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_lfm2.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ..._gemma2 import Gemma2RotaryEmbedding from ..llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM...

[View in documentation](modular_lfm2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_u...

[View in documentation](modular_lfm2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_lfm2.py_docs.md)

### `norm_eps`

Occurrences: 5

Context: ...layernorm = Lfm2RMSNorm(self.head_dim, eps=config.norm_eps)         self.k_layernorm = Lfm2RMSNorm(self.head...

[View in documentation](modular_lfm2.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...elf.q_proj = nn.Linear(config.hidden_size, config.num_attention_heads * self.head_dim, bias=False)         self.k_proj ...

[View in documentation](modular_lfm2.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...r.     Attention layer cache shape: `[batch_size, num_heads, seq_len, head_dim]`.     Conv layer cache shape:...

[View in documentation](modular_lfm2.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...not None else None          for _ in range(config.num_hidden_layers):             conv_state = torch.zeros(          ...

[View in documentation](modular_lfm2.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...elf.k_proj = nn.Linear(config.hidden_size, config.num_key_value_heads * self.head_dim, bias=False)         self.v_proj ...

[View in documentation](modular_lfm2.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...f.head_dim, eps=config.norm_eps)         del self.o_proj         del self.attention_dropout      def forwa...

[View in documentation](modular_lfm2.py_docs.md)

### `operator_norm`

Occurrences: 3

Context: ... self.feed_forward = Lfm2MLP(config)         self.operator_norm = Lfm2RMSNorm(config.hidden_size, eps=config.norm...

[View in documentation](modular_lfm2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...      in_channels=config.hidden_size,             out_channels=config.hidden_size,             kernel_size=self....

[View in documentation](modular_lfm2.py_docs.md)

### `out_proj`

Occurrences: 5

Context: ...e_heads * self.head_dim, bias=False)         self.out_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modular_lfm2.py_docs.md)

### `past_key_values`

Occurrences: 33

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Lfm2HybridConvCache] = None,         ca...

[View in documentation](modular_lfm2.py_docs.md)

### `past_seen_tokens`

Occurrences: 5

Context: ...   query_length = cache_position.shape[0]         past_seen_tokens = self.get_seq_length()         kv_length = query...

[View in documentation](modular_lfm2.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_lfm2.py_docs.md)

### `position_ids`

Occurrences: 13

Context: ...ition: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_lfm2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_lfm2.py_docs.md)

### `q_layernorm`

Occurrences: 2

Context: ...dim, config.hidden_size, bias=False)         self.q_layernorm = Lfm2RMSNorm(self.head_dim, eps=config.norm_eps)...

[View in documentation](modular_lfm2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modular_lfm2.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...      """         full_mask_kv_offset = 0         query_length = cache_position.shape[0]         past_seen_token...

[View in documentation](modular_lfm2.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_layernorm(self.q_proj(hidden_states).vie...

[View in documentation](modular_lfm2.py_docs.md)

### `reorder_cache`

Occurrences: 1

Context: ...[layer_idx], self.value_cache[layer_idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reo...

[View in documentation](modular_lfm2.py_docs.md)

### `reset`

Occurrences: 1

Context: ... int:         return len(self.key_cache)      def reset(self):         for layer_idx in range(len(self.co...

[View in documentation](modular_lfm2.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids=position_ids)        ...

[View in documentation](modular_lfm2.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...     if self.is_attention_layer:             self.self_attn = Lfm2Attention(config, layer_idx)         else: ...

[View in documentation](modular_lfm2.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...ntion layer cache shape: `[batch_size, num_heads, seq_len, head_dim]`.     Conv layer cache shape: `[batch_...

[View in documentation](modular_lfm2.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...lengths (kv_length, kv_offset) and patterns (i.e. sliding_window, chunk_size),         for each layer.         """...

[View in documentation](modular_lfm2.py_docs.md)

### `slow_forward`

Occurrences: 2

Context: ...e(-1, -2).contiguous())         return y      def slow_forward(         self,         x: torch.Tensor,         p...

[View in documentation](modular_lfm2.py_docs.md)

### `torch`

Occurrences: 53

Context: ...e from typing import Any, Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_lfm2.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... import Any, Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ...masking_utils ...

[View in documentation](modular_lfm2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Any, Optional, Union  import torch import ...

[View in documentation](modular_lfm2.py_docs.md)

### `update`

Occurrences: 2

Context: ...elf.value_cache.append(torch.tensor([]))      def update(         self,         key_states: torch.Tensor, ...

[View in documentation](modular_lfm2.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_lfm2.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...e_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_lfm2.py_docs.md)

### `value_cache`

Occurrences: 12

Context: ...  is_compileable = False     key_cache = None     value_cache = None      def __init__(         self,         c...

[View in documentation](modular_lfm2.py_docs.md)

### `value_states`

Occurrences: 9

Context: ...  self,         key_states: torch.Tensor,         value_states: torch.Tensor,         layer_idx: int,         ca...

[View in documentation](modular_lfm2.py_docs.md)

