# Keywords: configuration_moshi.py

**File**: `src/transformers/models/moshi/configuration_moshi.py`
**Keywords extracted**: 70

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...ort logging from ..auto.configuration_auto import AutoConfig   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_moshi.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Meta AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_moshi.py_docs.md)

### `MoshiConfig`

Occurrences: 7

Context: ...embeddings=tie_word_embeddings, **kwargs)   class MoshiConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_moshi.py_docs.md)

### `MoshiDecoder`

Occurrences: 2

Context: ...lts to 32000):             Vocabulary size of the MoshiDecoder model. Defines the number of different tokens tha...

[View in documentation](configuration_moshi.py_docs.md)

### `MoshiDepthConfig`

Occurrences: 6

Context: ...g   logger = logging.get_logger(__name__)   class MoshiDepthConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_moshi.py_docs.md)

### `MoshiDepthDecoder`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`MoshiDepthDecoder`]. It is used to instantiate a     Moshi depth de...

[View in documentation](configuration_moshi.py_docs.md)

### `MoshiForConditionalGeneration`

Occurrences: 4

Context: ...ers import (     ...     MoshiConfig,     ...     MoshiForConditionalGeneration,     ... )      >>> configuration = MoshiConfig()...

[View in documentation](configuration_moshi.py_docs.md)

### `MoshiModel`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`MoshiModel`]. It is used to instantiate a     Moshi model ac...

[View in documentation](configuration_moshi.py_docs.md)

### `Optional`

Occurrences: 19

Context: ..."Moshi model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_moshi.py_docs.md)

### `PreTrainedConfig`

Occurrences: 11

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_moshi.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_moshi.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ut         if ffn_dim % 2 == 1:             raise ValueError(f"`ffn_dim={ffn_dim}` must be even.")         sel...

[View in documentation](configuration_moshi.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size=32000,         ...

[View in documentation](configuration_moshi.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...e. If not specified, will default to `8`.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_moshi.py_docs.md)

### `audio_codes`

Occurrences: 2

Context: ...okens that can be             represented by the `audio_codes` passed when calling the Moshi models.         ma...

[View in documentation](configuration_moshi.py_docs.md)

### `audio_encoder_config`

Occurrences: 15

Context: ...f keyword arguments. Notably:                 - **audio_encoder_config** ([`PreTrainedConfig`], *optional*) -- An instan...

[View in documentation](configuration_moshi.py_docs.md)

### `audio_encoder_model_type`

Occurrences: 2

Context: ... = kwargs.pop("audio_encoder_config", {})         audio_encoder_model_type = audio_encoder_config.pop("model_type", "mimi") ...

[View in documentation](configuration_moshi.py_docs.md)

### `audio_vocab_size`

Occurrences: 11

Context: ...d, will default to `num_attention_heads`.         audio_vocab_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_moshi.py_docs.md)

### `codebook_size`

Occurrences: 1

