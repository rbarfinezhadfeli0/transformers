# Keywords: configuration_janus.py

**File**: `src/transformers/models/janus/configuration_janus.py`
**Keywords extracted**: 60

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class J...

[View in documentation](configuration_janus.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_janus.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](configuration_janus.py_docs.md)

### `JanusConfig`

Occurrences: 4

Context: ...e_token_embed_dim = image_token_embed_dim   class JanusConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_janus.py_docs.md)

### `JanusForConditionalGeneration`

Occurrences: 2

Context: ...:      ```python     >>> from transformers import JanusForConditionalGeneration, JanusConfig, JanusVisionConfig, JanusVQVAEConfig...

[View in documentation](configuration_janus.py_docs.md)

### `JanusModel`

Occurrences: 1

Context: ...iguration class to store the configuration of a [`JanusModel`]. It is used to instantiate an     Janus model a...

[View in documentation](configuration_janus.py_docs.md)

### `JanusVQVAEConfig`

Occurrences: 11

Context: ... self.num_image_tokens = num_image_tokens   class JanusVQVAEConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_janus.py_docs.md)

### `JanusVisionConfig`

Occurrences: 11

Context: ...g   logger = logging.get_logger(__name__)   class JanusVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_janus.py_docs.md)

### `JanusVisionModel`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`JanusVisionModel`]. It is used to instantiate a     `JanusVisionMo...

[View in documentation](configuration_janus.py_docs.md)

### `LlamaConfig`

Occurrences: 4

Context: ...nion[AutoConfig, dict]`, *optional*, defaults to `LlamaConfig`):             The config object or dictionary of...

[View in documentation](configuration_janus.py_docs.md)

### `PreTrainedConfig`

Occurrences: 11

Context: ... the License.  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_janus.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...fig = text_config         else:             raise ValueError(                 f"Invalid type for `text_config`...

[View in documentation](configuration_janus.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...l"     base_config_key = "vision_config"      def __init__(         self,         hidden_size=1024,         ...

[View in documentation](configuration_janus.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...mensionality to embedding dimensionality.         attention_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_janus.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...     The size (resolution) of each image.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_janus.py_docs.md)

### `base_channels`

Occurrences: 4

Context: ...o 3):             Number of out channels.         base_channels (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_janus.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...   """      model_type = "janus_vision_model"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_janus.py_docs.md)

### `channel_multiplier`

Occurrences: 4

Context: ... to 128):             Base channel count.         channel_multiplier (`list[int]`, *optional*, defaults to `[1, 1, 2, ...

[View in documentation](configuration_janus.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_janus.py_docs.md)

### `double_latent`

Occurrences: 4

Context: ...           Number of codebook embeddings.         double_latent (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_janus.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...pseek-community/Janus-Pro-1B).      Args:         embed_dim (`int`, *optional*, defaults to 8):             D...

[View in documentation](configuration_janus.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ..., `"gelu"`,             `"relu"`, `"selu"`, and `"gelu_new"` are supported.         mlp_ratio (`float`, *opt...

[View in documentation](configuration_janus.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class JanusVisionConfig(PreTrainedCon...

[View in documentation](configuration_janus.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...n used by the layer normalization layers.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_janus.py_docs.md)

### `hidden_dropout_rate`

Occurrences: 4

Context: ...keys, and values in the attention layers.         hidden_dropout_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_janus.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...dConfig`] for more information.     Args:         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_janus.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...     The size (resolution) of each patch.         image_size (`int`, *optional*, defaults to 384):            ...

[View in documentation](configuration_janus.py_docs.md)

### `image_token_embed_dim`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         image_token_embed_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_janus.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...ject or dictionary of the VQVAE backbone.         image_token_id (`int`, *optional*, defaults to 100581):         ...

[View in documentation](configuration_janus.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...hes the input images can be divided into.         in_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_janus.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ... to normalize the query and key matrices.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_janus.py_docs.md)

### `janus_vision_model`

Occurrences: 1

Context: ...umber of image tokens.     """      model_type = "janus_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_janus.py_docs.md)

### `janus_vqgan`

Occurrences: 1

Context: ...ty of text embeddings.     """      model_type = "janus_vqgan"     base_config_key = "vq_config"      def __ini...

[View in documentation](configuration_janus.py_docs.md)

### `latent_channels`

Occurrences: 4

Context: ...        Whether to use double z channels.         latent_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_janus.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...ropout probability for attention weights.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_janus.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_janus.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...`"selu"`, and `"gelu_new"` are supported.         mlp_ratio (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](configuration_janus.py_docs.md)

### `model_type`

Occurrences: 6

Context: ...             Number of image tokens.     """      model_type = "janus_vision_model"     base_config_key = "vis...

[View in documentation](configuration_janus.py_docs.md)

### `modular_janus`

Occurrences: 2

Context: ...ally generated from src/transformers/models/janus/modular_janus.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_janus.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_janus.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_janus.py_docs.md)

### `num_embeddings`

Occurrences: 4

Context: ... Dimensionality of each embedding vector.         num_embeddings (`int`, *optional*, defaults to 16384):          ...

[View in documentation](configuration_janus.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_janus.py_docs.md)

### `num_image_tokens`

Occurrences: 4

Context: ...r of hidden layers in the aligner module.         num_image_tokens (`int`, *optional*, defaults to 576):            ...

[View in documentation](configuration_janus.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ... Number of channels for the latent space.         num_patches (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_janus.py_docs.md)

### `num_res_blocks`

Occurrences: 4

Context: ... Channel multipliers for each resolution.         num_res_blocks (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_janus.py_docs.md)

### `out_channels`

Occurrences: 4

Context: ...3):             Number of input channels.         out_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_janus.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...            The number of input channels.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_janus.py_docs.md)

### `projection_dim`

Occurrences: 8

Context: ...or fully connected layers in the encoder.         projection_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_janus.py_docs.md)

### `projection_dropout`

Occurrences: 4

Context: ...imensionality of the MLP projection head.         projection_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_janus.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...l.config     ```"""      model_type = "janus"     sub_configs = {         "text_config": AutoConfig,         "v...

[View in documentation](configuration_janus.py_docs.md)

### `text_config`

Occurrences: 20

Context: ...Config`] for more information.      Args:         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_janus.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/janus/modular_janus.py. #               Do...

[View in documentation](configuration_janus.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         pro...

[View in documentation](configuration_janus.py_docs.md)

### `use_qk_norm`

Occurrences: 4

Context: ...out probability for the projection layer.         use_qk_norm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_janus.py_docs.md)

### `vision_config`

Occurrences: 21

Context: ...ype = "janus_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_janus.py_docs.md)

### `vq_config`

Occurrences: 19

Context: ...model_type = "janus_vqgan"     base_config_key = "vq_config"      def __init__(         self,         embed_d...

[View in documentation](configuration_janus.py_docs.md)

