# Keywords: configuration_idefics.py

**File**: `src/transformers/models/idefics/configuration_idefics.py`
**Keywords extracted**: 66

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2022 EleutherAI and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](configuration_idefics.py_docs.md)

### `IdeficsConfig`

Occurrences: 4

Context: ...eiver          super().__init__(**kwargs)   class IdeficsConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_idefics.py_docs.md)

### `IdeficsModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`IdeficsModel`]. It is used to instantiate an     Idefics model...

[View in documentation](configuration_idefics.py_docs.md)

### `IdeficsPerceiverConfig`

Occurrences: 6

Context: ...n_act          super().__init__(**kwargs)   class IdeficsPerceiverConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_idefics.py_docs.md)

### `IdeficsVisionConfig`

Occurrences: 6

Context: ...g   logger = logging.get_logger(__name__)   class IdeficsVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_idefics.py_docs.md)

### `PreTrainedConfig`

Occurrences: 11

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_idefics.py_docs.md)

### `__init__`

Occurrences: 7

Context: ...       "hidden_size": "embed_dim",     }      def __init__(         self,         embed_dim=768,         ima...

[View in documentation](configuration_idefics.py_docs.md)

### `additional_vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         additional_vocab_size (`int`, *optional*, defaults to 0):             A...

[View in documentation](configuration_idefics.py_docs.md)

### `alpha_initializer`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         alpha_initializer (`str`, *optional*, defaults to `"zeros"`):      ...

[View in documentation](configuration_idefics.py_docs.md)

### `alpha_type`

Occurrences: 4

Context: ...in the Gated Cross             Attention.         alpha_type (`str`, *optional*, defaults to `"float"`):      ...

[View in documentation](configuration_idefics.py_docs.md)

### `alphas_initializer_range`

Occurrences: 4

Context: ...      Initialization type for the alphas.         alphas_initializer_range (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_idefics.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_idefics.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...).     """      model_type = "idefics_vision"     attribute_map = {         "hidden_size": "embed_dim",     }    ...

[View in documentation](configuration_idefics.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...aults to 0)             Padding token id.         bos_token_id (`int`, *optional*, defaults to 1)             Be...

[View in documentation](configuration_idefics.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """Idefics model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_idefics.py_docs.md)

### `cross_layer_interval`

Occurrences: 4

Context: ...         Whether to tie weight embeddings         cross_layer_interval (`int`, *optional*, default to 1)             Int...

