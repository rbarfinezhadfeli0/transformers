# Keywords: configuration_idefics2.py

**File**: `src/transformers/models/idefics2/configuration_idefics2.py`
**Keywords extracted**: 58

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class I...

[View in documentation](configuration_idefics2.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_idefics2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](configuration_idefics2.py_docs.md)

### `Idefics2Config`

Occurrences: 4

Context: ...     )         super().__init__(**kwargs)   class Idefics2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_idefics2.py_docs.md)

### `Idefics2Model`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Idefics2Model`]. It is used to instantiate a     Idefics2 model...

[View in documentation](configuration_idefics2.py_docs.md)

### `Idefics2PerceiverConfig`

Occurrences: 5

Context: ...elf.initializer_range = initializer_range   class Idefics2PerceiverConfig(PreTrainedConfig):     r"""     Configuration obj...

[View in documentation](configuration_idefics2.py_docs.md)

### `Idefics2VisionConfig`

Occurrences: 8

Context: ...g   logger = logging.get_logger(__name__)   class Idefics2VisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_idefics2.py_docs.md)

### `Idefics2VisionTransformer`

Occurrences: 3

Context: ...sformers.models.idefics2.modeling_idefics2 import Idefics2VisionTransformer     >>> from transformers.models.idefics2.configu...

[View in documentation](configuration_idefics2.py_docs.md)

### `IdeficsPerceiverConfig`

Occurrences: 1

Context: ... vision config or dict         perceiver_config (`IdeficsPerceiverConfig` or `dict`, *optional*):             Custom perce...

[View in documentation](configuration_idefics2.py_docs.md)

### `IdeficsVisionConfig`

Occurrences: 1

Context: ...ith the token embeddings.         vision_config (`IdeficsVisionConfig` or `dict`, *optional*):             Custom visio...

[View in documentation](configuration_idefics2.py_docs.md)

### `MistralConfig`

Occurrences: 1

Context: ...om perceiver config or dict         text_config (`MistralConfig` or `dict`, *optional*):             Custom text ...

[View in documentation](configuration_idefics2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_idefics2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...heads > self.resampler_n_heads:             raise ValueError(                 f"num_key_value_heads={self.num_...

[View in documentation](configuration_idefics2.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...n"     base_config_key = "vision_config"      def __init__(         self,         hidden_size=768,         i...

[View in documentation](configuration_idefics2.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_idefics2.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...   ```"""      model_type = "idefics2_vision"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_idefics2.py_docs.md)

### `configuration_mistral`

Occurrences: 1

Context: ..._eps=1e-5,                 # None in the original configuration_mistral, we set it to the unk_token_id                 pa...

[View in documentation](configuration_idefics2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """Idefics2 model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_idefics2.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](configuration_idefics2.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 2

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](configuration_idefics2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class Idefics2VisionConfig(PreTrained...

[View in documentation](configuration_idefics2.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...     The size (resolution) of each patch.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_idefics2.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_idefics2.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...  Number of channels in the input images.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_idefics2.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...y/value pairs of the attention mechanism.         image_token_id (`int`, *optional*, defaults to 32001):          ...

[View in documentation](configuration_idefics2.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_idefics2.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_idefics2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_idefics2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_idefics2.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...nfig = CONFIG_MAPPING["mistral"](                 max_position_embeddings=4096 * 8,                 rms_norm_eps=1e-5,     ...

[View in documentation](configuration_idefics2.py_docs.md)

### `model_type`

Occurrences: 6

Context: ... >>> configuration = model.config     ```"""      model_type = "idefics2_vision"     base_config_key = "vision...

[View in documentation](configuration_idefics2.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_idefics2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_idefics2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_idefics2.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...head projection in the Transformer block.         num_key_value_heads (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_idefics2.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...al, we set it to the unk_token_id                 pad_token_id=0,                 tie_word_embeddings=False,    ...

[View in documentation](configuration_idefics2.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_idefics2.py_docs.md)

### `perceiver_config`

Occurrences: 15

Context: ...             Custom vision config or dict         perceiver_config (`IdeficsPerceiverConfig` or `dict`, *optional*):...

[View in documentation](configuration_idefics2.py_docs.md)

### `perciver_config`

Occurrences: 1

Context: ...defics2PerceiverConfig()             logger.info("perciver_config is None, using default perceiver config")        ...

[View in documentation](configuration_idefics2.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`,...

[View in documentation](configuration_idefics2.py_docs.md)

### `resampler_depth`

Occurrences: 4

Context: ...") the input sequence to (usually < 128).         resampler_depth (`int`, *optional*, defaults to 3):             D...

[View in documentation](configuration_idefics2.py_docs.md)

### `resampler_head_dim`

Occurrences: 4

Context: ... block (for multi-headed self-attention).         resampler_head_dim (`int`, *optional*, defaults to 96):             ...

[View in documentation](configuration_idefics2.py_docs.md)

### `resampler_n_heads`

Occurrences: 7

Context: ...oss attention). Should be shallow (<= 3).         resampler_n_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_idefics2.py_docs.md)

### `resampler_n_latents`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         resampler_n_latents (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_idefics2.py_docs.md)

### `rms_norm_eps`

Occurrences: 8

Context: ... Dimension of the hidden representations.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_idefics2.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "idefics2"     sub_configs = {         "text_config": AutoConfig,         "p...

[View in documentation](configuration_idefics2.py_docs.md)

### `text_config`

Occurrences: 17

Context: ...          Custom perceiver config or dict         text_config (`MistralConfig` or `dict`, *optional*):         ...

[View in documentation](configuration_idefics2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 7

Context: ...             The id of the "image" token.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_idefics2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... model.      Example:      ```python     >>> from transformers.models.idefics2.modeling_idefics2 import Idefics2...

[View in documentation](configuration_idefics2.py_docs.md)

### `transformers.models.idefics2.configuration_idefics2`

Occurrences: 1

Context: ...cs2 import Idefics2VisionTransformer     >>> from transformers.models.idefics2.configuration_idefics2 import Idefics2VisionConfig      >>> # Initializi...

[View in documentation](configuration_idefics2.py_docs.md)

### `transformers.models.idefics2.modeling_idefics2`

Occurrences: 1

Context: ... model.      Example:      ```python     >>> from transformers.models.idefics2.modeling_idefics2 import Idefics2VisionTransformer     >>> from tra...

[View in documentation](configuration_idefics2.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ... original configuration_mistral, we set it to the unk_token_id                 pad_token_id=0,                 t...

[View in documentation](configuration_idefics2.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...Config`] for more information.      Args:         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_idefics2.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...l_type = "idefics2_vision"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_idefics2.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ... self.text_config.rms_norm_eps             logger.warning_once(                 "Perceiver config has a differen...

[View in documentation](configuration_idefics2.py_docs.md)

