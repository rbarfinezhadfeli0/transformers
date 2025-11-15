# Keywords: modular_phi.py

**File**: `src/transformers/models/phi/modular_phi.py`
**Keywords extracted**: 137

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...elOutputWithPast, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_phi.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPast, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modular_phi.py_docs.md)

### `CLIPMLP`

Occurrences: 2

Context: ...sKwargs, logging from ..clip.modeling_clip import CLIPMLP from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_phi.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...import torch.nn as nn  from ...cache_utils import Cache, DynamicCache from ...masking_utils import create...

[View in documentation](modular_phi.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...from collections.abc import Callable from typing import Optional  import torch import ...

[View in documentation](modular_phi.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...torch.nn as nn  from ...cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask f...

[View in documentation](modular_phi.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...]] = None,         **kwargs,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_phi.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_phi.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...f.qk_layernorm:             self.q_layernorm = nn.LayerNorm(                 config.hidden_size // config.num...

[View in documentation](modular_phi.py_docs.md)

### `Llama`

Occurrences: 3

Context: ..._emb,     eager_attention_forward,  # copied from Llama ) from .configuration_phi import PhiConfig   logg...

[View in documentation](modular_phi.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ... CLIPMLP from ..llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM,     LlamaForSequenceClassi...

[View in documentation](modular_phi.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...t (     LlamaAttention,     LlamaForCausalLM,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaModel,...

[View in documentation](modular_phi.py_docs.md)

### `LlamaForTokenClassification`

Occurrences: 2

Context: ...CausalLM,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaModel,     LlamaRotaryEmbedding,     ap...

[View in documentation](modular_phi.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...ssification,     LlamaForTokenClassification,     LlamaModel,     LlamaRotaryEmbedding,     apply_rotary_pos_e...

[View in documentation](modular_phi.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ... LlamaForTokenClassification,     LlamaModel,     LlamaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_fo...

[View in documentation](modular_phi.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modular_phi.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList(             [PhiDecoderLayer(config, layer_idx) ...

[View in documentation](modular_phi.py_docs.md)

### `Optional`

Occurrences: 26

Context: ...ollections.abc import Callable from typing import Optional  import torch import torch.nn as nn  from ...cach...

[View in documentation](modular_phi.py_docs.md)

### `PhiAttention`

Occurrences: 2

Context: ...        return inv_freq, attention_factor   class PhiAttention(LlamaAttention):     def __init__(self, config: P...

[View in documentation](modular_phi.py_docs.md)

### `PhiConfig`

Occurrences: 6

Context: ...opied from Llama ) from .configuration_phi import PhiConfig   logger = logging.get_logger(__name__)  _CHECKPO...

[View in documentation](modular_phi.py_docs.md)

### `PhiDecoderLayer`

Occurrences: 2

Context: ...weights   class PhiMLP(CLIPMLP):     pass   class PhiDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_phi.py_docs.md)

### `PhiForCausalLM`

Occurrences: 2

Context: ...     attentions=all_self_attns,         )   class PhiForCausalLM(LlamaForCausalLM):     def __init__(self, config)...

[View in documentation](modular_phi.py_docs.md)

### `PhiForSequenceClassification`

Occurrences: 2

Context: ...idden_size, config.vocab_size, bias=True)   class PhiForSequenceClassification(LlamaForSequenceClassification):     pass   class...

[View in documentation](modular_phi.py_docs.md)

### `PhiForTokenClassification`

Occurrences: 2

Context: ...LlamaForSequenceClassification):     pass   class PhiForTokenClassification(LlamaForTokenClassification):     pass   __all__ ...

[View in documentation](modular_phi.py_docs.md)

### `PhiMLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class PhiMLP(CLIPMLP):     pass   class PhiDecoderLayer(Gradie...

[View in documentation](modular_phi.py_docs.md)

### `PhiModel`

Occurrences: 2

Context: ...lf_attn_weights,)          return outputs   class PhiModel(LlamaModel):     def __init__(self, config: PhiCo...

[View in documentation](modular_phi.py_docs.md)

### `PhiPreTrainedModel`

Occurrences: 1

Context: ...TokenClassification):     pass   __all__ = [     "PhiPreTrainedModel",  # noqa: F822     "PhiModel",     "PhiForCausal...

[View in documentation](modular_phi.py_docs.md)

### `PhiRotaryEmbedding`

Occurrences: 1

Context: ...soft/phi-1" _CONFIG_FOR_DOC = "PhiConfig"   class PhiRotaryEmbedding(LlamaRotaryEmbedding):     @staticmethod     def ...

[View in documentation](modular_phi.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modular_phi.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ..clip.modeling_clip import CLIPMLP...

[View in documentation](modular_phi.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_phi.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_phi.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...tor   class PhiAttention(LlamaAttention):     def __init__(self, config: PhiConfig, layer_idx: int):        ...

[View in documentation](modular_phi.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...s=position_ids)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_phi.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modular_phi.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...on,     LlamaModel,     LlamaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward,  # copied from Llam...

[View in documentation](modular_phi.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             **...

[View in documentation](modular_phi.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modular_phi.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_phi.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_phi.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_phi.py_docs.md)

### `attn_outputs`

Occurrences: 4

Context: ...(hidden_states)          # Self Attention         attn_outputs, self_attn_weights = self.self_attn(             ...

[View in documentation](modular_phi.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_phi.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...s[..., self.rotary_ndims :],         )         # [batch_size, seq_length, num_heads, head_dim // config.partia...

[View in documentation](modular_phi.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_phi.py_docs.md)

### `cache_position`

Occurrences: 15

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_phi.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...onal  import torch import torch.nn as nn  from ...cache_utils import Cache, DynamicCache from ...masking_utils ...

[View in documentation](modular_phi.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_phi.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_phi.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 1

Context: ...(LlamaRotaryEmbedding):     @staticmethod     def compute_default_rope_parameters(         config: Optional[PhiConfig] = None,     ...

[View in documentation](modular_phi.py_docs.md)

### `configuration_phi`

Occurrences: 1

Context: ...r_attention_forward,  # copied from Llama ) from .configuration_phi import PhiConfig   logger = logging.get_logger(__...

[View in documentation](modular_phi.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ... Cache, DynamicCache from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_phi.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_phi.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...amaRotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward,  # copied from Llama ) from .configuration_phi i...

[View in documentation](modular_phi.py_docs.md)

### `elementwise_affine`

Occurrences: 2

Context: ...g.num_attention_heads, eps=config.layer_norm_eps, elementwise_affine=True             )             self.k_layernorm =...

[View in documentation](modular_phi.py_docs.md)

### `embd_pdrop`

Occurrences: 1

Context: ... )         self.embed_dropout = nn.Dropout(config.embd_pdrop)         self.final_layernorm = nn.LayerNorm(conf...

[View in documentation](modular_phi.py_docs.md)

### `embed_dropout`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.embed_dropout = nn.Dropout(config.embd_pdrop)         self.fina...

[View in documentation](modular_phi.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          if use_cache and past_key_val...

[View in documentation](modular_phi.py_docs.md)

### `feed_forward_hidden_states`

Occurrences: 2

Context: ...tputs = self.resid_dropout(attn_outputs)          feed_forward_hidden_states = self.resid_dropout(self.mlp(hidden_states))    ...

[View in documentation](modular_phi.py_docs.md)

### `final_layernorm`

Occurrences: 2

Context: ...pout = nn.Dropout(config.embd_pdrop)         self.final_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modular_phi.py_docs.md)

### `forward`

Occurrences: 3

Context: ...s, elementwise_affine=True             )      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_phi.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_phi import PhiConfig   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "microsoft/phi-1...

[View in documentation](modular_phi.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_phi.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ... of input_ids or inputs_embeds")          if self.gradient_checkpointing and self.training and use_cache:             logg...

[View in documentation](modular_phi.py_docs.md)

### `head_dim`

Occurrences: 11

Context: ...ttr(config, "partial_rotary_factor", 1.0)         head_dim = getattr(config, "head_dim", None) or config.hid...

[View in documentation](modular_phi.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_phi.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(h...

[View in documentation](modular_phi.py_docs.md)

### `hidden_states`

Occurrences: 24

Context: ...        )      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_phi.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_phi.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...self.norm      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_phi.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...x)         self.mlp = PhiMLP(config)         self.input_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modular_phi.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_phi.py_docs.md)

### `inputs_embeds`

Occurrences: 11

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_phi.py_docs.md)

### `inv_freq`

Occurrences: 2

Context: ...        # Compute the inverse frequencies         inv_freq = 1.0 / (             base ** (torch.arange(0, di...

[View in documentation](modular_phi.py_docs.md)

### `k_layernorm`

Occurrences: 2

Context: ...ntwise_affine=True             )             self.k_layernorm = nn.LayerNorm(                 config.hidden_siz...

[View in documentation](modular_phi.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...on_heads * self.head_dim, bias=True)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_phi.py_docs.md)

### `key_pass`

Occurrences: 2

Context: ... self.rotary_ndims :],         )         key_rot, key_pass = (             key_states[..., : self.rotary_ndi...

[View in documentation](modular_phi.py_docs.md)

### `key_rot`

Occurrences: 4

Context: ...ates[..., self.rotary_ndims :],         )         key_rot, key_pass = (             key_states[..., : self....

[View in documentation](modular_phi.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_phi.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_phi.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...ntion):     def __init__(self, config: PhiConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_phi.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...en_size // config.num_attention_heads, eps=config.layer_norm_eps, elementwise_affine=True             )           ...

[View in documentation](modular_phi.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modular_phi.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...g):         super().__init__(config)         self.lm_head = nn.Linear(config.hidden_size, config.vocab_size...

[View in documentation](modular_phi.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modular_phi.py_docs.md)

### `modeling_clip`

Occurrences: 1

Context: ...ls import TransformersKwargs, logging from ..clip.modeling_clip import CLIPMLP from ..llama.modeling_llama import...

[View in documentation](modular_phi.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_phi.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ... ..clip.modeling_clip import CLIPMLP from ..llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM...

[View in documentation](modular_phi.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPast, ) from ...m...

[View in documentation](modular_phi.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...s import (     BaseModelOutputWithPast, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_phi.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(head_dim * partial_rotary_facto...

[View in documentation](modular_phi.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ... :],         )         # [batch_size, seq_length, num_heads, head_dim // config.partial_rotary_factor]       ...

[View in documentation](modular_phi.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.embed_dropout = nn.Dropo...

[View in documentation](modular_phi.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...elf.k_proj = nn.Linear(config.hidden_size, config.num_key_value_heads * self.head_dim, bias=True)         self.v_proj =...

[View in documentation](modular_phi.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ..., config.hidden_size, bias=True)         del self.o_proj         self.rotary_ndims = int(self.head_dim * c...

[View in documentation](modular_phi.py_docs.md)

### `output_attentions`

Occurrences: 13

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modular_phi.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_phi.py_docs.md)

### `partial_rotary_factor`

Occurrences: 5

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modular_phi.py_docs.md)

### `past_key_values`

Occurrences: 17

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_phi.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_phi.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_phi.py_docs.md)

### `position_ids`

Occurrences: 13

Context: ...ition: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_phi.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_phi.py_docs.md)

### `q_layernorm`

Occurrences: 2

Context: ...rm         if self.qk_layernorm:             self.q_layernorm = nn.LayerNorm(                 config.hidden_siz...

[View in documentation](modular_phi.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modular_phi.py_docs.md)

### `qk_layernorm`

Occurrences: 4

Context: ..._dim * config.partial_rotary_factor)         self.qk_layernorm = config.qk_layernorm         if self.qk_layernor...

[View in documentation](modular_phi.py_docs.md)

### `query_pass`

Occurrences: 2

Context: ...    # Partial rotary embedding         query_rot, query_pass = (             query_states[..., : self.rotary_n...

[View in documentation](modular_phi.py_docs.md)

### `query_rot`

Occurrences: 4

Context: ...ddings         # Partial rotary embedding         query_rot, query_pass = (             query_states[..., : s...

[View in documentation](modular_phi.py_docs.md)

### `query_states`

Occurrences: 7

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_phi.py_docs.md)

### `resid_dropout`

Occurrences: 3

Context: ...den_size, eps=config.layer_norm_eps)         self.resid_dropout = nn.Dropout(config.resid_pdrop)      def forward...

[View in documentation](modular_phi.py_docs.md)

### `resid_pdrop`

Occurrences: 1

Context: ...s)         self.resid_dropout = nn.Dropout(config.resid_pdrop)      def forward(         self,         hidden_s...

[View in documentation](modular_phi.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ... type of RoPE).         """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = get...

[View in documentation](modular_phi.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modular_phi.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids=position_ids)        ...

[View in documentation](modular_phi.py_docs.md)

### `rotary_ndims`

Occurrences: 5

Context: ..., bias=True)         del self.o_proj         self.rotary_ndims = int(self.head_dim * config.partial_rotary_facto...

[View in documentation](modular_phi.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...dx: int):         super().__init__()         self.self_attn = PhiAttention(config, layer_idx=layer_idx)      ...

[View in documentation](modular_phi.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...)          # Self Attention         attn_outputs, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modular_phi.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modular_phi.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...rotary_ndims :],         )         # [batch_size, seq_length, num_heads, head_dim // config.partial_rotary_fac...

[View in documentation](modular_phi.py_docs.md)

### `torch`

Occurrences: 34

Context: ...port Callable from typing import Optional  import torch import torch.nn as nn  from ...cache_utils import...

[View in documentation](modular_phi.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn as nn  from ...cache_utils import Cache, DynamicC...

[View in documentation](modular_phi.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from collections.abc import Callable from typing import Optional  import torch import torch.nn as ...

[View in documentation](modular_phi.py_docs.md)

### `use_cache`

Occurrences: 16

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_phi.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ue_heads * self.head_dim, bias=True)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_phi.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_phi.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...lf.lm_head = nn.Linear(config.hidden_size, config.vocab_size, bias=True)   class PhiForSequenceClassification(...

[View in documentation](modular_phi.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...d self.training and use_cache:             logger.warning_once(                 "`use_cache=True` is incompatibl...

[View in documentation](modular_phi.py_docs.md)

