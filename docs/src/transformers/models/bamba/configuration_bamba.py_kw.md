# Keywords: configuration_bamba.py

**File**: `src/transformers/models/bamba/configuration_bamba.py`
**Keywords extracted**: 63

---

## Keyword Index

### `BambaConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class BambaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_bamba.py_docs.md)

### `BambaModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`BambaModel`]. It is used to instantiate a     BambaModel mod...

[View in documentation](configuration_bamba.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 IBM and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_bamba.py_docs.md)

### `Optional`

Occurrences: 30

Context: ..."Bamba model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_bamba.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_bamba.py_docs.md)

### `RopeParameters`

Occurrences: 3

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_bamba.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ermediate % mamba_n_heads != 0:             raise ValueError("mamba_n_heads must divide mamba_expand * hidden_...

[View in documentation](configuration_bamba.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_bamba.py_docs.md)

### `attention_bias`

Occurrences: 1

Context: ...ttention_dropout = attention_dropout         self.attention_bias = False         self.mlp_bias = False          # ...

[View in documentation](configuration_bamba.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... Max cached sequence length for the model         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_bamba.py_docs.md)

### `attn_layer_indices`

Occurrences: 6

Context: ...ut ratio for the attention probabilities.         attn_layer_indices (`list`, *optional*):             Specifies the l...

[View in documentation](configuration_bamba.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...             The id of the padding token.         bos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_bamba.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_bamba.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_bamba.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class BambaConfig(PreTrainedConfig): ...

[View in documentation](configuration_bamba.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...it is not specified, will default to `8`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_bamba.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...model has an output word embedding layer.         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_bamba.py_docs.md)

### `in_proj`

Occurrences: 1

Context: ...o use bias in the input and output projections (["in_proj", "out_proj"]) of the mamba mixer block         z...

[View in documentation](configuration_bamba.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...tion (function or string) in the decoder.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_bamba.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`BambaModel`]         tie_w...

[View in documentation](configuration_bamba.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 14336):          ...

[View in documentation](configuration_bamba.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         num_logits_to_keep (`int` or `None...

[View in documentation](configuration_bamba.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_bamba.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...mbeddings`.     """      model_type = "bamba"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_bamba.py_docs.md)

### `layers_block_type`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def layers_block_type(self):         return [             "attention" i...

[View in documentation](configuration_bamba.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class B...

[View in documentation](configuration_bamba.py_docs.md)

### `mamba_chunk_size`

Occurrences: 4

Context: ... to determine the mamba intermediate size         mamba_chunk_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_bamba.py_docs.md)

### `mamba_conv_bias`

Occurrences: 4

Context: ... the sequence when doing prefill/training         mamba_conv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_bamba.py_docs.md)

### `mamba_d_conv`

Occurrences: 4

Context: ...e dimension the mamba state space latents         mamba_d_conv (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_bamba.py_docs.md)

### `mamba_d_head`

Occurrences: 7

Context: ...amba heads used in the v2 implementation.         mamba_d_head (`int`, *optional*, defaults to `"auto"`):       ...

[View in documentation](configuration_bamba.py_docs.md)

### `mamba_d_state`

Occurrences: 4

Context: ...mba groups used in the v2 implementation.         mamba_d_state (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_bamba.py_docs.md)

### `mamba_expand`

Occurrences: 6

Context: ... The size of the mamba convolution kernel         mamba_expand (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_bamba.py_docs.md)

### `mamba_intermediate`

Occurrences: 4

Context: ...ta)         rope_config_validation(self)          mamba_intermediate = mamba_expand * hidden_size          if mamba_in...

[View in documentation](configuration_bamba.py_docs.md)

### `mamba_n_groups`

Occurrences: 4

Context: ...            Head embedding dimension size         mamba_n_groups (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_bamba.py_docs.md)

### `mamba_n_heads`

Occurrences: 8

Context: ...contain values at most num_hidden_layers.         mamba_n_heads (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_bamba.py_docs.md)

### `mamba_proj_bias`

Occurrences: 4

Context: ...nvolution layer of the mamba mixer block.         mamba_proj_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_bamba.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...   The id of the "end-of-sequence" token.         max_position_embeddings (`int`, *optional*, defaults to 262144):         ...

[View in documentation](configuration_bamba.py_docs.md)

### `mlp_bias`

Occurrences: 1

Context: ...         self.attention_bias = False         self.mlp_bias = False          # for backward compatibility    ...

[View in documentation](configuration_bamba.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...th longer `max_position_embeddings`.     """      model_type = "bamba"     keys_to_ignore_at_inference = ["pas...

[View in documentation](configuration_bamba.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_bamba.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_bamba.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_bamba.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_bamba.py_docs.md)

### `num_logits_to_keep`

Occurrences: 6

Context: ...    relevant if `config.is_decoder=True`.         num_logits_to_keep (`int` or `None`, *optional*, defaults to 1):    ...

[View in documentation](configuration_bamba.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...in the input and output projections (["in_proj", "out_proj"]) of the mamba mixer block         z_loss_coeffi...

[View in documentation](configuration_bamba.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...mory footprint             significantly.         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_bamba.py_docs.md)

### `partial_rotary_factor`

Occurrences: 1

Context: ...ble, otherwise use `rope_parameters`         self.partial_rotary_factor = 0.5         rope_scaling = kwargs.pop("rope_sca...

[View in documentation](configuration_bamba.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...ype = "bamba"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_bamba.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_bamba.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_bamba.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...d to control logit growth during training         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_bamba.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...ndices = attn_layer_indices         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_bamba.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_bamba.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_bamba.py_docs.md)

### `tie_word_embeddings`

Occurrences: 6

Context: ...s_ids` passed when calling [`BambaModel`]         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_bamba.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_bamba.py_docs.md)

### `typing`

Occurrences: 1

Context: ...he License. """Bamba model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_bamba.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_bamba.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 128000):         ...

[View in documentation](configuration_bamba.py_docs.md)

### `z_loss_coefficient`

Occurrences: 4

Context: ...j", "out_proj"]) of the mamba mixer block         z_loss_coefficient (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_bamba.py_docs.md)

