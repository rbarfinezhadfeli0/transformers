# Keywords: configuration_zamba.py

**File**: `src/transformers/models/zamba/configuration_zamba.py`
**Keywords extracted**: 59

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2024 Zyphra Technologies and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_zamba.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...  import math  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_zamba.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...amba modules are running on a CUDA device. Raises ValueError if             `True` and kernels are not availab...

[View in documentation](configuration_zamba.py_docs.md)

### `ZambaConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class ZambaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_zamba.py_docs.md)

### `ZambaModel`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`ZambaModel`]. It is used to instantiate a     Zamba model ac...

[View in documentation](configuration_zamba.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size=32000,         ...

[View in documentation](configuration_zamba.py_docs.md)

### `_layers_block_type`

Occurrences: 2

Context: ..._proj_bias          self.layers_block_type = self._layers_block_type(num_hidden_layers, attn_layer_period, attn_layer_...

[View in documentation](configuration_zamba.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...r sequences, but performance may degrade.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_zamba.py_docs.md)

### `attention_head_dim`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         attention_head_dim (`int`, *optional*):             Dimension of the...

[View in documentation](configuration_zamba.py_docs.md)

### `attention_hidden_size`

Occurrences: 6

Context: ... Dimension of the hidden representations.         attention_hidden_size (`int`, *optional*):             Dimension of the...

[View in documentation](configuration_zamba.py_docs.md)

### `attn_layer_offset`

Occurrences: 7

Context: ...rs, we will have a shared attention layer         attn_layer_offset (`int`, *optional*, defaults to 4):             O...

[View in documentation](configuration_zamba.py_docs.md)

### `attn_layer_period`

Occurrences: 7

Context: ...ut ratio for the attention probabilities.         attn_layer_period (`int`, *optional*, defaults to 6):             O...

[View in documentation](configuration_zamba.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...             The id of the padding token.         bos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_zamba.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...amba model configuration"""  import math  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_zamba.py_docs.md)

### `dt_proj`

Occurrences: 1

Context: ...0001):             Minimum clamping value of the `dt_proj.bias` layer initialization.         mamba_conv_bi...

[View in documentation](configuration_zamba.py_docs.md)

### `dt_proj_bias`

Occurrences: 2

Context: ...):             Minimum `time_step` used to bound `dt_proj_bias`.         time_step_max (`float`, *optional*, def...

[View in documentation](configuration_zamba.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_zamba.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class ZambaConfig(PreTrainedConfig): ...

[View in documentation](configuration_zamba.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...mber of mamba heads for each mamba layer.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_zamba.py_docs.md)

### `hidden_mamba_act`

Occurrences: 4

Context: ...tion (function or string) in the decoder.         hidden_mamba_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_zamba.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ... model has a output word embedding layer.         hidden_size (`int`, *optional*, defaults to 3712):           ...

[View in documentation](configuration_zamba.py_docs.md)

### `in_proj`

Occurrences: 1

Context: ...o use bias in the input and output projections (["in_proj", "out_proj"]) of the mamba mixer block      """ ...

[View in documentation](configuration_zamba.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... (function or string) in the mamba layer.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_zamba.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`ZambaModel`]         tie_w...

[View in documentation](configuration_zamba.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...ons of the inputs to the Attention layer.         intermediate_size (`int`, *optional*, defaults to 14848):          ...

[View in documentation](configuration_zamba.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         num_logits_to_keep (`int` or `None...

[View in documentation](configuration_zamba.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...efaults to 16):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_zamba.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...ixer block      """      model_type = "zamba"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_zamba.py_docs.md)

### `layers_block_type`

Occurrences: 1

Context: ...f.mamba_proj_bias = mamba_proj_bias          self.layers_block_type = self._layers_block_type(num_hidden_layers, attn...

[View in documentation](configuration_zamba.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class Z...

[View in documentation](configuration_zamba.py_docs.md)

### `mamba_conv_bias`

Occurrences: 4

Context: ... the `dt_proj.bias` layer initialization.         mamba_conv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_zamba.py_docs.md)

### `mamba_d_conv`

Occurrences: 4

Context: ...e dimension the mamba state space latents         mamba_d_conv (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_zamba.py_docs.md)

### `mamba_d_state`

Occurrences: 4

Context: ...     `True` and kernels are not available         mamba_d_state (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_zamba.py_docs.md)

### `mamba_dt_rank`

Occurrences: 5

Context: ... to determine the mamba intermediate size         mamba_dt_rank (`Union[int,str]`, *optional*, defaults to `"auto...

[View in documentation](configuration_zamba.py_docs.md)

### `mamba_expand`

Occurrences: 5

Context: ... The size of the mamba convolution kernel         mamba_expand (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_zamba.py_docs.md)

### `mamba_proj_bias`

Occurrences: 4

Context: ...nvolution layer of the mamba mixer block.         mamba_proj_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_zamba.py_docs.md)

### `math`

Occurrences: 3

Context: ... License. """Zamba model configuration"""  import math  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_zamba.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...   The id of the "end-of-sequence" token.         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_zamba.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ut_proj"]) of the mamba mixer block      """      model_type = "zamba"     keys_to_ignore_at_inference = ["pas...

[View in documentation](configuration_zamba.py_docs.md)

### `n_mamba_heads`

Occurrences: 6

Context: ...ttps://huggingface.co/papers/2305.13245).         n_mamba_heads (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_zamba.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...    Number of hidden layers in the model.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_zamba.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 76):             ...

[View in documentation](configuration_zamba.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...ttention head in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_zamba.py_docs.md)

### `num_logits_to_keep`

Occurrences: 6

Context: ...    relevant if `config.is_decoder=True`.         num_logits_to_keep (`int` or `None`, *optional*, defaults to 1):    ...

[View in documentation](configuration_zamba.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...in the input and output projections (["in_proj", "out_proj"]) of the mamba mixer block      """      model_t...

[View in documentation](configuration_zamba.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...mory footprint             significantly.         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_zamba.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...ype = "zamba"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_zamba.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_zamba.py_docs.md)

### `tie_word_embeddings`

Occurrences: 6

Context: ...s_ids` passed when calling [`ZambaModel`]         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_zamba.py_docs.md)

### `time_step`

Occurrences: 2

Context: ...tional*, defaults to 0.001):             Minimum `time_step` used to bound `dt_proj_bias`.         time_step_...

[View in documentation](configuration_zamba.py_docs.md)

### `time_step_floor`

Occurrences: 4

Context: ...`time_step` used to bound `dt_proj_bias`.         time_step_floor (`float`, *optional*, defaults to 0.0001):       ...

[View in documentation](configuration_zamba.py_docs.md)

### `time_step_max`

Occurrences: 4

Context: ...`time_step` used to bound `dt_proj_bias`.         time_step_max (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_zamba.py_docs.md)

### `time_step_min`

Occurrences: 4

Context: ...ult to `math.ceil(self.hidden_size / 16)`         time_step_min (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_zamba.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_zamba.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_zamba.py_docs.md)

### `use_mamba_kernels`

Occurrences: 4

Context: ...     Offset of the shared attention layer         use_mamba_kernels (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_zamba.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_zamba.py_docs.md)

