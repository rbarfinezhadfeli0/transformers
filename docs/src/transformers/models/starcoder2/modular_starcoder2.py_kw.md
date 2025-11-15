# Keywords: modular_starcoder2.py

**File**: `src/transformers/models/starcoder2/modular_starcoder2.py`
**Keywords extracted**: 111

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...rt check_model_inputs  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_starcoder2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_starcoder2.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...shAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_starcoder2.py_docs.md)

### `BigCode`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 BigCode and the HuggingFace Inc. team. All rights reserve...

[View in documentation](modular_starcoder2.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils import create...

[View in documentation](modular_starcoder2.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...Starcoder2 model."""  from collections.abc import Callable from typing import Optional  import torch from to...

[View in documentation](modular_starcoder2.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_starcoder2.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_starcoder2.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...forward(self, hidden_states: Optional[tuple[torch.FloatTensor]]) -> torch.FloatTensor:         hidden_states = ...

[View in documentation](modular_starcoder2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 BigCode and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modular_starcoder2.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...der2MLP(config)         self.input_layernorm = nn.LayerNorm(config.hidden_size, eps=config.norm_epsilon)     ...

[View in documentation](modular_starcoder2.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_starcoder2.py_docs.md)

### `MistralAttention`

Occurrences: 2

Context: ...ging from ..mistral.modeling_mistral import (     MistralAttention,     MistralDecoderLayer,     MistralForCausalLM,...

[View in documentation](modular_starcoder2.py_docs.md)

### `MistralDecoderLayer`

Occurrences: 2

Context: ...deling_mistral import (     MistralAttention,     MistralDecoderLayer,     MistralForCausalLM,     MistralForSequenceCl...

[View in documentation](modular_starcoder2.py_docs.md)

### `MistralForSequenceClassification`

Occurrences: 2

Context: ... MistralDecoderLayer,     MistralForCausalLM,     MistralForSequenceClassification,     MistralForTokenClassification,     MistralMo...

[View in documentation](modular_starcoder2.py_docs.md)

### `MistralForTokenClassification`

Occurrences: 2

Context: ...usalLM,     MistralForSequenceClassification,     MistralForTokenClassification,     MistralModel,     apply_rotary_pos_emb,     ...

[View in documentation](modular_starcoder2.py_docs.md)

### `MistralModel`

Occurrences: 2

Context: ...ification,     MistralForTokenClassification,     MistralModel,     apply_rotary_pos_emb,     eager_attention_fo...

[View in documentation](modular_starcoder2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList(             [Starcoder2DecoderLayer(config, laye...

[View in documentation](modular_starcoder2.py_docs.md)

### `Optional`

Occurrences: 15

Context: ...ollections.abc import Callable from typing import Optional  import torch from torch import nn  from transfor...

[View in documentation](modular_starcoder2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Starcoder2 model."""  from collections.abc import...

[View in documentation](modular_starcoder2.py_docs.md)

### `Starcoder2Attention`

Occurrences: 2

Context: ...lf.training)         return hidden_states   class Starcoder2Attention(MistralAttention):     def __init__(self, config:...

[View in documentation](modular_starcoder2.py_docs.md)

### `Starcoder2Config`

Occurrences: 5

Context: ..._forward, ) from .configuration_starcoder2 import Starcoder2Config   logger = logging.get_logger(__name__)   class S...

[View in documentation](modular_starcoder2.py_docs.md)

### `Starcoder2DecoderLayer`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Starcoder2DecoderLayer(MistralDecoderLayer):     def __init__(self, conf...

[View in documentation](modular_starcoder2.py_docs.md)

### `Starcoder2ForCausalLM`

Occurrences: 2

Context: ..._values if use_cache else None,         )   class Starcoder2ForCausalLM(MistralForCausalLM):     pass   class Starcoder2F...

[View in documentation](modular_starcoder2.py_docs.md)

### `Starcoder2ForSequenceClassification`

Occurrences: 2

Context: ...ForCausalLM(MistralForCausalLM):     pass   class Starcoder2ForSequenceClassification(MistralForSequenceClassification):     pass   cla...

