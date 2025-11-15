# Keywords: configuration_fuyu.py

**File**: `src/transformers/models/fuyu/configuration_fuyu.py`
**Keywords extracted**: 54

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class F...

[View in documentation](configuration_fuyu.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 2

Context: ...s from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_fuyu.py_docs.md)

### `FuyuConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class FuyuConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_fuyu.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 Adept AI and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_fuyu.py_docs.md)

### `Optional`

Occurrences: 25

Context: ...""Fuyu model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_fuyu.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_fuyu.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_fuyu.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_fuyu.py_docs.md)

### `attention_dropout`

Occurrences: 6

Context: ...er applying the MLP to the hidden states.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_fuyu.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...           The id of the *padding* token.         bos_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_fuyu.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_fuyu.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ... id of the *beginning-of-sequence* token.         eos_token_id (`Union[int, list[int]]`, *optional*, defaults to...

[View in documentation](configuration_fuyu.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class FuyuConfig(PreTrainedConfig):  ...

[View in documentation](configuration_fuyu.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...tention layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_fuyu.py_docs.md)

### `hidden_dropout`

Occurrences: 6

Context: ...d Keys after projecting the hidden states         hidden_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_fuyu.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...` passed when calling [`FuyuForCausalLM`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_fuyu.py_docs.md)

### `image_size`

Occurrences: 4

Context: ... that this model might ever be used with.         image_size (`int`, *optional*, defaults to 300):            ...

[View in documentation](configuration_fuyu.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...to set multiple *end-of-sequence* tokens.         image_token_id (`int`, *optional*, defaults to 71011):          ...

[View in documentation](configuration_fuyu.py_docs.md)

### `initializer_range`

Occurrences: 6

Context: ...      The input image number of channels.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_fuyu.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`FuyuForCausalLM`]         ...

[View in documentation](configuration_fuyu.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 16384):          ...

[View in documentation](configuration_fuyu.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`. Whether to tie weight embeddings         t...

[View in documentation](configuration_fuyu.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...    sub_configs = {"text_config": AutoConfig}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_fuyu.py_docs.md)

### `layer_norm_eps`

Occurrences: 6

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_fuyu.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_fuyu.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 16384):          ...

[View in documentation](configuration_fuyu.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = FuyuConfig()     ```"""      model_type = "fuyu"     sub_configs = {"text_config": AutoCo...

[View in documentation](configuration_fuyu.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_fuyu.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_fuyu.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...t vision transformer encoding patch size.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_fuyu.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 36):             ...

[View in documentation](configuration_fuyu.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...d keys which will have rotary embedding.          pad_token_id (`int`, *optional*):             The id of the *p...

[View in documentation](configuration_fuyu.py_docs.md)

### `partial_rotary_factor`

Occurrences: 6

Context: ...tio after computing the attention scores.         partial_rotary_factor (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_fuyu.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...: AutoConfig}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_fuyu.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...o 300):             The input image size.         patch_size (`int`, *optional*, defaults to 30):             ...

[View in documentation](configuration_fuyu.py_docs.md)

### `qk_layernorm`

Occurrences: 6

Context: ...   with longer `max_position_embeddings`.         qk_layernorm (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_fuyu.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_fuyu.py_docs.md)

### `rope_parameters`

Occurrences: 7

Context: ...ether to tie input and output embeddings.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_fuyu.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...e_token_id = image_token_id         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_fuyu.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_fuyu.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging from ..auto import C...

[View in documentation](configuration_fuyu.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...uConfig()     ```"""      model_type = "fuyu"     sub_configs = {"text_config": AutoConfig}     keys_to_ignore_...

[View in documentation](configuration_fuyu.py_docs.md)

### `text_config`

Occurrences: 9

Context: ...   The id of the image placeholder token.         text_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](configuration_fuyu.py_docs.md)

### `text_model_type`

Occurrences: 2

Context: ...ing the text model with default values.")         text_model_type = text_config.get("model_type", "persimmon")     ...

[View in documentation](configuration_fuyu.py_docs.md)

### `tie_word_embeddings`

Occurrences: 6

Context: ...r=True`. Whether to tie weight embeddings         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_fuyu.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...e `language``[`Aut`].      ```python     >>> from transformers import FuyuConfig      >>> # Initializing a Fuyu ...

[View in documentation](configuration_fuyu.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_fuyu.py_docs.md)

### `typing`

Occurrences: 1

Context: ...the License. """Fuyu model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_fuyu.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_fuyu.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 262144):         ...

[View in documentation](configuration_fuyu.py_docs.md)

