# Keywords: modular_mistral.py

**File**: `src/transformers/models/mistral/modular_mistral.py`
**Keywords extracted**: 105

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_mistral.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...stionAnswering, ) from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_mistral.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...rt check_model_inputs  from ...cache_utils import Cache, DynamicCache from ...masking_utils import create...

[View in documentation](modular_mistral.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...from collections.abc import Callable from typing import Optional  import torch from to...

[View in documentation](modular_mistral.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...k_model_inputs  from ...cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_mistral.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import (     GenericForQu...

[View in documentation](modular_mistral.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_mistral.py_docs.md)

### `GenericForQuestionAnswering`

Occurrences: 2

Context: ...entionKwargs from ...modeling_layers import (     GenericForQuestionAnswering, ) from ...modeling_outputs import BaseModelOutpu...

[View in documentation](modular_mistral.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ... logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,    ...

[View in documentation](modular_mistral.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...a.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForSequenceClassi...

[View in documentation](modular_mistral.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaMLP,  ...

[View in documentation](modular_mistral.py_docs.md)

### `LlamaForTokenClassification`

Occurrences: 2

Context: ...CausalLM,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaMLP,     LlamaModel,     LlamaPreTraine...

[View in documentation](modular_mistral.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...   LlamaForTokenClassification,     LlamaMLP,     LlamaModel,     LlamaPreTrainedModel,     apply_rotary_pos_e...

[View in documentation](modular_mistral.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...Classification,     LlamaMLP,     LlamaModel,     LlamaPreTrainedModel,     apply_rotary_pos_emb,     eager_attention_fo...

[View in documentation](modular_mistral.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_mistral.py_docs.md)

### `MistralAttention`

Occurrences: 3

Context: ...diate_size, self.hidden_size, bias=False)   class MistralAttention(LlamaAttention):     def __init__(self, config: M...

[View in documentation](modular_mistral.py_docs.md)

### `MistralConfig`

Occurrences: 3

Context: ...ion_forward, ) from .configuration_mistral import MistralConfig   logger = logging.get_logger(__name__)   class M...

[View in documentation](modular_mistral.py_docs.md)

### `MistralDecoderLayer`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class MistralDecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_mistral.py_docs.md)

### `MistralForCausalLM`

Occurrences: 2

Context: ..._values if use_cache else None,         )   class MistralForCausalLM(LlamaForCausalLM):     pass   class MistralForTok...

[View in documentation](modular_mistral.py_docs.md)

### `MistralForQuestionAnswering`

Occurrences: 2

Context: ...LlamaForSequenceClassification):     pass   class MistralForQuestionAnswering(GenericForQuestionAnswering, MistralPreTrainedMod...

[View in documentation](modular_mistral.py_docs.md)

### `MistralForSequenceClassification`

Occurrences: 2

Context: ...on(LlamaForTokenClassification):     pass   class MistralForSequenceClassification(LlamaForSequenceClassification):     pass   class...

[View in documentation](modular_mistral.py_docs.md)

### `MistralForTokenClassification`

Occurrences: 2

Context: ...alForCausalLM(LlamaForCausalLM):     pass   class MistralForTokenClassification(LlamaForTokenClassification):     pass   class Mi...

[View in documentation](modular_mistral.py_docs.md)

### `MistralMLP`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class MistralMLP(LlamaMLP):     def __init__(self, config):       ...

[View in documentation](modular_mistral.py_docs.md)

### `MistralModel`

Occurrences: 2

Context: ...    "attentions": MistralAttention,     }   class MistralModel(LlamaModel):     @check_model_inputs()     @auto_...

[View in documentation](modular_mistral.py_docs.md)

### `MistralPreTrainedModel`

Occurrences: 3

Context: ...dx)         self.mlp = MistralMLP(config)   class MistralPreTrainedModel(LlamaPreTrainedModel):     _can_record_outputs = ...

[View in documentation](modular_mistral.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...ollections.abc import Callable from typing import Optional  import torch from torch import nn  from transfor...

[View in documentation](modular_mistral.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ..llama.modeling_ll...

[View in documentation](modular_mistral.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_mistral.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_mistral.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...r(__name__)   class MistralMLP(LlamaMLP):     def __init__(self, config):         super().__init__(config)  ...

[View in documentation](modular_mistral.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...LP,     LlamaModel,     LlamaPreTrainedModel,     apply_rotary_pos_emb,     eager_attention_forward, ) from .configurati...

[View in documentation](modular_mistral.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             sl...

[View in documentation](modular_mistral.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_mistral.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_mistral.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_mistral.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_mistral.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ..llama.modeling_llama import (    ...

[View in documentation](modular_mistral.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_mistral.py_docs.md)

### `cache_position`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_mistral.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ....utils.generic import check_model_inputs  from ...cache_utils import Cache, DynamicCache from ...masking_utils ...

[View in documentation](modular_mistral.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...ne else create_sliding_window_causal_mask         causal_mask = mask_function(             config=self.config, ...

[View in documentation](modular_mistral.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...import nn  from transformers.utils.generic import check_model_inputs  from ...cache_utils import Cache, DynamicCache f...

[View in documentation](modular_mistral.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_mistral.py_docs.md)

### `configuration_mistral`

Occurrences: 1

Context: ...ary_pos_emb,     eager_attention_forward, ) from .configuration_mistral import MistralConfig   logger = logging.get_logge...

[View in documentation](modular_mistral.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ... Cache, DynamicCache from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_mistral.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_mistral.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_mistral.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_mistral.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...amaPreTrainedModel,     apply_rotary_pos_emb,     eager_attention_forward, ) from .configuration_mistral import MistralConf...

[View in documentation](modular_mistral.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          if use_cache and past_key_val...

[View in documentation](modular_mistral.py_docs.md)

### `forward`

Occurrences: 2

Context: ...ead_dim, config.hidden_size, bias=False)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_mistral.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...g):         super().__init__(config)         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_mistral.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n_mistral import MistralConfig   logger = logging.get_logger(__name__)   class MistralMLP(LlamaMLP):     def _...

[View in documentation](modular_mistral.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_mistral.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ... super().__init__(config, layer_idx)         self.head_dim = getattr(config, "head_dim", None) or config.hid...

[View in documentation](modular_mistral.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_mistral.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ..._(config)         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=False)         self...

[View in documentation](modular_mistral.py_docs.md)

### `hidden_states`

Occurrences: 13

Context: ...as=False)      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_mistral.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...tion(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_mistral.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_mistral.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_mistral.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_mistral.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=False)         self.up_proj = nn.Linear(sel...

[View in documentation](modular_mistral.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...n_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_mistral.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_mistral.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_mistral.py_docs.md)

### `layer_idx`

Occurrences: 7

Context: ...n):     def __init__(self, config: MistralConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_mistral.py_docs.md)

### `mask_function`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          mask_function = create_causal_mask if self.config.sliding_windo...

[View in documentation](modular_mistral.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_mistral.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modular_mistral.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import (     GenericForQuestionAnswering, ) from ...

[View in documentation](modular_mistral.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...rmersKwargs, auto_docstring, logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLaye...

[View in documentation](modular_mistral.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...port (     GenericForQuestionAnswering, ) from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_u...

[View in documentation](modular_mistral.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_mistral.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         self.q_proj = nn.Linear(config.hidden_siz...

[View in documentation](modular_mistral.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...   for decoder_layer in self.layers[: self.config.num_hidden_layers]:             hidden_states = decoder_layer(     ...

[View in documentation](modular_mistral.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...elf.k_proj = nn.Linear(config.hidden_size, config.num_key_value_heads * self.head_dim, bias=False)         self.v_proj ...

[View in documentation](modular_mistral.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...e_heads * self.head_dim, bias=False)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modular_mistral.py_docs.md)

### `past_key_values`

Occurrences: 14

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_mistral.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_mistral.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_mistral.py_docs.md)

### `position_ids`

Occurrences: 9

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_mistral.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_mistral.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...n_size // config.num_attention_heads         self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modular_mistral.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_mistral.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids=position_ids)        ...

[View in documentation](modular_mistral.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ... super().__init__(config, layer_idx)         self.self_attn = MistralAttention(config=config, layer_idx=layer...

[View in documentation](modular_mistral.py_docs.md)

### `sliding_window`

Occurrences: 3

Context: ...ut,             scaling=self.scaling,             sliding_window=getattr(self.config, "sliding_window", None),  # ...

[View in documentation](modular_mistral.py_docs.md)

### `torch`

Occurrences: 15

Context: ...port Callable from typing import Optional  import torch from torch import nn  from transformers.utils.gen...

[View in documentation](modular_mistral.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...Optional  import torch from torch import nn  from transformers.utils.generic import check_model_inputs  from ...cache_utils im...

[View in documentation](modular_mistral.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from collections.abc import Callable from typing import Optional  import torch from torch import n...

[View in documentation](modular_mistral.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_mistral.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_mistral.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...e_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_mistral.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_mistral.py_docs.md)

