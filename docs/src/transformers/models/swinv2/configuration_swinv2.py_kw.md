# Keywords: configuration_swinv2.py

**File**: `src/transformers/models/swinv2/configuration_swinv2.py`
**Keywords extracted**: 43

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   log...

[View in documentation](configuration_swinv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_swinv2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_swinv2.py_docs.md)

### `Swinv2Config`

Occurrences: 4

Context: ...s   logger = logging.get_logger(__name__)   class Swinv2Config(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](configuration_swinv2.py_docs.md)

### `VisionEncoderDecoderModel`

Occurrences: 1

Context: ..._size attribute in order to make Swinv2 work with VisionEncoderDecoderModel         # this indicates the channel dimension af...

[View in documentation](configuration_swinv2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..."num_hidden_layers": "num_layers",     }      def __init__(         self,         image_size=224,         pa...

[View in documentation](configuration_swinv2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...ted layers in the embeddings and encoder.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_swinv2.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...config     ```"""      model_type = "swinv2"      attribute_map = {         "num_attention_heads": "num_heads",  ...

[View in documentation](configuration_swinv2.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_swinv2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...winv2 Transformer model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_swinv2.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         drop_path_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_swinv2.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...            The number of input channels.         embed_dim (`int`, *optional*, defaults to 96):             ...

[View in documentation](configuration_swinv2.py_docs.md)

### `encoder_stride`

Occurrences: 4

Context: ...n used by the layer normalization layers.         encoder_stride (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_swinv2.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`, `"relu"`,             `"selu"` and `"gelu_new"` are supported.         use_absolute_embeddings ...

[View in documentation](configuration_swinv2.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_swinv2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...output_features_output_indices   logger = logging.get_logger(__name__)   class Swinv2Config(BackboneConfigMixi...

[View in documentation](configuration_swinv2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ... 0.1):             Stochastic depth rate.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_swinv2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...be added to the queries, keys and values.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_swinv2.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...s=self.stage_names         )         # we set the hidden_size attribute in order to make Swinv2 work with Visio...

[View in documentation](configuration_swinv2.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_swinv2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ition embeddings to the patch embeddings.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_swinv2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_swinv2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import BackboneConfi...

[View in documentation](configuration_swinv2.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...      Size of windows during pretraining.         mlp_ratio (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](configuration_swinv2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "swinv2"      attribute_map = {         "num_at...

[View in documentation](configuration_swinv2.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...l_type = "swinv2"      attribute_map = {         "num_attention_heads": "num_heads",         "num_hidden_layers": "num_...

[View in documentation](configuration_swinv2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_swinv2.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...of each layer in the Transformer encoder.         num_heads (`list(int)`, *optional*, defaults to `[3, 6, 12,...

[View in documentation](configuration_swinv2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...     "num_attention_heads": "num_heads",         "num_hidden_layers": "num_layers",     }      def __init__(         ...

[View in documentation](configuration_swinv2.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...eads": "num_heads",         "num_hidden_layers": "num_layers",     }      def __init__(         self,         ...

[View in documentation](configuration_swinv2.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...e decoder head for masked image modeling.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_swinv2.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](configuration_swinv2.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_swinv2.py_docs.md)

### `pretrained_window_sizes`

Occurrences: 4

Context: ...aults to 7):             Size of windows.         pretrained_window_sizes (`list(int)`, *optional*, defaults to `[0, 0, 0, ...

[View in documentation](configuration_swinv2.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...mensionality to embedding dimensionality.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_swinv2.py_docs.md)

### `stage_names`

Occurrences: 3

Context: ...self.encoder_stride = encoder_stride         self.stage_names = ["stem"] + [f"stage{idx}" for idx in range(1, l...

[View in documentation](configuration_swinv2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... stage.      Example:      ```python     >>> from transformers import Swinv2Config, Swinv2Model      >>> # Initi...

[View in documentation](configuration_swinv2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_swinv2.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         use_absolute_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_swinv2.py_docs.md)

### `window_size`

Occurrences: 4

Context: ...in each layer of the Transformer encoder.         window_size (`int`, *optional*, defaults to 7):             S...

[View in documentation](configuration_swinv2.py_docs.md)

