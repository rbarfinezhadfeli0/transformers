# Keywords: configuration_siglip2.py

**File**: `src/transformers/models/siglip2/configuration_siglip2.py`
**Keywords extracted**: 41

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_siglip2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ... the License.  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_siglip2.py_docs.md)

### `Siglip2Config`

Occurrences: 8

Context: ...ct         self.num_patches = num_patches   class Siglip2Config(PreTrainedConfig):     r"""     [`Siglip2Config`]...

[View in documentation](configuration_siglip2.py_docs.md)

### `Siglip2TextConfig`

Occurrences: 13

Context: ...g   logger = logging.get_logger(__name__)   class Siglip2TextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_siglip2.py_docs.md)

### `Siglip2VisionConfig`

Occurrences: 13

Context: ...jection_size is not None else hidden_size   class Siglip2VisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_siglip2.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...del"     base_config_key = "text_config"      def __init__(         self,         vocab_size=32000,         ...

[View in documentation](configuration_siglip2.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_siglip2.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...```"""      model_type = "siglip2_text_model"     base_config_key = "text_config"      def __init__(         self, ...

[View in documentation](configuration_siglip2.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...d of the padding token in the vocabulary.         bos_token_id (`int`, *optional*, defaults to 49406):          ...

[View in documentation](configuration_siglip2.py_docs.md)

### `config_text`

Occurrences: 2

Context: ...glip2Text and Siglip2Vision configuration     >>> config_text = Siglip2TextConfig()     >>> config_vision = Sig...

[View in documentation](configuration_siglip2.py_docs.md)

### `config_vision`

Occurrences: 2

Context: ...    >>> config_text = Siglip2TextConfig()     >>> config_vision = Siglip2VisionConfig()      >>> config = Siglip2...

[View in documentation](configuration_siglip2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_siglip2.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ning-of-sequence token in the vocabulary.         eos_token_id (`int`, *optional*, defaults to 49407):          ...

[View in documentation](configuration_siglip2.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](configuration_siglip2.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 4

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](configuration_siglip2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class Siglip2TextConfig(PreTrainedCon...

[View in documentation](configuration_siglip2.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...just in case (e.g., 512 or 1024 or 2048).         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_siglip2.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...ds` passed when calling [`Siglip2Model`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_siglip2.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...  self.vision_config = vision_config         self.initializer_factor = 1.0          super().__init__(**kwargs)   __all...

[View in documentation](configuration_siglip2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`Siglip2Model`].         hi...

[View in documentation](configuration_siglip2.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_siglip2.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_siglip2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_siglip2.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         max_position_embeddings (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_siglip2.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "siglip2_text_model"     base_config_key = "tex...

[View in documentation](configuration_siglip2.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_siglip2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_siglip2.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_siglip2.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...  Number of channels in the input images.         num_patches (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_siglip2.py_docs.md)

### `openai`

Occurrences: 1

Context: ...s differs from `CLIPTokenizer`'s default and from openai/siglip2         # See https://github.com/huggingf...

[View in documentation](configuration_siglip2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         pad_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_siglip2.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...number of patches in the image with the size of (`patch_size`, `patch_size`).             The image is resized...

[View in documentation](configuration_siglip2.py_docs.md)

### `projection_size`

Occurrences: 5

Context: ... end-of-sequence token in the vocabulary.         projection_size (`int`, *optional*, defaults to `hidden_size`):  ...

[View in documentation](configuration_siglip2.py_docs.md)

### `quick_gelu`

Occurrences: 2

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`,...

[View in documentation](configuration_siglip2.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...ision)     ```"""      model_type = "siglip2"     sub_configs = {"text_config": Siglip2TextConfig, "vision_conf...

[View in documentation](configuration_siglip2.py_docs.md)

### `text_config`

Occurrences: 13

Context: ...ype = "siglip2_text_model"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_siglip2.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...   This file was automatically generated from src/transformers/models/siglip2/modular_siglip2.py. #             ...

[View in documentation](configuration_siglip2.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...e = "siglip2_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_siglip2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_siglip2.py_docs.md)

