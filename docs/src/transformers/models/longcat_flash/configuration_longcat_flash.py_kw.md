# Keywords: configuration_longcat_flash.py

**File**: `src/transformers/models/longcat_flash/configuration_longcat_flash.py`
**Keywords extracted**: 72

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Meituan and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `LongCat`

Occurrences: 7

Context: ...missions and # limitations under the License.  """LongCat Flash model configuration"""  from typing import ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `LongcatFlashConfig`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class LongcatFlashConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `LongcatFlashModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`LongcatFlashModel`]. It is used to instantiate     a LongCat Flash ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `Optional`

Occurrences: 32

Context: ... Flash model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ..._embeddings` to the expected new maximum.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...*.mlp.experts.*.down_proj": "rowwise",     }      base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.*.q_b_proj": "col...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `beta_fast`

Occurrences: 1

Context: ...elf, rope_theta=rope_theta)          for key in ["beta_fast", "beta_slow", "factor"]:             if key in s...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `beta_slow`

Occurrences: 1

Context: ...ta=rope_theta)          for key in ["beta_fast", "beta_slow", "factor"]:             if key in self.rope_para...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...optional*):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...s.*.up_proj": "colwise",         "layers.*.mlps.*.down_proj": "rowwise",         "layers.*.mlp.experts.*.gate...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wise",     }      base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `expert_ffn_hidden_size`

Occurrences: 4

Context: ...tity function) to add to the expert pool.         expert_ffn_hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `ffn_hidden_size`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         ffn_hidden_size (`int`, *optional*, defaults to 12288):          ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...tn.*.o_proj": "rowwise",         "layers.*.mlps.*.gate_proj": "colwise",         "layers.*.mlps.*.up_proj": "...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...sion of the RoPE part of query/key heads.         head_dim (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...passed when calling [`LongcatFlashModel`]         hidden_size (`int`, *optional*, defaults to 6144):           ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...okens that can be represented by the             `input_ids` passed when calling [`LongcatFlashModel`]       ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...     ```"""      model_type = "longcat_flash"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `kv_b_proj`

Occurrences: 1

Context: ...b_proj": "colwise",         "layers.*.self_attn.*.kv_b_proj": "colwise",         "layers.*.self_attn.*.o_proj...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `kv_lora_rank`

Occurrences: 4

Context: ...ion in MLA (Multi-head Latent Attention).         kv_lora_rank (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `longcat_flash`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "longcat_flash"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 131072):         ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "longcat_flash"     keys_to_ignore_at_inference...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `moe_topk`

Occurrences: 4

Context: ...to `qk_nope_head_dim + qk_rope_head_dim`.         moe_topk (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `n_routed_experts`

Occurrences: 4

Context: ...route to for each token in the MoE layer.         n_routed_experts (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ... number of layers, each with 2 sublayers.         num_attention_heads (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... Dimension of the hidden representations.         num_hidden_layers (`int`, *optional*, defaults to 56):             ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...hidden layers in the Transformer decoder.         num_layers (`int`, *optional*, defaults to 28):             ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...b_proj": "colwise",         "layers.*.self_attn.*.o_proj": "rowwise",         "layers.*.mlps.*.gate_proj":...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             Padding token id...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...ongcat_flash"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `q_b_proj`

Occurrences: 1

Context: ...e_model_tp_plan = {         "layers.*.self_attn.*.q_b_proj": "colwise",         "layers.*.self_attn.*.kv_b_p...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `q_lora_rank`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         q_lora_rank (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `qk_head_dim`

Occurrences: 6

Context: ...            The dimension of value heads.         qk_head_dim (`int`, *optional*):             The total dimens...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `qk_nope_head_dim`

Occurrences: 6

Context: ... of the key-value LoRA projection in MLA.         qk_nope_head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `qk_rope_head_dim`

Occurrences: 6

Context: ...osition encoding part of query/key heads.         qk_rope_head_dim (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class LongcatFlashConf...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `rope_parameters`

Occurrences: 8

Context: ...ether to tie input and output embeddings.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...tor = routed_scaling_factor         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ... of rotary position embeddings parameters         rope_theta = kwargs.get("rope_theta", 10000000.0)         st...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `routed_scaling_factor`

Occurrences: 4

Context: ...den size of individual expert FFN layers.         routed_scaling_factor (`float`, *optional*, defaults to 6.0):          ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.*.q_b_proj": "colwise",         "layers.*.self_at...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class LongcatFlashConfig(PreTrainedConfig):    ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...o 2):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... the routing weights.      ```python     >>> from transformers import LongcatFlashModel, LongcatFlashConfig     ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e.  """LongCat Flash model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...*.gate_proj": "colwise",         "layers.*.mlps.*.up_proj": "colwise",         "layers.*.mlps.*.down_proj":...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lue used by the RMS normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `v_head_dim`

Occurrences: 4

Context: ...ension of qk heads, unused except for CI.         v_head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 131072):         ...

[View in documentation](configuration_longcat_flash.py_docs.md)

### `zero_expert_num`

Occurrences: 4

Context: ...umber of routed experts in the MoE layer.         zero_expert_num (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_longcat_flash.py_docs.md)

