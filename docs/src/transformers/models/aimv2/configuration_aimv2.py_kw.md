# Keywords: configuration_aimv2.py

**File**: `src/transformers/models/aimv2/configuration_aimv2.py`
**Keywords extracted**: 50

---

## Keyword Index

### `Aimv2Config`

Occurrences: 8

Context: ...         self.rms_norm_eps = rms_norm_eps   class Aimv2Config(PreTrainedConfig):     r"""     [`Aimv2Config`] i...

[View in documentation](configuration_aimv2.py_docs.md)

### `Aimv2TextConfig`

Occurrences: 10

Context: ...rm_eps         self.is_native = is_native   class Aimv2TextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_aimv2.py_docs.md)

### `Aimv2VisionConfig`

Occurrences: 12

Context: ...g   logger = logging.get_logger(__name__)   class Aimv2VisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_aimv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2025 Apple Inc. and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_aimv2.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...imitations under the License.  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_aimv2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_aimv2.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 1

Context: ...:      ```python     >>> from transformers import SiglipVisionConfig, SiglipVisionModel      >>> # Initializing a Aimv...

[View in documentation](configuration_aimv2.py_docs.md)

### `SiglipVisionModel`

Occurrences: 1

Context: ... >>> from transformers import SiglipVisionConfig, SiglipVisionModel      >>> # Initializing a Aimv2VisionConfig with ...

[View in documentation](configuration_aimv2.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...l"     base_config_key = "vision_config"      def __init__(         self,         hidden_size: int = 1024,  ...

[View in documentation](configuration_aimv2.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...lon used by the rms normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_aimv2.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...```"""      model_type = "aimv2_vision_model"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_aimv2.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...d of the padding token in the vocabulary.         bos_token_id (`int`, *optional*, defaults to 49406):          ...

[View in documentation](configuration_aimv2.py_docs.md)

### `config_text`

Occurrences: 2

Context: ...a AIMv2Text and AIMv2Vision configuration     >>> config_text = Aimv2TextConfig()     >>> config_vision = Aimv2...

[View in documentation](configuration_aimv2.py_docs.md)

### `config_vision`

Occurrences: 2

Context: ...n     >>> config_text = Aimv2TextConfig()     >>> config_vision = Aimv2VisionConfig()      >>> config = Aimv2Conf...

[View in documentation](configuration_aimv2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...he License.  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_aimv2.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ning-of-sequence token in the vocabulary.         eos_token_id (`int`, *optional*, defaults to 49407):          ...

[View in documentation](configuration_aimv2.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         initializ...

[View in documentation](configuration_aimv2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class Aimv2VisionConfig(PreTrainedCon...

[View in documentation](configuration_aimv2.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...o add a bias to the Linear layers or Not.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_aimv2.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_aimv2.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...  Number of channels in the input images.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_aimv2.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ..."gelu_new"` `"quick_gelu"` are supported.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_aimv2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`Aimv2Model`].         hidd...

[View in documentation](configuration_aimv2.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 2816):           ...

[View in documentation](configuration_aimv2.py_docs.md)

### `is_native`

Occurrences: 4

Context: ...her to use Attention Pooling Head or Not.         is_native (`str`, *optional*, defaults to `False`):        ...

[View in documentation](configuration_aimv2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class A...

[View in documentation](configuration_aimv2.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...to 2.6592):             The initial value of the *logit_scale* parameter.         kwargs (*optional*):         ...

[View in documentation](configuration_aimv2.py_docs.md)

### `logit_scale_init_value`

Occurrences: 4

Context: ...ity of text and vision projection layers.         logit_scale_init_value (`float`, *optional*, defaults to 2.6592):       ...

[View in documentation](configuration_aimv2.py_docs.md)

### `max_logit_scale`

Occurrences: 1

Context: ..._init_value = logit_scale_init_value         self.max_logit_scale = 100.0         if text_config is None:          ...

[View in documentation](configuration_aimv2.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ... end-of-sequence token in the vocabulary.         max_position_embeddings (`int`, *optional*, defaults to 77):             ...

[View in documentation](configuration_aimv2.py_docs.md)

### `mlp_bias`

Occurrences: 8

Context: ...d a bias to the queries, keys and values.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_aimv2.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "aimv2_vision_model"     base_config_key = "vis...

[View in documentation](configuration_aimv2.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_aimv2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_aimv2.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_aimv2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ..."gelu_new"` `"quick_gelu"` are supported.         pad_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_aimv2.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](configuration_aimv2.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...used to initialize [`Aimv2VisionConfig`].         projection_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_aimv2.py_docs.md)

### `qkv_bias`

Occurrences: 8

Context: ...ut ratio for the attention probabilities.         qkv_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_aimv2.py_docs.md)

### `quick_gelu`

Occurrences: 2

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         initializer_range (`floa...

[View in documentation](configuration_aimv2.py_docs.md)

### `rms_norm_eps`

Occurrences: 8

Context: ...     The size (resolution) of each patch.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_aimv2.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ..._vision)     ```"""      model_type = "aimv2"     sub_configs = {"text_config": Aimv2TextConfig, "vision_config...

[View in documentation](configuration_aimv2.py_docs.md)

### `text_config`

Occurrences: 13

Context: ..._type = "aimv2_text_model"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_aimv2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/aimv2/modular_aimv2.py. #               Do...

[View in documentation](configuration_aimv2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_aimv2.py_docs.md)

### `use_head`

Occurrences: 4

Context: ...the for initializing all weight matrices.         use_head (`str`, *optional*, defaults to `True`):         ...

[View in documentation](configuration_aimv2.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...ype = "aimv2_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_aimv2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 49408):          ...

[View in documentation](configuration_aimv2.py_docs.md)

