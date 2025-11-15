# Keywords: configuration_video_llava.py

**File**: `src/transformers/models/video_llava/configuration_video_llava.py`
**Keywords extracted**: 44

---

## Keyword Index

### `AutoConfig`

Occurrences: 4

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_video_llava.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_video_llava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...esearch & University of Wisconsin-Madison and the HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](configuration_video_llava.py_docs.md)

### `LanguageBind`

Occurrences: 3

Context: ...yield a similar configuration to that of the like LanguageBind/Video-LLaVA-7B-hf.      e.g. [LanguageBind/Video-...

[View in documentation](configuration_video_llava.py_docs.md)

### `LlamaConfig`

Occurrences: 4

Context: ...onfig object of the text backbone. Can be any of `LlamaConfig` or `MistralConfig`.             Defaults to `Lla...

[View in documentation](configuration_video_llava.py_docs.md)

### `MistralConfig`

Occurrences: 1

Context: ...he text backbone. Can be any of `LlamaConfig` or `MistralConfig`.             Defaults to `LlamaConfig` if not in...

[View in documentation](configuration_video_llava.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_video_llava.py_docs.md)

### `VideoLlava`

Occurrences: 3

Context: ...rmissions and # limitations under the License. """VideoLlava model configuration"""  from ...configuration_uti...

[View in documentation](configuration_video_llava.py_docs.md)

### `VideoLlavaConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class VideoLlavaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_video_llava.py_docs.md)

### `VideoLlavaForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`VideoLlavaForConditionalGeneration`]. It is used to instantiate an     VideoLlava mo...

[View in documentation](configuration_video_llava.py_docs.md)

### `VideoLlavaVisionConfig`

Occurrences: 1

Context: ...e information.      Args:         vision_config (`VideoLlavaVisionConfig`, *optional*):             Custom vision config o...

[View in documentation](configuration_video_llava.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...AutoConfig, "vision_config": AutoConfig}      def __init__(         self,         vision_config=None,       ...

[View in documentation](configuration_video_llava.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...ig     ```"""      model_type = "video_llava"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_video_llava.py_docs.md)

### `clip_vision_model`

Occurrences: 3

Context: ...g:                 vision_config["model_type"] = "clip_vision_model"                 logger.warning("Key=`model_type`...

[View in documentation](configuration_video_llava.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...se. """VideoLlava model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_video_llava.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class VideoLlavaConfig(PreTrainedConf...

[View in documentation](configuration_video_llava.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...          intermediate_size=4096,                 hidden_size=1024,                 patch_size=14,             ...

[View in documentation](configuration_video_llava.py_docs.md)

### `image_seq_length`

Occurrences: 4

Context: ... to form the             vision features.         image_seq_length (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_video_llava.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...4,                 patch_size=14,                 image_size=224,                 num_hidden_layers=24,       ...

[View in documentation](configuration_video_llava.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...pe = "video_llava"     attribute_map = {         "image_token_id": "image_token_index",         "video_token_id": ...

[View in documentation](configuration_video_llava.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ...faults to `LlamaConfig` if not indicated.         image_token_index (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_video_llava.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...FIG_MAPPING["clip_vision_model"](                 intermediate_size=4096,                 hidden_size=1024,          ...

[View in documentation](configuration_video_llava.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_video_llava.py_docs.md)

### `model_type`

Occurrences: 9

Context: ... >>> configuration = model.config     ```"""      model_type = "video_llava"     attribute_map = {         "im...

[View in documentation](configuration_video_llava.py_docs.md)

### `multimodal_projector_bias`

Occurrences: 4

Context: ...  Sequence length of one video embedding.         multimodal_projector_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_video_llava.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...            num_hidden_layers=24,                 num_attention_heads=16,                 vocab_size=32000,            ...

[View in documentation](configuration_video_llava.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...,                 image_size=224,                 num_hidden_layers=24,                 num_attention_heads=16,      ...

[View in documentation](configuration_video_llava.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...                hidden_size=1024,                 patch_size=14,                 image_size=224,              ...

[View in documentation](configuration_video_llava.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...                vocab_size=32000,                 projection_dim=768,             )          if isinstance(text_co...

[View in documentation](configuration_video_llava.py_docs.md)

### `projector_hidden_act`

Occurrences: 4

Context: ...o token index to encode the image prompt.         projector_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_video_llava.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "video_token_id": "video_token_index",     }     sub_configs = {"text_config": AutoConfig, "vision_config": Au...

[View in documentation](configuration_video_llava.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...s to `CLIPVisionConfig` if not indicated.         text_config (`Union[AutoConfig, dict]`, *optional*):         ...

[View in documentation](configuration_video_llava.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...jector.      Example:      ```python     >>> from transformers import VideoLlavaForConditionalGeneration, VideoL...

[View in documentation](configuration_video_llava.py_docs.md)

### `video_llava`

Occurrences: 3

Context: ...lamaConfig()      >>> # Initializing a VideoLlava video_llava-1.5-7b style configuration     >>> configuration ...

[View in documentation](configuration_video_llava.py_docs.md)

### `video_seq_length`

Occurrences: 4

Context: ...  Sequence length of one image embedding.         video_seq_length (`int`, *optional*, defaults to 2056):           ...

[View in documentation](configuration_video_llava.py_docs.md)

### `video_token_id`

Occurrences: 1

Context: ...  "image_token_id": "image_token_index",         "video_token_id": "video_token_index",     }     sub_configs = {"...

[View in documentation](configuration_video_llava.py_docs.md)

### `video_token_index`

Occurrences: 5

Context: ...e token index to encode the image prompt.         video_token_index (`int`, *optional*, defaults to 32001):          ...

[View in documentation](configuration_video_llava.py_docs.md)

### `vision_config`

Occurrences: 15

Context: ...Config`] for more information.      Args:         vision_config (`VideoLlavaVisionConfig`, *optional*):          ...

[View in documentation](configuration_video_llava.py_docs.md)

### `vision_feature_layer`

Occurrences: 4

Context: ...efault" to select features without `CLS`.         vision_feature_layer (`Union[int, list[int]]`, *optional*, defaults to...

[View in documentation](configuration_video_llava.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 4

Context: ...unction used by the multimodal projector.         vision_feature_select_strategy (`str`, *optional*, defaults to `"default"`):    ...

[View in documentation](configuration_video_llava.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...          num_attention_heads=16,                 vocab_size=32000,                 projection_dim=768,       ...

[View in documentation](configuration_video_llava.py_docs.md)

