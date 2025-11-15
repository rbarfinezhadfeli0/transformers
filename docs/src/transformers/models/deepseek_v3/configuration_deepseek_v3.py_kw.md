# Keywords: configuration_deepseek_v3.py

**File**: `src/transformers/models/deepseek_v3/configuration_deepseek_v3.py`
**Keywords extracted**: 79

---

## Keyword Index

### `DeepSeek`

Occurrences: 4

Context: ... based on the DeepSeekV3 implementations from the DeepSeek AI team. (https://huggingface.co/deepseek-ai/Deep...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `DeepseekV3Config`

Occurrences: 4

Context: ...EPSEEK_PRETRAINED_CONFIG_ARCHIVE_MAP = {}   class DeepseekV3Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `DeepseekV3Model`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`DeepseekV3Model`]. It is used to instantiate an DeepSeek     mode...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 bzantium and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `Optional`

Occurrences: 35

Context: ...SeekV3 model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ocal_experts": "n_routed_experts",     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...nterleave the rotary position embeddings.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...(["hidden_states"], ["hidden_states"]),     }     attribute_map = {         "num_local_experts": "n_routed_expert...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ... only moment where results are gathered     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {  # TODO: only replicate attention layers when...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `beta_fast`

Occurrences: 1

Context: ...elf, rope_theta=rope_theta)          for key in ["beta_fast", "beta_slow", "factor"]:             if key in s...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `beta_slow`

Occurrences: 1

Context: ...ta=rope_theta)          for key in ["beta_fast", "beta_slow", "factor"]:             if key in self.rope_para...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...optional*):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 0):             B...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ... "local_colwise",         "layers.*.mlp.experts.*.down_proj": "local_rowwise",         "layers.*.mlp.experts....

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...athered     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 1):             E...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `first_k_dense_replace`

Occurrences: 5

Context: ...selected experts, None means dense model.         first_k_dense_replace (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `gate_proj`

Occurrences: 3

Context: ...t_k_dense_replace         "layers.*.mlp.experts.*.gate_proj": "local_colwise",         "layers.*.mlp.experts....

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ... qk_nope_head_dim + qk_rope_head_dim         self.head_dim = qk_rope_head_dim         self.n_group = n_group...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...malize the weights of the routed experts.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...` passed when calling [`DeepseekV3Model`]         hidden_size (`int`, *optional*, defaults to 7168):           ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`DeepseekV3Model`]         ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 18432):          ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...faults to 128):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...ig     ```"""      model_type = "deepseek_v3"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `kv_lora_rank`

Occurrences: 4

Context: ...        Scaling factor or routed experts.         kv_lora_rank (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...ers(embed->dense->dense->...->dense->moe->moe...->lm_head).                                                ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `local_colwise`

Occurrences: 6

Context: ...lace         "layers.*.mlp.experts.*.gate_proj": "local_colwise",         "layers.*.mlp.experts.*.up_proj": "loca...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `local_rowwise`

Occurrences: 3

Context: ...se",         "layers.*.mlp.experts.*.down_proj": "local_rowwise",         "layers.*.mlp.experts.*": "local",  # e...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "deepseek_v3"     keys_to_ignore_at_inference =...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `moe_intermediate_size`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         moe_intermediate_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `n_group`

Occurrences: 4

Context: ...hat don't use rotary position embeddings.         n_group (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `n_routed_experts`

Occurrences: 5

Context: ...1):             Number of shared experts.         n_routed_experts (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `n_shared_experts`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         n_shared_experts (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `norm_topk_prob`

Occurrences: 4

Context: ...                     \--k dense layers--/         norm_topk_prob (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...erts is only within `topk_group` groups).         num_experts_per_tok (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MoE representations.         num_hidden_layers (`int`, *optional*, defaults to 61):             ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `num_local_experts`

Occurrences: 1

Context: ...n_states"]),     }     attribute_map = {         "num_local_experts": "n_routed_experts",     }      def __init__(   ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             Padding token id...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..."deepseek_v3"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {  # TODO: only replic...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `pretraining_tp`

Occurrences: 4

Context: ...o 1):             End of stream token id.         pretraining_tp (`int`, *optional*, defaults to 1):             E...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `q_lora_rank`

Occurrences: 4

Context: ...A matrices for key and value projections.         q_lora_rank (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `qk_head_dim`

Occurrences: 1

Context: ....qk_nope_head_dim = qk_nope_head_dim         self.qk_head_dim = qk_nope_head_dim + qk_rope_head_dim         sel...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `qk_nope_head_dim`

Occurrences: 5

Context: ...            Dimension of the value heads.         qk_nope_head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `qk_rope_head_dim`

Occurrences: 6

Context: ... the LoRA matrices for query projections.         qk_rope_head_dim (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   DEEPSEEK_PRETRAINED_CO...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `rope_interleave`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         rope_interleave (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `rope_parameters`

Occurrences: 8

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `routed_scaling_factor`

Occurrences: 4

Context: ...6):             Number of routed experts.         routed_scaling_factor (`float`, *optional*, defaults to 2.5):          ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `shared_experts`

Occurrences: 4

Context: ...is wrapped in a module list         "layers.*.mlp.shared_experts.gate_proj": "local_colwise",         "layers.*.ml...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   DEEPSEEK_PRETRAINED_CONFIG_ARCHIVE_MAP = {}   c...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...github.com/pytorch/pytorch/issues/76232).         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `topk_group`

Occurrences: 5

Context: ...     Number of groups for routed experts.         topk_group (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...            document](https://huggingface.co/docs/transformers/parallelism) to understand more about it. This va...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. """DeepSeekV3 model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `up_proj`

Occurrences: 3

Context: ... "local_colwise",         "layers.*.mlp.experts.*.up_proj": "local_colwise",         "layers.*.mlp.experts....

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `v_head_dim`

Occurrences: 4

Context: ...eads that use rotary position embeddings.         v_head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 129280):         ...

[View in documentation](configuration_deepseek_v3.py_docs.md)

