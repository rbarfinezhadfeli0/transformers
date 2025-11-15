# Keywords: configuration_owlvit.py

**File**: `src/transformers/models/owlvit/configuration_owlvit.py`
**Keywords extracted**: 44

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_owlvit.py_docs.md)

### `OwlViTConfig`

Occurrences: 3

Context: ...f.initializer_factor = initializer_factor   class OwlViTConfig(PreTrainedConfig):     r"""     [`OwlViTConfig`] ...

[View in documentation](configuration_owlvit.py_docs.md)

### `OwlViTTextConfig`

Occurrences: 10

Context: ...g   logger = logging.get_logger(__name__)   class OwlViTTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_owlvit.py_docs.md)

### `OwlViTVisionConfig`

Occurrences: 9

Context: ...f.initializer_factor = initializer_factor   class OwlViTVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_owlvit.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_owlvit.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...del"     base_config_key = "text_config"      def __init__(         self,         vocab_size=49408,         ...

[View in documentation](configuration_owlvit.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_owlvit.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ... ```"""      model_type = "owlvit_text_model"     base_config_key = "text_config"      def __init__(         self, ...

[View in documentation](configuration_owlvit.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...the padding token in the input sequences.         bos_token_id (`int`, *optional*, defaults to 49406):          ...

[View in documentation](configuration_owlvit.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """OWL-ViT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_owlvit.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...of-sequence token in the input sequences.         eos_token_id (`int`, *optional*, defaults to 49407):          ...

[View in documentation](configuration_owlvit.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](configuration_owlvit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class OwlViTTextConfig(PreTrainedConf...

[View in documentation](configuration_owlvit.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...just in case (e.g., 512 or 1024 or 2048).         hidden_act (`str` or `function`, *optional*, defaults to `"q...

[View in documentation](configuration_owlvit.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ... passed when calling [`OwlViTTextModel`].         hidden_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_owlvit.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...  Number of channels in the input images.         image_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_owlvit.py_docs.md)

### `initializer_factor`

Occurrences: 9

Context: ...zer for initializing all weight matrices.         initializer_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_owlvit.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_owlvit.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented             by the `inputs_ids` passed when calling [`OwlViTTextModel`].        ...

[View in documentation](configuration_owlvit.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_owlvit.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_owlvit.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class O...

[View in documentation](configuration_owlvit.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...to 2.6592):             The initial value of the *logit_scale* parameter. Default is used as per the original O...

[View in documentation](configuration_owlvit.py_docs.md)

### `logit_scale_init_value`

Occurrences: 4

Context: ...ity of text and vision projection layers.         logit_scale_init_value (`float`, *optional*, defaults to 2.6592):       ...

[View in documentation](configuration_owlvit.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         max_position_embeddings (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_owlvit.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "owlvit_text_model"     base_config_key = "text...

[View in documentation](configuration_owlvit.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_owlvit.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_owlvit.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_owlvit.py_docs.md)

### `owlvit_text_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "owlvit_text_model"     base_config_key = "text_config"      def __i...

[View in documentation](configuration_owlvit.py_docs.md)

### `owlvit_vision_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "owlvit_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_owlvit.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ... for initialization             testing).         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_owlvit.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_owlvit.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...sed to initialize [`OwlViTVisionConfig`].         projection_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_owlvit.py_docs.md)

### `quick_gelu`

Occurrences: 6

Context: ...t (`str` or `function`, *optional*, defaults to `"quick_gelu"`):             The non-linear activation functio...

[View in documentation](configuration_owlvit.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...ginal OWL-ViT             implementation.         return_dict (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_owlvit.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...arguments.     """      model_type = "owlvit"     sub_configs = {"text_config": OwlViTTextConfig, "vision_confi...

[View in documentation](configuration_owlvit.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...type = "owlvit_text_model"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_owlvit.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...uences.      Example:      ```python     >>> from transformers import OwlViTTextConfig, OwlViTTextModel      >>>...

[View in documentation](configuration_owlvit.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](configuration_owlvit.py_docs.md)

### `vision_config`

Occurrences: 12

Context: ...pe = "owlvit_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_owlvit.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 49408):          ...

[View in documentation](configuration_owlvit.py_docs.md)

