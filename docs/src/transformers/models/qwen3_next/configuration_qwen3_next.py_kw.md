# Keywords: configuration_qwen3_next.py

**File**: `src/transformers/models/qwen3_next/configuration_qwen3_next.py`
**Keywords extracted**: 81

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `Optional`

Occurrences: 33

Context: ...3-Next model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `Qwen3NextConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class Qwen3NextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `Qwen3NextModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Qwen3NextModel`]. It is used to instantiate a     Qwen3-Next mod...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...nd keys which will have rotary embedding.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `decoder_sparse_step`

Occurrences: 5

Context: ...ue heads used in linear attention layers.         decoder_sparse_step (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ...proj": "colwise",         "layers.*.mlp.experts.*.down_proj": "rowwise",         "layers.*.mlp.shared_expert....

[View in documentation](configuration_qwen3_next.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...ention" if bool((i + 1) % interval_pattern) else "full_attention"                 for i in range(self.num_hidden_l...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `full_attention_interval`

Occurrences: 1

Context: ... None:             interval_pattern = kwargs.get("full_attention_interval", 4)             self.layer_types = [            ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `gate_proj`

Occurrences: 3

Context: ...proj": "rowwise",         "layers.*.mlp.experts.*.gate_proj": "colwise",         "layers.*.mlp.experts.*.up_p...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class Qwen3NextConfig(PreTrainedConfi...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         head_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...t is not specified, will default to `32`.         hidden_act (`str`, *optional*, defaults to `"silu"`):       ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...resented by the             `inputs_ids`.         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids`.         hidden_size (`int`, *optional*, default...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 5632):           ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `interval_pattern`

Occurrences: 2

Context: ...         if self.layer_types is None:             interval_pattern = kwargs.get("full_attention_interval", 4)       ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 2):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...   ```     """      model_type = "qwen3_next"     keys_to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ..._step` is used to determine the sparsity.         layer_types (`list[str]`, *optional*):             Types of e...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `linear_attention`

Occurrences: 1

Context: ...            self.layer_types = [                 "linear_attention" if bool((i + 1) % interval_pattern) else "full_a...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `linear_conv_kernel_dim`

Occurrences: 4

Context: ...eights dimension in multi-head attention.         linear_conv_kernel_dim (`int`, *optional*, defaults to 4):             K...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `linear_key_head_dim`

Occurrences: 4

Context: ...volution used in linear attention layers.         linear_key_head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `linear_num_key_heads`

Occurrences: 4

Context: ...n of each value head in linear attention.         linear_num_key_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `linear_num_value_heads`

Occurrences: 4

Context: ...ey heads used in linear attention layers.         linear_num_value_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `linear_value_head_dim`

Occurrences: 4

Context: ...ion of each key head in linear attention.         linear_value_head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class Q...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...inear activation function in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 32768):          ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `mlp_only_layers`

Occurrences: 5

Context: ...  The aux loss factor for the total loss.         mlp_only_layers (`list[int]`, *optional*, defaults to `[]`):     ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "qwen3_next"     keys_to_ignore_at_inference = ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `moe_intermediate_size`

Occurrences: 4

Context: ...          The frequency of the MoE layer.         moe_intermediate_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `norm_topk_prob`

Occurrences: 4

Context: ...2):             Number of routed experts.         norm_topk_prob (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `num_experts`

Occurrences: 4

Context: ...:             Number of selected experts.         num_experts (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...  Intermediate size of the shared expert.         num_experts_per_tok (`int`, *optional*, defaults to 10):             ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 48):             ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...         The list contains layer index, from 0 to num_layers-1 if we have num_layers layers             If `ml...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.experts.*.gate...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...ther to normalize the topk probabilities.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `partial_rotary_factor`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         partial_rotary_factor (`float`, *optional*, defaults to 0.25):         ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ... "qwen3_next"     keys_to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {         "layers.*.s...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...nd output word embeddings should be tied.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...   self.head_dim = head_dim         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 4

Context: ...ng load balancing loss and router z-loss.         router_aux_loss_coef (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...s"]      base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `shared_expert`

Occurrences: 3

Context: ...ts.*.down_proj": "rowwise",         "layers.*.mlp.shared_expert.gate_proj": "colwise",         "layers.*.mlp.shar...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `shared_expert_intermediate_size`

Occurrences: 4

Context: ...  Intermediate size of the routed expert.         shared_expert_intermediate_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...attention or linear).      ```python     >>> from transformers import Qwen3NextModel, Qwen3NextConfig      >>> #...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. """Qwen3-Next model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `up_proj`

Occurrences: 3

Context: ...proj": "colwise",         "layers.*.mlp.experts.*.up_proj": "colwise",         "layers.*.mlp.experts.*.down...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_qwen3_next.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 151936):         ...

[View in documentation](configuration_qwen3_next.py_docs.md)