[View in documentation](modular_starcoder2.py_docs.md)

### `Starcoder2ForTokenClassification`

Occurrences: 2

Context: ...stralForSequenceClassification):     pass   class Starcoder2ForTokenClassification(MistralForTokenClassification):     pass   __all_...

[View in documentation](modular_starcoder2.py_docs.md)

### `Starcoder2MLP`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class Starcoder2MLP(nn.Module):     def __init__(self, config: Starco...

[View in documentation](modular_starcoder2.py_docs.md)

### `Starcoder2Model`

Occurrences: 2

Context: ...fig.hidden_size, eps=config.norm_epsilon)   class Starcoder2Model(MistralModel):     def __init__(self, config: Sta...

[View in documentation](modular_starcoder2.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ..mistral.modeling_mistral import (...

[View in documentation](modular_starcoder2.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_starcoder2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_starcoder2.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...name__)   class Starcoder2MLP(nn.Module):     def __init__(self, config: Starcoder2Config):         super()....

[View in documentation](modular_starcoder2.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...tralForTokenClassification,     MistralModel,     apply_rotary_pos_emb,     eager_attention_forward, ) from .configurati...

[View in documentation](modular_starcoder2.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             sl...

[View in documentation](modular_starcoder2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_starcoder2.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_starcoder2.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_starcoder2.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_starcoder2.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...      embed_dim = config.hidden_size         self.c_fc = nn.Linear(embed_dim, config.intermediate_size, ...

[View in documentation](modular_starcoder2.py_docs.md)

### `c_proj`

Occurrences: 2

Context: ...rmediate_size, bias=config.use_bias)         self.c_proj = nn.Linear(config.intermediate_size, embed_dim, ...

[View in documentation](modular_starcoder2.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_starcoder2.py_docs.md)

### `cache_position`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_starcoder2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...inputs  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...masking_utils ...

[View in documentation](modular_starcoder2.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...ne else create_sliding_window_causal_mask         causal_mask = mask_function(             config=self.config, ...

[View in documentation](modular_starcoder2.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...import nn  from transformers.utils.generic import check_model_inputs  from ...activations import ACT2FN from ...cache_...

[View in documentation](modular_starcoder2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...he License. """PyTorch Starcoder2 model."""  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_starcoder2.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ... Cache, DynamicCache from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_starcoder2.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_starcoder2.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_starcoder2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...,     MistralModel,     apply_rotary_pos_emb,     eager_attention_forward, ) from .configuration_starcoder2 import Starcode...

[View in documentation](modular_starcoder2.py_docs.md)

### `embed_dim`

Occurrences: 3

Context: ...coder2Config):         super().__init__()         embed_dim = config.hidden_size         self.c_fc = nn.Linea...

[View in documentation](modular_starcoder2.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          if use_cache and past_key_val...

[View in documentation](modular_starcoder2.py_docs.md)

### `embedding_dropout`

Occurrences: 3

Context: ...idden_size, eps=config.norm_epsilon)         self.embedding_dropout = config.embedding_dropout      @check_model_inpu...

[View in documentation](modular_starcoder2.py_docs.md)

### `forward`

Occurrences: 3

Context: ...sidual_dropout = config.residual_dropout      def forward(self, hidden_states: Optional[tuple[torch.FloatTe...

[View in documentation](modular_starcoder2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...coder2 import Starcoder2Config   logger = logging.get_logger(__name__)   class Starcoder2MLP(nn.Module):     d...

[View in documentation](modular_starcoder2.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_starcoder2.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...ig.hidden_size, config.num_attention_heads * self.head_dim, bias=config.use_bias)         self.k_proj = nn.L...

[View in documentation](modular_starcoder2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config.use_bias)         self.act = ACT2FN[config.hidden_act]         self.residual_dropout = config.residual_...

[View in documentation](modular_starcoder2.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_starcoder2.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...    super().__init__()         embed_dim = config.hidden_size         self.c_fc = nn.Linear(embed_dim, config.i...

[View in documentation](modular_starcoder2.py_docs.md)

### `hidden_states`

Occurrences: 24

Context: ... = config.residual_dropout      def forward(self, hidden_states: Optional[tuple[torch.FloatTensor]]) -> torch.Flo...

[View in documentation](modular_starcoder2.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...tion(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_starcoder2.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...l_inputs()     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_starcoder2.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...    self.mlp = Starcoder2MLP(config)         self.input_layernorm = nn.LayerNorm(config.hidden_size, eps=config.nor...

[View in documentation](modular_starcoder2.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_starcoder2.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_starcoder2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...e         self.c_fc = nn.Linear(embed_dim, config.intermediate_size, bias=config.use_bias)         self.c_proj = nn.L...

[View in documentation](modular_starcoder2.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...self.head_dim, bias=config.use_bias)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_starcoder2.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_starcoder2.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_starcoder2.py_docs.md)

### `layer_idx`

Occurrences: 10

Context: ...     def __init__(self, config: Starcoder2Config, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_starcoder2.py_docs.md)

### `mask_function`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          mask_function = create_causal_mask if self.config.sliding_windo...

[View in documentation](modular_starcoder2.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_starcoder2.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modular_starcoder2.py_docs.md)

### `modeling_mistral`

Occurrences: 1

Context: ...import TransformersKwargs, logging from ..mistral.modeling_mistral import (     MistralAttention,     MistralDecoder...

[View in documentation](modular_starcoder2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_u...

[View in documentation](modular_starcoder2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_starcoder2.py_docs.md)

### `norm_epsilon`

Occurrences: 3

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.norm_epsilon)         self.post_attention_layernorm = nn.Layer...

[View in documentation](modular_starcoder2.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...elf.q_proj = nn.Linear(config.hidden_size, config.num_attention_heads * self.head_dim, bias=config.use_bias)         se...

[View in documentation](modular_starcoder2.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = nn.LayerNorm(conf...

[View in documentation](modular_starcoder2.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...elf.k_proj = nn.Linear(config.hidden_size, config.num_key_value_heads * self.head_dim, bias=config.use_bias)         se...

[View in documentation](modular_starcoder2.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...self.head_dim, bias=config.use_bias)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modular_starcoder2.py_docs.md)

### `past_key_values`

Occurrences: 14

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_starcoder2.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_starcoder2.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_starcoder2.py_docs.md)

### `position_ids`

Occurrences: 9

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_starcoder2.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...idden_size, eps=config.norm_epsilon)         self.post_attention_layernorm = nn.LayerNorm(config.hidden_size, eps=config.nor...

[View in documentation](modular_starcoder2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_starcoder2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...al_dropout = config.residual_dropout         self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modular_starcoder2.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_starcoder2.py_docs.md)

### `residual_dropout`

Occurrences: 6

Context: ...self.act = ACT2FN[config.hidden_act]         self.residual_dropout = config.residual_dropout      def forward(self, ...

[View in documentation](modular_starcoder2.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...iff with Llama         position_embeddings = self.rotary_emb(hidden_states, position_ids=position_ids)        ...

[View in documentation](modular_starcoder2.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ... super().__init__(config, layer_idx)         self.self_attn = Starcoder2Attention(config=config, layer_idx=la...

[View in documentation](modular_starcoder2.py_docs.md)

### `sliding_window`

Occurrences: 3

Context: ...ut,             scaling=self.scaling,             sliding_window=getattr(self.config, "sliding_window", None),  # ...

[View in documentation](modular_starcoder2.py_docs.md)

### `torch`

Occurrences: 18

Context: ...port Callable from typing import Optional  import torch from torch import nn  from transformers.utils.gen...

[View in documentation](modular_starcoder2.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...Optional  import torch from torch import nn  from transformers.utils.generic import check_model_inputs  from ...activations im...

[View in documentation](modular_starcoder2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional  import torch from torch import n...

[View in documentation](modular_starcoder2.py_docs.md)

### `use_bias`

Occurrences: 6

Context: ...(embed_dim, config.intermediate_size, bias=config.use_bias)         self.c_proj = nn.Linear(config.intermedi...

[View in documentation](modular_starcoder2.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_starcoder2.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...self.head_dim, bias=config.use_bias)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modular_starcoder2.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_starcoder2.py_docs.md)

