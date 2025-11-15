# Keywords: configuration_florence2.py

**File**: `src/transformers/models/florence2/configuration_florence2.py`
**Keywords extracted**: 42

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class F...

[View in documentation](configuration_florence2.py_docs.md)

### `BartConfig`

Occurrences: 2

Context: ...nalGeneration, Florence2Config, CLIPVisionConfig, BartConfig      >>> # Initializing a clip-like vision config...

[View in documentation](configuration_florence2.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_florence2.py_docs.md)

### `Florence2Config`

Occurrences: 4

Context: ...ction          super().__init__(**kwargs)   class Florence2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_florence2.py_docs.md)

### `Florence2ForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Florence2ForConditionalGeneration`]. It is used to instantiate an     Florence-2 mo...

[View in documentation](configuration_florence2.py_docs.md)

### `Florence2VisionConfig`

Occurrences: 9

Context: ...g   logger = logging.get_logger(__name__)   class Florence2VisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_florence2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Microsoft and the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_florence2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...r the License. from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_florence2.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...`"""      model_type = "florence_vision"      def __init__(         self,         in_channels=3,         dep...

[View in documentation](configuration_florence2.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...dd a learnable bias to query, key, value.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_florence2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ions and # limitations under the License. from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_florence2.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...            The window size of the model.         drop_path_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_florence2.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...ization before the patch embedding layer.         embed_dim (`Tuple[int]`, *optional*, defaults to `(128, 256...

[View in documentation](configuration_florence2.py_docs.md)

### `florence_vision`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "florence_vision"      def __init__(         self,         in_chan...

[View in documentation](configuration_florence2.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         projection_dim (`int`, *...

[View in documentation](configuration_florence2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class Florence2VisionConfig(PreTraine...

[View in documentation](configuration_florence2.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ... to initialize [`Florence2VisionConfig`].         image_token_id (`int`, *optional*, defaults to 51289):          ...

[View in documentation](configuration_florence2.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...Config`] for more information.      Args:         in_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_florence2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...guration of the image position embedding.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_florence2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ...e token index to encode the image prompt.         is_encoder_decoder (bool, optional, *optional*, defaults to `True`):...

[View in documentation](configuration_florence2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_florence2.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...uration of the visual temporal embedding.         max_position_embeddings (`int`, *optional*, defaults to 50):             ...

[View in documentation](configuration_florence2.py_docs.md)

### `max_temporal_embeddings`

Occurrences: 4

Context: ...   The dimension of the projection layer.         max_temporal_embeddings (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_florence2.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ... The dropout rate of the drop path layer.         mlp_ratio (`int`, *optional*, defaults to 4.0):            ...

[View in documentation](configuration_florence2.py_docs.md)

### `model_type`

Occurrences: 5

Context: ... >>> configuration = model.config     ```"""      model_type = "florence_vision"      def __init__(         se...

[View in documentation](configuration_florence2.py_docs.md)

### `num_groups`

Occurrences: 4

Context: ...           The number of attention heads.         num_groups (`Tuple[int]`, *optional*, defaults to `(4, 8, 16...

[View in documentation](configuration_florence2.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...    The dimension of the embedding layer.         num_heads (`Tuple[int]`, *optional*, defaults to `(4, 8, 16...

[View in documentation](configuration_florence2.py_docs.md)

### `patch_padding`

Occurrences: 4

Context: ...           The patch stride of the image.         patch_padding (`Tuple[int]`, *optional*, defaults to `(3, 1, 1,...

[View in documentation](configuration_florence2.py_docs.md)

### `patch_prenorm`

Occurrences: 4

Context: ...          The patch padding of the image.         patch_prenorm (`Tuple[bool]`, *optional*, defaults to `(False, ...

[View in documentation](configuration_florence2.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...1)`):             The depth of the model.         patch_size (`Tuple[int]`, *optional*, defaults to `(7, 3, 3,...

[View in documentation](configuration_florence2.py_docs.md)

### `patch_stride`

Occurrences: 4

Context: ...             The patch size of the image.         patch_stride (`Tuple[int]`, *optional*, defaults to `(4, 2, 2,...

[View in documentation](configuration_florence2.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         projection_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_florence2.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...Ratio of mlp hidden dim to embedding dim.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_florence2.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...nfig     ```"""      model_type = "florence2"     sub_configs = {         "text_config": AutoConfig,         "v...

[View in documentation](configuration_florence2.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...Config`] for more information.      Args:         text_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](configuration_florence2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/florence2/modular_florence2.py. #         ...

[View in documentation](configuration_florence2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.     Example...

[View in documentation](configuration_florence2.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...ptions used to initialize [`AutoConfig`].         vision_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](configuration_florence2.py_docs.md)

### `window_size`

Occurrences: 4

Context: ... 32)`):             The number of groups.         window_size (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_florence2.py_docs.md)

