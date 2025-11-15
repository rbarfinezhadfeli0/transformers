# Keywords: configuration_video_llama_3.py

**File**: `src/transformers/models/video_llama_3/configuration_video_llama_3.py`
**Keywords extracted**: 34

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...eTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class VideoLlama3VisionConfig(PreTrainedConfig)...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ..._utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class VideoLlama3VisionConfig(PreTr...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 9

Context: ...r the License. from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   c...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...vision_config"]()         else:             raise ValueError(                 f"vision_config must be of type ...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `VideoLlama3Config`

Occurrences: 2

Context: ...elf.initializer_range = initializer_range   class VideoLlama3Config(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `VideoLlama3VisionConfig`

Occurrences: 4

Context: ... ..auto import CONFIG_MAPPING, AutoConfig   class VideoLlama3VisionConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...n"     base_config_key = "vision_config"      def __init__(         self,         hidden_size=768,         i...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ... """      model_type = "video_llama_3_vision"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ions and # limitations under the License. from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 2

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...lkhl/VideoLLaMA3-2B-Image-HF).      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...ect or dictionary of the vision backbone.         image_token_id (`int`, *optional*, defaults to 151655):         ...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...lama3VisionConfig, "text_config": AutoConfig}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...or initializing all weight matrices.     """      model_type = "video_llama_3_vision"     base_config_key = "v...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...: AutoConfig}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         text_c...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...  Number of channels in the input images.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`,...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `sub_configs`

Occurrences: 3

Context: ...pt.     """      model_type = "video_llama_3"     sub_configs = {"vision_config": VideoLlama3VisionConfig, "tex...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `text_config`

Occurrences: 14

Context: ...lkhl/VideoLLaMA3-2B-Image-HF).      Args:         text_config (`Union[PreTrainedConfig, dict]`, *optional*, def...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.     """    ...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `video_token_id`

Occurrences: 4

Context: ...e token index to encode the image prompt.         video_token_id (`int`, *optional*, defaults to 151656):         ...

[View in documentation](configuration_video_llama_3.py_docs.md)

### `vision_config`

Occurrences: 16

Context: ...e = "video_llama_3_vision"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_video_llama_3.py_docs.md)

