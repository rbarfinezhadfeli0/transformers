# Keywords: configuration_falcon_h1.py

**File**: `src/transformers/models/falcon_h1/configuration_falcon_h1.py`
**Keywords extracted**: 74

---

## Keyword Index

### `FalconH1Config`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class FalconH1Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 TII and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...`):             Whether to use RMSNorm instead of LayerNorm in the Mamba block         projectors_bias (`bool...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `Optional`

Occurrences: 41

Context: ...lconH1 model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `RopeParameters`

Occurrences: 3

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ermediate % mamba_n_heads != 0:             raise ValueError("mamba_n_heads must divide mamba_expand * hidden_...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `attention_bias`

Occurrences: 1

Context: ...ttention_dropout = attention_dropout         self.attention_bias = False         self.mlp_bias = False          # ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... Max cached sequence length for the model         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `attention_in_multiplier`

Occurrences: 6

Context: ... scale the output of the attention output         attention_in_multiplier (`float`, *optional*):             The multiplier...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `attention_out_multiplier`

Occurrences: 6

Context: ...sed to scale the output of the key layer.         attention_out_multiplier (`float`, *optional*):             The multiplier...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...             The id of the padding token.         bos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ... layer, the second value is the multiplier of the down_proj layer.         key_multiplier (`float`, *optional...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `embedding_multiplier`

Occurrences: 4

Context: ... used to scale the output of the LM head.         embedding_multiplier (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class FalconH1Config(PreTrainedConfig...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...it is not specified, will default to `8`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ... model has a output word embedding layer.         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `in_proj`

Occurrences: 2

Context: ...o use bias in the input and output projections (["in_proj", "out_proj"]) of the mamba mixer block         m...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...tion (function or string) in the decoder.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`FalconH1Model`]         ti...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 14336):          ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         num_logits_to_keep (`int` or `None...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `key_multiplier`

Occurrences: 6

Context: ...is the multiplier of the down_proj layer.         key_multiplier (`float`, *optional*):             The multiplier...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ... layer.     """      model_type = "falcon_h1"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `layers_block_type`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def layers_block_type(self):         return ["attention" for i in range...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `lm_head_multiplier`

Occurrences: 4

Context: ...ddings. If `None`, no scaling is applied.         lm_head_multiplier (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class F...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mamba_chunk_size`

Occurrences: 4

Context: ... to determine the mamba intermediate size         mamba_chunk_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mamba_conv_bias`

Occurrences: 4

Context: ... the sequence when doing prefill/training         mamba_conv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mamba_d_conv`

Occurrences: 4

Context: ...e dimension the mamba state space latents         mamba_d_conv (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mamba_d_head`

Occurrences: 7

Context: ...amba heads used in the v2 implementation.         mamba_d_head (`int`, *optional*, defaults to `"auto"`):       ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mamba_d_ssm`

Occurrences: 6

Context: ...ut ratio for the attention probabilities.         mamba_d_ssm (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mamba_d_state`

Occurrences: 4

Context: ...mba groups used in the v2 implementation.         mamba_d_state (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mamba_expand`

Occurrences: 6

Context: ... The size of the mamba convolution kernel         mamba_expand (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mamba_intermediate`

Occurrences: 4

Context: ...   self.projectors_bias = projectors_bias         mamba_intermediate = mamba_expand * hidden_size if mamba_d_ssm is No...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mamba_n_groups`

Occurrences: 4

Context: ...           Head embeddding dimension size         mamba_n_groups (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mamba_n_heads`

Occurrences: 8

Context: ...dimension of the SSM state space latents.         mamba_n_heads (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mamba_norm_before_gate`

Occurrences: 4

Context: ...j", "out_proj"]) of the mamba mixer block         mamba_norm_before_gate (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mamba_proj_bias`

Occurrences: 4

Context: ...nvolution layer of the mamba mixer block.         mamba_proj_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mamba_rms_norm`

Occurrences: 4

Context: ...MSNorm before the gate in the Mamba block         mamba_rms_norm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...   The id of the "end-of-sequence" token.         max_position_embeddings (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mlp_bias`

Occurrences: 1

Context: ...         self.attention_bias = False         self.mlp_bias = False          # for backward compatibility    ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `mlp_multipliers`

Occurrences: 6

Context: ... scale the output of the embedding layer.         mlp_multipliers (`list[float]`, *optional*):             The mult...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... the output of the SSM output layer.     """      model_type = "falcon_h1"     keys_to_ignore_at_inference = [...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `num_logits_to_keep`

Occurrences: 6

Context: ...    relevant if `config.is_decoder=True`.         num_logits_to_keep (`int` or `None`, *optional*, defaults to 1):    ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...in the input and output projections (["in_proj", "out_proj"]) of the mamba mixer block         mamba_norm_be...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...mory footprint             significantly.         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...= "falcon_h1"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `projectors_bias`

Occurrences: 4

Context: ...m instead of LayerNorm in the Mamba block         projectors_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...roj", "out_proj"]) of the attention block         rope_parameters (`float`, *optional*):             The scaling va...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...o_keep = num_logits_to_keep         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ... of rotary position embeddings parameters         rope_theta = kwargs.get("rope_theta", 10000.0)         stand...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `ssm_in_multiplier`

Occurrences: 6

Context: ...ed to scale the output of the SSM layers.         ssm_in_multiplier (`float`, *optional*):             The multiplier...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `ssm_multipliers`

Occurrences: 6

Context: ... the output of the attention input layer.         ssm_multipliers (`list[float]`, *optional*):             The mult...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `ssm_out_multiplier`

Occurrences: 6

Context: ... scale the output of the SSM input layer.         ssm_out_multiplier (`float`, *optional*):             The multiplier...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...ds` passed when calling [`FalconH1Model`]         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `typing`

Occurrences: 1

Context: ...License. """FalconH1 model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_falcon_h1.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...dConfig`] for more information.     Args:         vocab_size (`int`, *optional*, defaults to 128000):         ...

[View in documentation](configuration_falcon_h1.py_docs.md)

