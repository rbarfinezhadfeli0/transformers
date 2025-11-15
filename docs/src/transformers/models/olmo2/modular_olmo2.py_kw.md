# Keywords: modular_olmo2.py

**File**: `src/transformers/models/olmo2/modular_olmo2.py`
**Keywords extracted**: 118

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...port RopeParameters from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_olmo2.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...rt TransformersKwargs  from ...cache_utils import Cache from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_olmo2.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...s under the License.  from collections.abc import Callable from typing import Optional  import torch import ...

[View in documentation](modular_olmo2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modular_olmo2.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...import logging from ..llama.modeling_llama import LlamaPreTrainedModel, LlamaRMSNorm, eager_attention_forward from ..olm...

[View in documentation](modular_olmo2.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modular_olmo2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...eps=config.rms_norm_eps)         self.layers = nn.ModuleList(             [Olmo2DecoderLayer(config, layer_idx...

[View in documentation](modular_olmo2.py_docs.md)

### `Olmo2Attention`

Occurrences: 2

Context: ...tion queries and keys. # - No qkv clipping. class Olmo2Attention(OlmoAttention):     def __init__(self, config: Ol...

[View in documentation](modular_olmo2.py_docs.md)

### `Olmo2Config`

Occurrences: 7

Context: ...)   logger = logging.get_logger(__name__)   class Olmo2Config(OlmoConfig):     r"""     This is the configurati...

[View in documentation](modular_olmo2.py_docs.md)

### `Olmo2DecoderLayer`

Occurrences: 2

Context: ...r attention/feedforward rather than before. class Olmo2DecoderLayer(OlmoDecoderLayer):     def __init__(self, config:...

[View in documentation](modular_olmo2.py_docs.md)

### `Olmo2ForCausalLM`

Occurrences: 2

Context: ... model inside to the correct `RobertaModel` class Olmo2ForCausalLM(OlmoForCausalLM):     pass   __all__ = [     "Olm...

[View in documentation](modular_olmo2.py_docs.md)

### `Olmo2Model`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`Olmo2Model`]. It is used to instantiate an OLMo2     model a...

[View in documentation](modular_olmo2.py_docs.md)

### `Olmo2PreTrainedModel`

Occurrences: 2

Context: ...idden_states         return hidden_states   class Olmo2PreTrainedModel(LlamaPreTrainedModel):     pass   # The OLMo2 mod...

[View in documentation](modular_olmo2.py_docs.md)

### `Olmo2RMSNorm`

Occurrences: 6

Context: ...back to the input dtype, rather than after. class Olmo2RMSNorm(LlamaRMSNorm):     def forward(self, hidden_state...

[View in documentation](modular_olmo2.py_docs.md)

### `Olmo2RotaryEmbedding`

Occurrences: 1

Context: ...f.weight * hidden_states).to(input_dtype)   class Olmo2RotaryEmbedding(OlmoRotaryEmbedding):     pass   def rotate_half(...

[View in documentation](modular_olmo2.py_docs.md)

### `OlmoAttention`

Occurrences: 2

Context: ...OlmoConfig from ..olmo.modeling_olmo import (     OlmoAttention,     OlmoDecoderLayer,     OlmoForCausalLM,     O...

[View in documentation](modular_olmo2.py_docs.md)

### `OlmoConfig`

Occurrences: 2

Context: ...ion_forward from ..olmo.configuration_olmo import OlmoConfig from ..olmo.modeling_olmo import (     OlmoAttent...

[View in documentation](modular_olmo2.py_docs.md)

### `OlmoDecoderLayer`

Occurrences: 2

Context: ...lmo.modeling_olmo import (     OlmoAttention,     OlmoDecoderLayer,     OlmoForCausalLM,     OlmoModel,     OlmoRota...

[View in documentation](modular_olmo2.py_docs.md)

### `OlmoModel`

Occurrences: 2

Context: ...n,     OlmoDecoderLayer,     OlmoForCausalLM,     OlmoModel,     OlmoRotaryEmbedding,     apply_rotary_pos_em...

[View in documentation](modular_olmo2.py_docs.md)

### `OlmoRotaryEmbedding`

Occurrences: 2

Context: ...derLayer,     OlmoForCausalLM,     OlmoModel,     OlmoRotaryEmbedding,     apply_rotary_pos_emb, )   logger = logging.g...

[View in documentation](modular_olmo2.py_docs.md)

### `Optional`

Occurrences: 31

Context: ...ollections.abc import Callable from typing import Optional  import torch import torch.nn as nn  from transfo...

[View in documentation](modular_olmo2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...24-hf).      Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. R...

[View in documentation](modular_olmo2.py_docs.md)

### `RobertaModel`

Occurrences: 1

Context: ...need to redefine the model inside to the correct `RobertaModel` class Olmo2ForCausalLM(OlmoForCausalLM):     pas...

[View in documentation](modular_olmo2.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...s import Cache from ...modeling_rope_utils import RopeParameters from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_olmo2.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ....nn as nn  from transformers.utils.generic import TransformersKwargs  from ...cache_utils import Cache from ...modelin...

[View in documentation](modular_olmo2.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import logging from ..llama.modelin...

[View in documentation](modular_olmo2.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_olmo2.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...alLM,     OlmoModel,     OlmoRotaryEmbedding,     apply_rotary_pos_emb, )   logger = logging.get_logger(__name__)   clas...

[View in documentation](modular_olmo2.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](modular_olmo2.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_olmo2.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_olmo2.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_olmo2.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_olmo2.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_olmo2.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_olmo2.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...fig     ```     """      model_type = "olmo2"     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_olmo2.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 1):             Padding token id.         bos_token_id (`int`, *optional*):             Beginning of str...

[View in documentation](modular_olmo2.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_olmo2.py_docs.md)

### `cache_position`

Occurrences: 7

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_olmo2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ....utils.generic import TransformersKwargs  from ...cache_utils import Cache from ...modeling_rope_utils import R...

[View in documentation](modular_olmo2.py_docs.md)

### `clip_qkv`

Occurrences: 1

Context: ...self.rms_norm_eps = rms_norm_eps         del self.clip_qkv   # OLMo2 RMS norm is identical to Llama RMS norm...

[View in documentation](modular_olmo2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_olmo2.py_docs.md)

### `colwise_rep`

Occurrences: 3

Context: ...tp_plan = {         "layers.*.self_attn.q_proj": "colwise_rep",  # we need to replicate here due to the added n...

[View in documentation](modular_olmo2.py_docs.md)

### `configuration_olmo`

Occurrences: 1

Context: ...LlamaRMSNorm, eager_attention_forward from ..olmo.configuration_olmo import OlmoConfig from ..olmo.modeling_olmo impor...

[View in documentation](modular_olmo2.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](modular_olmo2.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ..._llama import LlamaPreTrainedModel, LlamaRMSNorm, eager_attention_forward from ..olmo.configuration_olmo import OlmoConfig ...

[View in documentation](modular_olmo2.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_olmo2.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 50279):          ...

[View in documentation](modular_olmo2.py_docs.md)

### `forward`

Occurrences: 3

Context: ... after. class Olmo2RMSNorm(LlamaRMSNorm):     def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modular_olmo2.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...o the added norm on q and k         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](modular_olmo2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g,     apply_rotary_pos_emb, )   logger = logging.get_logger(__name__)   class Olmo2Config(OlmoConfig):     r"...

[View in documentation](modular_olmo2.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ... = Olmo2RMSNorm(config.num_attention_heads * self.head_dim, config.rms_norm_eps)         self.k_norm = Olmo2...

[View in documentation](modular_olmo2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_olmo2.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_olmo2.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...s_ids` passed when calling [`Olmo2Model`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_olmo2.py_docs.md)

### `hidden_states`

Occurrences: 34

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_olmo2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_olmo2.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...m):     def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modular_olmo2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_olmo2.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...fig=config, layer_idx=layer_idx)         del self.input_layernorm      def forward(         self,         hidden_st...

[View in documentation](modular_olmo2.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_olmo2.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_olmo2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Olmo2Model`]         hidde...

[View in documentation](modular_olmo2.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 11008):          ...

[View in documentation](modular_olmo2.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](modular_olmo2.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ... self.head_dim, config.rms_norm_eps)         self.k_norm = Olmo2RMSNorm(config.num_key_value_heads * self....

[View in documentation](modular_olmo2.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...added norm on q and k         "layers.*.self_attn.k_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](modular_olmo2.py_docs.md)

### `key_states`

Occurrences: 8

Context: ...= self.q_norm(self.q_proj(hidden_states))         key_states = self.k_norm(self.k_proj(hidden_states))        ...

[View in documentation](modular_olmo2.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_olmo2.py_docs.md)

### `layer_idx`

Occurrences: 11

Context: ...ion):     def __init__(self, config: Olmo2Config, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_olmo2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import logging from ..llama.modeling_llama import LlamaPreTraine...

[View in documentation](modular_olmo2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_olmo2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "olmo2"     base_model_tp_plan = {         "lay...

[View in documentation](modular_olmo2.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ... Unpack from ...utils import logging from ..llama.modeling_llama import LlamaPreTrainedModel, LlamaRMSNorm, eager_...

[View in documentation](modular_olmo2.py_docs.md)

### `modeling_olmo`

Occurrences: 1

Context: ....configuration_olmo import OlmoConfig from ..olmo.modeling_olmo import (     OlmoAttention,     OlmoDecoderLayer,...

[View in documentation](modular_olmo2.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...sKwargs  from ...cache_utils import Cache from ...modeling_rope_utils import RopeParameters from ...modeling_utils impo...

[View in documentation](modular_olmo2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...modeling_rope_utils import RopeParameters from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_olmo2.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_olmo2.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_olmo2.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](modular_olmo2.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...added norm on q and k         "layers.*.self_attn.o_proj": "rowwise_rep",  # we need to replicate here due...

[View in documentation](modular_olmo2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 1):             P...

[View in documentation](modular_olmo2.py_docs.md)

### `past_key_values`

Occurrences: 6

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_olmo2.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_olmo2.py_docs.md)

### `position_ids`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_olmo2.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ..._init__(config, layer_idx=layer_idx)         self.post_attention_layernorm = Olmo2RMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_olmo2.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_feedforward_layernorm = Olmo2RMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_olmo2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import logging from ....

[View in documentation](modular_olmo2.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ..._init__(config, layer_idx=layer_idx)         self.q_norm = Olmo2RMSNorm(config.num_attention_heads * self....

[View in documentation](modular_olmo2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](modular_olmo2.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_norm(self.q_proj(hidden_states))        ...

[View in documentation](modular_olmo2.py_docs.md)

### `rms_norm_eps`

Occurrences: 9

Context: ...ut ratio for the attention probabilities.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_olmo2.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_olmo2.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_olmo2.py_docs.md)

### `rotate_half`

Occurrences: 1

Context: ...aryEmbedding(OlmoRotaryEmbedding):     pass   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modular_olmo2.py_docs.md)

### `rowwise_rep`

Occurrences: 1

Context: ... on q and k         "layers.*.self_attn.o_proj": "rowwise_rep",  # we need to replicate here due to the added n...

[View in documentation](modular_olmo2.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ...mo2"     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise_rep",  # we need to replicate h...

[View in documentation](modular_olmo2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...279):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_olmo2.py_docs.md)

### `torch`

Occurrences: 20

Context: ...port Callable from typing import Optional  import torch import torch.nn as nn  from transformers.utils.ge...

[View in documentation](modular_olmo2.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn as nn  from transformers.utils.generic import Tra...

[View in documentation](modular_olmo2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ptional  import torch import torch.nn as nn  from transformers.utils.generic import TransformersKwargs  from ......

[View in documentation](modular_olmo2.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...ptional  import torch import torch.nn as nn  from transformers.utils.generic import TransformersKwargs  from ...cache_utils im...

[View in documentation](modular_olmo2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         use...

[View in documentation](modular_olmo2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional  import torch import torch.nn as ...

[View in documentation](modular_olmo2.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](modular_olmo2.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...zer for initializing all weight matrices.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_olmo2.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...added norm on q and k         "layers.*.self_attn.v_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](modular_olmo2.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...= self.k_norm(self.k_proj(hidden_states))         value_states = self.v_proj(hidden_states)          query_state...

[View in documentation](modular_olmo2.py_docs.md)

### `variance_epsilon`

Occurrences: 1

Context: ...tes = hidden_states * torch.rsqrt(variance + self.variance_epsilon)         return (self.weight * hidden_states).to(...

[View in documentation](modular_olmo2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50304):          ...

[View in documentation](modular_olmo2.py_docs.md)

