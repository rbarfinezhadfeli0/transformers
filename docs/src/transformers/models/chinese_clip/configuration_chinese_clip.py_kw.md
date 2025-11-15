# Keywords: configuration_chinese_clip.py

**File**: `src/transformers/models/chinese_clip/configuration_chinese_clip.py`
**Keywords extracted**: 55

---

## Keyword Index

### `ChineseCLIPConfig`

Occurrences: 8

Context: ..._eps         self.hidden_act = hidden_act   class ChineseCLIPConfig(PreTrainedConfig):     r"""     [`ChineseCLIPConf...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `ChineseCLIPTextConfig`

Occurrences: 15

Context: ...g   logger = logging.get_logger(__name__)   class ChineseCLIPTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `ChineseCLIPVisionConfig`

Occurrences: 15

Context: ...rm_eps         self.use_cache = use_cache   class ChineseCLIPVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The OFA-Sys Team Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `__init__`

Occurrences: 7

Context: ...del"     base_config_key = "text_config"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ..."      model_type = "chinese_clip_text_model"     base_config_key = "text_config"      def __init__(         self, ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `chinese_clip`

Occurrences: 1

Context: ...nfig=config_vision)     ```"""      model_type = "chinese_clip"     sub_configs = {"text_config": ChineseCLIPTex...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `chinese_clip_text_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "chinese_clip_text_model"     base_config_key = "text_config"      def __i...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `chinese_clip_vision_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "chinese_clip_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `config_text`

Occurrences: 2

Context: ...and ChineseCLIPVisionConfig configuration     >>> config_text = ChineseCLIPTextConfig()     >>> config_vision =...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `config_vision`

Occurrences: 2

Context: ...>>> config_text = ChineseCLIPTextConfig()     >>> config_vision = ChineseCLIPVisionConfig()      >>> config = Chi...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: .... """Chinese-CLIP model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `default`

Occurrences: 4

Context: ...         )                     # If inferred from default argument values (just to be super careful)       ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class ChineseCLIPTextConfig(PreTraine...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...passed when calling [`ChineseCLIPModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...            The number of input channels.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `initializer_factor`

Occurrences: 9

Context: ...zer for initializing all weight matrices.         initializer_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `initializer_range`

Occurrences: 9

Context: ...passed when calling [`ChineseCLIPModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented             by the `inputs_ids` passed when calling [`ChineseCLIPModel`].       ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.      Example:      ```python     >>> from ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ... for initialization             testing).         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...to 2.6592):             The initial value of the *logit_scale* parameter. Default is used as per the original C...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `logit_scale_init_value`

Occurrences: 4

Context: ...ity of text and vision projection layers.         logit_scale_init_value (`float`, *optional*, defaults to 2.6592):       ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "chinese_clip_text_model"     base_config_key =...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...n used by the layer normalization layers.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `projection_dim`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         projection_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `quick_gelu`

Occurrences: 3

Context: ...t (`str` or `function`, *optional*, defaults to `"quick_gelu"`):             The non-linear activation functio...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...)     ```"""      model_type = "chinese_clip"     sub_configs = {"text_config": ChineseCLIPTextConfig, "vision_...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `text_config`

Occurrences: 22

Context: ... "chinese_clip_text_model"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `text_config_dict`

Occurrences: 10

Context: ...ch causes a lot         # of confusion!).         text_config_dict = kwargs.pop("text_config_dict", None)         vi...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ..._dict = ChineseCLIPTextConfig(**text_config_dict).to_dict()              # Give a warning if the values exi...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`ChineseCLIPModel`].       ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...=True`.      Example:      ```python     >>> from transformers import ChineseCLIPTextConfig, ChineseCLIPTextMode...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `transformers_version`

Occurrences: 2

Context: ..._config and value != text_config[key] and key != "transformers_version":                     # If specified in `text_con...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `vision_config`

Occurrences: 22

Context: ...chinese_clip_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `vision_config_dict`

Occurrences: 10

Context: ...ct = kwargs.pop("text_config_dict", None)         vision_config_dict = kwargs.pop("vision_config_dict", None)         ...

[View in documentation](configuration_chinese_clip.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_chinese_clip.py_docs.md)