Context: ...ab_size = (             self.audio_encoder_config.codebook_size if audio_vocab_size is None else audio_vocab_size...

[View in documentation](configuration_moshi.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...e_params from ...utils import logging from ..auto.configuration_auto import AutoConfig   logger = logging.get_logger(_...

[View in documentation](configuration_moshi.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_moshi.py_docs.md)

### `depth__config`

Occurrences: 1

Context: ...nes the audio encoder config.                 - **depth__config** ([`PreTrainedConfig`], *optional*) -- An instan...

[View in documentation](configuration_moshi.py_docs.md)

### `depth_decoder_config`

Occurrences: 6

Context: ...b_configs = {"audio_encoder_config": AutoConfig, "depth_decoder_config": MoshiDepthConfig}      def __init__(         se...

[View in documentation](configuration_moshi.py_docs.md)

### `ffn_dim`

Occurrences: 14

Context: ...ut ratio for the attention probabilities.         ffn_dim (`int`, *optional*, defaults to 5632):           ...

[View in documentation](configuration_moshi.py_docs.md)

### `for_model`

Occurrences: 1

Context: ...)          self.audio_encoder_config = AutoConfig.for_model(audio_encoder_model_type, **audio_encoder_config)...

[View in documentation](configuration_moshi.py_docs.md)

### `from_audio_encoder_config`

Occurrences: 1

Context: ...er_config.sampling_rate      @classmethod     def from_audio_encoder_config(         cls,         audio_encoder_config: PreTr...

[View in documentation](configuration_moshi.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...trained folder     >>> moshi_config = MoshiConfig.from_pretrained("kmhf/hf-moshiko")     >>> model = MoshiForCondit...

[View in documentation](configuration_moshi.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_auto import AutoConfig   logger = logging.get_logger(__name__)   class MoshiDepthConfig(PreTrainedConf...

[View in documentation](configuration_moshi.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...function or string) in the depth decoder.         head_dim (`int`, *optional*, defaults to `hidden_size // n...

[View in documentation](configuration_moshi.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...just in case (e.g., 512 or 1024 or 2048).         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_moshi.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ...assed when calling [`MoshiDepthDecoder`].         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_moshi.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...            The attention head dimension.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_moshi.py_docs.md)

### `input_size`

Occurrences: 5

Context: ...nd the pooler layer of the depth decoder.         input_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_moshi.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...okens that can be             represented by the `inputs_ids` passed when calling [`MoshiDepthDecoder`].      ...

[View in documentation](configuration_moshi.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...all models). Only             relevant if `config.is_decoder=True`.         sliding_window (`int`, *optional*,...

[View in documentation](configuration_moshi.py_docs.md)

### `key_value`

Occurrences: 2

Context: ...`, *optional*):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_moshi.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 2

Context: ...ig     ```"""      model_type = "moshi_depth"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_moshi.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging from ..auto.configuration_auto import AutoConfig ...

[View in documentation](configuration_moshi.py_docs.md)

### `max_position_embeddings`

Occurrences: 9

Context: ...es` passed when calling the Moshi models.         max_position_embeddings (`int`, *optional*, defaults to 9):             T...

[View in documentation](configuration_moshi.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "moshi_depth"     keys_to_ignore_at_inference =...

[View in documentation](configuration_moshi.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_moshi.py_docs.md)

### `moshi_config`

Occurrences: 2

Context: ...g model and config from pretrained folder     >>> moshi_config = MoshiConfig.from_pretrained("kmhf/hf-moshiko") ...

[View in documentation](configuration_moshi.py_docs.md)

### `moshi_depth`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "moshi_depth"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_moshi.py_docs.md)

### `num_attention_heads`

Occurrences: 18

Context: ...          Number of depth decoder layers.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_moshi.py_docs.md)

### `num_codebooks`

Occurrences: 15

Context: ...lon used by the rms normalization layers.         num_codebooks (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_moshi.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...ct the main decoder to the depth decoder.         num_hidden_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_moshi.py_docs.md)

### `num_key_value_heads`

Occurrences: 14

Context: ...tention layer in the depth decoder block.         num_key_value_heads (`int`, *optional*):             This is the numb...

[View in documentation](configuration_moshi.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ..."moshi_depth"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](configuration_moshi.py_docs.md)

### `pretrained`

Occurrences: 1

Context: ...oshiko")      >>> # loading model and config from pretrained folder     >>> moshi_config = MoshiConfig.from_pr...

[View in documentation](configuration_moshi.py_docs.md)

### `rms_norm_eps`

Occurrences: 8

Context: ...in the depth decoder block. Must be even.         rms_norm_eps (`float`, *optional*, defaults to 1e-08):        ...

[View in documentation](configuration_moshi.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_moshi.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...just in case (e.g., 512 or 1024 or 2048).         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_moshi.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...m_codebooks = num_codebooks         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_moshi.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_moshi.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...word_embeddings, **kwargs)      @property     def sampling_rate(self):         return self.audio_encoder_config.s...

[View in documentation](configuration_moshi.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ... model, including its configuration     >>> model.save_pretrained("kmhf/hf-moshiko")      >>> # loading model and c...

[View in documentation](configuration_moshi.py_docs.md)

### `sliding_window`

Occurrences: 8

Context: ...    relevant if `config.is_decoder=True`.         sliding_window (`int`, *optional*, defaults to 8):             S...

[View in documentation](configuration_moshi.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging from ..auto.configur...

[View in documentation](configuration_moshi.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     sub_configs = {"audio_encoder_config": AutoConfig, "depth_dec...

[View in documentation](configuration_moshi.py_docs.md)

### `tie_word_embeddings`

Occurrences: 8

Context: ... audio codebooks for each audio channels.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_moshi.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...        audio_encoder_config=audio_encoder_config.to_dict(),             **kwargs,         )   __all__ = ["...

[View in documentation](configuration_moshi.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...config.      Example:      ```python     >>> from transformers import (     ...     MoshiDepthConfig,     ...   ...

[View in documentation](configuration_moshi.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         use...

[View in documentation](configuration_moshi.py_docs.md)

### `typing`

Occurrences: 1

Context: ...he License. """Moshi model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_moshi.py_docs.md)

### `use_cache`

Occurrences: 8

Context: ...zer for initializing all weight matrices.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_moshi.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_moshi.py_docs.md)

