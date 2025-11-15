# Keywords: configuration_x_clip.py

**File**: `src/transformers/models/x_clip/configuration_x_clip.py`
**Keywords extracted**: 62

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_x_clip.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_x_clip.py_docs.md)

### `XCLIPConfig`

Occurrences: 3

Context: ...     self.drop_path_rate = drop_path_rate   class XCLIPConfig(PreTrainedConfig):     r"""     [`XCLIPConfig`] i...

[View in documentation](configuration_x_clip.py_docs.md)

### `XCLIPTextConfig`

Occurrences: 12

Context: ...g   logger = logging.get_logger(__name__)   class XCLIPTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_x_clip.py_docs.md)

### `XCLIPTextModel`

Occurrences: 3

Context: ...:      ```python     >>> from transformers import XCLIPTextModel, XCLIPTextConfig      >>> # Initializing a XCLIPT...

[View in documentation](configuration_x_clip.py_docs.md)

### `XCLIPVisionConfig`

Occurrences: 11

Context: ...elf.attention_dropout = attention_dropout   class XCLIPVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_x_clip.py_docs.md)

### `XCLIPVisionModel`

Occurrences: 4

Context: ...:      ```python     >>> from transformers import XCLIPVisionModel, XCLIPVisionConfig      >>> # Initializing a XCLI...

[View in documentation](configuration_x_clip.py_docs.md)

### `__init__`

Occurrences: 7

Context: ...del"     base_config_key = "text_config"      def __init__(         self,         vocab_size=49408,         ...

[View in documentation](configuration_x_clip.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_x_clip.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...  ```"""      model_type = "xclip_text_model"     base_config_key = "text_config"      def __init__(         self, ...

[View in documentation](configuration_x_clip.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...lizer_factor=1.0,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ...

[View in documentation](configuration_x_clip.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...icense. """X-CLIP model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_x_clip.py_docs.md)

### `default`

Occurrences: 4

Context: ...         )                     # If inferred from default argument values (just to be super careful)       ...

[View in documentation](configuration_x_clip.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ... for initialization             testing).         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_x_clip.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ):         super().__ini...

[View in documentation](configuration_x_clip.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](configuration_x_clip.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class XCLIPTextConfig(PreTrainedConfi...

[View in documentation](configuration_x_clip.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...just in case (e.g., 512 or 1024 or 2048).         hidden_act (`str` or `function`, *optional*, defaults to `"q...

[View in documentation](configuration_x_clip.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ..._ids` passed when calling [`XCLIPModel`].         hidden_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_x_clip.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...Multiframe Integration Transformer (MIT).         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_x_clip.py_docs.md)

### `initializer_factor`

Occurrences: 9

Context: ...zer for initializing all weight matrices.         initializer_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_x_clip.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_x_clip.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`XCLIPModel`].         hidd...

[View in documentation](configuration_x_clip.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_x_clip.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_x_clip.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class X...

[View in documentation](configuration_x_clip.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...to 2.6592):             The initial value of the *logit_scale* parameter. Default is used as per the original X...

[View in documentation](configuration_x_clip.py_docs.md)

### `logit_scale_init_value`

Occurrences: 4

Context: ...s in the video specific prompt generator.         logit_scale_init_value (`float`, *optional*, defaults to 2.6592):       ...

[View in documentation](configuration_x_clip.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         max_position_embeddings (`int`, *optional*, defaults to 77):             ...

[View in documentation](configuration_x_clip.py_docs.md)

### `mit_hidden_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         mit_hidden_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_x_clip.py_docs.md)

### `mit_intermediate_size`

Occurrences: 4

Context: ...Multiframe Integration Transformer (MIT).         mit_intermediate_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_x_clip.py_docs.md)

### `mit_num_attention_heads`

Occurrences: 4

Context: ...Multiframe Integration Transformer (MIT).         mit_num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_x_clip.py_docs.md)

### `mit_num_hidden_layers`

Occurrences: 4

Context: ...ntegration Transformer             (MIT).         mit_num_hidden_layers (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_x_clip.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "xclip_text_model"     base_config_key = "text_...

[View in documentation](configuration_x_clip.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_x_clip.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...ers=1,         mit_num_attention_heads=8,         num_channels=3,         image_size=224,         patch_size=32,...

[View in documentation](configuration_x_clip.py_docs.md)

### `num_frames`

Occurrences: 3

Context: ...   image_size=224,         patch_size=32,         num_frames=8,         hidden_act="quick_gelu",         layer...

[View in documentation](configuration_x_clip.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_x_clip.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...nge=0.02,         initializer_factor=1.0,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_x_clip.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_x_clip.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...used to initialize [`XCLIPVisionConfig`].         projection_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_x_clip.py_docs.md)

### `prompt_alpha`

Occurrences: 4

Context: ...s in the video specific prompt generator.         prompt_alpha (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_x_clip.py_docs.md)

### `prompt_attention_dropout`

Occurrences: 4

Context: ...n of the video specific prompt generator.         prompt_attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_x_clip.py_docs.md)

### `prompt_hidden_act`

Occurrences: 4

Context: ...e in the video specific prompt generator.         prompt_hidden_act (`str` or `function`, *optional*, defaults to `"q...

[View in documentation](configuration_x_clip.py_docs.md)

### `prompt_layers`

Occurrences: 4

Context: ...ity of text and vision projection layers.         prompt_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_x_clip.py_docs.md)

### `prompt_num_attention_heads`

Occurrences: 4

Context: ..."gelu_new"` `"quick_gelu"` are supported.         prompt_num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_x_clip.py_docs.md)

### `prompt_projection_dropout`

Occurrences: 4

Context: ...s in the video specific prompt generator.         prompt_projection_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_x_clip.py_docs.md)

### `quick_gelu`

Occurrences: 9

Context: ...t (`str` or `function`, *optional*, defaults to `"quick_gelu"`):             The non-linear activation functio...

[View in documentation](configuration_x_clip.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... arguments.     """      model_type = "xclip"     sub_configs = {"text_config": XCLIPTextConfig, "vision_config...

[View in documentation](configuration_x_clip.py_docs.md)

### `text_config`

Occurrences: 21

Context: ..._type = "xclip_text_model"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_x_clip.py_docs.md)

### `text_config_dict`

Occurrences: 10

Context: ...ch causes a lot         # of confusion!).         text_config_dict = kwargs.pop("text_config_dict", None)         vi...

[View in documentation](configuration_x_clip.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...config_dict = XCLIPTextConfig(**text_config_dict).to_dict()              # Give a warning if the values exi...

[View in documentation](configuration_x_clip.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...sting).      Example:      ```python     >>> from transformers import XCLIPTextModel, XCLIPTextConfig      >>> #...

[View in documentation](configuration_x_clip.py_docs.md)

### `transformers_version`

Occurrences: 2

Context: ..._config and value != text_config[key] and key != "transformers_version":                     # If specified in `text_con...

[View in documentation](configuration_x_clip.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_x_clip.py_docs.md)

### `vision_config`

Occurrences: 21

Context: ...ype = "xclip_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_x_clip.py_docs.md)

### `vision_config_dict`

Occurrences: 10

Context: ...ct = kwargs.pop("text_config_dict", None)         vision_config_dict = kwargs.pop("vision_config_dict", None)         ...

[View in documentation](configuration_x_clip.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 49408):          ...

[View in documentation](configuration_x_clip.py_docs.md)

### `xclip_text_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "xclip_text_model"     base_config_key = "text_config"      def __i...

[View in documentation](configuration_x_clip.py_docs.md)

### `xclip_vision_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "xclip_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_x_clip.py_docs.md)

