# Keywords: configuration_jamba.py

**File**: `src/transformers/models/jamba/configuration_jamba.py`
**Keywords extracted**: 57

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...ing=utf-8 # Copyright 2024 AI21 Labs Ltd. and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_jamba.py_docs.md)

### `JambaConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class JambaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_jamba.py_docs.md)

### `JambaModel`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`JambaModel`]. It is used to instantiate a     Jamba model ac...

[View in documentation](configuration_jamba.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...  import math  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_jamba.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...amba modules are running on a CUDA device. Raises ValueError if             `True` and kernels are not availab...

[View in documentation](configuration_jamba.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...num_local_experts": "num_experts",     }      def __init__(         self,         vocab_size=65536,         ...

[View in documentation](configuration_jamba.py_docs.md)

### `_check_supported_offset`

Occurrences: 3

Context: ...tn_layer_offset = attn_layer_offset          self._check_supported_offset("attention", self.attn_layer_period, self.attn_la...

[View in documentation](configuration_jamba.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...r sequences, but performance may degrade.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_jamba.py_docs.md)

### `attn_layer_offset`

Occurrences: 6

Context: ...s, we will have a vanilla attention layer         attn_layer_offset (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_jamba.py_docs.md)

### `attn_layer_period`

Occurrences: 6

Context: ...r index that contains an expert mlp layer         attn_layer_period (`int`, *optional*, defaults to 8):             O...

[View in documentation](configuration_jamba.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_local_experts": "num_experts",  ...

[View in documentation](configuration_jamba.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...             The id of the padding token.         bos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_jamba.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...amba model configuration"""  import math  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_jamba.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_jamba.py_docs.md)

### `expert_layer_offset`

Occurrences: 6

Context: ...many layers, we will have an expert layer         expert_layer_offset (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_jamba.py_docs.md)

### `expert_layer_period`

Occurrences: 6

Context: ...  Number of experts per Sparse MLP layer.         expert_layer_period (`int`, *optional*, defaults to 2):             O...

[View in documentation](configuration_jamba.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class JambaConfig(PreTrainedConfig): ...

[View in documentation](configuration_jamba.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...it is not specified, will default to `8`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_jamba.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ... model has a output word embedding layer.         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_jamba.py_docs.md)

### `in_proj`

Occurrences: 1

Context: ...o use bias in the input and output projections (["in_proj", "out_proj"]) of the mamba mixer block      """ ...

[View in documentation](configuration_jamba.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...tion (function or string) in the decoder.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_jamba.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`JambaModel`]         tie_w...

[View in documentation](configuration_jamba.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 14336):          ...

[View in documentation](configuration_jamba.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         output_router_logits (`bool`, *opt...

[View in documentation](configuration_jamba.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_jamba.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...ixer block      """      model_type = "jamba"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_jamba.py_docs.md)

### `layers_block_type`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def layers_block_type(self):         return [             "attention" i...

[View in documentation](configuration_jamba.py_docs.md)

### `layers_num_experts`

Occurrences: 1

Context: ...m_hidden_layers)         ]      @property     def layers_num_experts(self):         return [             self.num_expe...

[View in documentation](configuration_jamba.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class J...

[View in documentation](configuration_jamba.py_docs.md)

### `mamba_conv_bias`

Occurrences: 4

Context: ...ult to `math.ceil(self.hidden_size / 16)`         mamba_conv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_jamba.py_docs.md)

### `mamba_d_conv`

Occurrences: 4

Context: ...e dimension the mamba state space latents         mamba_d_conv (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_jamba.py_docs.md)

### `mamba_d_state`

Occurrences: 4

Context: ...     `True` and kernels are not available         mamba_d_state (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_jamba.py_docs.md)

### `mamba_dt_rank`

Occurrences: 5

Context: ... to determine the mamba intermediate size         mamba_dt_rank (`Union[int,str]`, *optional*, defaults to `"auto...

[View in documentation](configuration_jamba.py_docs.md)

### `mamba_expand`

Occurrences: 4

Context: ... The size of the mamba convolution kernel         mamba_expand (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_jamba.py_docs.md)

### `mamba_proj_bias`

Occurrences: 4

Context: ...nvolution layer of the mamba mixer block.         mamba_proj_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_jamba.py_docs.md)

### `math`

Occurrences: 3

Context: ... License. """Jamba model configuration"""  import math  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_jamba.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...   The id of the "end-of-sequence" token.         max_position_embeddings (`int`, *optional*, defaults to 262144):         ...

[View in documentation](configuration_jamba.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ut_proj"]) of the mamba mixer block      """      model_type = "jamba"     keys_to_ignore_at_inference = ["pas...

[View in documentation](configuration_jamba.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_jamba.py_docs.md)

### `num_experts`

Occurrences: 6

Context: ...the `top-p` routing             parameter         num_experts (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_jamba.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         num_experts_per_tok (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_jamba.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_jamba.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_jamba.py_docs.md)

### `num_local_experts`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "num_local_experts": "num_experts",     }      def __init__(        ...

[View in documentation](configuration_jamba.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...in the input and output projections (["in_proj", "out_proj"]) of the mamba mixer block      """      model_t...

[View in documentation](configuration_jamba.py_docs.md)

### `output_router_logits`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_jamba.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...  The aux loss factor for the total loss.         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_jamba.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...ype = "jamba"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_local_expert...

[View in documentation](configuration_jamba.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_jamba.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 4

Context: ...liary loss. See [here]() for more details         router_aux_loss_coef (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_jamba.py_docs.md)

### `tie_word_embeddings`

Occurrences: 6

Context: ...s_ids` passed when calling [`JambaModel`]         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_jamba.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_jamba.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_jamba.py_docs.md)

### `use_mamba_kernels`

Occurrences: 4

Context: ...at contains a vanilla attention mlp layer         use_mamba_kernels (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_jamba.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 65536):          ...

[View in documentation](configuration_jamba.py_docs.md)

