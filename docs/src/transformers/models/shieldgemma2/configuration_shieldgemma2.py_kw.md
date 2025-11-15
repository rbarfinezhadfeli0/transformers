# Keywords: configuration_shieldgemma2.py

**File**: `src/transformers/models/shieldgemma2/configuration_shieldgemma2.py`
**Keywords extracted**: 30

---

## Keyword Index

### `AutoConfig`

Occurrences: 4

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... the License.  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `ShieldGemma2Config`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class ShieldGemma2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `ShieldGemma2ForConditionalGeneration`

Occurrences: 1

Context: ...:      ```python     >>> from transformers import ShieldGemma2ForConditionalGeneration, ShieldGemma2Config, SiglipVisionConfig, ShieldGe...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 2

Context: ...mma2ForConditionalGeneration, ShieldGemma2Config, SiglipVisionConfig, ShieldGemma2TextConfig      >>> # Initializing a...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...AutoConfig, "vision_config": AutoConfig}      def __init__(         self,         text_config=None,         ...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...g     ```"""      model_type = "shieldgemma2"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `boi_token_id`

Occurrences: 1

Context: ...  "image_token_id": "image_token_index",         "boi_token_id": "boi_token_index",         "eoi_token_id": "eoi...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `boi_token_index`

Occurrences: 5

Context: ...The number of tokens per image embedding.         boi_token_index (`int`, *optional*, defaults to 255999):         ...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `eoi_token_id`

Occurrences: 1

Context: ...      "boi_token_id": "boi_token_index",         "eoi_token_id": "eoi_token_index",     }     sub_configs = {"te...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `eoi_token_index`

Occurrences: 5

Context: ...age token index to wrap the image prompt.         eoi_token_index (`int`, *optional*, defaults to 256000):         ...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class ShieldGemma2Config(PreTrainedCo...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...e = "shieldgemma2"     attribute_map = {         "image_token_id": "image_token_index",         "boi_token_id": "b...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ...age token index to wrap the image prompt.         image_token_index (`int`, *optional*, defaults to 262144):         ...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...e token index to encode the image prompt.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `mm_tokens_per_image`

Occurrences: 4

Context: ...            Custom vision config or dict.         mm_tokens_per_image (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `model_type`

Occurrences: 7

Context: ... >>> configuration = model.config     ```"""      model_type = "shieldgemma2"     attribute_map = {         "i...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `siglip_vision_model`

Occurrences: 2

Context: ...["model_type"] = vision_config.get("model_type", "siglip_vision_model")             vision_config = CONFIG_MAPPING[visi...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...     "eoi_token_id": "eoi_token_index",     }     sub_configs = {"text_config": AutoConfig, "vision_config": Au...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...Config`] for more information.      Args:         text_config (`Union[ShieldGemma2TextConfig, dict]`, *optional...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...rices.       Example:      ```python     >>> from transformers import ShieldGemma2ForConditionalGeneration, Shie...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.       Examp...

[View in documentation](configuration_shieldgemma2.py_docs.md)

### `vision_config`

Occurrences: 17

Context: ...  The config object of the text backbone.         vision_config (`Union[AutoConfig, dict]`,  *optional*):        ...

[View in documentation](configuration_shieldgemma2.py_docs.md)

