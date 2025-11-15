# Keywords: configuration_dots1.py

**File**: `src/transformers/models/dots1/configuration_dots1.py`
**Keywords extracted**: 75

---

## Keyword Index

### `Dots1Config`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class Dots1Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_dots1.py_docs.md)

### `Dots1Model`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Dots1Model`]. It is used to instantiate a     `dots.llm1` mo...

[View in documentation](configuration_dots1.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...8 # Copyright 2025 The rednote-hilab team and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_dots1.py_docs.md)

### `Optional`

Occurrences: 28

Context: ...limitations under the License. from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_dots1.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_dots1.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_dots1.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ocal_experts": "n_routed_experts",     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_dots1.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dots1.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...a bias in the self-attention projections.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_dots1.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_dots1.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...(["hidden_states"], ["hidden_states"]),     }     attribute_map = {         "num_local_experts": "n_routed_expert...

[View in documentation](configuration_dots1.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...only moment where results are gathered     }      base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_dots1.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {  # TODO: only replicate attention layers when...

[View in documentation](configuration_dots1.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...the License. from typing import Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_dots1.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ... "local_colwise",         "layers.*.mlp.experts.*.down_proj": "local_rowwise",         "layers.*.mlp.experts....

[View in documentation](configuration_dots1.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...thered     }      base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_dots1.py_docs.md)

### `first_k_dense_replace`

Occurrences: 5

Context: ...selected experts. None means dense model.         first_k_dense_replace (`int`, *optional*, defaults to 0):             N...

[View in documentation](configuration_dots1.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...i >= self.max_window_layers                 else "full_attention"                 for i in range(self.num_hidden_l...

[View in documentation](configuration_dots1.py_docs.md)

### `gate_proj`

Occurrences: 3

Context: ...proj": "rowwise",         "layers.*.mlp.experts.*.gate_proj": "local_colwise",         "layers.*.mlp.experts....

[View in documentation](configuration_dots1.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class Dots1Config(PreTrainedConfig): ...

[View in documentation](configuration_dots1.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...malize the weights of the routed experts.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_dots1.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ..._ids` passed when calling [`Dots1Model`].         hidden_size (`int`, *optional*, defaults to 4608):           ...

[View in documentation](configuration_dots1.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_dots1.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...length the model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_dots1.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...okens that can be represented by the             `input_ids` passed when calling [`Dots1Model`].         hidd...

[View in documentation](configuration_dots1.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_dots1.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 10944):          ...

[View in documentation](configuration_dots1.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...t key/values attentions. Only relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](configuration_dots1.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_dots1.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...        ```     """      model_type = "dots1"     keys_to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {...

[View in documentation](configuration_dots1.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_dots1.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ... will use SWA (Sliding Window Attention).         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](configuration_dots1.py_docs.md)

### `local_colwise`

Occurrences: 6

Context: ...se",         "layers.*.mlp.experts.*.gate_proj": "local_colwise",         "layers.*.mlp.experts.*.up_proj": "loca...

[View in documentation](configuration_dots1.py_docs.md)

### `local_rowwise`

Occurrences: 3

Context: ...se",         "layers.*.mlp.experts.*.down_proj": "local_rowwise",         "layers.*.mlp.experts.*": "local",  # e...

[View in documentation](configuration_dots1.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_dots1.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...activation function (function or string).         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_dots1.py_docs.md)

### `max_window_layers`

Occurrences: 6

Context: ...on. If not specified, defaults to `4096`.         max_window_layers (`int`, *optional*, defaults to 62):             ...

[View in documentation](configuration_dots1.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...iguration = model.config         ```     """      model_type = "dots1"     keys_to_ignore_at_inference = ["pas...

[View in documentation](configuration_dots1.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_dots1.py_docs.md)

### `moe_intermediate_size`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         moe_intermediate_size (`int`, *optional*, defaults to 1408):           ...

[View in documentation](configuration_dots1.py_docs.md)

### `n_group`

Occurrences: 4

Context: ...f routed experts. None means dense model.         n_group (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_dots1.py_docs.md)

### `n_routed_experts`

Occurrences: 5

Context: ...f shared experts. None means dense model.         n_routed_experts (`int`, *optional*, default=None):             Nu...

[View in documentation](configuration_dots1.py_docs.md)

### `n_shared_experts`

Occurrences: 4

Context: ...ified, defaults to `num_attention_heads`.         n_shared_experts (`int`, *optional*, default=None):             Nu...

[View in documentation](configuration_dots1.py_docs.md)

### `norm_topk_prob`

Occurrences: 4

Context: ... of the model before the first MoE layer.         norm_topk_prob (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dots1.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_dots1.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...experts only within `topk_group` groups).         num_experts_per_tok (`int`, *optional*, default=None):             Nu...

[View in documentation](configuration_dots1.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MoE representations.         num_hidden_layers (`int`, *optional*, defaults to 62):             ...

[View in documentation](configuration_dots1.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_dots1.py_docs.md)

### `num_local_experts`

Occurrences: 1

Context: ...n_states"]),     }     attribute_map = {         "num_local_experts": "n_routed_experts",     }      def __init__(   ...

[View in documentation](configuration_dots1.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.experts.*.gate...

[View in documentation](configuration_dots1.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...ype = "dots1"     keys_to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {  # TODO: only repli...

[View in documentation](configuration_dots1.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...first_k_dense_replace         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_dots1.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_dots1.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_dots1.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...tie the input and output word embeddings.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_dots1.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...layers = max_window_layers          # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_dots1.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_dots1.py_docs.md)

### `routed_scaling_factor`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         routed_scaling_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_dots1.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...rs when > first_k_dense_replace         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_dots1.py_docs.md)

### `shared_experts`

Occurrences: 4

Context: ...is wrapped in a module list         "layers.*.mlp.shared_experts.gate_proj": "local_colwise",         "layers.*.ml...

[View in documentation](configuration_dots1.py_docs.md)

### `sliding_attention`

Occurrences: 1

Context: ...            self.layer_types = [                 "sliding_attention"                 if self.sliding_window is not No...

[View in documentation](configuration_dots1.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ...       Scaling factor for routed experts.         sliding_window (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_dots1.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_dots1.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...nly relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dots1.py_docs.md)

### `topk_group`

Occurrences: 5

Context: ...     Number of groups for routed experts.         topk_group (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_dots1.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Examples:         ```python         >>> from transformers import Dots1Model, Dots1Config          >>> # Ini...

[View in documentation](configuration_dots1.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ...s to 0.02):             Standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_dots1.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_dots1.py_docs.md)

### `up_proj`

Occurrences: 3

Context: ... "local_colwise",         "layers.*.mlp.experts.*.up_proj": "local_colwise",         "layers.*.mlp.experts....

[View in documentation](configuration_dots1.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the RMS normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dots1.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_dots1.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 152064):         ...

[View in documentation](configuration_dots1.py_docs.md)

