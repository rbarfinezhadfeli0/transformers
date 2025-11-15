# Keywords: configuration_exaone4.py

**File**: `src/transformers/models/exaone4/configuration_exaone4.py`
**Keywords extracted**: 65

---

## Keyword Index

### `Exaone4Config`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class Exaone4Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_exaone4.py_docs.md)

### `Exaone4Model`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`Exaone4Model`]. It is used to     instantiate a EXAONE 4.0 mod...

[View in documentation](configuration_exaone4.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ing=utf-8 # Copyright 2025 The LG AI Research and HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_exaone4.py_docs.md)

### `LlamaModel`

Occurrences: 1

Context: ...   # Default tensor parallel plan for base model `LlamaModel`     base_model_tp_plan = {         "layers.*.sel...

[View in documentation](configuration_exaone4.py_docs.md)

### `Optional`

Occurrences: 20

Context: ...limitations under the License. from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_exaone4.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_exaone4.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_exaone4.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_exaone4.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_exaone4.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_exaone4.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_exaone4.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...sor parallel plan for base model `LlamaModel`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_exaone4.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...  relevant if ``config.is_decoder=True``.         bos_token_id (`int`, *optional*, defaults to 0):             B...

[View in documentation](configuration_exaone4.py_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...ing_window" in self.layer_types:             self.cache_implementation = "hybrid"         layer_type_validation(self.lay...

[View in documentation](configuration_exaone4.py_docs.md)

### `configuration`

Occurrences: 11

Context: ...onfig(PreTrainedConfig):     r"""     This is the configuration class to store the configuration of a [`Exaone4Mo...

[View in documentation](configuration_exaone4.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...the License. from typing import Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_exaone4.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_exaone4.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_exaone4.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_exaone4.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...i < self.num_hidden_layers)                 else "full_attention"                 for i in range(self.num_hidden_l...

[View in documentation](configuration_exaone4.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](configuration_exaone4.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_exaone4.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...ds` passed when calling [`Exaone4Model`].         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_exaone4.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_exaone4.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ust in case (e.g., 32768 for EXAONE 3.5).         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_exaone4.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_exaone4.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_exaone4.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Exaone4Model`].         hi...

[View in documentation](configuration_exaone4.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to `hidden_size * 4`...

[View in documentation](configuration_exaone4.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ll models). Only             relevant if ``config.is_decoder=True``.         bos_token_id (`int`, *optional*, ...

[View in documentation](configuration_exaone4.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_exaone4.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_exaone4.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...config     ```"""      model_type = "exaone4"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](configuration_exaone4.py_docs.md)

### `layer`

Occurrences: 5

Context: ...     Number of attention heads for each attention layer in the Transformer decoder.         num_key_value...

[View in documentation](configuration_exaone4.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_exaone4.py_docs.md)

### `layer_types`

Occurrences: 8

Context: ... attention,                 ...(repeated)         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](configuration_exaone4.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_exaone4.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "exaone4"     keys_to_ignore_at_inference = ["p...

[View in documentation](configuration_exaone4.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_exaone4.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_exaone4.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...imensionality of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_exaone4.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_exaone4.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_exaone4.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...e = "exaone4"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](configuration_exaone4.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_exaone4.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_exaone4.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class Exaone4Config(Pr...

[View in documentation](configuration_exaone4.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_exaone4.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...rn = sliding_window_pattern         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_exaone4.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_exaone4.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...del`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_exaone4.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...            self.layer_types = [                 "sliding_attention"                 if ((i + 1) % (sliding_window_pa...

[View in documentation](configuration_exaone4.py_docs.md)

### `sliding_window`

Occurrences: 9

Context: ...ut ratio for the attention probabilities.         sliding_window (`int`, *optional*):             The size of the ...

[View in documentation](configuration_exaone4.py_docs.md)

### `sliding_window_pattern`

Occurrences: 8

Context: ... window for the sliding window attention.         sliding_window_pattern (`str`, *optional*):             The pattern to u...

[View in documentation](configuration_exaone4.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class Exaone4Config(PreTrainedConfig):     r"""...

[View in documentation](configuration_exaone4.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...o 2):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_exaone4.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/exaone4/modular_exaone4.py. #             ...

[View in documentation](configuration_exaone4.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_exaone4.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_exaone4.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](configuration_exaone4.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...n used by the layer normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_exaone4.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_exaone4.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 102400):         ...

[View in documentation](configuration_exaone4.py_docs.md)

