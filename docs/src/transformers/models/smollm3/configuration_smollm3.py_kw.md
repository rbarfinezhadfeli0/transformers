# Keywords: configuration_smollm3.py

**File**: `src/transformers/models/smollm3/configuration_smollm3.py`
**Keywords extracted**: 66

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_smollm3.py_docs.md)

### `Optional`

Occurrences: 24

Context: ...imitations under the License.  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_smollm3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_smollm3.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_smollm3.py_docs.md)

### `SmolLM3Config`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class SmolLM3Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_smollm3.py_docs.md)

### `SmolLM3Model`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`SmolLM3Model`]. It is used to instantiate a     SmolLM3 model ...

[View in documentation](configuration_smollm3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_smollm3.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...ased on sliding window and NoPE settings.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_smollm3.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_smollm3.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_smollm3.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_smollm3.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_smollm3.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...             The id of the padding token.         bos_token_id (`int`, *optional*, defaults to 128000):         ...

[View in documentation](configuration_smollm3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License.  from typing import Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_smollm3.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_smollm3.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_smollm3.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...he id of the beginning of sentence token.         eos_token_id (`int`, *optional*, defaults to 128001):         ...

[View in documentation](configuration_smollm3.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...    else:                     layer_types.append("full_attention")          self.layer_types = layer_types        ...

[View in documentation](configuration_smollm3.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](configuration_smollm3.py_docs.md)

### `has_rope`

Occurrences: 2

Context: ..._idx in range(num_hidden_layers):                 has_rope = self.no_rope_layers[layer_idx]                 ...

[View in documentation](configuration_smollm3.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...t is not specified, will default to `16`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_smollm3.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ids` passed when calling [`SmolLM3Model`]         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_smollm3.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_smollm3.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_smollm3.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_smollm3.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_smollm3.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`SmolLM3Model`]         hid...

[View in documentation](configuration_smollm3.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 11008):          ...

[View in documentation](configuration_smollm3.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](configuration_smollm3.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_smollm3.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 4):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_smollm3.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...config     ```"""      model_type = "smollm3"     keys_to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {...

[View in documentation](configuration_smollm3.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...     self.no_rope_layers = [                 int((layer_idx + 1) % no_rope_layer_interval != 0) for layer_idx...

[View in documentation](configuration_smollm3.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_smollm3.py_docs.md)

### `layer_types`

Occurrences: 10

Context: ...         `no_rope_layer_interval` layers.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](configuration_smollm3.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 32768):          ...

[View in documentation](configuration_smollm3.py_docs.md)

### `mlp_bias`

Occurrences: 3

Context: ...attention_dropout: Optional[float] = 0.0,         mlp_bias: Optional[bool] = False,         **kwargs,     ):...

[View in documentation](configuration_smollm3.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "smollm3"     keys_to_ignore_at_inference = ["p...

[View in documentation](configuration_smollm3.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_smollm3.py_docs.md)

### `no_rope_layer_interval`

Occurrences: 6

Context: ...e a `0` indicates that it's a NoPE layer.         no_rope_layer_interval (`int`, *optional*, defaults to 4):             I...

[View in documentation](configuration_smollm3.py_docs.md)

### `no_rope_layers`

Occurrences: 8

Context: ...If not specified, will default to `None`.         no_rope_layers (`List[int]`, *optional*):             List with ...

[View in documentation](configuration_smollm3.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_smollm3.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 36):             ...

[View in documentation](configuration_smollm3.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_smollm3.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_smollm3.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 128004):         ...

[View in documentation](configuration_smollm3.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...e = "smollm3"     keys_to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {         "layers.*.s...

[View in documentation](configuration_smollm3.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_smollm3.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_smollm3.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class SmolLM3Config(Pr...

[View in documentation](configuration_smollm3.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...     The id of the end of sentence token.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_smollm3.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_smollm3.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...s"]      base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_smollm3.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...has_rope:                     layer_types.append("sliding_attention")                 else:                     layer...

[View in documentation](configuration_smollm3.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ... Whether to use sliding window attention.         sliding_window (`int`, *optional*):             Sliding window a...

[View in documentation](configuration_smollm3.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class SmolLM3Config(PreTrainedConfig):     r"""...

[View in documentation](configuration_smollm3.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/smollm3/modular_smollm3.py. #             ...

[View in documentation](configuration_smollm3.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_smollm3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_smollm3.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](configuration_smollm3.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_smollm3.py_docs.md)

### `use_sliding_window`

Occurrences: 5

Context: ...   with longer `max_position_embeddings`.         use_sliding_window (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_smollm3.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_smollm3.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 128256):         ...

[View in documentation](configuration_smollm3.py_docs.md)

