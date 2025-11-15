# Keywords: modular_smollm3.py

**File**: `src/transformers/models/smollm3/modular_smollm3.py`
**Keywords extracted**: 120

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_smollm3.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ptional  import torch  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_smollm3.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...s under the License.  from collections.abc import Callable from typing import Optional  import torch  from ....

[View in documentation](modular_smollm3.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ion from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_smollm3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_smollm3.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ... logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,    ...

[View in documentation](modular_smollm3.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...a.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForQuestionAnswer...

[View in documentation](modular_smollm3.py_docs.md)

### `LlamaForQuestionAnswering`

Occurrences: 2

Context: ...     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaFor...

[View in documentation](modular_smollm3.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...maForCausalLM,     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaPreTra...

[View in documentation](modular_smollm3.py_docs.md)

### `LlamaForTokenClassification`

Occurrences: 2

Context: ...nswering,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaPreTrainedModel,     apply_rotary_pos_e...

[View in documentation](modular_smollm3.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...ssification,     LlamaForTokenClassification,     LlamaPreTrainedModel,     apply_rotary_pos_emb,     eager_attention_fo...

[View in documentation](modular_smollm3.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_smollm3.py_docs.md)

### `Optional`

Occurrences: 28

Context: ...ollections.abc import Callable from typing import Optional  import torch  from ...cache_utils import Cache f...

[View in documentation](modular_smollm3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_flash_att...

[View in documentation](modular_smollm3.py_docs.md)

### `Qwen2Model`

Occurrences: 2

Context: ...ion_forward, ) from ..qwen2.modeling_qwen2 import Qwen2Model, Qwen2RotaryEmbedding   logger = logging.get_logg...

[View in documentation](modular_smollm3.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ttentionKwargs from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_smollm3.py_docs.md)

### `SmolLM3Attention`

Occurrences: 1

Context: ...Embedding(Qwen2RotaryEmbedding):     pass   class SmolLM3Attention(LlamaAttention):     def __init__(self, config: S...

[View in documentation](modular_smollm3.py_docs.md)

### `SmolLM3Config`

Occurrences: 6

Context: ...g   logger = logging.get_logger(__name__)   class SmolLM3Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_smollm3.py_docs.md)

### `SmolLM3DecoderLayer`

Occurrences: 1

Context: ...         return attn_output, attn_weights   class SmolLM3DecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_smollm3.py_docs.md)

### `SmolLM3ForCausalLM`

Occurrences: 2

Context: ... class SmolLM3Model(Qwen2Model):     pass   class SmolLM3ForCausalLM(LlamaForCausalLM):     pass   class SmolLM3ForSeq...

[View in documentation](modular_smollm3.py_docs.md)

### `SmolLM3ForQuestionAnswering`

Occurrences: 2

Context: ...on(LlamaForTokenClassification):     pass   class SmolLM3ForQuestionAnswering(LlamaForQuestionAnswering):     pass   __all__ = ...

[View in documentation](modular_smollm3.py_docs.md)

### `SmolLM3ForSequenceClassification`

Occurrences: 2

Context: ...M3ForCausalLM(LlamaForCausalLM):     pass   class SmolLM3ForSequenceClassification(LlamaForSequenceClassification):     pass   class...

[View in documentation](modular_smollm3.py_docs.md)

### `SmolLM3ForTokenClassification`

Occurrences: 2

Context: ...LlamaForSequenceClassification):     pass   class SmolLM3ForTokenClassification(LlamaForTokenClassification):     pass   class Sm...

[View in documentation](modular_smollm3.py_docs.md)

### `SmolLM3Model`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`SmolLM3Model`]. It is used to instantiate a     SmolLM3 model ...

[View in documentation](modular_smollm3.py_docs.md)

### `SmolLM3PreTrainedModel`

Occurrences: 2

Context: ...tion_type = config.layer_types[layer_idx]   class SmolLM3PreTrainedModel(LlamaPreTrainedModel):     pass   class SmolLM3Mo...

[View in documentation](modular_smollm3.py_docs.md)

### `SmolLM3RotaryEmbedding`

Occurrences: 1

Context: ...eta)         rope_config_validation(self)   class SmolLM3RotaryEmbedding(Qwen2RotaryEmbedding):     pass   class SmolLM3At...

[View in documentation](modular_smollm3.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import logging from ..llama.modelin...

[View in documentation](modular_smollm3.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_smollm3.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...okenClassification,     LlamaPreTrainedModel,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..qwen2.mode...

[View in documentation](modular_smollm3.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...ased on sliding window and NoPE settings.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_smollm3.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_smollm3.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_smollm3.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_smollm3.py_docs.md)

### `attention_type`

Occurrences: 1

Context: ... super().__init__(config, layer_idx)         self.attention_type = config.layer_types[layer_idx]   class SmolLM3Pr...

[View in documentation](modular_smollm3.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_smollm3.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_smollm3.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_smollm3.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_smollm3.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...             The id of the padding token.         bos_token_id (`int`, *optional*, defaults to 128000):         ...

[View in documentation](modular_smollm3.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...      if past_key_values is not None:             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modular_smollm3.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_smollm3.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...rom typing import Optional  import torch  from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modular_smollm3.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_smollm3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...t torch  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](modular_smollm3.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](modular_smollm3.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...amaPreTrainedModel,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..qwen2.modeling_qwen2 import Qwen2Model,...

[View in documentation](modular_smollm3.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_smollm3.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...he id of the beginning of sentence token.         eos_token_id (`int`, *optional*, defaults to 128001):         ...

[View in documentation](modular_smollm3.py_docs.md)

### `forward`

Occurrences: 1

Context: ...tention"             else None         )      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_smollm3.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...    else:                     layer_types.append("full_attention")          self.layer_types = layer_types        ...

[View in documentation](modular_smollm3.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](modular_smollm3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...en2Model, Qwen2RotaryEmbedding   logger = logging.get_logger(__name__)   class SmolLM3Config(PreTrainedConfig)...

[View in documentation](modular_smollm3.py_docs.md)

### `has_rope`

Occurrences: 2

Context: ..._idx in range(num_hidden_layers):                 has_rope = self.no_rope_layers[layer_idx]                 ...

[View in documentation](modular_smollm3.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...1]         hidden_shape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_state...

[View in documentation](modular_smollm3.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...t is not specified, will default to `16`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_smollm3.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_smollm3.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ids` passed when calling [`SmolLM3Model`]         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_smollm3.py_docs.md)

### `hidden_states`

Occurrences: 9

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_smollm3.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_smollm3.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_smollm3.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_smollm3.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_smollm3.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`SmolLM3Model`]         hid...

[View in documentation](modular_smollm3.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 11008):          ...

[View in documentation](modular_smollm3.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](modular_smollm3.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](modular_smollm3.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_smollm3.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 4):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_smollm3.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...config     ```"""      model_type = "smollm3"     keys_to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {...

[View in documentation](modular_smollm3.py_docs.md)

### `layer_idx`

Occurrences: 12

Context: ...     self.no_rope_layers = [                 int((layer_idx + 1) % no_rope_layer_interval != 0) for layer_idx...

[View in documentation](modular_smollm3.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_smollm3.py_docs.md)

### `layer_types`

Occurrences: 12

Context: ...         `no_rope_layer_interval` layers.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](modular_smollm3.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import logging from ..llama.modeling_llama import (     LlamaAtt...

[View in documentation](modular_smollm3.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 32768):          ...

[View in documentation](modular_smollm3.py_docs.md)

### `mlp_bias`

Occurrences: 3

Context: ...attention_dropout: Optional[float] = 0.0,         mlp_bias: Optional[bool] = False,         **kwargs,     ):...

[View in documentation](modular_smollm3.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "smollm3"     keys_to_ignore_at_inference = ["p...

[View in documentation](modular_smollm3.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_rope...

[View in documentation](modular_smollm3.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ... Unpack from ...utils import logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLaye...

[View in documentation](modular_smollm3.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_smollm3.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_smollm3.py_docs.md)

### `no_rope_layer_interval`

Occurrences: 6

Context: ...e a `0` indicates that it's a NoPE layer.         no_rope_layer_interval (`int`, *optional*, defaults to 4):             I...

[View in documentation](modular_smollm3.py_docs.md)

### `no_rope_layers`

Occurrences: 9

Context: ...If not specified, will default to `None`.         no_rope_layers (`List[int]`, *optional*):             List with ...

[View in documentation](modular_smollm3.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_smollm3.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 36):             ...

[View in documentation](modular_smollm3.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_smollm3.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](modular_smollm3.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 128004):         ...

[View in documentation](modular_smollm3.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...e = "smollm3"     keys_to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {         "layers.*.s...

[View in documentation](modular_smollm3.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_smollm3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import logging from ....

[View in documentation](modular_smollm3.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](modular_smollm3.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_smollm3.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_smollm3.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_smollm3.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...     The id of the end of sentence token.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_smollm3.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_smollm3.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...s"]      base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](modular_smollm3.py_docs.md)

### `sliding_attention`

Occurrences: 2

Context: ...has_rope:                     layer_types.append("sliding_attention")                 else:                     layer...

[View in documentation](modular_smollm3.py_docs.md)

### `sliding_window`

Occurrences: 9

Context: ... Whether to use sliding window attention.         sliding_window (`int`, *optional*):             Sliding window a...

[View in documentation](modular_smollm3.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_smollm3.py_docs.md)

### `torch`

Occurrences: 8

Context: ...port Callable from typing import Optional  import torch  from ...cache_utils import Cache from ...configu...

[View in documentation](modular_smollm3.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ention probabilities.      ```python     >>> from transformers import SmolLM3Model, SmolLM3Config      >>> # Ini...

[View in documentation](modular_smollm3.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_smollm3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional  import torch  from ...cache_util...

[View in documentation](modular_smollm3.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](modular_smollm3.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_smollm3.py_docs.md)

### `use_rope`

Occurrences: 2

Context: ...super().__init__(config, layer_idx)          self.use_rope = config.no_rope_layers[layer_idx]         self.s...

[View in documentation](modular_smollm3.py_docs.md)

### `use_sliding_window`

Occurrences: 6

Context: ...   with longer `max_position_embeddings`.         use_sliding_window (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_smollm3.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_smollm3.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_smollm3.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 128256):         ...

[View in documentation](modular_smollm3.py_docs.md)

