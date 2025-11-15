# Keywords: modular_granitemoehybrid.py

**File**: `src/transformers/models/granitemoehybrid/modular_granitemoehybrid.py`
**Keywords extracted**: 126

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `BambaConfig`

Occurrences: 2

Context: ...el_inputs from ..bamba.configuration_bamba import BambaConfig from ..bamba.modeling_bamba import BambaMixer, Ba...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `BambaMixer`

Occurrences: 2

Context: ...rt BambaConfig from ..bamba.modeling_bamba import BambaMixer, BambaRMSNormGated, HybridMambaAttentionDynamicCa...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...reate_causal_mask from ...modeling_outputs import BaseModelOutputWithPast, MoeModelOutputWithPast from ...modeling_utils im...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...initialization as init from ...cache_utils import Cache from ...masking_utils import create_causal_mask f...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns under the License. from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...raniteFlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `Gemma2RotaryEmbedding`

Occurrences: 2

Context: ...DynamicCache from ..gemma2.modeling_gemma2 import Gemma2RotaryEmbedding from ..granitemoeshared.modeling_granitemoeshared...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteFlashAttentionKwargs`

Occurrences: 3

Context: ...emoeshared.modeling_granitemoeshared import (     GraniteFlashAttentionKwargs,     GraniteMoeSharedAttention,     GraniteMoeSha...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridAttention`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class GraniteMoeHybridAttention(GraniteMoeSharedAttention):     def __init__(self...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridConfig`

Occurrences: 8

Context: ...rd, ) from .configuration_granitemoehybrid import GraniteMoeHybridConfig   logger = logging.get_logger(__name__)   class G...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridDecoderLayer`

Occurrences: 3

Context: ...mbedding(Gemma2RotaryEmbedding):     pass   class GraniteMoeHybridDecoderLayer(GraniteMoeSharedDecoderLayer):     def __init__(s...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridForCausalLM`

Occurrences: 2

Context: ...mba_mask = None         return mamba_mask   class GraniteMoeHybridForCausalLM(GraniteMoeSharedForCausalLM):     _tied_weights_k...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridMLP`

Occurrences: 2

Context: ...       super().__init__(hidden_size, eps)   class GraniteMoeHybridMLP(GraniteMoeSharedMLP):     def __init__(self, conf...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridMambaLayer`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class GraniteMoeHybridMambaLayer(BambaMixer):     def __init__(self, config: Grani...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridModel`

Occurrences: 3

Context: ...d):             init.ones_(module.weight)   class GraniteMoeHybridModel(GraniteMoeSharedModel):     def __init__(self, co...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridPreTrainedModel`

Occurrences: 2

Context: ...l_multiplier         return hidden_states   class GraniteMoeHybridPreTrainedModel(GraniteMoeSharedPreTrainedModel):     config: Gra...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridRMSNormGated`

Occurrences: 2

Context: ....__init__(BambaConfig(config), layer_idx)   class GraniteMoeHybridRMSNormGated(BambaRMSNormGated):     def __init__(self, hidden...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridRotaryEmbedding`

Occurrences: 1

Context: ...Config):         super().__init__(config)   class GraniteMoeHybridRotaryEmbedding(Gemma2RotaryEmbedding):     pass   class GraniteM...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteMoeSharedAttention`

Occurrences: 2

Context: ...red import (     GraniteFlashAttentionKwargs,     GraniteMoeSharedAttention,     GraniteMoeSharedDecoderLayer,     GraniteMoe...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteMoeSharedDecoderLayer`

Occurrences: 2

Context: ...tentionKwargs,     GraniteMoeSharedAttention,     GraniteMoeSharedDecoderLayer,     GraniteMoeSharedForCausalLM,     GraniteMoeS...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteMoeSharedModel`

Occurrences: 2

Context: ...oeSharedForCausalLM,     GraniteMoeSharedMLP,     GraniteMoeSharedModel,     GraniteMoeSharedPreTrainedModel,     eager_a...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `GraniteMoeSharedPreTrainedModel`

Occurrences: 2

Context: ...aniteMoeSharedMLP,     GraniteMoeSharedModel,     GraniteMoeSharedPreTrainedModel,     eager_attention_forward, ) from .configurati...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 IBM and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `HybridMambaAttentionDynamicCache`

Occurrences: 3

Context: ...eling_bamba import BambaMixer, BambaRMSNormGated, HybridMambaAttentionDynamicCache from ..gemma2.modeling_gemma2 import Gemma2Rotary...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList(             [GraniteMoeHybridDecoderLayer(config...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 2

Context: ....modeling_outputs import BaseModelOutputWithPast, MoeModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...bridAttention(GraniteMoeSharedAttention):     def __init__(self, config: GraniteMoeHybridConfig, layer_idx: ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ..._is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `_update_mamba_mask`

Occurrences: 2

Context: ...t_key_values,         )         mamba_mask = self._update_mamba_mask(attention_mask, cache_position)          # embed ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             **...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `attention_mask`

Occurrences: 21

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import check_model...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `block_sparse_moe`

Occurrences: 1

Context: ...has_experts:             moe_hidden_states = self.block_sparse_moe(hidden_states)             hidden_states = moe_hi...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...      if past_key_values is not None:             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `cache_params`

Occurrences: 1

Context: ...   cache_position=cache_position,                 cache_params=past_key_values,                 attention_mask=a...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `cache_position`

Occurrences: 27

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...cache_utils import Cache from ...masking_utils import create_...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(             self.config,   ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...o_docstring, logging from ...utils.generic import check_model_inputs from ..bamba.configuration_bamba import BambaConf...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `configuration_bamba`

Occurrences: 1

Context: ...ls.generic import check_model_inputs from ..bamba.configuration_bamba import BambaConfig from ..bamba.modeling_bamba im...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `configuration_granitemoehybrid`

Occurrences: 1

Context: ...rainedModel,     eager_attention_forward, ) from .configuration_granitemoehybrid import GraniteMoeHybridConfig   logger = logging....

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...e_utils import Cache from ...masking_utils import create_causal_mask from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers:             # Depending on the la...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `dt_bias`

Occurrences: 1

Context: ...eHybridMambaLayer):             init.ones_(module.dt_bias)             init.copy_(module.A_log, torch.log(t...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...edModel,     GraniteMoeSharedPreTrainedModel,     eager_attention_forward, ) from .configuration_granitemoehybrid import Gr...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          inputs_embeds = inputs_embeds...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `embedding_multiplier`

Occurrences: 3

Context: ...config.num_hidden_layers)]         )         self.embedding_multiplier = config.embedding_multiplier      @auto_docstrin...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `empty_past_kv`

Occurrences: 4

Context: ...type, `HybridMambaAttentionDynamicCache`          empty_past_kv = past_key_values is None          # If we have c...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `forward`

Occurrences: 5

Context: ...     super().__init__(config, layer_idx)      def forward(  # FIME: @ARTHUR this forward is also classic: a...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... import GraniteMoeHybridConfig   logger = logging.get_logger(__name__)   class GraniteMoeHybridAttention(Grani...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `has_experts`

Occurrences: 2

Context: ...: skip MoE if num_local_experts == 0         self.has_experts = getattr(config, "num_local_experts", 0) > 0    ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `has_previous_state`

Occurrences: 2

Context: ...       if past_key_values and not past_key_values.has_previous_state:             past_key_values.has_previous_state =...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...1]         hidden_shape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_state...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...mGated(BambaRMSNormGated):     def __init__(self, hidden_size, eps=1e-6):         super().__init__(hidden_size,...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `hidden_states`

Occurrences: 35

Context: ...lso classic: attention nope         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...cache_utils import Cache from ......

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...cessed tokens         # Exception 1: when passing input_embeds, input_ids may be missing entries         # Excep...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ...l_inputs()     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.input_layernorm(hidden_states)          if self.mamba is not None...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `inputs_embeds`

Occurrences: 17

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ..._shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `key_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...       return MoeModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `layer_idx`

Occurrences: 13

Context: ...ef __init__(self, config: GraniteMoeHybridConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `layer_mask`

Occurrences: 2

Context: ...(Mamba) or 4D causal mask (Attention)             layer_mask = mamba_mask if decoder_layer.layer_type == "mamb...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...oeHybridAttention(config, layer_idx)         self.layer_type = config.layers_block_type[layer_idx]          # ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `layers_block_type`

Occurrences: 2

Context: ...None         self.mamba = None          if config.layers_block_type[layer_idx] == "mamba":             self.mamba = G...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...MoeSharedForCausalLM):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `mamba_mask`

Occurrences: 5

Context: ...n,             past_key_values,         )         mamba_mask = self._update_mamba_mask(attention_mask, cache_p...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...sk.long().cumsum(-1) - 1             position_ids.masked_fill_(attention_mask == 0, 1)             if not empty_...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ... as init from ...cache_utils import Cache from ...masking_utils import create_causal_mask from ...modeling_output...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `model_inputs`

Occurrences: 6

Context: ...embeds is not None and empty_past_kv:             model_inputs = {"inputs_embeds": inputs_embeds}         else: ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `modeling_bamba`

Occurrences: 1

Context: ...nfiguration_bamba import BambaConfig from ..bamba.modeling_bamba import BambaMixer, BambaRMSNormGated, HybridMamba...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `modeling_granitemoeshared`

Occurrences: 1

Context: ...ort Gemma2RotaryEmbedding from ..granitemoeshared.modeling_granitemoeshared import (     GraniteFlashAttentionKwargs,     Gra...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_outputs import BaseModelOutputWithPast, MoeModelOutputWit...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...delOutputWithPast, MoeModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `moe_hidden_states`

Occurrences: 2

Context: ...states)          if self.has_experts:             moe_hidden_states = self.block_sparse_moe(hidden_states)           ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ecoderLayer"]     _is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...y_(module.A_log, torch.log(torch.arange(1, module.num_heads + 1)))             init.ones_(module.D)         e...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.embedding_multiplier = c...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `num_local_experts`

Occurrences: 2

Context: ...yer_idx]          # Accept 0 experts: skip MoE if num_local_experts == 0         self.has_experts = getattr(config, "...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...hape, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `past_key_values`

Occurrences: 23

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...r          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `position_ids`

Occurrences: 13

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.post_attention_layernorm(hidden_states)          if self.has_experts:     ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def prepare_inputs_for_generation(        ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...inal processing         self.post_init()      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ..., -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `residual_multiplier`

Occurrences: 2

Context: ...  hidden_states = residual + hidden_states * self.residual_multiplier         residual = hidden_states         hidden_s...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids)          for decoder...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ...alized, depending on the layer type.         self.self_attn = None         self.mamba = None          if conf...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `shared_mlp`

Occurrences: 3

Context: ... super().__init__(config, layer_idx)         self.shared_mlp = GraniteMoeHybridMLP(config)         # Either at...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `torch`

Occurrences: 25

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `use_cache`

Occurrences: 11

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...hape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_granitemoehybrid.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_granitemoehybrid.py_docs.md)

