# Keywords: configuration_minimax.py

**File**: `src/transformers/models/minimax/configuration_minimax.py`
**Keywords extracted**: 76

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨 # coding=utf-8 # Copyright 2025 MiniMaxAI and HuggingFace Inc. teams. All rights reserved. # # # Licensed u...

[View in documentation](configuration_minimax.py_docs.md)

### `MiniMax`

Occurrences: 8

Context: ...`MiniMaxModel`]. It is used to instantiate an     MiniMax model according to the specified arguments, defin...

[View in documentation](configuration_minimax.py_docs.md)

### `MiniMaxConfig`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class MiniMaxConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_minimax.py_docs.md)

### `MiniMaxModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`MiniMaxModel`]. It is used to instantiate an     MiniMax model...

[View in documentation](configuration_minimax.py_docs.md)

### `Optional`

Occurrences: 33

Context: ...imitations under the License.  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_minimax.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_minimax.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_minimax.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...num_experts": "num_local_experts",     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_minimax.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...If not specified, will default to `4096`.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_minimax.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_minimax.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...(["hidden_states"], ["hidden_states"]),     }     attribute_map = {         "num_experts": "num_local_experts",  ...

[View in documentation](configuration_minimax.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ..."layers.*.mlp.experts.*.w3": "colwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_minimax.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_minimax.py_docs.md)

### `block_size`

Occurrences: 4

Context: ...        Attention pattern for each layer.         block_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_minimax.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...             The id of the padding token.         bos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_minimax.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...o_proj": "rowwise",         "layers.*.mlp.gate": "colwise_rep",  # we need to replicate here to correctly route...

[View in documentation](configuration_minimax.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License.  from typing import Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_minimax.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...lwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_minimax.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_minimax.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...            self.layer_types = [                 "full_attention" if bool((i + 1) % 2) else "linear_attention" for...

[View in documentation](configuration_minimax.py_docs.md)

### `full_attn_alpha_factor`

Occurrences: 4

Context: ...sed for intra- and inter-block attention.         full_attn_alpha_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_minimax.py_docs.md)

### `full_attn_beta_factor`

Occurrences: 4

Context: ...sidual connection after normal attention.         full_attn_beta_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_minimax.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...it is not specified, will default to `8`.         head_dim (`int`, *optional*, defaults to `hidden_size // n...

[View in documentation](configuration_minimax.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...            The attention head dimension.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_minimax.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...ids` passed when calling [`MiniMaxModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_minimax.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_minimax.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... allows sequence of up to 4096*32 tokens.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_minimax.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_minimax.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_minimax.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`MiniMaxModel`]         hid...

[View in documentation](configuration_minimax.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 14336):          ...

[View in documentation](configuration_minimax.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](configuration_minimax.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_minimax.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_minimax.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...config     ```"""      model_type = "minimax"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_minimax.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_minimax.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ...   with longer `max_position_embeddings`.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](configuration_minimax.py_docs.md)

### `linear_attention`

Occurrences: 1

Context: ...      "full_attention" if bool((i + 1) % 2) else "linear_attention" for i in range(self.num_hidden_layers)          ...

[View in documentation](configuration_minimax.py_docs.md)

### `linear_attn_alpha_factor`

Occurrences: 4

Context: ...sidual connection after normal attention.         linear_attn_alpha_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_minimax.py_docs.md)

### `linear_attn_beta_factor`

Occurrences: 4

Context: ...ual connection after lightning attention.         linear_attn_beta_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_minimax.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to `4096*32`):      ...

[View in documentation](configuration_minimax.py_docs.md)

### `mlp_alpha_factor`

Occurrences: 4

Context: ...ual connection after lightning attention.         mlp_alpha_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_minimax.py_docs.md)

### `mlp_beta_factor`

Occurrences: 4

Context: ...l value in residual connection after MLP.         mlp_beta_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_minimax.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "minimax"     keys_to_ignore_at_inference = ["p...

[View in documentation](configuration_minimax.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_minimax.py_docs.md)

### `modular_minimax`

Occurrences: 2

Context: ...ly generated from src/transformers/models/minimax/modular_minimax.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_minimax.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_minimax.py_docs.md)

### `num_experts`

Occurrences: 1

Context: ...n_states"]),     }     attribute_map = {         "num_experts": "num_local_experts",     }      def __init__(  ...

[View in documentation](configuration_minimax.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         num_experts_per_tok (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_minimax.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_minimax.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_minimax.py_docs.md)

### `num_local_experts`

Occurrences: 5

Context: ...the `top-k` routing             parameter         num_local_experts (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_minimax.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate": "colwis...

[View in documentation](configuration_minimax.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...  Number of experts per Sparse MLP layer.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_minimax.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             The id of the pa...

[View in documentation](configuration_minimax.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...e = "minimax"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](configuration_minimax.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_minimax.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_minimax.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class MiniMaxConfig(Pr...

[View in documentation](configuration_minimax.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...    Amount of noise to add to the router.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_minimax.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...ta_factor = mlp_beta_factor         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_minimax.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_minimax.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 4

Context: ...liary loss. See [here]() for more details         router_aux_loss_coef (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_minimax.py_docs.md)

### `router_jitter_noise`

Occurrences: 4

Context: ...  The aux loss factor for the total loss.         router_jitter_noise (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_minimax.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_minimax.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...nd output word embeddings should be tied.         sliding_window (`int`, *optional*):             Sliding window a...

[View in documentation](configuration_minimax.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class MiniMaxConfig(PreTrainedConfig):     r"""...

[View in documentation](configuration_minimax.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...   The id of the "end-of-sequence" token.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_minimax.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/minimax/modular_minimax.py. #             ...

[View in documentation](configuration_minimax.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_minimax.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_minimax.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_minimax.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_minimax.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_minimax.py_docs.md)