[View in documentation](configuration_idefics.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...Config`] for more information.      Args:         embed_dim (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_idefics.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 2)             En...

[View in documentation](configuration_idefics.py_docs.md)

### `freeze_lm_head`

Occurrences: 4

Context: ...ayers when `freeze_text_layers` is `True`         freeze_lm_head (`bool`, *optional*, defaults to `False`): Whethe...

[View in documentation](configuration_idefics.py_docs.md)

### `freeze_text_layers`

Occurrences: 5

Context: ...: Whether to add layer norm after q and k         freeze_text_layers (`bool`, *optional*, defaults to `True`): Whether...

[View in documentation](configuration_idefics.py_docs.md)

### `freeze_text_module_exceptions`

Occurrences: 4

Context: ...to `True`): Whether to freeze text layers         freeze_text_module_exceptions (`bool`, *optional*, defaults to `[]`):          ...

[View in documentation](configuration_idefics.py_docs.md)

### `freeze_vision_layers`

Occurrences: 5

Context: ...ts to `False`): Whether to freeze lm head         freeze_vision_layers (`bool`, *optional*, defaults to `True`):  Whethe...

[View in documentation](configuration_idefics.py_docs.md)

### `freeze_vision_module_exceptions`

Occurrences: 4

Context: ...`True`):  Whether to freeze vision layers         freeze_vision_module_exceptions (`bool`, *optional*, defaults to `[]`):          ...

[View in documentation](configuration_idefics.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...the constructor, since         # PreTrainedConfig.from_dict first instantiates the class with the config dict...

[View in documentation](configuration_idefics.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...   # updates the config object with `kwargs` from from_pretrained, so during the instantiation         # of this ob...

[View in documentation](configuration_idefics.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](configuration_idefics.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class IdeficsVisionConfig(PreTrainedC...

[View in documentation](configuration_idefics.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...3):             Number of image channels.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_idefics.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ... and the pooler layer. (elsewhere referred to as `hidden_size`)         image_size (`int`, *optional*, defaults...

[View in documentation](configuration_idefics.py_docs.md)

### `idefics_perciever`

Occurrences: 1

Context: ...yer norms in perceiver     """      model_type = "idefics_perciever"      def __init__(         self,         use_res...

[View in documentation](configuration_idefics.py_docs.md)

### `idefics_vision`

Occurrences: 1

Context: ...             testing).     """      model_type = "idefics_vision"     attribute_map = {         "hidden_size": "em...

[View in documentation](configuration_idefics.py_docs.md)

### `image_size`

Occurrences: 4

Context: ... (elsewhere referred to as `hidden_size`)         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_idefics.py_docs.md)

### `initializer_factor`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         initializer_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_idefics.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_idefics.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`~IdeficsModel`]         hi...

[View in documentation](configuration_idefics.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...     The size (resolution) of each image.         intermediate_size (`int`, *optional*, defaults to 5120):           ...

[View in documentation](configuration_idefics.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](configuration_idefics.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_idefics.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class I...

[View in documentation](configuration_idefics.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...initialization             testing).     """      model_type = "idefics_vision"     attribute_map = {         ...

[View in documentation](configuration_idefics.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_idefics.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_idefics.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...     The size (resolution) of each patch.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_idefics.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0)             Pa...

[View in documentation](configuration_idefics.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](configuration_idefics.py_docs.md)

### `perceiver_config`

Occurrences: 11

Context: ...*optional*): Custom vision config or dict         perceiver_config (`IdeficsPerceiverConfig`,  *optional*): Custom p...

[View in documentation](configuration_idefics.py_docs.md)

### `qk_layer_norms`

Occurrences: 4

Context: ...ss attention (from text to image) layers.         qk_layer_norms (`bool`, *optional*, defaults to `False`): Whethe...

[View in documentation](configuration_idefics.py_docs.md)

### `qk_layer_norms_perceiver`

Occurrences: 4

Context: ...head projection in the Transformer block.         qk_layer_norms_perceiver (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_idefics.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`,...

[View in documentation](configuration_idefics.py_docs.md)

### `resampler_depth`

Occurrences: 4

Context: ...") the input sequence to (usually < 128).         resampler_depth (`int`, *optional*, defaults to 6):             D...

[View in documentation](configuration_idefics.py_docs.md)

### `resampler_head_dim`

Occurrences: 4

Context: ... block (for multi-headed self-attention).         resampler_head_dim (`int`, *optional*, defaults to 96):             ...

[View in documentation](configuration_idefics.py_docs.md)

### `resampler_n_heads`

Occurrences: 4

Context: ...ross attention). Should be shallow (< 3).         resampler_n_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_idefics.py_docs.md)

### `resampler_n_latents`

Occurrences: 4

Context: ...      Whether or not to use the resampler         resampler_n_latents (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_idefics.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...lphas should be vectors or single floats.         rms_norm_eps (`float`, *optional*, defaults to 1e-6):         ...

[View in documentation](configuration_idefics.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...config     ```"""      model_type = "idefics"     sub_configs = {"perceiver_config": IdeficsPerceiverConfig, "v...

[View in documentation](configuration_idefics.py_docs.md)

### `text`

Occurrences: 3

Context: ...1)             Interval for cross attention (from text to image) layers.         qk_layer_norms (`bool`,...

[View in documentation](configuration_idefics.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...to 2)             End of stream token id.         tie_word_embeddings(`bool`, *optional*, defaults to `False`):        ...

[View in documentation](configuration_idefics.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...or dict      Example:      ```python     >>> from transformers import IdeficsModel, IdeficsConfig      >>> # Ini...

[View in documentation](configuration_idefics.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 3

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_idefics.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_idefics.py_docs.md)

### `use_resampler`

Occurrences: 8

Context: ...Config`] for more information.      Args:         use_resampler (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_idefics.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...to `False`): Whether to use the Resampler         vision_config (`IdeficsVisionConfig`,  *optional*): Custom visi...

[View in documentation](configuration_idefics.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...egular vocab tokens can be frozen or not.         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_idefics.py_docs.md)

### `with`

Occurrences: 6

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](configuration_idefics.py_docs.md)

