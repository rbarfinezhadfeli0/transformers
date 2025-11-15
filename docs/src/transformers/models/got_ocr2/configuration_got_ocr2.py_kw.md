# Keywords: configuration_got_ocr2.py

**File**: `src/transformers/models/got_ocr2/configuration_got_ocr2.py`
**Keywords extracted**: 55

---

## Keyword Index

### `AutoConfig`

Occurrences: 4

Context: ...eTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class GotOcr2VisionConfig(PreTrainedConfig):   ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ..._utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class GotOcr2VisionConfig(PreTraine...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `GotOcr2Config`

Occurrences: 4

Context: ...tn_indexes         self.mlp_dim = mlp_dim   class GotOcr2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `GotOcr2ForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`GotOcr2ForConditionalGeneration`]. It is used to instantiate a     GotOcr2 model ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `GotOcr2VisionConfig`

Occurrences: 6

Context: ... ..auto import CONFIG_MAPPING, AutoConfig   class GotOcr2VisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `LlamaConfig`

Occurrences: 1

Context: ...nion[AutoConfig, dict]`, *optional*, defaults to `LlamaConfig`):             The config object or dictionary of...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...mitations under the License.   from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   c...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `__init__`

Occurrences: 4

Context: ..."      base_config_key = "vision_config"      def __init__(         self,         hidden_size=768,         o...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "got_ocr2"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...LP layer in the Transformer encoder.     """      base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e License.   from typing import Optional  from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `global_attn_indexes`

Occurrences: 4

Context: ...       Window size for relative position.         global_attn_indexes (`list[int]`, *optional*, defaults to `[2, 5, 8, ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...hes to be extracted from the input image.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `image_seq_length`

Occurrences: 4

Context: ...e token index to encode the image prompt.         image_seq_length (`int`, *optional*, defaults to 576):            ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...   Number of channels in the input image.         image_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ..._type = "got_ocr2"     attribute_map = {         "image_token_id": "image_token_index",     }     sub_configs = {"...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ...bject or dictionary of the text backbone.         image_token_index (`int`, *optional*, defaults to 151859):         ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 1e-10):        ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...                hidden_size=1024,                 intermediate_size=2816,                 num_hidden_layers=24,      ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ... activation function (function or string)         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...               hidden_act="silu",                 max_position_embeddings=32768,                 initializer_range=0.02,   ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `max_window_layers`

Occurrences: 1

Context: ...             sliding_window=4096,                 max_window_layers=21,                 attention_dropout=0.0,       ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `mlp_dim`

Occurrences: 4

Context: ...e indexes of the global attention layers.         mlp_dim (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `model_type`

Occurrences: 4

Context: ... >>> configuration = model.config     ```"""      model_type = "got_ocr2"     attribute_map = {         "image...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...the output channels in the Patch Encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...          num_attention_heads=16,                 num_key_value_heads=16,                 hidden_act="silu",           ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `output_channels`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         output_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...  Sequence length of one image embedding.         pad_token_id (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `patch_size`

Occurrences: 4

Context: .... Target size of the resized input image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...          initializer_range=0.02,                 rms_norm_eps=1e-6,                 use_cache=True,            ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ...            rope_theta=1000000.0,                 rope_parameters=None,                 use_sliding_window=False,  ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...        tie_word_embeddings=True,                 rope_theta=1000000.0,                 rope_parameters=None, ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...        use_sliding_window=False,                 sliding_window=4096,                 max_window_layers=21,      ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "image_token_id": "image_token_index",     }     sub_configs = {"text_config": AutoConfig, "vision_config": Go...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `text_config`

Occurrences: 13

Context: ...ect or dictionary of the vision backbone.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...,                 use_cache=True,                 tie_word_embeddings=True,                 rope_theta=1000000.0,      ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/got_ocr2/modular_got_ocr2.py. #           ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ...1e-10):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         qkv...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sions and # limitations under the License.   from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `use_abs_pos`

Occurrences: 4

Context: ... a bias to query, key, value projections.         use_abs_pos (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...               rms_norm_eps=1e-6,                 use_cache=True,                 tie_word_embeddings=True,  ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `use_rel_pos`

Occurrences: 4

Context: ...ether to use absolute position embedding.         use_rel_pos (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `use_sliding_window`

Occurrences: 1

Context: ...            rope_parameters=None,                 use_sliding_window=False,                 sliding_window=4096,      ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `vision_config`

Occurrences: 12

Context: ...nsformer encoder.     """      base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...config = CONFIG_MAPPING["qwen2"](                 vocab_size=151860,                 hidden_size=1024,        ...

[View in documentation](configuration_got_ocr2.py_docs.md)

### `window_size`

Occurrences: 4

Context: ...ether to use relative position embedding.         window_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](configuration_got_ocr2.py_docs.md)

