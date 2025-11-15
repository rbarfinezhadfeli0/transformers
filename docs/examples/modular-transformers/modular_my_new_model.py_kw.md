# Keywords: modular_my_new_model.py

**File**: `examples/modular-transformers/modular_my_new_model.py`
**Keywords extracted**: 52

---

## Keyword Index

### `CodeLlama`

Occurrences: 1

Context: ...2048 tokens,             MyNewModel 2 up to 4096, CodeLlama up to 16384.         initializer_range (`float`, ...

[View in documentation](modular_my_new_model.py_docs.md)

### `LlamaConfig`

Occurrences: 2

Context: ...nsformers.models.llama.configuration_llama import LlamaConfig   # Example where we only want to only add a new ...

[View in documentation](modular_my_new_model.py_docs.md)

### `MyNewModel`

Occurrences: 8

Context: ...[`MyNewModelModel`]. It is used to instantiate an MyNewModel     model according to the specified arguments, d...

[View in documentation](modular_my_new_model.py_docs.md)

### `MyNewModelConfig`

Occurrences: 3

Context: ...y add a new config argument and new arg doc class MyNewModelConfig(LlamaConfig):     r"""     This is the configurat...

[View in documentation](modular_my_new_model.py_docs.md)

### `MyNewModelModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`MyNewModelModel`]. It is used to instantiate an MyNewModel     mo...

[View in documentation](modular_my_new_model.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...-7b-hf)      Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. R...

[View in documentation](modular_my_new_model.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...iguration = model.config     ```     """      def __init__(self, mlp_bias=True, new_param=0, **super_kwargs)...

[View in documentation](modular_my_new_model.py_docs.md)

### `attention_bias`

Occurrences: 1

Context: ... to high frequency components of the RoPE         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_my_new_model.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_my_new_model.py_docs.md)

### `attention_factor`

Occurrences: 1

Context: ...                    pretraining.                 `attention_factor` (`float`, *optional*):                     Used ...

[View in documentation](modular_my_new_model.py_docs.md)

### `beta_fast`

Occurrences: 1

Context: ...ld to infer the suggested value.                 `beta_fast` (`float`, *optional*):                     Only ...

[View in documentation](modular_my_new_model.py_docs.md)

### `beta_slow`

Occurrences: 1

Context: ... unspecified, it defaults to 32.                 `beta_slow` (`float`, *optional*):                     Only ...

[View in documentation](modular_my_new_model.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...optional*):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 1):             B...

[View in documentation](modular_my_new_model.py_docs.md)

### `configuration_llama`

Occurrences: 1

Context: ...from transformers.models.llama.configuration_llama import LlamaConfig   # Example where we only want...

[View in documentation](modular_my_new_model.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         h...

[View in documentation](modular_my_new_model.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2):             E...

[View in documentation](modular_my_new_model.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...  Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers.         head_dim (`int`...

[View in documentation](modular_my_new_model.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...j and gate_proj layers in the MLP layers.         head_dim (`int`, *optional*):             The attention he...

[View in documentation](modular_my_new_model.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...ult to             `num_attention_heads`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_my_new_model.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...` passed when calling [`MyNewModelModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_my_new_model.py_docs.md)

### `high_freq_factor`

Occurrences: 1

Context: ...frequency components of the RoPE                 `high_freq_factor` (`float`, *optional*):                     Only ...

[View in documentation](modular_my_new_model.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...odel 2 up to 4096, CodeLlama up to 16384.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_my_new_model.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`MyNewModelModel`]         ...

[View in documentation](modular_my_new_model.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 11008):          ...

[View in documentation](modular_my_new_model.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*): ...

[View in documentation](modular_my_new_model.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_my_new_model.py_docs.md)

### `long_factor`

Occurrences: 1

Context: ... of attention heads divided by 2                 `long_factor` (`list[float]`, *optional*):                    ...

[View in documentation](modular_my_new_model.py_docs.md)

### `low_freq_factor`

Occurrences: 1

Context: ... of attention heads divided by 2                 `low_freq_factor` (`float`, *optional*):                     Only ...

[View in documentation](modular_my_new_model.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_my_new_model.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_my_new_model.py_docs.md)

### `my_new_model`

Occurrences: 4

Context: ...tion to that of the MyNewModel-7B.     e.g. [meta-my_new_model/MyNewModel-2-7b-hf](https://huggingface.co/meta-m...

[View in documentation](modular_my_new_model.py_docs.md)

### `new_param`

Occurrences: 3

Context: ...``     """      def __init__(self, mlp_bias=True, new_param=0, **super_kwargs):         super().__init__(self...

[View in documentation](modular_my_new_model.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_my_new_model.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_my_new_model.py_docs.md)

### `num_key_value_heads`

Occurrences: 3

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](modular_my_new_model.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 3

Context: ...inal maximum pre-trained length.                 `original_max_position_embeddings` (`int`, *optional*):                     Used wi...

[View in documentation](modular_my_new_model.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*):             Padding token id...

[View in documentation](modular_my_new_model.py_docs.md)

### `perf_train_gpu_many`

Occurrences: 1

Context: ...nt](https://huggingface.co/docs/transformers/main/perf_train_gpu_many#tensor-parallelism) to             understand mor...

[View in documentation](modular_my_new_model.py_docs.md)

### `pretraining_tp`

Occurrences: 1

Context: ...o 2):             End of stream token id.         pretraining_tp (`int`, *optional*, defaults to 1):             E...

[View in documentation](modular_my_new_model.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_my_new_model.py_docs.md)

### `rope_scaling`

Occurrences: 1

Context: ...  The base period of the RoPE embeddings.         rope_scaling (`Dict`, *optional*):             Dictionary cont...

[View in documentation](modular_my_new_model.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...         Whether to tie weight embeddings         rope_theta (`float`, *optional*, defaults to 10000.0):      ...

[View in documentation](modular_my_new_model.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ....             Expected contents:                 `rope_type` (`str`):                     The sub-variant of ...

[View in documentation](modular_my_new_model.py_docs.md)

### `short_factor`

Occurrences: 1

Context: ...f unspecified, it defaults to 1.                 `short_factor` (`list[float]`, *optional*):                    ...

[View in documentation](modular_my_new_model.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ... def __init__(self, mlp_bias=True, new_param=0, **super_kwargs):         super().__init__(self, **super_kwargs) ...

[View in documentation](modular_my_new_model.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...github.com/pytorch/pytorch/issues/76232).         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_my_new_model.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...from transformers.models.llama.configuration_llama import LlamaConf...

[View in documentation](modular_my_new_model.py_docs.md)

### `transformers.models.llama.configuration_llama`

Occurrences: 1

Context: ...from transformers.models.llama.configuration_llama import LlamaConfig   # Example where we only want...

[View in documentation](modular_my_new_model.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_my_new_model.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...to `False`):             Whether to use a bias in up_proj, down_proj and gate_proj layers in the MLP layers...

[View in documentation](modular_my_new_model.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_my_new_model.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](modular_my_new_model.py_docs.md)

