# Keywords: configuration_dia.py

**File**: `src/transformers/models/dia/configuration_dia.py`
**Keywords extracted**: 59

---

## Keyword Index

### `DiaConfig`

Occurrences: 5

Context: ...der_decoder=is_encoder_decoder, **kwargs)   class DiaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_dia.py_docs.md)

### `DiaDecoder`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`DiaDecoder`]. It is used to instantiate a Dia     decoder ac...

[View in documentation](configuration_dia.py_docs.md)

### `DiaDecoderConfig`

Occurrences: 8

Context: ...(self)         super().__init__(**kwargs)   class DiaDecoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_dia.py_docs.md)

### `DiaEncoder`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`DiaEncoder`]. It is used to instantiate a Dia     encoder ac...

[View in documentation](configuration_dia.py_docs.md)

### `DiaEncoderConfig`

Occurrences: 8

Context: ...g   logger = logging.get_logger(__name__)   class DiaEncoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_dia.py_docs.md)

### `DiaModel`

Occurrences: 6

Context: ...he             `inputs_ids` passed when calling [`DiaModel`].         hidden_act (`str` or `function`, *opti...

[View in documentation](configuration_dia.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The Nari Labs and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_dia.py_docs.md)

### `Optional`

Occurrences: 6

Context: ..."""Dia model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_dia.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_dia.py_docs.md)

### `RopeParameters`

Occurrences: 5

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_dia.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...     """      model_type = "dia_encoder"      def __init__(         self,         max_position_embeddings: i...

[View in documentation](configuration_dia.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...024):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 1026):           ...

[View in documentation](configuration_dia.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_dia.py_docs.md)

### `cross_head_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         cross_head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_dia.py_docs.md)

### `cross_hidden_size`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         cross_hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_dia.py_docs.md)

### `cross_num_attention_heads`

Occurrences: 4

Context: ...    Dimensionality of the attention head.         cross_num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_dia.py_docs.md)

### `cross_num_key_value_heads`

Occurrences: 4

Context: ...mensionality of the cross-attention head.         cross_num_key_value_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_dia.py_docs.md)

### `decoder_config`

Occurrences: 12

Context: ... default `DiaEncoderConfig` will be used.         decoder_config (`DiaDecoderConfig`, *optional*):             Con...

[View in documentation](configuration_dia.py_docs.md)

### `delay_pattern`

Occurrences: 6

Context: ...            Beginning of stream token id.         delay_pattern (`list[int]`, *optional*, defaults to `[0, 8, 9, ...

[View in documentation](configuration_dia.py_docs.md)

### `dia_decoder`

Occurrences: 1

Context: ...-decoder architecture.     """      model_type = "dia_decoder"      def __init__(         self,         max_pos...

[View in documentation](configuration_dia.py_docs.md)

### `dia_encoder`

Occurrences: 1

Context: ...g all weight matrices.     """      model_type = "dia_encoder"      def __init__(         self,         max_pos...

[View in documentation](configuration_dia.py_docs.md)

### `encoder_config`

Occurrences: 9

Context: ...Config`] for more information.      Args:         encoder_config (`DiaEncoderConfig`, *optional*):             Con...

[View in documentation](configuration_dia.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...s to 1025):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_dia.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ..., `"gelu"`,             `"relu"`, `"swish"` and `"gelu_new"` are supported.         rope_parameters (`RopePa...

[View in documentation](configuration_dia.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class DiaEncoderConfig(PreTrainedConf...

[View in documentation](configuration_dia.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...decoder,             **kwargs,         )      def get_text_config(self, *args, **kwargs):         """Defaulting to ...

[View in documentation](configuration_dia.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_dia.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...ts_ids` passed when calling [`DiaModel`].         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_dia.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_dia.py_docs.md)

### `initializer_range`

Occurrences: 12

Context: ...   with longer `max_position_embeddings`.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_dia.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`DiaModel`].         hidden...

[View in documentation](configuration_dia.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...    Dimensionality of the attention head.         intermediate_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_dia.py_docs.md)

### `is_encoder_decoder`

Occurrences: 8

Context: ...lues attentions (not used by all models).         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dia.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...onfig     ```     """      model_type = "dia"     keys_to_ignore_at_inference = ["past_key_values"]     sub_configs = {"encoder...

[View in documentation](configuration_dia.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_dia.py_docs.md)

### `max_position_embeddings`

Occurrences: 10

Context: ...Config`] for more information.      Args:         max_position_embeddings (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_dia.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...or initializing all weight matrices.     """      model_type = "dia_encoder"      def __init__(         self, ...

[View in documentation](configuration_dia.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_dia.py_docs.md)

### `norm_eps`

Occurrences: 12

Context: ...orward) layer in the Transformer encoder.         norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_dia.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_dia.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...`"swish"` and `"gelu_new"` are supported.         num_channels (`int`, *optional*, defaults to 9):             N...

[View in documentation](configuration_dia.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ... that this model might ever be used with.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_dia.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_dia.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...del uses an encoder-decoder architecture.         pad_token_id (`int`, *optional*, defaults to 1025):           ...

[View in documentation](configuration_dia.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..._type = "dia"     keys_to_ignore_at_inference = ["past_key_values"]     sub_configs = {"encoder_config": DiaEncoder...

[View in documentation](configuration_dia.py_docs.md)

### `rope_config_validation`

Occurrences: 3

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_dia.py_docs.md)

### `rope_parameters`

Occurrences: 10

Context: ...`"swish"` and `"gelu_new"` are supported.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_dia.py_docs.md)

### `rope_scaling`

Occurrences: 8

Context: ...r_range = initializer_range         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_dia.py_docs.md)

### `rope_theta`

Occurrences: 10

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_dia.py_docs.md)

### `standardize_rope_params`

Occurrences: 3

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_dia.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     sub_configs = {"encoder_config": DiaEncoderConfig, "decoder_c...

[View in documentation](configuration_dia.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...odels).      Example:      ```python     >>> from transformers import DiaConfig, DiaModel      >>> # Initializin...

[View in documentation](configuration_dia.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 3

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.     """    ...

[View in documentation](configuration_dia.py_docs.md)

### `typing`

Occurrences: 1

Context: ... the License. """Dia model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_dia.py_docs.md)

### `use_cache`

Occurrences: 8

Context: ...zer for initializing all weight matrices.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dia.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...epsilon used by the normalization layers.         vocab_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_dia.py_docs.md)

