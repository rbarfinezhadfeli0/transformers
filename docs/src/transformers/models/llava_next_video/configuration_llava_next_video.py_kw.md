# Keywords: configuration_llava_next_video.py

**File**: `src/transformers/models/llava_next_video/configuration_llava_next_video.py`
**Keywords extracted**: 43

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...eTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class LlavaNextVideoConfig(PreTrainedConfig):  ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ..._utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class LlavaNextVideoConfig(PreTrain...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `LlamaConfig`

Occurrences: 3

Context: ...nion[AutoConfig, dict]`, *optional*, defaults to `LlamaConfig`):             The config object or dictionary of...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `LlavaNextVideoConfig`

Occurrences: 4

Context: ... ..auto import CONFIG_MAPPING, AutoConfig   class LlavaNextVideoConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `LlavaNextVideoForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`LlavaNextVideoForConditionalGeneration`]. It is used to instantiate an     Llava-NeXT mo...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... the License.  from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   c...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...egy not in ["default", "full"]:             raise ValueError(                 "vision_feature_select_strategy ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...AutoConfig, "vision_config": AutoConfig}      def __init__(         self,         vision_config=None,       ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...  ```"""      model_type = "llava_next_video"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `clip_vision_model`

Occurrences: 2

Context: ...["model_type"] = vision_config.get("model_type", "clip_vision_model")             vision_config = CONFIG_MAPPING[visi...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...          intermediate_size=4096,                 hidden_size=1024,                 patch_size=14,             ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 7

Context: ... to form the             vision features.         image_grid_pinpoints (`List`, *optional*, defaults to `[[336, 672], [6...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `image_seq_length`

Occurrences: 4

Context: ...ide used in the pooling layer for videos.         image_seq_length (`int`, *optional*, defaults to 576):            ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...4,                 patch_size=14,                 image_size=336,                 num_hidden_layers=24,       ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ..."llava_next_video"     attribute_map = {         "image_token_id": "image_token_index",         "video_token_id": ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ...bject or dictionary of the text backbone.         image_token_index (`int`, *optional*, defaults to 32001):          ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...FIG_MAPPING["clip_vision_model"](                 intermediate_size=4096,                 hidden_size=1024,          ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `llava_next_video`

Occurrences: 2

Context: ...omatically generated from src/transformers/models/llava_next_video/modular_llava_next_video.py. #               Do N...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `model_type`

Occurrences: 7

Context: ... >>> configuration = model.config     ```"""      model_type = "llava_next_video"     attribute_map = {       ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `modular_llava_next_video`

Occurrences: 2

Context: ...ted from src/transformers/models/llava_next_video/modular_llava_next_video.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `multimodal_projector_bias`

Occurrences: 4

Context: ...unction used by the multimodal projector.         multimodal_projector_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...            num_hidden_layers=24,                 num_attention_heads=16,                 vocab_size=32000,            ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...,                 image_size=336,                 num_hidden_layers=24,                 num_attention_heads=16,      ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...                hidden_size=1024,                 patch_size=14,                 image_size=336,              ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...                vocab_size=32000,                 projection_dim=768,             )          self.vision_config = ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `projector_hidden_act`

Occurrences: 4

Context: ...e token index to encode the image prompt.         projector_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `spatial_pool_mode`

Occurrences: 4

Context: ...o token index to encode the image prompt.         spatial_pool_mode (`str`, *optional*, defaults to `"average"`):    ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `spatial_pool_stride`

Occurrences: 4

Context: ...ideos. Can be "average", "max" or "conv".         spatial_pool_stride (`int`, *optional*, defaults to 2):             S...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "video_token_id": "video_token_index",     }     sub_configs = {"text_config": AutoConfig, "vision_config": Au...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...ect or dictionary of the vision backbone.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...           of the form `(height, width)`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/llava_next_video/modular_llava_next_video....

[View in documentation](configuration_llava_next_video.py_docs.md)

### `video_seq_length`

Occurrences: 4

Context: ...  Sequence length of one image embedding.         video_seq_length (`int`, *optional*, defaults to 288):            ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `video_token_id`

Occurrences: 1

Context: ...  "image_token_id": "image_token_index",         "video_token_id": "video_token_index",     }     sub_configs = {"...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `video_token_index`

Occurrences: 5

Context: ...nd output word embeddings should be tied.         video_token_index (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `vision_config`

Occurrences: 15

Context: ...Config`] for more information.      Args:         vision_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `vision_feature_layer`

Occurrences: 4

Context: ...ull"`, the full vision features are used.         vision_feature_layer (`Union[int, list[int]]`, *optional*, defaults to...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 7

Context: ... to use bias in the multimodal projector.         vision_feature_select_strategy (`str`, *optional*, defaults to `"default"`):    ...

[View in documentation](configuration_llava_next_video.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...          num_attention_heads=16,                 vocab_size=32000,                 projection_dim=768,       ...

[View in documentation](configuration_llava_next_video.py_docs.md)

