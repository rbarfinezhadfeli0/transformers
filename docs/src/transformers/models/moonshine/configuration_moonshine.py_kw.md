# Keywords: configuration_moonshine.py

**File**: `src/transformers/models/moonshine/configuration_moonshine.py`
**Keywords extracted**: 54

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_moonshine.py_docs.md)

### `MoonshineConfig`

Occurrences: 4

Context: ...onfig_validation, standardize_rope_params   class MoonshineConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_moonshine.py_docs.md)

### `MoonshineModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`MoonshineModel`]. It is used to instantiate a Moonshine     mode...

[View in documentation](configuration_moonshine.py_docs.md)

### `Optional`

Occurrences: 24

Context: ...imitations under the License.  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_moonshine.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_moonshine.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_moonshine.py_docs.md)

### `UsefulSensors`

Occurrences: 3

Context: ...milar configuration to that of the Moonshine     [UsefulSensors/moonshine-tiny](https://huggingface.co/UsefulSens...

[View in documentation](configuration_moonshine.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ers": "encoder_num_hidden_layers",     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_moonshine.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...del is used as an encoder/decoder or not.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_moonshine.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_moonshine.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_key_value_heads": "encoder_num_k...

[View in documentation](configuration_moonshine.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         bos_token_id (`int`, *optional*, defaults to 1):             D...

[View in documentation](configuration_moonshine.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License.  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_moonshine.py_docs.md)

### `decoder_hidden_act`

Occurrences: 4

Context: ...tion (function or string) in the encoder.         decoder_hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_moonshine.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...pt|>" token, which is automatically used when no `decoder_input_ids`             are provided to the `generate` funct...

[View in documentation](configuration_moonshine.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 7

Context: ...tention layer in the Transformer encoder.         decoder_num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_moonshine.py_docs.md)

### `decoder_num_hidden_layers`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         decoder_num_hidden_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_moonshine.py_docs.md)

### `decoder_num_key_value_heads`

Occurrences: 8

Context: ...ult to             `num_attention_heads`.         decoder_num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_moonshine.py_docs.md)

### `decoder_start_token_id`

Occurrences: 6

Context: ...zer for initializing all weight matrices.         decoder_start_token_id (`int`, *optional*, defaults to 1):             C...

[View in documentation](configuration_moonshine.py_docs.md)

### `encoder_hidden_act`

Occurrences: 4

Context: ...     optimized attention implementations.         encoder_hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_moonshine.py_docs.md)

### `encoder_num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer decoder.         encoder_num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_moonshine.py_docs.md)

### `encoder_num_hidden_layers`

Occurrences: 5

Context: ...    Dimension of the MLP representations.         encoder_num_hidden_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_moonshine.py_docs.md)

### `encoder_num_key_value_heads`

Occurrences: 9

Context: ...tention layer in the Transformer decoder.         encoder_num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_moonshine.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... Denotes beginning of sequences token id.         eos_token_id (`int`, *optional*, defaults to 2):             D...

[View in documentation](configuration_moonshine.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...uration     >>> configuration = MoonshineConfig().from_pretrained("UsefulSensors/moonshine-tiny")      >>> # Initia...

[View in documentation](configuration_moonshine.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...` passed when calling [`MoonshineModel`].         hidden_size (`int`, *optional*, defaults to 288):            ...

[View in documentation](configuration_moonshine.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_moonshine.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`MoonshineModel`].         ...

[View in documentation](configuration_moonshine.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 1152):           ...

[View in documentation](configuration_moonshine.py_docs.md)

### `is_encoder_decoder`

Occurrences: 6

Context: ...nd keys which will have rotary embedding.         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_moonshine.py_docs.md)

### `key_value`

Occurrences: 2

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_moonshine.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...nfig     ```"""      model_type = "moonshine"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_moonshine.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_moonshine.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "moonshine"     keys_to_ignore_at_inference = [...

[View in documentation](configuration_moonshine.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_moonshine.py_docs.md)

### `modular_moonshine`

Occurrences: 2

Context: ... generated from src/transformers/models/moonshine/modular_moonshine.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_moonshine.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...it is not specified, will default to             `num_attention_heads`.         decoder_num_key_value_heads (`int`, *op...

[View in documentation](configuration_moonshine.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...n_heads": "encoder_num_attention_heads",         "num_hidden_layers": "encoder_num_hidden_layers",     }      def __i...

[View in documentation](configuration_moonshine.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "num_key_value_heads": "encoder_num_key_value_heads",         "num_att...

[View in documentation](configuration_moonshine.py_docs.md)

### `pad_head_dim_to_multiple_of`

Occurrences: 4

Context: ...           `decoder_num_attention_heads`.         pad_head_dim_to_multiple_of (`int`, *optional*):             Pad head dimensi...

[View in documentation](configuration_moonshine.py_docs.md)

### `partial_rotary_factor`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         partial_rotary_factor (`float`, *optional*, defaults to 0.9):          ...

[View in documentation](configuration_moonshine.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...= "moonshine"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_key_value_he...

[View in documentation](configuration_moonshine.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params   class MoonshineConfig(...

[View in documentation](configuration_moonshine.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...lues attentions (not used by all models).         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_moonshine.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_moonshine.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_moonshine.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params   class MoonshineConfig(PreTrainedConfig):     r"...

[View in documentation](configuration_moonshine.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/moonshine/modular_moonshine.py. #         ...

[View in documentation](configuration_moonshine.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         dec...

[View in documentation](configuration_moonshine.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_moonshine.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...rocess depending on             the task.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_moonshine.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 32768):          ...

[View in documentation](configuration_moonshine.py_docs.md)

