# Keywords: configuration_deepseek_v2.py

**File**: `src/transformers/models/deepseek_v2/configuration_deepseek_v2.py`
**Keywords extracted**: 70

---

## Keyword Index

### `DeepSeek`

Occurrences: 6

Context: ... [`DeepseekV2Model`]. It is used to instantiate a DeepSeek     model according to the specified arguments, d...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `DeepseekV2Config`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class DeepseekV2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `DeepseekV2Model`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`DeepseekV2Model`]. It is used to instantiate a DeepSeek     model...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `Optional`

Occurrences: 34

Context: ...imitations under the License.  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...optional*):             Padding token ID.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License.  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...p.gate_up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...          Beginning-of-sequence token ID.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `first_k_dense_replace`

Occurrences: 4

Context: ...her to use a bias term in the MLP layers.         first_k_dense_replace (`int`, *optional*, defaults to 0):             N...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `gate_up_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...ut         self.mlp_bias = mlp_bias          self.head_dim = qk_rope_head_dim         # Try to set `rope_sca...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ... Attention (MQA). Otherwise, GQA is used.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... passed when calling [`DeepseekV2Model`].         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...okens that can be represented by the             `input_ids` passed when calling [`DeepseekV2Model`].        ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 11008):          ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...  ```     """      model_type = "deepseek_v2"     keys_to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `kv_b_proj`

Occurrences: 1

Context: ...q_b_proj": "colwise",         "layers.*.self_attn.kv_b_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `kv_lora_rank`

Occurrences: 4

Context: ...ow layers before switching to MoE layers.         kv_lora_rank (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...probability applied to attention weights.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...     >>> print(model.config)     ```     """      model_type = "deepseek_v2"     keys_to_ignore_at_inference =...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `moe_intermediate_size`

Occurrences: 4

Context: ...the model behaves as a dense Transformer.         moe_intermediate_size (`int`, *optional*, defaults to 1407):           ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `n_group`

Occurrences: 4

Context: ...head while maintaining model performance.         n_group (`int`, *optional*):             Number of groups...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `n_routed_experts`

Occurrences: 4

Context: ...     Number of groups for routed experts.         n_routed_experts (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `n_shared_experts`

Occurrences: 4

Context: ...d experts (None indicates a dense model).         n_shared_experts (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...alue projections in the attention layers.         num_experts_per_tok (`int`, *optional*):             The number of ex...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             The number of ke...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...v_b_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_up_proj":...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...ions (useful for inference optimization).         pad_token_id (`int`, *optional*):             Padding token ID...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..."deepseek_v2"     keys_to_ignore_at_inference = ["past_key_values"]      base_model_tp_plan = {         "layers.*.s...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `q_a_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.q_a_proj": "colwise",         "layers.*.self_attn.q_b_proj...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `q_b_proj`

Occurrences: 1

Context: ...q_a_proj": "colwise",         "layers.*.self_attn.q_b_proj": "colwise",         "layers.*.self_attn.kv_b_pro...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `q_lora_rank`

Occurrences: 4

Context: ... decomposition for key-value projections.         q_lora_rank (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.q_a_proj...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `qk_nope_head_dim`

Occurrences: 4

Context: ...d experts (None indicates a dense model).         qk_nope_head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `qk_rope_head_dim`

Occurrences: 5

Context: ...NOPE (Neural Operator Position Encoding).         qk_rope_head_dim (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class DeepseekV2Config...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...ether to tie input and output embeddings.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...head_dim = qk_rope_head_dim         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `routed_scaling_factor`

Occurrences: 4

Context: ...nsion for QK projections when using RoPE.         routed_scaling_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...s"]      base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.q...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class DeepseekV2Config(PreTrainedConfig):     r...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...2):             End-of-sequence token ID.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `topk_group`

Occurrences: 4

Context: ... factor for routed experts in MoE models.         topk_group (`int`, *optional*):             Number of select...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `topk_method`

Occurrences: 4

Context: ...ed groups per token for expert selection.         topk_method (`str`, *optional*, defaults to `"greedy"`):     ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/deepseek_v2/modular_deepseek_v2.py. #     ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lue used by the RMS normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `v_head_dim`

Occurrences: 4

Context: ...p-k experts in the routed gate mechanism.         v_head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_deepseek_v2.py_docs.md)

