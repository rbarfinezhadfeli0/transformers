# Keywords: configuration_smolvlm.py

**File**: `src/transformers/models/smolvlm/configuration_smolvlm.py`
**Keywords extracted**: 51

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_smolvlm.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_smolvlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 the HuggingFace Inc. team. All rights reserved. # Written by Orr ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `IdeficsVisionConfig`

Occurrences: 2

Context: ...ith the token embeddings.         vision_config (`IdeficsVisionConfig` or `dict`, *optional*, defaults to `IdeficsVisio...

[View in documentation](configuration_smolvlm.py_docs.md)

### `LlamaConfig`

Occurrences: 1

Context: ...rainedConfig` or `dict`, *optional*, defaults to `LlamaConfig`):             Custom text config or dict for the...

[View in documentation](configuration_smolvlm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 8

Context: ...r the License. from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_smolvlm.py_docs.md)

### `SmolVLMConfig`

Occurrences: 4

Context: ...elf.initializer_range = initializer_range   class SmolVLMConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_smolvlm.py_docs.md)

### `SmolVLMModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`SmolVLMModel`]. It is used to instantiate a     SmolVLM model ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `SmolVLMVisionConfig`

Occurrences: 9

Context: ...g   logger = logging.get_logger(__name__)   class SmolVLMVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_smolvlm.py_docs.md)

### `SmolVLMVisionTransformer`

Occurrences: 3

Context: ...ansformers.models.smolvlm.modeling_smolvlm import SmolVLMVisionTransformer     >>> from transformers.models.smolvlm.configur...

[View in documentation](configuration_smolvlm.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...n"     base_config_key = "vision_config"      def __init__(         self,         hidden_size=1152,         ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...    ```"""      model_type = "smolvlm_vision"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_smolvlm.py_docs.md)

### `configuration_smolvlm`

Occurrences: 1

Context: ...nsformer     >>> from transformers.models.smolvlm.configuration_smolvlm import SmolVLMVisionConfig      >>> # Initializin...

[View in documentation](configuration_smolvlm.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ions and # limitations under the License. from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_smolvlm.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](configuration_smolvlm.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 2

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](configuration_smolvlm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class SmolVLMVisionConfig(PreTrainedC...

[View in documentation](configuration_smolvlm.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_smolvlm.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 1152):           ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...  Number of channels in the input images.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         image_token_id (`int`, *optional*, defaults to 128257):         ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...n mechanism. Only             relevant if `config.is_decoder=True`.         image_token_id (`int`, *optional*,...

[View in documentation](configuration_smolvlm.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_smolvlm.py_docs.md)

### `model_type`

Occurrences: 5

Context: ... >>> configuration = model.config     ```"""      model_type = "smolvlm_vision"     base_config_key = "vision_...

[View in documentation](configuration_smolvlm.py_docs.md)

### `modeling_smolvlm`

Occurrences: 1

Context: ...``python     >>> from transformers.models.smolvlm.modeling_smolvlm import SmolVLMVisionTransformer     >>> from tran...

[View in documentation](configuration_smolvlm.py_docs.md)

### `modular_smolvlm`

Occurrences: 2

Context: ...ly generated from src/transformers/models/smolvlm/modular_smolvlm.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_smolvlm.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_smolvlm.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...  The scale factor for the image encoder.         pad_token_id (`int`, *optional*, defaults to 128002):         ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`,...

[View in documentation](configuration_smolvlm.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...config = CONFIG_MAPPING["llama"](                 rms_norm_eps=1e-5,                 pad_token_id=pad_token_id, ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `scale_factor`

Occurrences: 4

Context: ...om text config or dict for the text model         scale_factor (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_smolvlm.py_docs.md)

### `smolvlm_vision`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "smolvlm_vision"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_smolvlm.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...config     ```"""      model_type = "smolvlm"     sub_configs = {"text_config": AutoConfig, "vision_config": Sm...

[View in documentation](configuration_smolvlm.py_docs.md)

### `text_config`

Occurrences: 14

Context: ...ision config or dict for the vision tower         text_config (`PreTrainedConfig` or `dict`, *optional*, defaul...

[View in documentation](configuration_smolvlm.py_docs.md)

### `tie_word_embeddings`

Occurrences: 7

Context: ...             The id of the "image" token.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/smolvlm/modular_smolvlm.py. #             ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `transformers.models.smolvlm.configuration_smolvlm`

Occurrences: 1

Context: ...lvlm import SmolVLMVisionTransformer     >>> from transformers.models.smolvlm.configuration_smolvlm import SmolVLMVisionConfig      >>> # Initializin...

[View in documentation](configuration_smolvlm.py_docs.md)

### `transformers.models.smolvlm.modeling_smolvlm`

Occurrences: 1

Context: ...trices.      Example:      ```python     >>> from transformers.models.smolvlm.modeling_smolvlm import SmolVLMVisionTransformer     >>> from tran...

[View in documentation](configuration_smolvlm.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      Exampl...

[View in documentation](configuration_smolvlm.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...Config`] for more information.      Args:         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_smolvlm.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...el_type = "smolvlm_vision"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_smolvlm.py_docs.md)

