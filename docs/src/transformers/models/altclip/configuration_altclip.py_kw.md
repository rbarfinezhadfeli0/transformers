# Keywords: configuration_altclip.py

**File**: `src/transformers/models/altclip/configuration_altclip.py`
**Keywords extracted**: 63

---

## Keyword Index

### `AltCLIPConfig`

Occurrences: 7

Context: ..._eps         self.hidden_act = hidden_act   class AltCLIPConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_altclip.py_docs.md)

### `AltCLIPTextConfig`

Occurrences: 14

Context: ...g   logger = logging.get_logger(__name__)   class AltCLIPTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_altclip.py_docs.md)

### `AltCLIPTextModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`AltCLIPTextModel`]. It is used to instantiate a     AltCLIP text m...

[View in documentation](configuration_altclip.py_docs.md)

### `AltCLIPVisionConfig`

Occurrences: 14

Context: ...he         self.project_dim = project_dim   class AltCLIPVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_altclip.py_docs.md)

### `BoWenZhang`

Occurrences: 1

Context: ...ght 2022 WenXiang ZhongzhiCheng LedellWu LiuGuang BoWenZhang and The HuggingFace Inc. team. All rights reserve...

[View in documentation](configuration_altclip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...hongzhiCheng LedellWu LiuGuang BoWenZhang and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_altclip.py_docs.md)

### `LedellWu`

Occurrences: 1

Context: ...ing=utf-8 # Copyright 2022 WenXiang ZhongzhiCheng LedellWu LiuGuang BoWenZhang and The HuggingFace Inc. team...

[View in documentation](configuration_altclip.py_docs.md)

### `LiuGuang`

Occurrences: 1

Context: ... # Copyright 2022 WenXiang ZhongzhiCheng LedellWu LiuGuang BoWenZhang and The HuggingFace Inc. team. All rig...

[View in documentation](configuration_altclip.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_altclip.py_docs.md)

### `WenXiang`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 WenXiang ZhongzhiCheng LedellWu LiuGuang BoWenZhang and Th...

[View in documentation](configuration_altclip.py_docs.md)

### `ZhongzhiCheng`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 WenXiang ZhongzhiCheng LedellWu LiuGuang BoWenZhang and The HuggingFace ...

[View in documentation](configuration_altclip.py_docs.md)

### `__init__`

Occurrences: 7

Context: ..."      model_type = "altclip_text_model"      def __init__(         self,         vocab_size=250002,        ...

[View in documentation](configuration_altclip.py_docs.md)

### `altclip_text_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "altclip_text_model"      def __init__(         self,         vocab_s...

[View in documentation](configuration_altclip.py_docs.md)

### `altclip_vision_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "altclip_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_altclip.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_altclip.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_altclip.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...`"""      model_type = "altclip_vision_model"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_altclip.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...lts to 1): The id of the *padding* token.         bos_token_id (`int`, *optional*, defaults to 0): The id of the...

[View in documentation](configuration_altclip.py_docs.md)

### `config_text`

Occurrences: 2

Context: ...tCLIPText and AltCLIPVision configuration     >>> config_text = AltCLIPTextConfig()     >>> config_vision = Alt...

[View in documentation](configuration_altclip.py_docs.md)

### `config_vision`

Occurrences: 2

Context: ...    >>> config_text = AltCLIPTextConfig()     >>> config_vision = AltCLIPVisionConfig()      >>> config = AltCLIP...

[View in documentation](configuration_altclip.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """AltCLIP model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_altclip.py_docs.md)

### `default`

Occurrences: 4

Context: ...         )                     # If inferred from default argument values (just to be super careful)       ...

[View in documentation](configuration_altclip.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the *beginning-of-sequence* token.         eos_token_id (`Union[int, list[int]]`, *optional*, defaults to...

[View in documentation](configuration_altclip.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_altclip.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class AltCLIPTextConfig(PreTrainedCon...

[View in documentation](configuration_altclip.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_altclip.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_altclip.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...passed when calling [`AltCLIPTextModel`].         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_altclip.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...            The number of input channels.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_altclip.py_docs.md)

### `initializer_factor`

Occurrences: 9

Context: ...zer for initializing all weight matrices.         initializer_factor (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_altclip.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ... passed when calling [`AltCLIPTextModel`]         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_altclip.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`AltCLIPTextModel`].       ...

[View in documentation](configuration_altclip.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_altclip.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         project_dim (`int`, *optional*, de...

[View in documentation](configuration_altclip.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ... for initialization             testing).         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_altclip.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class A...

[View in documentation](configuration_altclip.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...to 2.6592):             The initial value of the *logit_scale* parameter. Default is used as per the original C...

[View in documentation](configuration_altclip.py_docs.md)

### `logit_scale_init_value`

Occurrences: 4

Context: ...ity of text and vision projection layers.         logit_scale_init_value (`float`, *optional*, defaults to 2.6592):       ...

[View in documentation](configuration_altclip.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 514):            ...

[View in documentation](configuration_altclip.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "altclip_text_model"      def __init__(        ...

[View in documentation](configuration_altclip.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_altclip.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_altclip.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_altclip.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...n used by the layer normalization layers.         pad_token_id (`int`, *optional*, defaults to 1): The id of the...

[View in documentation](configuration_altclip.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_altclip.py_docs.md)

### `project_dim`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         project_dim (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_altclip.py_docs.md)

### `projection_dim`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         projection_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_altclip.py_docs.md)

### `quick_gelu`

Occurrences: 3

Context: ...t (`str` or `function`, *optional*, defaults to `"quick_gelu"`):             The non-linear activation functio...

[View in documentation](configuration_altclip.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...ision)     ```"""      model_type = "altclip"     sub_configs = {"text_config": AltCLIPTextConfig, "vision_conf...

[View in documentation](configuration_altclip.py_docs.md)

### `text_config`

Occurrences: 21

Context: ...Config`] for more information.      Args:         text_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](configuration_altclip.py_docs.md)

### `text_config_dict`

Occurrences: 10

Context: ...ch causes a lot         # of confusion!).         text_config_dict = kwargs.pop("text_config_dict", None)         vi...

[View in documentation](configuration_altclip.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...nfig_dict = AltCLIPTextConfig(**text_config_dict).to_dict()              # Give a warning if the values exi...

[View in documentation](configuration_altclip.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 1):             The vocabulary size of the `token_type_ids` passed when calling [`AltCLIPTextModel`]        ...

[View in documentation](configuration_altclip.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...layer.      Examples:      ```python     >>> from transformers import AltCLIPTextModel, AltCLIPTextConfig      >...

[View in documentation](configuration_altclip.py_docs.md)

### `transformers_version`

Occurrences: 2

Context: ..._config and value != text_config[key] and key != "transformers_version":                     # If specified in `text_con...

[View in documentation](configuration_altclip.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_altclip.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_altclip.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...to set multiple *end-of-sequence* tokens.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_altclip.py_docs.md)

### `vision_config`

Occurrences: 22

Context: ...e = "altclip_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_altclip.py_docs.md)

### `vision_config_dict`

Occurrences: 10

Context: ...ct = kwargs.pop("text_config_dict", None)         vision_config_dict = kwargs.pop("vision_config_dict", None)         ...

[View in documentation](configuration_altclip.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 250002):         ...

[View in documentation](configuration_altclip.py_docs.md)

