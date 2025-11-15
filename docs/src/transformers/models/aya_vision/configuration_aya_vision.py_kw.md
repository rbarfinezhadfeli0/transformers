# Keywords: configuration_aya_vision.py

**File**: `src/transformers/models/aya_vision/configuration_aya_vision.py`
**Keywords extracted**: 35

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class A...

[View in documentation](configuration_aya_vision.py_docs.md)

### `AyaVision`

Occurrences: 3

Context: ...rmissions and # limitations under the License. """AyaVision model configuration"""  from ...configuration_uti...

[View in documentation](configuration_aya_vision.py_docs.md)

### `AyaVisionConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class AyaVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_aya_vision.py_docs.md)

### `AyaVisionForConditionalGeneration`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`AyaVisionForConditionalGeneration`]. It is used to instantiate an     AyaVision mod...

[View in documentation](configuration_aya_vision.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_aya_vision.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_aya_vision.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 1

Context: ...ion[AutoConfig, dict]`,  *optional*, defaults to `SiglipVisionConfig`):             The config object or dictionary of...

[View in documentation](configuration_aya_vision.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...egy not in ["default", "full"]:             raise ValueError(                 "vision_feature_select_strategy ...

[View in documentation](configuration_aya_vision.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...AutoConfig, "vision_config": AutoConfig}      def __init__(         self,         vision_config=None,       ...

[View in documentation](configuration_aya_vision.py_docs.md)

### `adapter_layer_norm_eps`

Occurrences: 4

Context: ...e factor to apply to the vision features.         adapter_layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_aya_vision.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...rompt.     """      model_type = "aya_vision"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_aya_vision.py_docs.md)

### `aya_vision`

Occurrences: 1

Context: ...code the image prompt.     """      model_type = "aya_vision"     attribute_map = {         "image_token_id": ...

[View in documentation](configuration_aya_vision.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...nse. """AyaVision model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_aya_vision.py_docs.md)

### `downsample_factor`

Occurrences: 4

Context: ...f the layer to select the vision feature.         downsample_factor (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_aya_vision.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class AyaVisionConfig(PreTrainedConfi...

[View in documentation](configuration_aya_vision.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...G_MAPPING["siglip_vision_model"](                 hidden_size=1152,                 intermediate_size=4304,    ...

[View in documentation](configuration_aya_vision.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...4,                 patch_size=14,                 image_size=384,                 num_hidden_layers=26,       ...

[View in documentation](configuration_aya_vision.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...ype = "aya_vision"     attribute_map = {         "image_token_id": "image_token_index",     }     sub_configs = {"...

[View in documentation](configuration_aya_vision.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ...d for layer normalization in the adapter.         image_token_index (`int`, *optional*, defaults to 255036):         ...

[View in documentation](configuration_aya_vision.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...                hidden_size=1152,                 intermediate_size=4304,                 patch_size=14,             ...

[View in documentation](configuration_aya_vision.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_aya_vision.py_docs.md)

### `model_type`

Occurrences: 7

Context: ...en index to encode the image prompt.     """      model_type = "aya_vision"     attribute_map = {         "ima...

[View in documentation](configuration_aya_vision.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...            num_hidden_layers=26,                 num_attention_heads=14,                 vision_use_head=False,       ...

[View in documentation](configuration_aya_vision.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...,                 image_size=384,                 num_hidden_layers=26,                 num_attention_heads=14,      ...

[View in documentation](configuration_aya_vision.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...          intermediate_size=4304,                 patch_size=14,                 image_size=384,              ...

[View in documentation](configuration_aya_vision.py_docs.md)

### `siglip_vision_model`

Occurrences: 2

Context: ...["model_type"] = vision_config.get("model_type", "siglip_vision_model")             vision_config = CONFIG_MAPPING[visi...

[View in documentation](configuration_aya_vision.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "image_token_id": "image_token_index",     }     sub_configs = {"text_config": AutoConfig, "vision_config": Au...

[View in documentation](configuration_aya_vision.py_docs.md)

### `text_config`

Occurrences: 13

Context: ...ect or dictionary of the vision backbone.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_aya_vision.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...Config`] for more information.      Args:         vision_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](configuration_aya_vision.py_docs.md)

### `vision_feature_layer`

Occurrences: 4

Context: ...ull"`, the full vision features are used.         vision_feature_layer (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_aya_vision.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 7

Context: ...bject or dictionary of the text backbone.         vision_feature_select_strategy (`str`, *optional*, defaults to `"full"`):       ...

[View in documentation](configuration_aya_vision.py_docs.md)

### `vision_use_head`

Occurrences: 1

Context: ...          num_attention_heads=14,                 vision_use_head=False,             )          self.vision_config ...

[View in documentation](configuration_aya_vision.py_docs.md)

