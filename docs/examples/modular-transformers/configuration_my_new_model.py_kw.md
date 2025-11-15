# Keywords: configuration_my_new_model.py

**File**: `examples/modular-transformers/configuration_my_new_model.py`
**Keywords extracted**: 75

---

## Keyword Index

### `CodeLlama`

Occurrences: 1

Context: ...2048 tokens,             MyNewModel 2 up to 4096, CodeLlama up to 16384.         initializer_range (`float`, ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `MyNewModel`

Occurrences: 8

Context: ...[`MyNewModelModel`]. It is used to instantiate an MyNewModel     model according to the specified arguments, d...

[View in documentation](configuration_my_new_model.py_docs.md)

### `MyNewModelConfig`

Occurrences: 3

Context: ...onfig_validation, standardize_rope_params   class MyNewModelConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_my_new_model.py_docs.md)

### `MyNewModelModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`MyNewModelModel`]. It is used to instantiate an MyNewModel     mo...

[View in documentation](configuration_my_new_model.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_my_new_model.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_my_new_model.py_docs.md)

### `RopeParameters`

Occurrences: 3

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ... to high frequency components of the RoPE         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `attention_factor`

Occurrences: 1

Context: ...                    pretraining.                 `attention_factor` (`float`, *optional*):                     Used ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_my_new_model.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_my_new_model.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...arallel plan for base model `MyNewModelModel`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_my_new_model.py_docs.md)

### `beta_fast`

Occurrences: 1

Context: ...ld to infer the suggested value.                 `beta_fast` (`float`, *optional*):                     Only ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `beta_slow`

Occurrences: 1

Context: ... unspecified, it defaults to 32.                 `beta_slow` (`float`, *optional*):                     Only ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...optional*):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](configuration_my_new_model.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_my_new_model.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         h...

[View in documentation](configuration_my_new_model.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_my_new_model.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_my_new_model.py_docs.md)

### `examples`

Occurrences: 1

Context: ...       This file was automatically generated from examples/modular-transformers/modular_my_new_model.py. #  ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...  Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         head_dim (`int`...

[View in documentation](configuration_my_new_model.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...j and gate_proj layers in the MLP layers.         head_dim (`int`, *optional*):             The attention he...

[View in documentation](configuration_my_new_model.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_my_new_model.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...` passed when calling [`MyNewModelModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `high_freq_factor`

Occurrences: 1

Context: ...frequency components of the RoPE                 `high_freq_factor` (`float`, *optional*):                     Only ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...odel 2 up to 4096, CodeLlama up to 16384.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_my_new_model.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_my_new_model.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`MyNewModelModel`]         ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 11008):          ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_my_new_model.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_my_new_model.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ... ```     """      model_type = "my_new_model"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](configuration_my_new_model.py_docs.md)

### `long_factor`

Occurrences: 1

Context: ... of attention heads divided by 2                 `long_factor` (`list[float]`, *optional*):                    ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `low_freq_factor`

Occurrences: 1

Context: ... of attention heads divided by 2                 `low_freq_factor` (`float`, *optional*):                     Only ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "my_new_model"     keys_to_ignore_at_inference ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_my_new_model.py_docs.md)

### `modular_my_new_model`

Occurrences: 2

Context: ...ally generated from examples/modular-transformers/modular_my_new_model.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_my_new_model.py_docs.md)

### `my_new_model`

Occurrences: 5

Context: ...tion to that of the MyNewModel-7B.     e.g. [meta-my_new_model/MyNewModel-2-7b-hf](https://huggingface.co/meta-m...

[View in documentation](configuration_my_new_model.py_docs.md)

### `new_param`

Occurrences: 3

Context: ...,         head_dim: Optional[int] = None,         new_param=0,         **kwargs,     ):         self.vocab_si...

[View in documentation](configuration_my_new_model.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_my_new_model.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_my_new_model.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 3

Context: ...inal maximum pre-trained length.                 `original_max_position_embeddings` (`int`, *optional*):                     Used wi...

[View in documentation](configuration_my_new_model.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             Padding token id...

[View in documentation](configuration_my_new_model.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...my_new_model"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](configuration_my_new_model.py_docs.md)

### `perf_train_gpu_many`

Occurrences: 1

Context: ...nt](https://huggingface.co/docs/transformers/main/perf_train_gpu_many#tensor-parallelism) to             understand mor...

[View in documentation](configuration_my_new_model.py_docs.md)

### `pretraining_tp`

Occurrences: 4

Context: ...o 2):             End of stream token id.         pretraining_tp (`int`, *optional*, defaults to 1):             E...

[View in documentation](configuration_my_new_model.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_my_new_model.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class MyNewModelConfig...

[View in documentation](configuration_my_new_model.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ..._word_embeddings: Optional[bool] = False,         rope_parameters: Optional[RopeParameters | dict[RopeParameters]] ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `rope_scaling`

Occurrences: 5

Context: ...  The base period of the RoPE embeddings.         rope_scaling (`Dict`, *optional*):             Dictionary cont...

[View in documentation](configuration_my_new_model.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_theta (`float`, *optional*, defaults to 10000.0):      ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ....             Expected contents:                 `rope_type` (`str`):                     The sub-variant of ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...del`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_my_new_model.py_docs.md)

### `short_factor`

Occurrences: 1

Context: ...f unspecified, it defaults to 1.                 `short_factor` (`list[float]`, *optional*):                    ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class MyNewModelConfig(PreTrainedConfig):     r...

[View in documentation](configuration_my_new_model.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...github.com/pytorch/pytorch/issues/76232).         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...was automatically generated from examples/modular-transformers/modular_my_new_model.py. #               Do NOT e...

[View in documentation](configuration_my_new_model.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_my_new_model.py_docs.md)

### `typing`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_my_new_model.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...to `False`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers...

[View in documentation](configuration_my_new_model.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_my_new_model.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_my_new_model.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_my_new_model.py_docs.md)

