# Keywords: configuration_vipllava.py

**File**: `src/transformers/models/vipllava/configuration_vipllava.py`
**Keywords extracted**: 38

---

## Keyword Index

### `AutoConfig`

Occurrences: 4

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_vipllava.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_vipllava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...esearch & University of Wisconsin-Madison and the HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](configuration_vipllava.py_docs.md)

### `LlamaConfig`

Occurrences: 3

Context: ...onfig object of the text backbone. Can be any of `LlamaConfig` or `MistralConfig`.         image_token_index (`...

[View in documentation](configuration_vipllava.py_docs.md)

### `MistralConfig`

Occurrences: 1

Context: ...he text backbone. Can be any of `LlamaConfig` or `MistralConfig`.         image_token_index (`int`, *optional*, d...

[View in documentation](configuration_vipllava.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_vipllava.py_docs.md)

### `VipLlava`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """VipLlava model configuration"""  from ...configuration_uti...

[View in documentation](configuration_vipllava.py_docs.md)

### `VipLlavaConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class VipLlavaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_vipllava.py_docs.md)

### `VipLlavaForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`VipLlavaForConditionalGeneration`]. It is used to instantiate an     VipLlava mode...

[View in documentation](configuration_vipllava.py_docs.md)

### `VipLlavaVisionConfig`

Occurrences: 1

Context: ...e information.      Args:         vision_config (`VipLlavaVisionConfig`,  *optional*):             Custom vision config ...

[View in documentation](configuration_vipllava.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...AutoConfig, "vision_config": AutoConfig}      def __init__(         self,         vision_config=None,       ...

[View in documentation](configuration_vipllava.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "vipllava"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_vipllava.py_docs.md)

### `clip_vision_model`

Occurrences: 2

Context: ...["model_type"] = vision_config.get("model_type", "clip_vision_model")             self.vision_config = CONFIG_MAPPING...

[View in documentation](configuration_vipllava.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """VipLlava model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_vipllava.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class VipLlavaConfig(PreTrainedConfig...

[View in documentation](configuration_vipllava.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...          intermediate_size=4096,                 hidden_size=1024,                 patch_size=14,             ...

[View in documentation](configuration_vipllava.py_docs.md)

### `image_seq_length`

Occurrences: 4

Context: ...ayers to select the vision features from.         image_seq_length (`int`, *optional*, defaults to 576):            ...

[View in documentation](configuration_vipllava.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...4,                 patch_size=14,                 image_size=336,                 num_hidden_layers=24,       ...

[View in documentation](configuration_vipllava.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ..._type = "vipllava"     attribute_map = {         "image_token_id": "image_token_index",     }     sub_configs = {"...

[View in documentation](configuration_vipllava.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ... any of `LlamaConfig` or `MistralConfig`.         image_token_index (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_vipllava.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...FIG_MAPPING["clip_vision_model"](                 intermediate_size=4096,                 hidden_size=1024,          ...

[View in documentation](configuration_vipllava.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_vipllava.py_docs.md)

### `model_type`

Occurrences: 7

Context: ... >>> configuration = model.config     ```"""      model_type = "vipllava"     attribute_map = {         "image...

[View in documentation](configuration_vipllava.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...            num_hidden_layers=24,                 num_attention_heads=16,                 vocab_size=32000,            ...

[View in documentation](configuration_vipllava.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...,                 image_size=336,                 num_hidden_layers=24,                 num_attention_heads=16,      ...

[View in documentation](configuration_vipllava.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...                hidden_size=1024,                 patch_size=14,                 image_size=336,              ...

[View in documentation](configuration_vipllava.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...                vocab_size=32000,                 projection_dim=768,             )          if isinstance(text_co...

[View in documentation](configuration_vipllava.py_docs.md)

### `projector_hidden_act`

Occurrences: 4

Context: ...e token index to encode the image prompt.         projector_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_vipllava.py_docs.md)

### `projector_layernorm_eps`

Occurrences: 4

Context: ...unction used by the multimodal projector.         projector_layernorm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_vipllava.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "image_token_id": "image_token_index",     }     sub_configs = {"text_config": AutoConfig, "vision_config": Au...

[View in documentation](configuration_vipllava.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...             Custom vision config or dict         text_config (`Union[AutoConfig, dict]`, *optional*):         ...

[View in documentation](configuration_vipllava.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...edding.      Example:      ```python     >>> from transformers import VipLlavaForConditionalGeneration, VipLlava...

[View in documentation](configuration_vipllava.py_docs.md)

### `vision_config`

Occurrences: 15

Context: ...Config`] for more information.      Args:         vision_config (`VipLlavaVisionConfig`,  *optional*):           ...

[View in documentation](configuration_vipllava.py_docs.md)

### `vision_feature_layers`

Occurrences: 4

Context: ...r norm epsilon of the projector layernorm         vision_feature_layers (`Union[int, list[int]]`, *optional*, defaults to...

[View in documentation](configuration_vipllava.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...          num_attention_heads=16,                 vocab_size=32000,                 projection_dim=768,       ...

[View in documentation](configuration_vipllava.py_docs.md)

