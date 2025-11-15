# Keywords: configuration_clip.py

**File**: `src/transformers/models/clip/configuration_clip.py`
**Keywords extracted**: 51

---

## Keyword Index

### `CLIPConfig`

Occurrences: 8

Context: ..._eps         self.hidden_act = hidden_act   class CLIPConfig(PreTrainedConfig):     r"""     [`CLIPConfig`] is...

[View in documentation](configuration_clip.py_docs.md)

### `CLIPTextConfig`

Occurrences: 15

Context: ...g   logger = logging.get_logger(__name__)   class CLIPTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_clip.py_docs.md)

### `CLIPVisionConfig`

Occurrences: 15

Context: ...elf.attention_dropout = attention_dropout   class CLIPVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_clip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_clip.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_clip.py_docs.md)

### `__init__`

Occurrences: 7

Context: ...del"     base_config_key = "text_config"      def __init__(         self,         vocab_size=49408,         ...

[View in documentation](configuration_clip.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_clip.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...   ```"""      model_type = "clip_text_model"     base_config_key = "text_config"      def __init__(         self, ...

[View in documentation](configuration_clip.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ults to 1):             Padding token id.         bos_token_id (`int`, *optional*, defaults to 49406):          ...

[View in documentation](configuration_clip.py_docs.md)

### `clip_text_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "clip_text_model"     base_config_key = "text_config"      def __i...

[View in documentation](configuration_clip.py_docs.md)

### `clip_vision_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "clip_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_clip.py_docs.md)

### `config_text`

Occurrences: 2

Context: ...g a CLIPText and CLIPVision configuration     >>> config_text = CLIPTextConfig()     >>> config_vision = CLIPVi...

[View in documentation](configuration_clip.py_docs.md)

### `config_vision`

Occurrences: 2

Context: ...on     >>> config_text = CLIPTextConfig()     >>> config_vision = CLIPVisionConfig()      >>> config = CLIPConfig...

[View in documentation](configuration_clip.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... License. """CLIP model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_clip.py_docs.md)

### `default`

Occurrences: 5

Context: ....0,         # This differs from `CLIPTokenizer`'s default and from openai/clip         # See https://github...

[View in documentation](configuration_clip.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 49407):          ...

[View in documentation](configuration_clip.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](configuration_clip.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class CLIPTextConfig(PreTrainedConfig...

[View in documentation](configuration_clip.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...just in case (e.g., 512 or 1024 or 2048).         hidden_act (`str` or `function`, *optional*, defaults to `"q...

[View in documentation](configuration_clip.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...s_ids` passed when calling [`CLIPModel`].         hidden_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_clip.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...            The number of input channels.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_clip.py_docs.md)

### `initializer_factor`

Occurrences: 9

Context: ...zer for initializing all weight matrices.         initializer_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_clip.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_clip.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`CLIPModel`].         hidde...

[View in documentation](configuration_clip.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_clip.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_clip.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_clip.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...to 2.6592):             The initial value of the *logit_scale* parameter. Default is used as per the original C...

[View in documentation](configuration_clip.py_docs.md)

### `logit_scale_init_value`

Occurrences: 4

Context: ...ity of text and vision projection layers.         logit_scale_init_value (`float`, *optional*, defaults to 2.6592):       ...

[View in documentation](configuration_clip.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         max_position_embeddings (`int`, *optional*, defaults to 77):             ...

[View in documentation](configuration_clip.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "clip_text_model"     base_config_key = "text_c...

[View in documentation](configuration_clip.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_clip.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_clip.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...ity of text and vision projection layers.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_clip.py_docs.md)

### `openai`

Occurrences: 13

Context: ...tion to that of the text encoder of the CLIP     [openai/clip-vit-base-patch32](https://huggingface.co/ope...

[View in documentation](configuration_clip.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ... for initialization             testing).         pad_token_id (`int`, *optional*, defaults to 1):             P...

[View in documentation](configuration_clip.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_clip.py_docs.md)

### `projection_dim`

Occurrences: 12

Context: ...orward) layer in the Transformer encoder.         projection_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_clip.py_docs.md)

### `quick_gelu`

Occurrences: 6

Context: ...t (`str` or `function`, *optional*, defaults to `"quick_gelu"`):             The non-linear activation functio...

[View in documentation](configuration_clip.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...g_vision)     ```"""      model_type = "clip"     sub_configs = {"text_config": CLIPTextConfig, "vision_config"...

[View in documentation](configuration_clip.py_docs.md)

### `text_config`

Occurrences: 22

Context: ...l_type = "clip_text_model"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_clip.py_docs.md)

### `text_config_dict`

Occurrences: 10

Context: ...ch causes a lot         # of confusion!).         text_config_dict = kwargs.pop("text_config_dict", None)         vi...

[View in documentation](configuration_clip.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ..._config_dict = CLIPTextConfig(**text_config_dict).to_dict()              # Give a warning if the values exi...

[View in documentation](configuration_clip.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ken id.      Example:      ```python     >>> from transformers import CLIPTextConfig, CLIPTextModel      >>> # I...

[View in documentation](configuration_clip.py_docs.md)

### `transformers_version`

Occurrences: 2

Context: ..._config and value != text_config[key] and key != "transformers_version":                     # If specified in `text_con...

[View in documentation](configuration_clip.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_clip.py_docs.md)

### `vision_config`

Occurrences: 22

Context: ...type = "clip_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_clip.py_docs.md)

### `vision_config_dict`

Occurrences: 10

Context: ...ct = kwargs.pop("text_config_dict", None)         vision_config_dict = kwargs.pop("vision_config_dict", None)         ...

[View in documentation](configuration_clip.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 49408):          ...

[View in documentation](configuration_clip.py_docs.md)

