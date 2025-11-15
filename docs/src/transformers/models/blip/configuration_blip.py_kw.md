# Keywords: configuration_blip.py

**File**: `src/transformers/models/blip/configuration_blip.py`
**Keywords extracted**: 55

---

## Keyword Index

### `BlipConfig`

Occurrences: 8

Context: ..._eps         self.hidden_act = hidden_act   class BlipConfig(PreTrainedConfig):     r"""     [`BlipConfig`] is...

[View in documentation](configuration_blip.py_docs.md)

### `BlipModel`

Occurrences: 4

Context: ...           the `inputs_ids` passed when calling [`BlipModel`].         hidden_size (`int`, *optional*, defaul...

[View in documentation](configuration_blip.py_docs.md)

### `BlipText`

Occurrences: 1

Context: ...ill yield a similar configuration to that of the `BlipText` used by the [base     architectures](https://hug...

[View in documentation](configuration_blip.py_docs.md)

### `BlipTextConfig`

Occurrences: 12

Context: ...g   logger = logging.get_logger(__name__)   class BlipTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_blip.py_docs.md)

### `BlipTextModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`BlipTextModel`]. It is used to instantiate a BLIP     text mode...

[View in documentation](configuration_blip.py_docs.md)

### `BlipVisionConfig`

Occurrences: 12

Context: ...   self.label_smoothing = label_smoothing   class BlipVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_blip.py_docs.md)

### `BlipVisionModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`BlipVisionModel`]. It is used to instantiate a     BLIP vision mo...

[View in documentation](configuration_blip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_blip.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_blip.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...del"     base_config_key = "text_config"      def __init__(         self,         vocab_size=30524,         ...

[View in documentation](configuration_blip.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_blip.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 3

Context: ...s=1e-12,         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,         initializer_range=0.02,         bos_...

[View in documentation](configuration_blip.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...   ```"""      model_type = "blip_text_model"     base_config_key = "text_config"      def __init__(         self, ...

[View in documentation](configuration_blip.py_docs.md)

### `blip_text_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "blip_text_model"     base_config_key = "text_config"      def __i...

[View in documentation](configuration_blip.py_docs.md)

### `blip_vision_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "blip_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_blip.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         bos_token_id (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_blip.py_docs.md)

### `config_text`

Occurrences: 2

Context: ...g a BLIPText and BLIPVision configuration     >>> config_text = BlipTextConfig()     >>> config_vision = BlipVi...

[View in documentation](configuration_blip.py_docs.md)

### `config_vision`

Occurrences: 2

Context: ...on     >>> config_text = BlipTextConfig()     >>> config_vision = BlipVisionConfig()      >>> config = BlipConfig...

[View in documentation](configuration_blip.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... License. """Blip model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_blip.py_docs.md)

### `encoder_hidden_size`

Occurrences: 5

Context: ... the encoder layers and the pooler layer.         encoder_hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_blip.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the `beginning-of-sequence` token.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_blip.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"gelu"` are supported.         layer_norm_eps ...

[View in documentation](configuration_blip.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class BlipTextConfig(PreTrainedConfig...

[View in documentation](configuration_blip.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...just in case (e.g., 512 or 1024 or 2048).         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_blip.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...n used by the layer normalization layers.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_blip.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...s_ids` passed when calling [`BlipModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_blip.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         image_size (`int`, *optional*, defaults to 384):            ...

[View in documentation](configuration_blip.py_docs.md)

### `image_text_hidden_size`

Occurrences: 4

Context: ... as per the original BLIP implementation.         image_text_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_blip.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ..._init_value = logit_scale_init_value         self.initializer_factor = 1.0         self.initializer_range = 0.02      ...

[View in documentation](configuration_blip.py_docs.md)

### `initializer_range`

Occurrences: 9

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_blip.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`BlipModel`].         hidde...

[View in documentation](configuration_blip.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...the encoder layers from the vision model.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_blip.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ...         The id of the `separator` token.         is_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_blip.py_docs.md)

### `label_smoothing`

Occurrences: 8

Context: ...lues attentions (not used by all models).         label_smoothing (float, *optional*):             A float in [0.0,...

[View in documentation](configuration_blip.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ... and `"gelu_new"` `"gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_blip.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class B...

[View in documentation](configuration_blip.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...to 2.6592):             The initial value of the *logit_scale* parameter. Default is used as per the original B...

[View in documentation](configuration_blip.py_docs.md)

### `logit_scale_init_value`

Occurrences: 4

Context: ...ity of text and vision projection layers.         logit_scale_init_value (`float`, *optional*, defaults to 2.6592):       ...

[View in documentation](configuration_blip.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_blip.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "blip_text_model"     base_config_key = "text_c...

[View in documentation](configuration_blip.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_blip.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_blip.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...   The id of the `end-of-sequence` token.         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_blip.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_blip.py_docs.md)

### `projection_dim`

Occurrences: 10

Context: ...size=768,         intermediate_size=3072,         projection_dim=768,         num_hidden_layers=12,         num_at...

[View in documentation](configuration_blip.py_docs.md)

### `sep_token_id`

Occurrences: 4

Context: ...           The id of the `padding` token.         sep_token_id (`int`, *optional*, defaults to 102):            ...

[View in documentation](configuration_blip.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...g_vision)     ```"""      model_type = "blip"     sub_configs = {"text_config": BlipTextConfig, "vision_config"...

[View in documentation](configuration_blip.py_docs.md)

### `text_config`

Occurrences: 14

Context: ...l_type = "blip_text_model"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_blip.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...:`0.0`.      Example:      ```python     >>> from transformers import BlipTextConfig, BlipTextModel      >>> # I...

[View in documentation](configuration_blip.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         bos...

[View in documentation](configuration_blip.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...  Whether the model is used as a decoder.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_blip.py_docs.md)

### `vision_config`

Occurrences: 14

Context: ...type = "blip_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_blip.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 30524):          ...

[View in documentation](configuration_blip.py_docs.md)

