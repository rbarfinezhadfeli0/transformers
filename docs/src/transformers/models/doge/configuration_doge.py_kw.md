# Keywords: configuration_doge.py

**File**: `src/transformers/models/doge/configuration_doge.py`
**Keywords extracted**: 77

---

## Keyword Index

### `DogeConfig`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class DogeConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_doge.py_docs.md)

### `DogeModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`DogeModel`]. It is used to instantiate an Doge     model ac...

[View in documentation](configuration_doge.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2025 Jingze Shi and the HuggingFace Inc. team. All rights reserved. # # The Doge fami...

[View in documentation](configuration_doge.py_docs.md)

### `Optional`

Occurrences: 26

Context: ...limitations under the License. from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_doge.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_doge.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_doge.py_docs.md)

### `SmallDoge`

Occurrences: 3

Context: ...oge family of small language models is trained by SmallDoge Team. # # Licensed under the Apache License, Vers...

[View in documentation](configuration_doge.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_doge.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...d, will default to `num_attention_heads`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](configuration_doge.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_doge.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_doge.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ..."layers.*.mlp.up_embed": "rowwise_rep",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_doge.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...nsor parallel plan for base model `DogeModel`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_doge.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...: "rowwise",         "layers.*.mlp.router_gate": "colwise_rep",         "layers.*.mlp.down_embed": "rowwise_rep...

[View in documentation](configuration_doge.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...the License. from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_doge.py_docs.md)

### `down_embed`

Occurrences: 1

Context: ...outer_gate": "colwise_rep",         "layers.*.mlp.down_embed": "rowwise_rep",         "layers.*.mlp.up_embed":...

[View in documentation](configuration_doge.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         s...

[View in documentation](configuration_doge.py_docs.md)

### `dt_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.dt_proj": "rowwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_doge.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...e_rep",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_doge.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...  Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         sliding_window ...

[View in documentation](configuration_doge.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ormation and state transformation module.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_doge.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ...hidden layers in the Transformer decoder.         hidden_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_doge.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ts_ids` passed when calling [`DogeModel`]         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_doge.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_doge.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...tion (function or string) in the decoder.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_doge.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_doge.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...*.self_attn.o_proj": "rowwise",         "layers.*.input_layernorm.weight": "sequence_parallel",         "layers.*.i...

[View in documentation](configuration_doge.py_docs.md)

### `input_residual`

Occurrences: 1

Context: ...m.weight": "sequence_parallel",         "layers.*.input_residual": "sequence_parallel",         "layers.*.post_att...

[View in documentation](configuration_doge.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_doge.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ... different tokens that can be represented by the `inputs_ids` passed when calling [`DogeModel`]         hidden...

[View in documentation](configuration_doge.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_doge.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](configuration_doge.py_docs.md)

### `is_moe`

Occurrences: 5

Context: ...n the sequence length exceeds this value.         is_moe (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_doge.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_doge.py_docs.md)

### `keep_window_size`

Occurrences: 4

Context: ...If not specified, will default to `None`.         keep_window_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_doge.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_doge.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...el.config     ```"""      model_type = "doge"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](configuration_doge.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...nd output word embeddings should be tied.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_doge.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_doge.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "doge"     keys_to_ignore_at_inference = ["past...

[View in documentation](configuration_doge.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_doge.py_docs.md)

### `modular_doge`

Occurrences: 2

Context: ...cally generated from src/transformers/models/doge/modular_doge.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_doge.py_docs.md)

### `norm_topk_prob`

Occurrences: 4

Context: ...r of selected experts to route per-token.         norm_topk_prob (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_doge.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...   with longer `max_position_embeddings`.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_doge.py_docs.md)

### `num_experts`

Occurrences: 4

Context: ...e MoE will inherit the MLP to initialize.         num_experts (`int`, *optional*, defaults to 16384):          ...

[View in documentation](configuration_doge.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...el. This is only used when `is_moe=True`.         num_experts_per_tok (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_doge.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_doge.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_doge.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ....dt_proj": "rowwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.input_layernorm.we...

[View in documentation](configuration_doge.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...ther to normalize the topk probabilities.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_doge.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...type = "doge"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](configuration_doge.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...residual": "sequence_parallel",         "layers.*.post_attention_layernorm.weight": "sequence_parallel",         "layers.*.p...

[View in documentation](configuration_doge.py_docs.md)

### `post_attention_residual`

Occurrences: 1

Context: ...m.weight": "sequence_parallel",         "layers.*.post_attention_residual": "sequence_parallel",         "norm.weight": "se...

[View in documentation](configuration_doge.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_doge.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_doge.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class DogeConfig(PreTr...

[View in documentation](configuration_doge.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ... that this model might ever be used with.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_doge.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...coef = router_aux_loss_coef         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_doge.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_doge.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 4

Context: ...ng load balancing loss and router z-loss.         router_aux_loss_coef (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_doge.py_docs.md)

### `router_gate`

Occurrences: 1

Context: ....mlp.down_proj": "rowwise",         "layers.*.mlp.router_gate": "colwise_rep",         "layers.*.mlp.down_embed...

[View in documentation](configuration_doge.py_docs.md)

### `rowwise_rep`

Occurrences: 2

Context: ...colwise_rep",         "layers.*.mlp.down_embed": "rowwise_rep",         "layers.*.mlp.up_embed": "rowwise_rep",...

[View in documentation](configuration_doge.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...del`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_doge.py_docs.md)

### `sequence_parallel`

Occurrences: 5

Context: ...ise",         "layers.*.input_layernorm.weight": "sequence_parallel",         "layers.*.input_residual": "sequence_pa...

[View in documentation](configuration_doge.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...j and gate_proj layers in the MLP layers.         sliding_window (`int`, *optional*):             Sliding window a...

[View in documentation](configuration_doge.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class DogeConfig(PreTrainedConfig):     r"""   ...

[View in documentation](configuration_doge.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_doge.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/doge/modular_doge.py. #               Do N...

[View in documentation](configuration_doge.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_doge.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_doge.py_docs.md)

### `up_embed`

Occurrences: 1

Context: ...down_embed": "rowwise_rep",         "layers.*.mlp.up_embed": "rowwise_rep",     }     base_model_pp_plan = {...

[View in documentation](configuration_doge.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...to `False`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers...

[View in documentation](configuration_doge.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_doge.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.dt_proj"...

[View in documentation](configuration_doge.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 32768):          ...

[View in documentation](configuration_doge.py_docs.md)

