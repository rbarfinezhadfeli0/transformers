# Keywords: configuration_ernie4_5_moe.py

**File**: `src/transformers/models/ernie4_5_moe/configuration_ernie4_5_moe.py`
**Keywords extracted**: 78

---

## Keyword Index

### `Ernie4_5_MoeConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class Ernie4_5_MoeConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `Ernie4_5_MoeModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`Ernie4_5_MoeModel`]. It is used to instantiate a     Ernie 4.5 MoE ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright (c) 2025 Baidu, Inc. and HuggingFace Inc. team. All Rights Reserved. # # Licensed unde...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `Optional`

Occurrences: 28

Context: ....5 MoE model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_experts": "moe_num_experts", "num_experts...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...ise",         "layers.*.mlp": "gather",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...r parallel plan for base model `Ernie4_5_MoE`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ...al_colwise",         "layers.*.mlp.shared_experts.down_proj": "local_rowwise",         "layers.*.mlp.experts....

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...ather",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `gate_proj`

Occurrences: 3

Context: ...e_parallel",         "layers.*.mlp.shared_experts.gate_proj": "local_colwise",         "layers.*.mlp.shared_e...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class Ernie4_5_MoeConfig(PreTrainedCo...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...t is not specified, will default to `32`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...o 2):             End of stream token id.         hidden_size (`int`, *optional*, defaults to 2560):           ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...weight": "sequence_parallel",         # "layers.*.input_layernorm.weight": "sequence_parallel",         # "layers.*...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Ernie4_5_MoeModel`]       ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 12288):          ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 4):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...g     ```"""      model_type = "ernie4_5_moe"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_e...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `local_colwise`

Occurrences: 6

Context: ...        "layers.*.mlp.shared_experts.gate_proj": "local_colwise",         "layers.*.mlp.shared_experts.up_proj": ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `local_rowwise`

Occurrences: 3

Context: ...        "layers.*.mlp.shared_experts.down_proj": "local_rowwise",         "layers.*.mlp.experts.*.gate_proj": "lo...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class E...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 131072):         ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "ernie4_5_moe"     keys_to_ignore_at_inference ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 4

Context: ... including mlp and attention for example.         moe_intermediate_size (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `moe_k`

Occurrences: 5

Context: ...  Intermediate size of the routed expert.         moe_k (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `moe_layer_end_index`

Occurrences: 5

Context: ...ndex at which MoE layers start to appear.         moe_layer_end_index (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `moe_layer_interval`

Occurrences: 4

Context: ... The last possible index for a MoE layer.         moe_layer_interval (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `moe_layer_start_index`

Occurrences: 4

Context: ...rts that are shared for all MoE forwards.         moe_layer_start_index (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `moe_norm_min`

Occurrences: 4

Context: ...e intervals between MoE layers to appear.         moe_norm_min (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `moe_num_experts`

Occurrences: 5

Context: ...:             Number of selected experts.         moe_num_experts (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `moe_num_shared_experts`

Occurrences: 4

Context: ...4):             Number of routed experts.         moe_num_shared_experts (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `num_experts`

Occurrences: 1

Context: ...rence = ["past_key_values"]     attribute_map = {"num_experts": "moe_num_experts", "num_experts_per_tok": "moe_...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ...tribute_map = {"num_experts": "moe_num_experts", "num_experts_per_tok": "moe_k"}      # Default tensor parallel plan fo...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 28):             ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         # sequence parallel is prett...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...ision value during routing normalization.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...passed when calling [`Ernie4_5_MoeModel`]         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...ernie4_5_moe"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {"num_experts": "moe_num_ex...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...weight": "sequence_parallel",         # "layers.*.post_attention_layernorm.weight": "sequence_parallel",         "layers.*.m...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...nd output word embeddings should be tied.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...   self.use_bias = use_bias         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 4

Context: ...ng load balancing loss and router z-loss.         router_aux_loss_coef (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...MoE`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `sequence_parallel`

Occurrences: 3

Context: ...parallel is pretty slow         # "norm.weight": "sequence_parallel",         # "layers.*.input_layernorm.weight": "s...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `shared_experts`

Occurrences: 3

Context: ...ight": "sequence_parallel",         "layers.*.mlp.shared_experts.gate_proj": "local_colwise",         "layers.*.ml...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...r for the total loss.      ```python     >>> from transformers import Ernie4_5_MoeModel, Ernie4_5_MoEConfig     ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """Ernie 4.5 MoE model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `up_proj`

Occurrences: 3

Context: ...al_colwise",         "layers.*.mlp.shared_experts.up_proj": "local_colwise",         "layers.*.mlp.shared_e...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `use_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         use_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 103424):         ...

[View in documentation](configuration_ernie4_5_moe.py_docs.md)

