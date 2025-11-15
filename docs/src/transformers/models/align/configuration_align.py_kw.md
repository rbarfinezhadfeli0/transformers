# Keywords: configuration_align.py

**File**: `src/transformers/models/align/configuration_align.py`
**Keywords extracted**: 64

---

## Keyword Index

### `AlignConfig`

Occurrences: 8

Context: ...idden_layers = sum(num_block_repeats) * 4   class AlignConfig(PreTrainedConfig):     r"""     [`AlignConfig`] i...

[View in documentation](configuration_align.py_docs.md)

### `AlignModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`AlignModel`]. It is used to     instantiate a ALIGN model ac...

[View in documentation](configuration_align.py_docs.md)

### `AlignTextConfig`

Occurrences: 13

Context: ...g   logger = logging.get_logger(__name__)   class AlignTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_align.py_docs.md)

### `AlignTextModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`AlignTextModel`]. It is used to instantiate a     ALIGN text enc...

[View in documentation](configuration_align.py_docs.md)

### `AlignVisionConfig`

Occurrences: 13

Context: ...         self.pad_token_id = pad_token_id   class AlignVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_align.py_docs.md)

### `AlignVisionModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`AlignVisionModel`]. It is used to instantiate a     ALIGN vision e...

[View in documentation](configuration_align.py_docs.md)

### `EfficientNet`

Occurrences: 1

Context: ...hitecture. The default values are copied     from EfficientNet (efficientnet-b7)      Configuration objects inhe...

[View in documentation](configuration_align.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_align.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_align.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...del"     base_config_key = "text_config"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_align.py_docs.md)

### `align_text_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "align_text_model"     base_config_key = "text_config"      def __i...

[View in documentation](configuration_align.py_docs.md)

### `align_vision_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "align_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_align.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_align.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...  ```"""      model_type = "align_text_model"     base_config_key = "text_config"      def __init__(         self, ...

[View in documentation](configuration_align.py_docs.md)

### `batch_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         batch_norm_eps (`float`, *optional*, defaults to 1e-3):         ...

[View in documentation](configuration_align.py_docs.md)

### `batch_norm_momentum`

Occurrences: 4

Context: ...n used by the batch normalization layers.         batch_norm_momentum (`float`, *optional*, defaults to 0.99):         ...

[View in documentation](configuration_align.py_docs.md)

### `config_text`

Occurrences: 2

Context: ...zing ALIGN Text and Vision configurations     >>> config_text = AlignTextConfig()     >>> config_vision = Align...

[View in documentation](configuration_align.py_docs.md)

### `config_vision`

Occurrences: 2

Context: ...s     >>> config_text = AlignTextConfig()     >>> config_vision = AlignVisionConfig()      >>> config = AlignConf...

[View in documentation](configuration_align.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...License. """ALIGN model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_align.py_docs.md)

### `depth_coefficient`

Occurrences: 4

Context: ...fficient for network width at each stage.         depth_coefficient (`float`, *optional*, defaults to 3.1):          ...

[View in documentation](configuration_align.py_docs.md)

### `depth_divisor`

Occurrences: 4

Context: ...fficient for network depth at each stage.         depth_divisor `int`, *optional*, defaults to 8):             A ...

[View in documentation](configuration_align.py_docs.md)

### `depthwise_padding`

Occurrences: 4

Context: ...d in each block for convolutional layers.         depthwise_padding (`list[int]`, *optional*, defaults to `[]`):     ...

[View in documentation](configuration_align.py_docs.md)

### `drop_connect_rate`

Occurrences: 4

Context: ...m used by the batch normalization layers.         drop_connect_rate (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_align.py_docs.md)

### `expand_ratios`

Occurrences: 4

Context: ...umber of times each block is to repeated.         expand_ratios (`list[int]`, *optional*, defaults to `[1, 6, 6, ...

[View in documentation](configuration_align.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_align.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class AlignTextConfig(PreTrainedConfi...

[View in documentation](configuration_align.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_align.py_docs.md)

### `hidden_dim`

Occurrences: 4

Context: ...w"`, `"silu"` and `"mish"` are supported.         hidden_dim (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_align.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_align.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...` passed when calling [`AlignTextModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_align.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...            The number of input channels.         image_size (`int`, *optional*, defaults to 600):            ...

[View in documentation](configuration_align.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...of kernel sizes to be used in each block.         in_channels (`list[int]`, *optional*, defaults to `[32, 16, 2...

[View in documentation](configuration_align.py_docs.md)

### `initializer_range`

Occurrences: 12

Context: ...` passed when calling [`AlignTextModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_align.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`AlignTextModel`].         ...

[View in documentation](configuration_align.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_align.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.      Example:      ```python     >>> from ...

[View in documentation](configuration_align.py_docs.md)

### `kernel_sizes`

Occurrences: 4

Context: ... 8):             A unit of network width.         kernel_sizes (`list[int]`, *optional*, defaults to `[3, 3, 5, ...

[View in documentation](configuration_align.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_align.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class A...

[View in documentation](configuration_align.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_align.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "align_text_model"     base_config_key = "text_...

[View in documentation](configuration_align.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_align.py_docs.md)

### `num_block_repeats`

Occurrences: 5

Context: ...d in each block for convolutional layers.         num_block_repeats (`list[int]`, *optional*, defaults to `[1, 2, 2, ...

[View in documentation](configuration_align.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_align.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_align.py_docs.md)

### `out_channels`

Occurrences: 4

Context: ...d in each block for convolutional layers.         out_channels (`list[int]`, *optional*, defaults to `[16, 24, 4...

[View in documentation](configuration_align.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...n used by the layer normalization layers.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_align.py_docs.md)

### `pooling_type`

Occurrences: 4

Context: ...the layer before the classification head.         pooling_type (`str` or `function`, *optional*, defaults to `"m...

[View in documentation](configuration_align.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...used to initialize [`AlignVisionConfig`].         projection_dim (`int`, *optional*, defaults to 640):            ...

[View in documentation](configuration_align.py_docs.md)

### `squeeze_expansion_ratio`

Occurrences: 4

Context: ...ist of scaling coefficient of each block.         squeeze_expansion_ratio (`float`, *optional*, defaults to 0.25):         ...

[View in documentation](configuration_align.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ..._vision)     ```"""      model_type = "align"     sub_configs = {"text_config": AlignTextConfig, "vision_config...

[View in documentation](configuration_align.py_docs.md)

### `temperature_init_value`

Occurrences: 4

Context: ...ity of text and vision projection layers.         temperature_init_value (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_align.py_docs.md)

### `text_config`

Occurrences: 13

Context: ..._type = "align_text_model"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_align.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`AlignTextModel`].         ...

[View in documentation](configuration_align.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...=True`.      Example:      ```python     >>> from transformers import AlignTextConfig, AlignTextModel      >>> #...

[View in documentation](configuration_align.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 3

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_align.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_align.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_align.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...ype = "align_vision_model"     base_config_key = "vision_config"      def __init__(         self,         num_cha...

[View in documentation](configuration_align.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_align.py_docs.md)

### `width_coefficient`

Occurrences: 4

Context: ...o 600):             The input image size.         width_coefficient (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_align.py_docs.md)

