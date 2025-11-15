# Keywords: configuration_llava_next.py

**File**: `src/transformers/models/llava_next/configuration_llava_next.py`
**Keywords extracted**: 40

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class L...

[View in documentation](configuration_llava_next.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_llava_next.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](configuration_llava_next.py_docs.md)

### `LlamaConfig`

Occurrences: 3

Context: ...nion[AutoConfig, dict]`, *optional*, defaults to `LlamaConfig`):             The config object or dictionary of...

[View in documentation](configuration_llava_next.py_docs.md)

### `LlavaNextConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class LlavaNextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_llava_next.py_docs.md)

### `LlavaNextForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`LlavaNextForConditionalGeneration`]. It is used to instantiate an     Llava-NeXT mo...

[View in documentation](configuration_llava_next.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_llava_next.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...egy not in ["default", "full"]:             raise ValueError(                 "vision_feature_select_strategy ...

[View in documentation](configuration_llava_next.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...AutoConfig, "vision_config": AutoConfig}      def __init__(         self,         vision_config=None,       ...

[View in documentation](configuration_llava_next.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...fig     ```"""      model_type = "llava_next"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_llava_next.py_docs.md)

### `clip_vision_model`

Occurrences: 2

Context: ...["model_type"] = vision_config.get("model_type", "clip_vision_model")             vision_config = CONFIG_MAPPING[visi...

[View in documentation](configuration_llava_next.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...se. """Llava-NeXT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_llava_next.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class LlavaNextConfig(PreTrainedConfi...

[View in documentation](configuration_llava_next.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...          intermediate_size=4096,                 hidden_size=1024,                 patch_size=14,             ...

[View in documentation](configuration_llava_next.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 7

Context: ... to form the             vision features.         image_grid_pinpoints (`List`, *optional*, defaults to `[[336, 672], [6...

[View in documentation](configuration_llava_next.py_docs.md)

### `image_seq_length`

Occurrences: 4

Context: ...nd output word embeddings should be tied.         image_seq_length (`int`, *optional*, defaults to 576):            ...

[View in documentation](configuration_llava_next.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...4,                 patch_size=14,                 image_size=336,                 num_hidden_layers=24,       ...

[View in documentation](configuration_llava_next.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...ype = "llava_next"     attribute_map = {         "image_token_id": "image_token_index",     }     sub_configs = {"...

[View in documentation](configuration_llava_next.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ...bject or dictionary of the text backbone.         image_token_index (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_llava_next.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...FIG_MAPPING["clip_vision_model"](                 intermediate_size=4096,                 hidden_size=1024,          ...

[View in documentation](configuration_llava_next.py_docs.md)

### `llava_next`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "llava_next"     attribute_map = {         "image_token_id": ...

[View in documentation](configuration_llava_next.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_llava_next.py_docs.md)

### `model_type`

Occurrences: 7

Context: ... >>> configuration = model.config     ```"""      model_type = "llava_next"     attribute_map = {         "ima...

[View in documentation](configuration_llava_next.py_docs.md)

### `multimodal_projector_bias`

Occurrences: 4

Context: ...  Sequence length of one image embedding.         multimodal_projector_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_llava_next.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...            num_hidden_layers=24,                 num_attention_heads=16,                 vocab_size=32000,            ...

[View in documentation](configuration_llava_next.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...,                 image_size=336,                 num_hidden_layers=24,                 num_attention_heads=16,      ...

[View in documentation](configuration_llava_next.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...                hidden_size=1024,                 patch_size=14,                 image_size=336,              ...

[View in documentation](configuration_llava_next.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...                vocab_size=32000,                 projection_dim=768,             )          self.vision_config = ...

[View in documentation](configuration_llava_next.py_docs.md)

### `projector_hidden_act`

Occurrences: 4

Context: ...e token index to encode the image prompt.         projector_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_llava_next.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "image_token_id": "image_token_index",     }     sub_configs = {"text_config": AutoConfig, "vision_config": Au...

[View in documentation](configuration_llava_next.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...ect or dictionary of the vision backbone.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_llava_next.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...           of the form `(height, width)`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_llava_next.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...jector.      Example:      ```python     >>> from transformers import LlavaNextForConditionalGeneration, LlavaNe...

[View in documentation](configuration_llava_next.py_docs.md)

### `vision_config`

Occurrences: 15

Context: ...Config`] for more information.      Args:         vision_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](configuration_llava_next.py_docs.md)

### `vision_feature_layer`

Occurrences: 4

Context: ...ull"`, the full vision features are used.         vision_feature_layer (`Union[int, list[int]]`, *optional*, defaults to...

[View in documentation](configuration_llava_next.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 7

Context: ...unction used by the multimodal projector.         vision_feature_select_strategy (`str`, *optional*, defaults to `"default"`):    ...

[View in documentation](configuration_llava_next.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...          num_attention_heads=16,                 vocab_size=32000,                 projection_dim=768,       ...

[View in documentation](configuration_llava_next.py_docs.md)

