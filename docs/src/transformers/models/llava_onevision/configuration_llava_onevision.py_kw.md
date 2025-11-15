# Keywords: configuration_llava_onevision.py

**File**: `src/transformers/models/llava_onevision/configuration_llava_onevision.py`
**Keywords extracted**: 40

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...    logging, ) from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class L...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ....utils import (     logging, ) from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `LlavaOnevisionConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class LlavaOnevisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `LlavaOnevisionForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`LlavaOnevisionForConditionalGeneration`]. It is used to instantiate an     Llava-NeXT mo...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...the License.   from ...configuration_utils import PreTrainedConfig from ...utils import (     logging, ) from ..auto...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 3

Context: ...ion[AutoConfig, dict]`,  *optional*, defaults to `SiglipVisionConfig`):             The config object or dictionary of...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...egy not in ["default", "full"]:             raise ValueError(                 "vision_feature_select_strategy ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...AutoConfig, "vision_config": AutoConfig}      def __init__(         self,         vision_config=None,       ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...   ```"""      model_type = "llava_onevision"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ns and # limitations under the License.   from ...configuration_utils import PreTrainedConfig from ...utils import (   ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class LlavaOnevisionConfig(PreTrained...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...G_MAPPING["siglip_vision_model"](                 hidden_size=1152,                 intermediate_size=4304,    ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 7

Context: ...res. The default value is "anyres_max_9".         image_grid_pinpoints (`List`, *optional*):             A list of possi...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...4,                 patch_size=14,                 image_size=384,                 num_hidden_layers=26,       ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ... "llava_onevision"     attribute_map = {         "image_token_id": "image_token_index",         "video_token_id": ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ...bject or dictionary of the text backbone.         image_token_index (`int`, *optional*, defaults to 151646):         ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...                hidden_size=1152,                 intermediate_size=4304,                 patch_size=14,             ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `llava_onevision`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "llava_onevision"     attribute_map = {         "image_token_id": ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `model_type`

Occurrences: 7

Context: ... >>> configuration = model.config     ```"""      model_type = "llava_onevision"     attribute_map = {        ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `multimodal_projector_bias`

Occurrences: 4

Context: ...nd output word embeddings should be tied.         multimodal_projector_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...            num_hidden_layers=26,                 num_attention_heads=16,                 vision_use_head=False,       ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...,                 image_size=384,                 num_hidden_layers=26,                 num_attention_heads=16,      ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...          intermediate_size=4304,                 patch_size=14,                 image_size=384,              ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `projector_hidden_act`

Occurrences: 4

Context: ...o token index to encode the video prompt.         projector_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `siglip_vision_model`

Occurrences: 2

Context: ...["model_type"] = vision_config.get("model_type", "siglip_vision_model")             vision_config = CONFIG_MAPPING[visi...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "video_token_id": "video_token_index",     }     sub_configs = {"text_config": AutoConfig, "vision_config": Au...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...ect or dictionary of the vision backbone.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...           of the form `(height, width)`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...jector.      Example:      ```python     >>> from transformers import LlavaOnevisionForConditionalGeneration, Ll...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `video_token_id`

Occurrences: 1

Context: ...  "image_token_id": "image_token_index",         "video_token_id": "video_token_index",     }     sub_configs = {"...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `video_token_index`

Occurrences: 5

Context: ...e token index to encode the image prompt.         video_token_index (`int`, *optional*, defaults to 151647):         ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `vision_aspect_ratio`

Occurrences: 4

Context: ... to form the             vision features.         vision_aspect_ratio (`str`, *optional*, defaults to `"anyres_max_9"`)...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `vision_config`

Occurrences: 15

Context: ...Config`] for more information.      Args:         vision_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `vision_feature_layer`

Occurrences: 4

Context: ...ull"`, the full vision features are used.         vision_feature_layer (`Union[int, list[int]]`, *optional*, defaults to...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 7

Context: ...unction used by the multimodal projector.         vision_feature_select_strategy (`str`, *optional*, defaults to `"full"`):       ...

[View in documentation](configuration_llava_onevision.py_docs.md)

### `vision_use_head`

Occurrences: 1

Context: ...          num_attention_heads=16,                 vision_use_head=False,             )          self.vision_config ...

[View in documentation](configuration_llava_onevision.py_docs.md)

