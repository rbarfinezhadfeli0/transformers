# Keywords: configuration_internvl.py

**File**: `src/transformers/models/internvl/configuration_internvl.py`
**Keywords extracted**: 49

---

## Keyword Index

### `AutoConfig`

Occurrences: 4

Context: ...eTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class InternVLVisionConfig(PreTrainedConfig):  ...

[View in documentation](configuration_internvl.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ..._utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class InternVLVisionConfig(PreTrain...

[View in documentation](configuration_internvl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_internvl.py_docs.md)

### `InternVLConfig`

Occurrences: 4

Context: ... self.use_mean_pooling = use_mean_pooling   class InternVLConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_internvl.py_docs.md)

### `InternVLForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`InternVLForConditionalGeneration`]. It is used to instantiate a     InternVL model...

[View in documentation](configuration_internvl.py_docs.md)

### `InternVLVisionConfig`

Occurrences: 8

Context: ... ..auto import CONFIG_MAPPING, AutoConfig   class InternVLVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_internvl.py_docs.md)

### `InternVisonConfig`

Occurrences: 1

Context: ...ion[AutoConfig, dict]`,  *optional*, defaults to `InternVisonConfig`):             The config object or dictionary of...

[View in documentation](configuration_internvl.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...the License.   from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   c...

[View in documentation](configuration_internvl.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...n"     base_config_key = "vision_config"      def __init__(         self,         hidden_size=1024,         ...

[View in documentation](configuration_internvl.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_internvl.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_internvl.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...   ```"""      model_type = "internvl_vision"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_internvl.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ns and # limitations under the License.   from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG...

[View in documentation](configuration_internvl.py_docs.md)

### `downsample_ratio`

Occurrences: 4

Context: ...r of image tokens to use per image patch.         downsample_ratio (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_internvl.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_internvl.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_internvl.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_internvl.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ....co/OpenGVLab/InternVL3-1B-hf)      Args:         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_internvl.py_docs.md)

### `image_seq_length`

Occurrences: 4

Context: ...e token index to encode the image prompt.         image_seq_length (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_internvl.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...n used by the layer normalization layers.         image_size (`int` or `list[int]`, *optional*, defaults to `[...

[View in documentation](configuration_internvl.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...bject or dictionary of the text backbone.         image_token_id (`int`, *optional*, defaults to 151667):         ...

[View in documentation](configuration_internvl.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...out probability for the projection layer.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_internvl.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... and keys before the attention operation.         intermediate_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_internvl.py_docs.md)

### `internvl_vision`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "internvl_vision"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_internvl.py_docs.md)

### `layer_norm`

Occurrences: 3

Context: ...      norm_type (`str`, *optional*, defaults to `"layer_norm"`):             The type of normalization to use ...

[View in documentation](configuration_internvl.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...r. Can be `"layer_norm"` or `"rms_norm"`.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_internvl.py_docs.md)

### `layer_scale_init_value`

Occurrences: 4

Context: ... BERT-style absolute position embeddings.         layer_scale_init_value (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_internvl.py_docs.md)

### `model_type`

Occurrences: 5

Context: ... >>> configuration = model.config     ```"""      model_type = "internvl_vision"     base_config_key = "vision...

[View in documentation](configuration_internvl.py_docs.md)

### `norm_type`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         norm_type (`str`, *optional*, defaults to `"layer_norm"`): ...

[View in documentation](configuration_internvl.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_internvl.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_internvl.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_internvl.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ...     The size (resolution) of each image.         patch_size (`int` or `list[int]`, *optional*, defaults to `[...

[View in documentation](configuration_internvl.py_docs.md)

### `projection_dropout`

Occurrences: 4

Context: ...ropout probability for attention weights.         projection_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_internvl.py_docs.md)

### `projector_hidden_act`

Occurrences: 4

Context: ... Factor by which to downsample the image.         projector_hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_internvl.py_docs.md)

### `rms_norm`

Occurrences: 1

Context: ...to use in the encoder. Can be `"layer_norm"` or `"rms_norm"`.         layer_norm_eps (`float`, *optional*, d...

[View in documentation](configuration_internvl.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "internvl"     sub_configs = {"text_config": AutoConfig, "vision_config": In...

[View in documentation](configuration_internvl.py_docs.md)

### `text_config`

Occurrences: 13

Context: ...ect or dictionary of the vision backbone.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_internvl.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...n head.      Example:      ```python     >>> from transformers import InternVLVisionConfig, InternVLVisionModel ...

[View in documentation](configuration_internvl.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         nor...

[View in documentation](configuration_internvl.py_docs.md)

### `use_absolute_position_embeddings`

Occurrences: 4

Context: ...e a mask token for masked image modeling.         use_absolute_position_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_internvl.py_docs.md)

### `use_mask_token`

Occurrences: 4

Context: ...            The number of input channels.         use_mask_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_internvl.py_docs.md)

### `use_mean_pooling`

Occurrences: 4

Context: ... for large. Set 0 to disable layer scale.         use_mean_pooling (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_internvl.py_docs.md)

### `use_qk_norm`

Occurrences: 4

Context: ...d a bias to the queries, keys and values.         use_qk_norm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_internvl.py_docs.md)

### `vision_config`

Occurrences: 12

Context: ...l_type = "internvl_vision"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_internvl.py_docs.md)

### `vision_feature_layer`

Occurrences: 4

Context: ...on (function or string) in the projector.         vision_feature_layer (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_internvl.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 4

Context: ...f the layer to use as the image features.         vision_feature_select_strategy (`str`, *optional*, defaults to `"default"`):    ...

[View in documentation](configuration_internvl.py_docs.md)

