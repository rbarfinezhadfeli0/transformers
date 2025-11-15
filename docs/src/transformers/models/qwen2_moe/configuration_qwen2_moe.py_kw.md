# Keywords: configuration_qwen2_moe.py

**File**: `src/transformers/models/qwen2_moe/configuration_qwen2_moe.py`
**Keywords extracted**: 74

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2024 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `Optional`

Occurrences: 29

Context: ...en2MoE model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `Qwen2MoeConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class Qwen2MoeConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `Qwen2MoeModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`Qwen2MoeModel`]. It is used to instantiate a     Qwen2MoE model...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... will use SWA (Sliding Window Attention).         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...ensor parallel plan for base model `Qwen2Moe`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `decoder_sparse_step`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         decoder_sparse_step (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...he attention type is one of `sliding_attention`, `full_attention`.     ```python     >>> from transformers import ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class Qwen2MoeConfig(PreTrainedConfig...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...t is not specified, will default to `32`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ds` passed when calling [`Qwen2MoeModel`]         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Qwen2MoeModel`]         hi...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 5632):           ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...efaults to 16):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...nfig     ```"""      model_type = "qwen2_moe"     keys_to_ignore_at_inference = ["past_key_values"]      # Default tensor paral...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ...d a bias to the queries, keys and values.         layer_types (`dict[int, str]`, *optional*): a dictionarry tha...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class Q...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 32768):          ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `max_window_layers`

Occurrences: 6

Context: ...If not specified, will default to `4096`.         max_window_layers (`int`, *optional*, defaults to 28):             ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `mlp_only_layers`

Occurrences: 6

Context: ...  The aux loss factor for the total loss.         mlp_only_layers (`list[int]`, *optional*, defaults to `[]`):     ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "qwen2_moe"     keys_to_ignore_at_inference = [...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 4

Context: ...          The frequency of the MoE layer.         moe_intermediate_size (`int`, *optional*, defaults to 1408):           ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 4

Context: ...0):             Number of routed experts.         norm_topk_prob (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `num_experts`

Occurrences: 4

Context: ...:             Number of selected experts.         num_experts (`int`, *optional*, defaults to 60):             ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...  Intermediate size of the shared expert.         num_experts_per_tok (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...         The list contains layer index, from 0 to num_layers-1 if we have num_layers layers             If `ml...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...ther to normalize the topk probabilities.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...= "qwen2_moe"     keys_to_ignore_at_inference = ["past_key_values"]      # Default tensor parallel plan for base mo...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ..._step` is used to determine the sparsity.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...nd output word embeddings should be tied.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 4

Context: ...ng load balancing loss and router z-loss.         router_aux_loss_coef (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...Moe`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `shared_expert_intermediate_size`

Occurrences: 4

Context: ...  Intermediate size of the routed expert.         shared_expert_intermediate_size (`int`, *optional*, defaults to 5632):           ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `sliding_attention`

Occurrences: 2

Context: ...the attention type. The attention type is one of `sliding_attention`, `full_attention`.     ```python     >>> from tr...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ... Whether to use sliding window attention.         sliding_window (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...on`, `full_attention`.     ```python     >>> from transformers import Qwen2MoeModel, Qwen2MoeConfig      >>> # I...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...License. """Qwen2MoE model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `use_sliding_window`

Occurrences: 6

Context: ...   with longer `max_position_embeddings`.         use_sliding_window (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_qwen2_moe.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 151936):         ...

[View in documentation](configuration_qwen2_moe.py_docs.md)

