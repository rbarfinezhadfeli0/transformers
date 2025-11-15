# Keywords: modular_qwen2.py

**File**: `src/transformers/models/qwen2/modular_qwen2.py`
**Keywords extracted**: 125

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...elOutputWithPast, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_qwen2.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...ntionKwargs from ...modeling_outputs import (     BaseModelOutputWithPast, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modular_qwen2.py_docs.md)

### `Cache`

Occurrences: 3

Context: ... from torch import nn  from ...cache_utils import Cache, DynamicCache from ...integrations import use_ker...

[View in documentation](modular_qwen2.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...from collections.abc import Callable from typing import Optional  import torch from pa...

[View in documentation](modular_qwen2.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...orch import nn  from ...cache_utils import Cache, DynamicCache from ...integrations import use_kernel_forward_fr...

[View in documentation](modular_qwen2.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_qwen2.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_qwen2.py_docs.md)

### `Gemma2RotaryEmbedding`

Occurrences: 2

Context: ...orch_version from ..gemma2.modeling_gemma2 import Gemma2RotaryEmbedding from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_qwen2.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...mbedding from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,    ...

[View in documentation](modular_qwen2.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...a.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForQuestionAnswer...

[View in documentation](modular_qwen2.py_docs.md)

### `LlamaForQuestionAnswering`

Occurrences: 2

Context: ...     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaFor...

[View in documentation](modular_qwen2.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...maForCausalLM,     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaMLP,  ...

[View in documentation](modular_qwen2.py_docs.md)

### `LlamaForTokenClassification`

Occurrences: 2

Context: ...nswering,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaMLP,     LlamaPreTrainedModel,     appl...

[View in documentation](modular_qwen2.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...   LlamaForTokenClassification,     LlamaMLP,     LlamaPreTrainedModel,     apply_rotary_pos_emb,     eager_attention_fo...

[View in documentation](modular_qwen2.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_qwen2.py_docs.md)

### `MistralModel`

Occurrences: 2

Context: ...forward, ) from ..mistral.modeling_mistral import MistralModel from .configuration_qwen2 import Qwen2Config   lo...

[View in documentation](modular_qwen2.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...ollections.abc import Callable from typing import Optional  import torch from packaging import version from ...

[View in documentation](modular_qwen2.py_docs.md)

### `Qwen2Attention`

Occurrences: 1

Context: ...mbedding(Gemma2RotaryEmbedding):     pass   class Qwen2Attention(LlamaAttention):     def __init__(self, config: Q...

[View in documentation](modular_qwen2.py_docs.md)

### `Qwen2Config`

Occurrences: 4

Context: ...ort MistralModel from .configuration_qwen2 import Qwen2Config   logger = logging.get_logger(__name__)   class Q...

[View in documentation](modular_qwen2.py_docs.md)

### `Qwen2DecoderLayer`

Occurrences: 1

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Qwen2DecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_qwen2.py_docs.md)

### `Qwen2ForCausalLM`

Occurrences: 2

Context: ..._values if use_cache else None,         )   class Qwen2ForCausalLM(LlamaForCausalLM):     pass   class Qwen2ForSeque...

[View in documentation](modular_qwen2.py_docs.md)

### `Qwen2ForQuestionAnswering`

Occurrences: 2

Context: ...on(LlamaForTokenClassification):     pass   class Qwen2ForQuestionAnswering(LlamaForQuestionAnswering):     pass   __all__ = ...

[View in documentation](modular_qwen2.py_docs.md)

### `Qwen2ForSequenceClassification`

Occurrences: 2

Context: ...n2ForCausalLM(LlamaForCausalLM):     pass   class Qwen2ForSequenceClassification(LlamaForSequenceClassification):     pass   class...

[View in documentation](modular_qwen2.py_docs.md)

### `Qwen2ForTokenClassification`

Occurrences: 2

Context: ...LlamaForSequenceClassification):     pass   class Qwen2ForTokenClassification(LlamaForTokenClassification):     pass   class Qw...

[View in documentation](modular_qwen2.py_docs.md)

### `Qwen2MLP`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__)   class Qwen2MLP(LlamaMLP):     def __init__(self, config):       ...

[View in documentation](modular_qwen2.py_docs.md)

### `Qwen2Model`

Occurrences: 2

Context: ...inedModel(LlamaPreTrainedModel):     pass   class Qwen2Model(MistralModel):     def __init__(self, config: Qwe...

[View in documentation](modular_qwen2.py_docs.md)

### `Qwen2PreTrainedModel`

Occurrences: 2

Context: ...tion_type = config.layer_types[layer_idx]   class Qwen2PreTrainedModel(LlamaPreTrainedModel):     pass   class Qwen2Mode...

[View in documentation](modular_qwen2.py_docs.md)

### `Qwen2RMSNorm`

Occurrences: 4

Context: ..._version()) >= version.parse("2.3.0"):      class Qwen2RMSNorm(nn.RMSNorm):         def __init__(self, hidden_si...

[View in documentation](modular_qwen2.py_docs.md)

### `Qwen2RotaryEmbedding`

Occurrences: 1

Context: ...diate_size, self.hidden_size, bias=False)   class Qwen2RotaryEmbedding(Gemma2RotaryEmbedding):     pass   class Qwen2Att...

[View in documentation](modular_qwen2.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modular_qwen2.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_qwen2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_qwen2.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...ger(__name__)   class Qwen2MLP(LlamaMLP):     def __init__(self, config):         super().__init__(config)  ...

[View in documentation](modular_qwen2.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...tion,     LlamaMLP,     LlamaPreTrainedModel,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..mistral.mo...

[View in documentation](modular_qwen2.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             sl...

[View in documentation](modular_qwen2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_qwen2.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_qwen2.py_docs.md)

### `attention_type`

Occurrences: 2

Context: ...(config=config, layer_idx=layer_idx)         self.attention_type = config.layer_types[layer_idx]   class Qwen2PreT...

[View in documentation](modular_qwen2.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_qwen2.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_qwen2.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import check_model...

[View in documentation](modular_qwen2.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_qwen2.py_docs.md)

### `cache_position`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_qwen2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ging import version from torch import nn  from ...cache_utils import Cache, DynamicCache from ...integrations i...

[View in documentation](modular_qwen2.py_docs.md)

### `causal_mask_mapping`

Occurrences: 4

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modular_qwen2.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...o_docstring, logging from ...utils.generic import check_model_inputs from ...utils.import_utils import get_torch_versi...

[View in documentation](modular_qwen2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_qwen2.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_qwen2.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_qwen2.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_qwen2.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_qwen2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...amaPreTrainedModel,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..mistral.modeling_mistral import Mistral...

[View in documentation](modular_qwen2.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...).__init__(normalized_shape=hidden_size, eps=eps, elementwise_affine=True)  else:      @use_kernel_forward_from_hub("R...

[View in documentation](modular_qwen2.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          if use_cache and past_key_val...

[View in documentation](modular_qwen2.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...ight * hidden_states.to(input_dtype)          def extra_repr(self):             return f"{tuple(self.weight.sh...

[View in documentation](modular_qwen2.py_docs.md)

### `forward`

Occurrences: 3

Context: ...er_type == "sliding_attention" else None      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_qwen2.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...         causal_mask_mapping = {                 "full_attention": create_causal_mask(**mask_kwargs),             ...

[View in documentation](modular_qwen2.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...g):         super().__init__(config)         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_qwen2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_qwen2 import Qwen2Config   logger = logging.get_logger(__name__)   class Qwen2MLP(LlamaMLP):     def __i...

[View in documentation](modular_qwen2.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_qwen2.py_docs.md)

### `get_torch_version`

Occurrences: 2

Context: ...ck_model_inputs from ...utils.import_utils import get_torch_version from ..gemma2.modeling_gemma2 import Gemma2Rotary...

[View in documentation](modular_qwen2.py_docs.md)

### `has_sliding_layers`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.has_sliding_layers = "sliding_attention" in self.config.layer_types ...

[View in documentation](modular_qwen2.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...ig.hidden_size, config.num_attention_heads * self.head_dim, bias=True)         self.k_proj = nn.Linear(confi...

[View in documentation](modular_qwen2.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_qwen2.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ..._(config)         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=False)         self...

[View in documentation](modular_qwen2.py_docs.md)

### `hidden_states`

Occurrences: 20

Context: ...else None      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_qwen2.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...s.generic import check_model_inputs from ...utils.import_utils import get_torch_version from ..gemma2.modeling_g...

[View in documentation](modular_qwen2.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...tates: torch.Tensor) -> torch.Tensor:             input_dtype = hidden_states.dtype             hidden_states =...

[View in documentation](modular_qwen2.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modular_qwen2.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_qwen2.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_qwen2.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_qwen2.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=False)         self.up_proj = nn.Linear(sel...

[View in documentation](modular_qwen2.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...on_heads * self.head_dim, bias=True)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_qwen2.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_qwen2.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_qwen2.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...ion):     def __init__(self, config: Qwen2Config, layer_idx: int):         self.layer_type = config.layer_typ...

[View in documentation](modular_qwen2.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...onfig: Qwen2Config, layer_idx: int):         self.layer_type = config.layer_types[layer_idx] if hasattr(config...

[View in documentation](modular_qwen2.py_docs.md)

### `layer_types`

Occurrences: 4

Context: ...layer_idx: int):         self.layer_type = config.layer_types[layer_idx] if hasattr(config, "layer_types") else...

[View in documentation](modular_qwen2.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modular_qwen2.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_qwen2.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modular_qwen2.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ..._gemma2 import Gemma2RotaryEmbedding from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLaye...

[View in documentation](modular_qwen2.py_docs.md)

### `modeling_mistral`

Occurrences: 1

Context: ...mb,     eager_attention_forward, ) from ..mistral.modeling_mistral import MistralModel from .configuration_qwen2 imp...

[View in documentation](modular_qwen2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import (     BaseModelOutputWithPast, ) from ...m...

[View in documentation](modular_qwen2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...s import (     BaseModelOutputWithPast, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_qwen2.py_docs.md)

### `normalized_shape`

Occurrences: 1

Context: ...oat = 1e-6) -> None:             super().__init__(normalized_shape=hidden_size, eps=eps, elementwise_affine=True)  e...

[View in documentation](modular_qwen2.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...elf.q_proj = nn.Linear(config.hidden_size, config.num_attention_heads * self.head_dim, bias=True)         self.k_proj =...

[View in documentation](modular_qwen2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...   for decoder_layer in self.layers[: self.config.num_hidden_layers]:             hidden_states = decoder_layer(     ...

[View in documentation](modular_qwen2.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...elf.k_proj = nn.Linear(config.hidden_size, config.num_key_value_heads * self.head_dim, bias=True)         self.v_proj =...

[View in documentation](modular_qwen2.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...ue_heads * self.head_dim, bias=True)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modular_qwen2.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...le from typing import Optional  import torch from packaging import version from torch import nn  from ...cach...

[View in documentation](modular_qwen2.py_docs.md)

### `past_key_values`

Occurrences: 14

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_qwen2.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_qwen2.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_qwen2.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_qwen2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_qwen2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modular_qwen2.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_qwen2.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids)          for decoder...

[View in documentation](modular_qwen2.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ...ow = config.sliding_window if self.layer_type == "sliding_attention" else None      def forward(         self,       ...

[View in documentation](modular_qwen2.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...dim, config.hidden_size, bias=False)         self.sliding_window = config.sliding_window if self.layer_type == "sl...

[View in documentation](modular_qwen2.py_docs.md)

### `torch`

Occurrences: 20

Context: ...port Callable from typing import Optional  import torch from packaging import version from torch import n...

[View in documentation](modular_qwen2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from collections.abc import Callable from typing import Optional  import torch from packaging impo...

[View in documentation](modular_qwen2.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_qwen2.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_qwen2.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...t Cache, DynamicCache from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_qwen2.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ue_heads * self.head_dim, bias=True)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_qwen2.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_qwen2.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...rameter(torch.ones(hidden_size))             self.variance_epsilon = eps          def forward(self, hidden_states: t...

[View in documentation](modular_qwen2.py_docs.md)

### `version`

Occurrences: 3

Context: ...port Optional  import torch from packaging import version from torch import nn  from ...cache_utils import ...

[View in documentation](modular_qwen2.py_docs.md)

